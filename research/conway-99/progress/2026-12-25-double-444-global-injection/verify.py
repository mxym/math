from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter,defaultdict
import json,sys,subprocess
here=Path(__file__).resolve().parent
D=next(p for p in (here.parent/'2026-12-25-double-444-only-mixed-endpoint',here.parent/'r38eight444mixed') if (p/'check.cpp').is_file())
sys.path.insert(0,str(D))
from labels import frames
from orbits import canon
from cores import run
from palette import cases
from cones import measure
def roots():
 with TemporaryDirectory()as tmp:
  exe=Path(tmp)/'m'
  subprocess.run(['c++','-std=c++17','-O2',str(D/'check.cpp'),'-o',str(exe)],check=True)
  inputs=subprocess.check_output([sys.executable,'-B',str(D/'writeframes.py')],text=True)
  a=subprocess.run([str(exe)],input=inputs,capture_output=True,text=True,check=True);board=[list(map(int,s.split()))for s in a.stderr.splitlines()]
  assert len(board)==1024
  V,g,F,_=list(frames())[20]; cls=defaultdict(list)
  for i in range(60):cls[(i if i<8 else V[i-8],g[i],F[0][i],F[1][i])].append(i)
  reps={};cc=Counter()
  for z in board:
   k=canon(z,list(cls.values()));reps[k]=z;cc[k]+=1
  assert len(cc)==16 and set(cc.values())=={64}
  return [reps[k]for k in sorted(reps)]
def main():
 price=json.loads((here/'prices.json').read_text());R=roots();U=C=G=H=0;tracks=0
 for (b,t,s,h),*data in cases(frames,R):
  if (t,s,h)==(0,0,0):
   _,o=run(data);ks={','.join(map(str,k)):k for k,ok in o.items()if ok};ds=price['neutral'][b];assert ks.keys()==ds.keys()
   for k,z in ks.items():
    tracks+=1
    if ds[k][0]==-1:U+=measure(data,z,ds[k],False);G+=1
    else:
     assert b==9 and ds[k]==[0,None];leftkey=z
  if b==9:
   H+=1;C+=measure(data,leftkey,price['color'][6*t+2*s+h],True)
 assert (tracks,G,H,U)==(54,53,18,62508)
 print('PASS 16 marked source types, 54 reciprocal thirty-site cores; 53 neutral and 18 terminal real-color strict integer prices;',U,'+',C,'columns. No 444 pair is used by two double unsigned exchange-25 supports.')
if __name__=='__main__':main()
