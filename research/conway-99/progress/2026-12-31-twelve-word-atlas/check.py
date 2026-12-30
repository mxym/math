"""From-zero twelve-word atlas and maximum-edge outside-footprint audit."""
from pathlib import Path
from collections import Counter
from itertools import chain
import subprocess,tempfile
import atlas
D=Path(__file__).resolve().parent
def run():
 graphs=list(atlas.enum());counts=Counter(e for e,j,b,s,A in graphs);assert counts=={0:1,4:1,8:5,12:60,16:325},counts
 expected=set();key={}
 for i,(e,j,b,s,A) in enumerate(graphs):
  if e!=16:continue
  for y in range(j,4):
   if j and y!=1:continue
   if 8-3*y-b>=0:expected.add((i,y))
  key[i]=(j,b,s)
 with tempfile.TemporaryDirectory() as td:
  exe=Path(td)/'ext';subprocess.run(['g++','-O3','-std=c++17',str(D/'outside.cc'),'-o',str(exe)],check=True)
  result=subprocess.run([str(exe)],input=''.join(' '.join(map(str,[i,*A]))+'\n' for i,(e,j,b,s,A) in enumerate(graphs)if e==16),text=True,capture_output=True,check=True)
 found=set();surv=set();nodes=0
 for line in result.stdout.splitlines():
  i,y,n,f,z,b=map(int,line.split());assert (i,y) in expected and (i,y) not in found and b==0 and z in (0,1) and n>=1 and z<=f;found.add((i,y));nodes+=n
  if z:surv.add(i)
 assert found==expected and len(expected)==606 and nodes==73194 and Counter(key[i]for i in surv)=={(0,4,8):152,(1,2,9):12}
 print('Internal',sorted(counts.items()),'total',len(graphs))
 print('16-edge',len(found),'high-degree cases;',nodes,'exact-search nodes; 164 possible cores',sorted(Counter(key[i] for i in surv).items()),'out of',len(key))
 print('Whole 12-word catalogue at most',392-325+len(surv),'necessary shapes (not realizations).')
if __name__=='__main__':run()
