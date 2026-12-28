from fractions import Fraction as Q
from pathlib import Path
from math import comb
from itertools import product
import json, tempfile, subprocess
P=Path(__file__).resolve().parent
def cols(k):
 for v in (0,1):
  for r in range(1,21):
   for u in range(r+1):
    for d in range(2,min(12,k-1-v)+1):
     if d<=3*r-u<=5*d and 3*r-2*u<=comb(d,2)-max(0,d-6):
      yield r,u,d,v,max(0,d+u-min(12,k-1-v)),max(0,r-18)
      break
def row(k,j):return 168-(14-k)*(13-k)+2*(7-k+j)
glob,records=json.loads((P/'stars.json').read_text());A,B,C=map(Q,glob);assert (A,B,C)==(Q(41,34),Q(506,511),0)
book={(k,j):list(map(Q,p))for k,j,p in records};assert len(book)==len(records)
nc=nr=0
for k in range(4,15):
 cols_k=list(cols(k))
 for j in range(max(0,k-7),k//2+1):
  if(k-2*j and not any(x[3]==0 for x in cols_k))or(2*j and not any(x[3]==1 for x in cols_k)):
   assert(k,j)not in book;continue
  l,b,c0,c1,w,t=book.pop((k,j));nc+=1
  assert 0<=2*l<=A and 0<=2*w<=B and 0<=t<=C
  assert l*row(k,j)+(k-2*j)*c0+2*j*c1<=8*k+2
  for r,u,d,v,z,o in cols_k:
   assert r<=l*(r+d)+b*(r-2*u)+c0*(1-v)+c1*v+w*z+t*o;nr+=1
assert nc==30 and not book
# If n+h>=16 then 2+A*(n+h)<=(4/3)*(n+h) with B<=A.
assert B<=A and Q(2,16)+A<=Q(4,3)
exc=set()
for n in range(16):
 for h in range(n+1):
  if 3*((2+A*n+B*h)//4)>n+h:exc.add((n,h))
assert exc=={(1,1),(2,0),(5,0)}
# For these n,h, 2k+floor((2+An+Bh)/4) <=30 <37, so DP only needs m<=37.
assert max(28+(2+A*n+B*h)//4 for n,h in exc)<37
with tempfile.TemporaryDirectory()as tmp:
 exe=Path(tmp)/'check';subprocess.run(['c++','-O3','-std=c++17',str(P/'small.cpp'),'-o',str(exe)],check=True)
 lines=subprocess.check_output([str(exe),'1','5'],text=True).splitlines()
 tab={};seen=set()
 for l in lines:
  k,j,n,h,m=map(int,l.split());idx=k,j,n,h;assert idx not in seen;seen.add(idx)
  tab[n,h]=max(tab.get((n,h),-100),m-2*k)
 assert len(seen)==330 and {t:tab[t]for t in exc}=={(1,1):0,(2,0):0,(5,0):1}
print('exact directed-port inequalities',nc,'domains',nr,'row checks; small integer star exceptions',sorted((t,tab[t])for t in exc),'; g+8D-P<=2772 PASS')
