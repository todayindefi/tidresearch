#!/usr/bin/env python3
"""Hash-bound acceptance for a scoped report release, before upload/activation.
No network, deployment, score changes or human-approval request. Invoke on trusted
local candidate manifests; normal editorial acceptance is an attestation, not proof.
"""
import argparse, hashlib, importlib.util, json, re, sys
from pathlib import Path
spec=importlib.util.spec_from_file_location('policy',Path(__file__).with_name('check-public-report-policy.py'));policy=importlib.util.module_from_spec(spec);spec.loader.exec_module(policy)
def filemap(path):
 x=json.loads(path.read_text());return x if isinstance(x,dict)else {v['path']:v['sha']for v in x}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--files',required=True,type=Path);ap.add_argument('--baseline',required=True,type=Path);ap.add_argument('--root',required=True,type=Path);ap.add_argument('--editorial',required=True,type=Path);ap.add_argument('--out',required=True,type=Path);ap.add_argument('--target',choices=['production','staging'],default='production');args=ap.parse_args()
 new=filemap(args.files);old=filemap(args.baseline);review=json.loads(args.editorial.read_text());assert review.get('accepted')is True and review.get('reviewer'),'editorial acceptance missing';assert review.get('summary_first')and review.get('descriptive_axes')and review.get('scores_and_dates_preserved')and review.get('substantive_limits_preserved'),'editorial criteria missing'
 if review.get('yield_explanation_reviewed') is not True:
  raise ValueError('First-reader yield review missing from editorial acceptance')

 changed={p for p,h in new.items()if old.get(p)!=h};assert not(set(old)-set(new)),'report release must not remove unrelated files';approved=set(review['sha256']);assert {p.lstrip('/')for p in changed}==approved,'changed manifest paths differ from editorial acceptance';inventory={p[:-10]if p.endswith('index.html')else p.rstrip('/')+'/'for p in old};rows=[];failures=[]
 for path in sorted(changed):
  local=(args.root/path.lstrip('/')).resolve();assert local.is_relative_to(args.root.resolve()),'path escape';raw=local.read_bytes();sha=hashlib.sha256(raw).hexdigest();assert hashlib.sha1(raw).hexdigest()==new[path],'candidate manifest hash mismatch';assert sha==review['sha256'][path.lstrip('/')],'editorial hash mismatch'
  is_report=bool(re.match(r'^/(reports|vaults|protocols)/[^/]+/index\.html$',path))
  if is_report:failures+=policy.findings(raw.decode(),path,compiled=True,production=args.target=='production',inventory=inventory)
  else:assert path.lstrip('/')in review.get('support_files',[]),'non-report change not explicitly authorized as support'
  rows.append({'path':path,'sha1':new[path],'sha256':sha,'strict_report_policy':is_report})
 assert any(x['strict_report_policy']for x in rows),'no report artifacts checked'
 result={'policy_version':'public-report-policy-v3','all_passed':not failures,'target':args.target,'checked_artifacts':rows,'editorial_reviewer':review['reviewer'],'editorial_receipt_sha256':hashlib.sha256(args.editorial.read_bytes()).hexdigest(),'failures':failures,'migration_exemptions':False,'no_deployment_performed':True};args.out.write_text(json.dumps(result,indent=2)+'\n');print('report-release:',len(rows),'artifacts;',len(failures),'policy failures');return 1 if failures else 0
if __name__=='__main__':sys.exit(main())
