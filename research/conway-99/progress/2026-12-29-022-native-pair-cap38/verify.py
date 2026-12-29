#!/usr/bin/env python3
"""Original integer arithmetic only; no group library, optimizer or floating point."""
from pathlib import Path
import sys
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from heavy22 import maxh
from fibers22 import D,V,walk
from fractions import Fraction as F

def prod(x,y):return (x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def sqrts():
 # Full normalized sphere. The two kernels are scaled by 8 or 48; coefficients a+b*sqrt(2).
 odd=[(i,0)for i in (0,1,0,0,0,0,-1,8,-8)]
 even=[(-2,2),(-1,0),(2,1),(0,-2),(0,-2),(2,1),(-1,0),(48,0),(48,0)]
 r0=0;minus={v:i for i,v in enumerate(V)};neg=[minus[tuple(-z%7 for z in v)]for v in V]
 def labels(i):return [7 if j==i else 8 if j==neg[i] else k for j,k in enumerate(D[i])]
 A=labels(r0)
 assert len(V)==2450 and {i:A.count(i)for i in range(9)}=={0:336,1:384,2:336,3:336,4:336,5:336,6:384,7:1,8:1}
 for K in (odd,even):
  diag=None;rows={}
  for k in range(9):
   y=A.index(k);B=labels(y);Z=[prod(K[i],K[j])for i,j in zip(A,B)]
   rows[k]=(sum(z[0]for z in Z),sum(z[1]for z in Z))
  diag=rows[7];s=K[7][0]
  assert all((s*u,s*v)==prod(diag,K[k])for k,(u,v)in rows.items())
  print('exact PSD convolution',s,diag)
 # All 36-or-fewer inequality is strict at K=37, even after replacing root2 by 141/100.
 t=F(141,100);assert t*t<2
 maxk=1+F(88,3)+(48-F(88,3))/(2*t)
 assert 36<maxk<37;print('finite class count ≤36')
if __name__=='__main__':
 sqrts();hi=maxh();CC=walk()
 # t is the exact number of class sizes equal to 3 if none exceeds 3.
 vals=[36,38,6+CC[2]]+[3*t+CC[3]-(t-3)for t in range(3,7)]
 assert vals==[36,38,34,19,21,23,25] and max(vals+list(hi.values()))==38
 print('PASS by number of triple classes:',vals,'; physical native bad-box charge ≤19 E230')
