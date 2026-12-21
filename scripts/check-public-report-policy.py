#!/usr/bin/env python3
"""Reader-facing policy gate. Stdlib only; source + exact release HTML share rules.
A pass supplements editorial review. Migration fingerprints never authorize release.
"""
import argparse, hashlib, html, json, re, sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / 'scripts/public-report-policy-baseline.json'
RULES = {
 'internal-owner': r'\b(?:risk[_ -]?analyst|security[_ -]?analyst|defi[_ -]?analyst|token[_ -]?analyst|pegtracker|dextracker|farm(?:analyst|tracker)|txdecoder)\b',
 'internal-coverage': r'\b(?:internal TIDR reports?|internal assessments?|internal (?:report|assessment) coverage)\b',
 'internal-pipeline': r'\b(?:BM\s+phase\s*\d|DA\s+canonical\s+project|SA\s+(?:reconstructed|reused)|BM[’\']s\s+(?:maintained producer|accounting pin))\b',
 'publishing-process': r'\b(?:no new collection schedule|production activation is created|(?:created|repeated) (?:by|for) this report|(?:this|our) (?:report|page) (?:previously|warns|called|said|takes|owes|was last verified))\b',
 'score-retention': r'\b(?:(?:overall|score|grade|issuer)\s+(?:\d+(?:\.\d+)?(?:/10)?\s+)?(?:retained|stays)|held at\s+\d+(?:\.\d+)?)\b',
 'local-path': r'(?:/home/[^\s<>]+|/tmp/[^\s<>]+|file://[^\s<>]+|(?<!\w)~/[^\s<>]+)',
}
INTERNAL_REPO = re.compile(r'^/(?:todayindefi|danger)/(?:tidresearch|riskanalyst|defianalyst|securityanalyst|pegtracker|dextracker|farmtracker|tokenanalyst)(?:/|$)', re.I)
UPDATE_DATE = re.compile(
 r'\b(?:20\d{2}-\d{2}-\d{2}|(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|'
 r'Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)\.?\s+\d{1,2})\b', re.I)
UPDATE_BLOCK = re.compile(
 r'^(?:[>!\[\] ]+|(?:note|important|warning|tip|caution)\s*[:—–-]\s*)*'
 r'(?:(?:targeted|evidence|editorial|report)\s+)?'
 r'(?:update|refresh|revision|correction|follow[- ]up|closeout)\b', re.I)
UPDATE_LABEL = re.compile(r'\b(?:update|refresh|revision|change log|correction|follow[- ]up|closeout)\b', re.I)
META = re.compile(r'^(?:sources?(?: and|,|$| )|assessment scope|review dates|score interpretation|scoring rationale|revision history)',re.I)

class Prose(HTMLParser):
 def __init__(self, require_body=False, standalone_stcusd=False):
  super().__init__(convert_charrefs=True); self.stack=[]; self.text=[]; self.links=[]; self.active=0; self.suppressed=0; self.require_body=require_body; self.found=False; self.standalone_stcusd=standalone_stcusd
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs); start='prose-report' in attrs.get('class','').split() or (self.standalone_stcusd and tag=='main' and 'shell' in attrs.get('class','').split()); self.stack.append((tag,start,tag in ('script','style','head')))
  if start:self.active+=1;self.found=True
  if tag in ('script','style','head'):self.suppressed+=1
  if (self.active or not self.require_body) and not self.suppressed:
   if tag in ('h1','h2','h3','h4','h5','h6'):self.text.append('\n\n'+('#' * int(tag[1]) + ' '))
   elif tag in ('p','li','tr','br','div','blockquote','aside'):self.text.append('\n\n')
   if tag=='a' and attrs.get('href'):self.links.append(attrs['href'])
  if tag in ('br','hr','img','meta','link','input','source','wbr'):
   self.stack.pop()
 def handle_endtag(self,tag):
  for i in range(len(self.stack)-1,-1,-1):
   if self.stack[i][0]==tag:
    for _,start,sup in self.stack[i:]:
     if start:self.active-=1
     if sup:self.suppressed-=1
    del self.stack[i:];break
  if tag in ('h1','h2','h3','h4','h5','h6','p','li','tr','div','blockquote','aside'):self.text.append('\n\n')
 def handle_data(self,data):
  if not self.suppressed and (self.active or not self.require_body):self.text.append(data)

def split_frontmatter(text):
 m=re.match(r'\A---\s*\n(.*?)\n---\s*\n',text,re.S)
 return (m.group(1),text[m.end():]) if m else ('',text)

def date_field(fm,key):
 m=re.search(r'^'+re.escape(key)+r':\s*[\'\"]?(\d{4}-\d{2}-\d{2})',fm,re.M)
 return m.group(1)if m else None

