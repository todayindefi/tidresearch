#!/usr/bin/env python3
import importlib.util, unittest, tempfile, subprocess, json, sys, re
from pathlib import Path
spec=importlib.util.spec_from_file_location('policy',Path(__file__).with_name('check-public-report-policy.py'));p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
class PolicyTests(unittest.TestCase):
 def check_bad(self,text,rule):self.assertIn(rule,{x['rule']for x in p.findings(text,'reports/example')})
 def test_retained(self):self.check_bad('Overall **5.5/10 retained.**','score-retention')
 def test_internal_coverage(self):self.check_bad('Five legs lack internal TIDR reports.','internal-coverage')
 def test_owner_variants(self):
  for name in ['SecurityAnalyst','DeFiAnalyst','tokenAnalyst','riskAnalyst','security_analyst']:self.check_bad(name+' supplied it.','internal-owner')
 def test_pipeline(self):self.check_bad('BM phase2 selected evidence.','internal-pipeline')
 def test_local_paths(self):
  for name in ['/home/danger/reports/x.md','/tmp/review.json','file:///home/private']:self.check_bad(name,'local-path')
 def test_staging_production_link(self):self.assertEqual(p.destination_problem('https://staging.tidresearch.com/reports/fxsp/',True),'nonpublic-destination')
 def test_staging_review_link(self):self.assertIsNone(p.destination_problem('https://staging.tidresearch.com/reports/fxsp/',False))
 def test_internal_repo(self):self.assertEqual(p.destination_problem('https://github.com/todayindefi/riskAnalyst/blob/main/x.md'),'internal-repository')
 def test_public_sources(self):
  for u in ['https://github.com/FraxFinance/frax-tokens','https://todayindefi.github.io/backing-monitor/data/x.json']:self.assertIsNone(p.destination_problem(u,True,set()))
 def test_inventory(self):
  self.assertEqual(p.destination_problem('/reports/absent/',True,{'/reports/present/'}),'unpublished-report-destination');self.assertIsNone(p.destination_problem('/reports/present/#details',True,{'/reports/present/'}))
 def test_date_quotes(self):
  for q in ['',"'",'"']:self.assertEqual(p.date_field('date: '+q+'2026-11-27'+q,'date'),'2026-11-27')
 def test_history_and_scope(self):self.assertEqual(p.findings('The ERC-20 previously used another ticker. Ethereum only; remote coverage is unavailable.\n\n## Revision history\n\nOverall 5.5 retained.','reports/example'),[])
 def test_dated_update_headings_in_source(self):
  text = '# Example\n\n## Summary\n### December 16 update\nFacts.\n\n## Revision history\n### December 16 update\nChanges.'
  issues = p.findings(text, 'reports/example')
  self.assertEqual([x['rule'] for x in issues], ['dated-update-heading'])
 def test_dated_update_headings_in_release(self):
  text = '<div class="prose-report"><h2>Liquidity</h2><h4>2026-12-16 refresh</h4><p>Facts.</p><h3>December 16 reserve observation</h3></div>'
  issues = p.findings(text, 'reports/example', compiled=True)
  self.assertEqual([x['rule'] for x in issues], ['dated-update-heading'])
 def test_dated_update_heading_after_history_is_rejected(self):
  text = '## Revision history\n### December 16 correction\n\n## Liquidity\n### Dec. 17 follow-up'
  self.assertEqual({x['rule'] for x in p.findings(text, 'reports/example')}, {'dated-update-heading', 'revision-order'})
 def test_legacy_fingerprint_cannot_be_duplicated(self):
  a=p.findings('Held at 5.5.','reports/example');self.assertEqual(len(p.unaccepted(a+a,a)),1)
 def test_dated_editorial_rules_have_no_baseline_exemption(self):
  rows=p.findings('## December 16 update\n\nDecember 16, 2026 update: fees','reports/example')
  self.assertEqual(len(rows),2)
  self.assertEqual(p.unaccepted(rows,rows),rows)
 def test_exact_fingerprint(self):
  a=p.findings('Held at 5.5.','reports/example')[0]['fingerprint'];b=p.findings('Held at 5.5. A new rationale.','reports/example')[0]['fingerprint'];self.assertNotEqual(a,b)
 def test_compiled_attribute_not_visible(self):self.assertEqual(p.findings('<div class="prose-report" data-source="RiskAnalyst">Public source <a href="https://github.com/liquity/bold">source</a></div>','reports/example',True),[])
 def test_compiled_hidden_path(self):self.assertIn('local-path',{x['rule']for x in p.findings('<script>const x="/home/private";</script><div class="prose-report">Public facts.</div>','reports/example',True)})
 def test_compiled_strict_fails_blind(self):
  with self.assertRaises(ValueError):p.findings('<main>No body selector</main>','reports/example',True)
 def test_compiled_revision_order(self):
  x=p.findings('<div class="prose-report"><h2>Revision history</h2><p>Dated note.</p><h2>Live dashboard</h2></div>','reports/example',True);self.assertIn('revision-order',{v['rule']for v in x})
 def test_compiled_internal_visible(self):self.assertTrue(p.findings('<div class="prose-report"><p>SecurityAnalyst checked this.</p></div>','reports/example',True))
 def test_release_has_no_legacy_allowance(self):self.check_bad('Held at 5.5.','score-retention')
 def test_strict_cli_checks_all_collections(self):
  with tempfile.TemporaryDirectory() as td:
   root=Path(td);inventory=root/'inventory.json';inventory.write_text('{}');paths=[]
   for col in ['reports','vaults','protocols']:
    q=root/col/'example.html';q.parent.mkdir();q.write_text('<div class="prose-report"><h1>Asset</h1><p>Overall 5.5/10 retained.</p></div>');paths.append(str(q))
   receipt=root/'receipt.json';run=subprocess.run([sys.executable,str(Path(__file__).with_name('check-public-report-policy.py')),'--html',*paths,'--production-inventory',str(inventory),'--json',str(receipt)],capture_output=True)
   self.assertEqual(run.returncode,1);data=json.loads(receipt.read_text());self.assertEqual(len(data['failures']),3);self.assertTrue(data['strict_artifact_check'])
 def test_compiled_metadata_does_not_hide_main_process_notes(self):
  self.assertTrue(p.findings('<div class="prose-report"><p>Source review establishes access.</p><p>No new collection schedule is created by this report.</p></div>','reports/example',True))
 def test_actual_format_gate_single_quoted_dates_and_strict_allowance(self):
  root=Path(__file__).resolve().parents[1]
  with tempfile.TemporaryDirectory() as td:
   d=Path(td);reports=d/'src/content/reports';reports.mkdir(parents=True);f=reports/'example.md';f.write_text("---\ndate: '2026-11-27'\nproduction: false\n---\n# Wrong title\n")
   command=['node','--import',str(root/'node_modules/tsx/dist/loader.mjs'),str(root/'scripts/check-report-format.ts')]
   run=subprocess.run(command,cwd=d,capture_output=True);self.assertEqual(run.returncode,1);self.assertIn(b'must end',run.stderr)
   f.unlink();(reports/'example.md').write_text('---\nproduction: true\n---\n# ONyc — Risk Report\n\nIn this database the value is measured.\n')
   gate=d/'format-fixture.ts';text=(root/'scripts/check-report-format.ts').read_text();text=re.sub(r'const SELF_REF_BACKLOG: Record<string, number> = \{[\s\S]*?\n\};','const SELF_REF_BACKLOG: Record<string, number> = {\n  \"example.md\": 1,\n};',text,count=1);gate.write_text(text);fixture_command=command[:-1]+[str(gate)]
   self.assertEqual(subprocess.run(fixture_command,cwd=d,capture_output=True).returncode,0)
   self.assertEqual(subprocess.run(fixture_command+['--strict','example.md'],cwd=d,capture_output=True).returncode,1)
 def test_rendered_editorial_gate_both_release_targets(self):
  script=Path(__file__).with_name('verify-report-release.py')
  cases=[
   ('<h2>Backing</h2><h3>December 16 update</h3><p>Evidence.</p>',False),
   ('<h2>Backing</h2><blockquote><strong>December 16 update</strong><br>Evidence.</blockquote>',False),
   ('<h2>Backing</h2><p><strong>December 16 update:</strong> Evidence.</p>',False),
   ('<h2>Backing</h2><div class="callout"><b>Update on December 16:</b> Evidence.</div>',False),
   ('<aside><strong>December 16, 2026 update</strong><p>Fees.</p></aside>',False),
   ('<p><strong>Update December 16</strong> Fees.</p>',False),
   ('<p><strong>December 16 Strategy update</strong> Fees.</p>',False),
   ('<aside><p><strong>December 16, 2026 — update: fees</strong></p></aside>',False),
   ('<h2>Backing</h2><p>On December 16, reserves were $10m.</p><h3>December 16 incident</h3><p>The queue paused.</p><h2>Revision history</h2><h3>December 16 update</h3><p>Restored source link.</p>',True),
  ]
  import hashlib
  with tempfile.TemporaryDirectory() as td:
   d=Path(td);name='reports/example/index.html';f=d/name;f.parent.mkdir(parents=True)
   base=d/'base.json';base.write_text(json.dumps({'/'+name:'old'}));files=d/'files.json';editorial=d/'editorial.json';out=d/'result.json'
   for title,ok in cases:
    raw=('<div class="prose-report">'+title+'</div>').encode();f.write_bytes(raw)
    files.write_text(json.dumps({'/'+name:hashlib.sha1(raw).hexdigest()}))
    editorial.write_text(json.dumps({'accepted':True,'reviewer':'test','summary_first':True,'yield_explanation_reviewed':True,'descriptive_axes':True,'scores_and_dates_preserved':True,'substantive_limits_preserved':True,'sha256':{name:hashlib.sha256(raw).hexdigest()}}))
    for target in ('staging','production'):
     run=subprocess.run([sys.executable,str(script),'--target',target,'--files',str(files),'--baseline',str(base),'--root',str(d),'--editorial',str(editorial),'--out',str(out)],capture_output=True)
     self.assertEqual(run.returncode,0 if ok else 1,(title,target,run.stderr))
     self.assertEqual(json.loads(out.read_text())['all_passed'],ok)
 def test_custom_stcusd_staging_input_blocks_callout(self):
  cmd=[sys.executable,str(Path(__file__).with_name('check-public-report-policy.py')),'--target','staging','--stcusd-html-stdin']
  for body,code in [('<p><b>December 16 update:</b> Evidence.</p>',1),('<p>The reserve balance was observed on December 16.</p>',0)]:
   run=subprocess.run(cmd,input=('<main class="shell">'+body+'</main>').encode(),capture_output=True)
   self.assertEqual(run.returncode,code,run.stderr)
 def test_release_verifier_binds_editorial_and_manifest_hashes(self):
  root=Path(__file__).resolve().parents[1]
  with tempfile.TemporaryDirectory() as td:
   import hashlib
   d=Path(td);path='/reports/example/index.html';f=d/path.lstrip('/');f.parent.mkdir(parents=True);raw=b'<div class="prose-report"><h1>Asset</h1><p>Public facts.</p></div>';f.write_bytes(raw);files=d/'files.json';files.write_text(json.dumps({path:hashlib.sha1(raw).hexdigest()}));baseline=d/'base.json';baseline.write_text(json.dumps({path:'old'}));editorial=d/'editorial.json';obj={'accepted':True,'reviewer':'test','summary_first':True,'yield_explanation_reviewed':True,'descriptive_axes':True,'scores_and_dates_preserved':True,'substantive_limits_preserved':True,'sha256':{path.lstrip('/'):hashlib.sha256(raw).hexdigest()}};editorial.write_text(json.dumps(obj));out=d/'result.json';cmd=[sys.executable,str(root/'scripts/verify-report-release.py'),'--files',str(files),'--baseline',str(baseline),'--root',str(d),'--editorial',str(editorial),'--out',str(out)]
   self.assertEqual(subprocess.run(cmd,capture_output=True).returncode,0);self.assertTrue(json.loads(out.read_text())['all_passed']);obj['yield_explanation_reviewed']=False;editorial.write_text(json.dumps(obj));self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0);obj['yield_explanation_reviewed']=True;editorial.write_text(json.dumps(obj));f.write_text('changed after acceptance');self.assertNotEqual(subprocess.run(cmd,capture_output=True).returncode,0)
if __name__=='__main__':unittest.main()
