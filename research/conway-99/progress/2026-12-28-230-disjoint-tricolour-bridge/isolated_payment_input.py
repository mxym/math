"""Produce exact named-deck input for isolated_payment_join.cpp.
Requires the neighboring published payment_even_check.py. Standard library only."""
from pathlib import Path
from fractions import Fraction
from math import lcm
import runpy, sys
g=runpy.run_path(str(Path(__file__).resolve().with_name('payment_even_check.py')))
prices={"33":[[0,0,0,1,0,1,0,1,0,1],[0,0,1,0,0,0,0,0,-1,1],[0,0,1,0,1,0,1,0,0,1],[0,1,0,0,0,0,0,-1,0,1],[1,0,0,0,0,0,-1,0,0,1],[1,1,-1,0,0,0,-1,-1,1,1],[0,0,0,1,0,0,0,1,0,1],[0,0,1,0,0,0,1,0,0,1],[1,0,-1,-1,0,-1,-1,-1,1,-1],[1,0,-1,-1,0,0,-1,-1,1,-1],[1,0,0,0,0,0,0,0,1,1],[1,0,0,0,1,0,0,0,1,1]],"00":[[1,1,0,0,0,1,-1,-1,0,0],[1,1,0,0,1,0,-1,-1,0,0],[0,0,0,1,0,0,0,1,0,1],[0,0,1,0,0,0,1,0,0,1],[1,0,-1,-1,0,0,-1,-1,1,-1],[1,0,0,0,0,0,0,0,1,1]],"03":[[1,1,0,0,1,0,-1,-1,0,0],[0,0,1,0,0,0,1,0,0,1],[1,0,0,0,0,0,0,0,1,1]]}
g['eligible'].__globals__['PRICES']=prices
key=sys.argv[1] if len(sys.argv)==2 else ''; assert key in prices
i,j=map(int,key);N,U,cs=g['eligible'](i,j)
ds=[g['domains'](h,cs,N,U) for h in range(4)]
def mask(n):return sum(int(v)<<j for j,v in enumerate(n))
def feature(m):return [1]+[m>>i&1 for i in range(6)]+[(m>>i&1)*(m>>j&1) for i in range(6) for j in range(i)]
def nullspace(rows):
 A=[list(map(Fraction,r)) for r in rows];piv=[]
 for r in range(22):
  k=len(piv);t=next((u for u in range(k,len(A)) if A[u][r]),None)
  if t is None:continue
  A[k],A[t]=A[t],A[k];d=A[k][r];A[k]=[v/d for v in A[k]]
  for t,row in enumerate(A):
   if t!=k and row[r]:A[t]=[a-row[r]*b for a,b in zip(row,A[k])]
  piv.append(r)
 for col in range(22):
  if col in piv:continue
  x=[Fraction(i==col) for i in range(22)]
  for i,k in enumerate(piv):x[k]=-A[i][col]
  den=lcm(*(v.denominator for v in x)); v=[int(t*den) for t in x]
  assert all(sum(t*u for t,u in zip(v,r))==0 for r in rows);yield v
print(len(cs))
for n,z,w,y in cs:print(mask(n),*z,w)
for r in N:print(*r)
for r in U:print(*r)
print(*g['nn']);print(len(g['word']),*g['word'])
for d in ds:
 print(len(d))
 for b in sorted(d):print(*b)
free=[feature(mask(n)) for n,z,w,y in cs if not any(z)]
kern=list(nullspace(free));print(len(kern))
for r in kern:print(*r)