def destination_problem(url,production=False,inventory=None):
 u=urlsplit(html.unescape(url)); host=(u.hostname or '').lower(); path=unquote(u.path)
 if host in ('localhost','127.0.0.1','0.0.0.0','::1') or re.search(r'^[a-f0-9]{24}--.*\.netlify\.app$',host) or (production and host=='staging.tidresearch.com'):return 'nonpublic-destination'
 if u.scheme=='file':return 'local-path'
 if host in ('github.com','raw.githubusercontent.com') and INTERNAL_REPO.search(path):return 'internal-repository'
 if production and inventory is not None and (not host or host in ('tidresearch.com','www.tidresearch.com')) and re.match(r'^/(reports|vaults|protocols)/[^/]+',path):
  route=path.rstrip('/')+'/'
  if route not in inventory:return 'unpublished-report-destination'
 return None

def findings(text,path,compiled=False,production=False,inventory=None,standalone_stcusd=False):
 fm,body=split_frontmatter(text)if not compiled else ('',text)
 if not compiled:production=bool(re.search(r'^production:\s*true\b',fm,re.M))
 p=Prose(require_body=compiled,standalone_stcusd=standalone_stcusd);p.feed(body)
 if compiled and not p.found:raise ValueError(f'{path}: no .prose-report body; refusing to pass blind')
 if compiled:
  visible=''.join(p.text);links=p.links
  if not visible.strip():raise ValueError(f'{path}: empty report body; refusing to pass blind')
 else:
  # Frontmatter/HTML data attributes are provenance, not visible prose.
  visible=re.sub(r'<[^>]*>',' ',body);visible=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',visible);links=re.findall(r'\]\(([^)]+)\)',body)+p.links
 visible=html.unescape(visible);visible=re.sub(r'[*`_]','',visible)
 out=[];metadata=False;history=False
 headings=re.findall(r'^## ([^\n]+)',visible,re.M)
 rev=next((i for i,h in enumerate(headings)if re.match(r'Revision history',h,re.I)),None)
 if rev is not None and rev!=len(headings)-1:
  context=' | '.join(headings[rev:]);out.append({'path':path,'rule':'revision-order','match':'Revision history is not last','context':context,'fingerprint':hashlib.sha256((path+'\0revision-order\0'+context).encode()).hexdigest()})
 # Detect ATX headings line by line so a heading adjacent to a paragraph is
 # still checked. Only children of the final revision section may use update labels.
 in_revision = False
 revision_level = 0
 for heading in re.finditer(r'^ {0,3}(#{1,6})[ \t]+([^\n]+)', visible, re.M):
  level = len(heading[1])
  title = ' '.join(heading[2].strip(' #').split())
  if in_revision and level <= revision_level:
   in_revision = False
  if re.fullmatch(r'Revision history', title, re.I):
   in_revision, revision_level = True, level
  if not in_revision and UPDATE_DATE.search(title) and UPDATE_LABEL.search(title):
   rule = 'dated-update-heading'
   fingerprint = hashlib.sha256((path+'\0'+rule+'\0'+title).encode()).hexdigest()
   out.append({'path':path,'rule':rule,'match':title,'context':title,'fingerprint':fingerprint})
 for para in re.split(r'\n\s*\n',visible):
  norm=' '.join(para.split()).strip(); head=norm.lstrip('# ').strip()
  if re.match(r'^#{1,3}\s',norm):
   metadata=bool(META.match(head))
   if norm.startswith('## '):history=bool(re.fullmatch(r'Revision history',head,re.I))
  elif not history:
   start=re.sub(r'^(?:[>!\[\] ]+|(?:note|warning|important|tip|caution)\s*[:—–-]\s*)*','',norm,flags=re.I)
   date=UPDATE_DATE.match(start)
   after_date=re.sub(r'^\s*,?\s*20\d{2}\b','',start[date.end():]).lstrip(' ,·:—–-') if date else ''
   dated_label=re.match(r'^(?:[A-Za-z][A-Za-z-]*[ \t]+){0,3}'
                        r'(?:update|refresh|revision|correction|follow[- ]up|closeout)\b',after_date,re.I)
   label=UPDATE_BLOCK.match(start)
   label_date=UPDATE_DATE.match(re.sub(r'^[ :—–(,-]*(?:(?:for|on|as of)\s+)?','',start[label.end():],flags=re.I)) if label else None
   if (date and dated_label) or label_date:
    rule='dated-update-block'
    fingerprint=hashlib.sha256((path+'\0'+rule+'\0'+norm).encode()).hexdigest()
    out.append({'path':path,'rule':rule,'match':norm,'context':norm,'fingerprint':fingerprint})
  for rule,pattern in RULES.items():
   if rule in ('score-retention','publishing-process') and (metadata or history):continue
   for m in re.finditer(pattern,norm,re.I):
    fingerprint=hashlib.sha256((path+'\0'+rule+'\0'+norm).encode()).hexdigest()
    out.append({'path':path,'rule':rule,'match':m.group(),'context':norm,'fingerprint':fingerprint})
 if compiled:
  # Public bytes must not leak local evidence paths even through non-visible attrs/JSON.
  for m in re.finditer(RULES['local-path'],text,re.I):
   context=m.group();out.append({'path':path,'rule':'local-path','match':context,'context':context,'fingerprint':hashlib.sha256((path+'\0local-path\0'+context).encode()).hexdigest()})
  links+=re.findall(r'(?:href|src)=[\"\']([^\"\']+)',text,re.I)
 for url in set(links):
  rule=destination_problem(url,production,inventory)
  if rule:out.append({'path':path,'rule':rule,'match':url,'context':url,'fingerprint':hashlib.sha256((path+'\0'+rule+'\0'+url).encode()).hexdigest()})
 return out

