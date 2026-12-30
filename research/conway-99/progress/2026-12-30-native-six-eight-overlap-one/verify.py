from pathlib import Path
import sys,runpy,subprocess,tempfile,base64,gzip,json,os
P=Path(__file__).resolve().parent
check=runpy.run_path(str(P/'check.py'))['check']
with tempfile.TemporaryDirectory()as d:
 D=Path(d)
 for n in ('atlas','station'):
  subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',P/(n+'.cpp'),'-o',D/n],check=True)
 p=subprocess.run([D/'atlas'],capture_output=True,check=True)
 lines=p.stderr.decode().splitlines();print(*lines,sep='\n',flush=True)
 assert lines==['G0 complete269 psd266 cumulative80 rank11..12','G6402816 complete10947 psd1781 cumulative828 rank10..12','G31965120 complete1909 psd1808 cumulative1691 rank10..12','G33150580 complete52752 psd9217 cumulative3274 rank10..12']
 assert len(set(p.stdout.splitlines()))==len(p.stdout.splitlines())==3274
 q=subprocess.run([D/'station','13'],input=p.stdout,capture_output=True,check=True)
 log=q.stderr.decode().splitlines();assert log[-1]=='low-rank 0 interval 1869 preserved 1405'
 keys=[r[5:] for r in log[:-1] if r.startswith('PASS ')];rows=q.stdout.decode().splitlines()
 wt=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')))))
 assert set(wt)==set(keys) and len(rows)==len(keys)==1405
 left=[];stats=[];cols=0
 for g,v in zip(keys,rows):
  if wt[g] is None:left.append(g);continue
  cols+=len(v.split());stats.append(check(g,v,wt[g],13))
 print('necessary 13-cases',len(keys),'priced',len(stats),'terms',sum(t[0]for t in stats),'columns',cols,'min',min(t[1]for t in stats),'remaining',left,flush=True)
 assert not left

runpy.run_path(str(P/'profiles.py'))
