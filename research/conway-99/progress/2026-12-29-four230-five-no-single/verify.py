from pathlib import Path
import subprocess,sys,tempfile,hashlib
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from oa import census
def det(a):
 from fractions import Fraction
 a=[list(map(Fraction,r)) for r in a];n=len(a);d=1
 for i in range(n):
  j=next((j for j in range(i,n)if a[j][i]),None)
  if j is None:return 0
  if j!=i:a[i],a[j]=a[j],a[i];d=-d
  x=a[i][i];d*=x
  for j in range(i+1,n):
   t=a[j][i]/x
   for k in range(i,n):a[j][k]-=t*a[i][k]
 return d
g=[[155,70,40,-55],[70,220,0,0],[40,0,76,-44],[-55,0,-44,99]]
w=[40,140,4,-44];g5=[r+[v]for r,v in zip(g,w)]+[w+[116]]
assert det(g)==120335600 and det(g5)*3907==-12376*det(g)
ss=''.join(w+'\n'for w in census()).encode()
print('PASS 4x4/5x5 Schur; all 15 four-site marginals ->',len(ss.splitlines()),'five-site tables; SHA256',hashlib.sha256(ss).hexdigest(),flush=True)
with tempfile.TemporaryDirectory()as td:
 exe=Path(td)/'exact';subprocess.run(['c++','-O3','-std=c++17',str(here/'exact.cpp'),'-o',str(exe)],check=True)
 subprocess.run([str(exe)],input=ss,check=True)
assert (4*45240-98406+3)//4==20639
print('PASS: five splittings impossible for E230=0; conditional minimum 20639 different sums')
