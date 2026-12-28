"""Zhang, Yongxian. No external data; Python standard library + C++17."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
import runpy,hashlib
P=Path(__file__).resolve().parent
src=P/'finite.py'
core=runpy.run_path(str(src))
prices=[(4,2,1,30),(9,3,1,90),(9,9,4,45),(15,12,5,90),(5,4,0,60)]
for size in range(13):
 q,t=divmod(size,3);b=3*comb(q,2)+q*t
 for c,z,w,m in prices:assert c*size<=min(z,w)*b+m
print('PASS three-group case with repeated actual rows; no nativity assumption',flush=True)
with TemporaryDirectory()as d:
 inp=Path(d)/'catalogue.txt';exe=Path(d)/'weights'
 with inp.open('w')as out:
  for r,counts in enumerate([(1,1,0),(1,1,0),(3,6,0),(10,45,9),(58,2225,751)],1):
   cases=total=bad=0
   for G,B in core['supports'](r):
    yes,no,V,U=core['compute'](G,B,3)
    cases+=1;total+=yes+len(no);bad+=len(no)
    for mask in no:
     indices=[i for i in range(len(V)) if mask>>i&1]
     assert indices[:r]==list(range(r)) and len(indices)<=10 and r in(4,5)
     A=[((sum(x*y for x,y in zip(V[i],U[j]))+3)%7)-3 for i in indices for j in indices]
     print(r,len(indices),*A,file=out)
   assert (cases,total,bad)==counts
   print('PASS rank',r,': pivots, maximal sets, requiring weighted branch:',counts,flush=True)
 run(['c++','-std=c++17','-O2',str(P/'weights.cpp'),'-o',str(exe)],check=True)
 with inp.open('rb')as f:run([exe],stdin=f,check=True)
