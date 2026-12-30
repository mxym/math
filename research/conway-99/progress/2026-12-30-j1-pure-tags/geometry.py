from math import comb
from itertools import product,combinations
from fractions import Fraction as F
from pathlib import Path
import runpy
def tables(finite):
 bo=[]
 for r,M in finite['covers']():
  if not any(a==r and finite['iso'](M,R) for a,R in bo):bo.append((r,M))
 for r,M in bo:
  h=len(M)
  neg=[I for k in range(1,h+1)for I in combinations(range(h),k)if all(M[x][y]*M[y][z]*M[z][x]<0 for x,y,z in combinations(I,3))]
  def gen(p):
   n=len(p)
   if n==h:
    yield tuple(p);return
   for a in range(1,8):
    q=p+[a]
    if any(sum(q[j]for j in I)>7 for I in neg if I[-1]==n):break
    yield from gen(q)
  yield r,M,neg,gen([])

def generate():
 f=runpy.run_path(str(Path(__file__).resolve().parent/'finite.py'));z=[]
 npop=0;ntypes=0
 for r,M,neg,gen in tables(f):
  ntypes+=1;h=len(M)
  for p in gen:
   npop+=1;m=sum(p);c=comb(m,2);ds=[sum(comb(a,2) for a in p)]if r>=4 else range(c+1)
   for d in ds:
    for b0 in range(d+1):
     m0=0
     for I in neg:
      sz=sum(p[i]for i in I);within=sum(comb(p[i],2)for i in I)if r>=4 else comb(sz,2)
      # squared word sum => at least fee bad pairs with two doubles each
      fee=max(0,(6*sz*(sz-1)-22*sz+22*(sz%2)+15)//16)
      m0=max(m0,fee-min(b0,within))
     for b1 in {max(1,m0),m0}:
      if b1>c-d:continue
      # If b1=0 then all cross pairs in a seven-type root mark, regardless of native corruptions.
      tags=c-d if h==7 and b1==0 else 0
      z.append((m,d,c,tags,b0,b1))
 assert ntypes==8 and npop==2078
 return set(z)

def check():
 z=generate();assert len(z)==6025
 for b0,b1 in [(7,98),(32,49)]:
  assert min(105+42*d-7*c+2*t+b0*p+b1*q for m,d,c,t,p,q in z)==0
 print('PASS eight finite pivot types, 2078 populations, 6025 local ledgers; tariffs (7,98), (32,49).')
if __name__=='__main__':check()
