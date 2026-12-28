from itertools import product
from fractions import Fraction as F
from math import comb
from pathlib import Path
import sys,importlib.util,json
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'tariffs'
spec=importlib.util.spec_from_file_location('mixed',base/'verify.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
v=m.run();terms=json.loads((base/'mixed.json').read_text())['6,2']
def H(k,u,r,t):return sum(n*v(tuple(tag),k,u,r,t)for tag,n in terms)
s=-max(H(k,u,r,t)for k in range(1,5)for u in range(k+1)for r in range(18,31)if r<=32-u and abs(26-r-F(14*u+7*k,8))<=F(31,2)for z in[(26-r)%7]for t in[z]+([7]if z==5 else [8]if z==2 else []));assert s>0
for r,maxcost in [(15,17),(16,9),(17,4)]:
 for k in range(1,5):
  for u in range(k+1):
   z=(26-r)%7
   for t in[z]+([7]if z==5 else [8]if z==2 else []):assert 1+H(k,u,r,t)/s<maxcost
def beta(n,b):
 q,t=divmod(n,b);return (b-t)*comb(q,2)+t*comb(q+1,2)
def census(j,d):
 bins=[]
 for w in range(3):
  zz=[]
  for h in range(5):
   nc=14-2*h;c=4-h;nf=84-(2*j-3*w-2*h)
   # all j+d=32 pencils with 3 or more groups cannot have a common secondary in any group
   f=25-j+h+(1 if w==0 and j+d==32 else [0,2,3][w])
   cap=(4 if j+d==32 else (6 if w==0 else 5));n=cap+1
   lhs=beta(n*c,nc)+beta(n*f,nf);rhs=(32-j-d)*comb(n,2)
   assert lhs>rhs, (j,d,w,h,cap,nc,nf,c,f,lhs,rhs)
   zz.append((lhs,rhs))
  bins.append(zz)
 return bins
for j,d in [(16,16),(17,15),(16,15)]: print('pencil width',j,'ambient separation',d,census(j,d))
print('PASS')
