import argparse,json,pathlib,subprocess,sys,os
from pathlib import Path
D=Path(__file__).resolve().parent
ids=json.loads((D/'manifest.json').read_text());assert len(ids)==106 and len({a['id']for a in ids})==len(ids)
p=argparse.ArgumentParser();p.add_argument('--shard',type=int,default=0);p.add_argument('--parts',type=int,default=1);p.add_argument('--list',action='store_true');args=p.parse_args(); assert 0<=args.shard<args.parts
J=[a['id'] for a in ids[args.shard::args.parts]]
if args.list:print(' '.join(J));quit()
pr=subprocess.Popen([sys.executable,'-u',str(D/'wing.py'),*J],stdout=subprocess.PIPE,text=True,env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}); seen=set()
for line in pr.stdout:
 if line.startswith('RESULT '):
  _,a,b,v,*r=line.split(); assert v=='CLOSED' and (k:=a+'/'+b) in J and k not in seen;seen.add(k);print(line,end='',flush=True)
assert pr.wait()==0 and seen==set(J);print('PASS',len(J))