def unaccepted(issues, legacy):
 remaining=Counter(x["fingerprint"] for x in legacy);failures=[]
 for issue in issues:
  key=issue["fingerprint"]
  if issue['rule'] in ('dated-update-heading','dated-update-block'):failures.append(issue)
  elif remaining[key]:remaining[key]-=1
  else:failures.append(issue)
 return failures

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--source',action='store_true');ap.add_argument('--built-root',type=Path);ap.add_argument('--target',choices=['staging','production'],default='production');ap.add_argument('--html',nargs='+',type=Path);ap.add_argument('--production-inventory',type=Path);ap.add_argument('--write-migration-baseline',action='store_true');ap.add_argument('--json',type=Path);ap.add_argument('--stcusd-html-stdin',action='store_true');args=ap.parse_args()
 if args.stcusd_html_stdin:
  if args.html or args.source or args.built_root or args.target!='staging':
   ap.error('standalone stcUSD input is staging-only and cannot be combined with other inputs')
  raw=sys.stdin.buffer.read()
  issues=[x for x in findings(raw.decode(),'/vaults/stcusd/index.html',compiled=True,standalone_stcusd=True)
          if x['rule'] in ('dated-update-heading','dated-update-block','revision-order')]
  for issue in issues:print(f"{issue['rule']}: {issue['match']}",file=sys.stderr)
  return int(bool(issues))
 if not args.source and not args.html and not args.built_root:ap.error('choose --source or --html; compiled release checks are always strict')
 if args.html and args.target=='production' and not args.production_inventory:ap.error('production artifact checks require --production-inventory; never guess that a staging counterpart is live')
 inventory=None
 if args.production_inventory:
  data=json.loads(args.production_inventory.read_text());paths=data.keys()if isinstance(data,dict)else[x['path']for x in data];inventory={p[:-10]if p.endswith('index.html')else p.rstrip('/')+'/'for p in paths}
 issues=[];checked=[]
 if args.built_root:
  for collection in ['reports','vaults','protocols']:
   published=set()
   for src in (ROOT/'src/content'/collection).glob('*.md'):
    fm,_=split_frontmatter(src.read_text());slug=re.search(r'^slug:\s*[\"\']?([^\s\"\']+)',fm,re.M)
    if re.search(r'^production:\s*true\b',fm,re.M):published.update([src.stem,slug.group(1)if slug else src.stem])
   for p in sorted((args.built_root/collection).glob('*/index.html')):
    source=ROOT/'src/content'/collection/(p.parent.name+'.md')
    fm,_=split_frontmatter(source.read_text()) if source.exists() else ('','')
    is_public=p.parent.name in published
    checked.append(str(p));issues+=findings(p.read_text(),collection+'/'+p.parent.name,compiled=True,production=is_public)
  baseline=ROOT/'scripts/public-report-policy-artifact-baseline.json'
 else:baseline=BASELINE
 if args.source:
  for collection in ['reports','vaults','protocols','staging-reports']:
   for p in sorted((ROOT/'src/content'/collection).glob('*.md')):
    rel=str(p.relative_to(ROOT));checked.append(rel)
    text=p.read_text()
    standalone=collection=='staging-reports' and bool(re.match(r'\A<div class="prose-report(?:[ "\t])',text))
    issues+=findings(text,rel,compiled=standalone)
 if args.html:
  for p in args.html:
   checked.append(str(p));issues+=findings(p.read_text(),str(p),compiled=True,production=args.target=='production',inventory=inventory)
 if not checked:raise ValueError('no report files found')
 if args.write_migration_baseline:
  if (not args.source and not args.built_root) or args.html:ap.error('baseline is source migration only; never an artifact release waiver')
  baseline.write_text(json.dumps({'version':1,'note':'Exact paragraph/link fingerprints for untouched legacy content only. No release exemption; never regenerate to accept new findings.','findings':issues},indent=2)+'\n');print('Wrote migration ledger; review exact findings:',len(issues));return 0
 legacy=[]
 if not args.html and baseline.exists():legacy=json.loads(baseline.read_text())['findings']
 failures=issues if args.html else unaccepted(issues,legacy)
 result={'policy_version':'public-report-policy-v3','all_passed':not failures,'checked_paths':checked,'strict_artifact_check':bool(args.html),'checked_sha256':{str(p):hashlib.sha256(Path(p).read_bytes()).hexdigest()for p in args.html or []},'legacy_findings':len(issues)-len(failures),'failures':failures,'editorial_review_still_required':True}
 if args.json:args.json.write_text(json.dumps(result,indent=2)+'\n')
 for x in failures:print(f"{x['path']}: {x['rule']}: {x['match']}",file=sys.stderr)
 print(f"public-report-policy: {len(checked)} files, {len(failures)} failures, {len(issues)-len(failures)} exact legacy findings (not release waivers)")
 return 1 if failures else 0
if __name__=='__main__':sys.exit(main())
