from pathlib import Path
import json,subprocess,os,tempfile,runpy,itertools
P=Path(__file__).resolve().parent
prices=json.loads((P/'prices.json').read_text());check=runpy.run_path(str(P/'check.py'))['check']
expected={'155':(0,0,0,0),'244':(5,3,3,1),'246':(3,2,2,1),'335':(3,3,3,0),'337':(7,4,3,1),'355':(6,5,5,2),'444':(139,79,75,15)}
terms=cols=0;gap=None
with tempfile.TemporaryDirectory()as d:
 D=Path(d)
 for s in ('atlas','station'):
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',P/(s+'.cpp'),'-o',D/s],check=True)
 for key,(n0,n1,n2,n3)in expected.items():
  q=subprocess.run([D/'atlas',*key],capture_output=True,check=True);e=q.stderr.decode().splitlines()[-1].split();assert e[:4]==['final',str(n0),'PSD',str(n1)]
  assert len(q.stdout.splitlines())==len(set(q.stdout.splitlines()))==n1
  p=subprocess.run([D/'station',*key],input=q.stdout,capture_output=True,check=True);l=p.stderr.decode().splitlines();assert l[-1]==f'low-rank 0 interval {n1-n2} preserved {n2}'
  ids=[r[5:]for r in l[:-1]];ms=p.stdout.decode().splitlines();zz=prices[key]
  assert len(ms)==len(ids)==n2 and set(zz)==set(ids);left=[]
  for g,m in zip(ids,ms):
   if zz[g] is None:left.append(g);continue
   t,sp=check(g,m,zz[g],sum(map(int,key)));terms+=t;cols+=len(m.split());gap=sp if gap is None else min(gap,sp)
  assert len(left)==n3;print('partition',key,'diagram/PSD/population/unresolved',n0,n1,n2,n3,'retained identifiers',left,flush=True)
print('all strict prices: terms',terms,'columns',cols,'minimum gap',gap)

runpy.run_path(str(P/'profiles.py'))
