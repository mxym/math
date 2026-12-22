#!/usr/bin/env python3
"""Finite difference-plane test for a fixed eight-label SRG marking; standard library."""
from itertools import product, combinations, permutations, combinations_with_replacement
from math import gcd,isqrt
from collections import Counter
II=range(4); PAIRS=list(combinations(II,2))
axis=((1,0),(-1,0),(0,1),(0,-1)); diag=((2,2),(-2,-2),(2,-2),(-2,2))
def dot(v,w):return sum(a*b for a,b in zip(v,w))
def primitive(v):
 d=gcd(*v) or 1
 for a in v:
  if a:return tuple(x//(d if a>0 else -d) for x in v)
 return v
def normal(x,y):return primitive((x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]))
# Elements of D=Z^4 with sum zero and entries in [-2,2]. Omit last entry. All combinations are allowed.
station=[r for r in product(range(-2,3),repeat=3) if abs(sum(r))<=2]
planes={normal(v,w) for v,w in combinations(station,2)}-{(0,0,0)}
short=list(product(range(-2,3),repeat=3))

def check(H,r):
 H=(*H,0);i,j=next((i,j) for i,j in PAIRS if H[i]!=H[j]);k,l=[s for s in II if s not in (i,j)];den=H[j]-H[i];v=[None]*4;v[k]=(den,0);v[l]=(0,den);v[j]=(H[i]-H[k],H[i]-H[l]);v[i]=tuple(-v[k][a]-v[l][a]-v[j][a] for a in (0,1));dd=den*den
 gram7=[[3*dot(x,y)%7 for y in r]for x in r];out=0
 D=lambda z: [a for a in range(22,85,2)if a%7==gram7[z][z]]
 for u,w in product(D(k),D(l)):
  cap=isqrt(u*w-1)
  for t in range(-cap,cap+1):
   if t%7!=gram7[k][l]:continue
   G=[[u*a*c+t*(a*d+b*c)+w*b*d for c,d in v] for a,b in v]
   if any(z%dd for row in G for z in row):continue
   G=[[z//dd for z in row]for row in G]
   if any(G[a][b]%7!=gram7[a][b] for a,b in combinations_with_replacement(II,2)):continue
   if any(G[s][s]<22 or G[s][s]>84 or G[s][s]%2 for s in II):continue
   # Every small integer combination is itself a neutral integer minus-four field. Loosen shell floors: 24 is permitted.
   def allowed(x):
    n=sum(a*b*G[i][j] for i,a in enumerate(x)for j,b in enumerate(x));return n==0 or n>=22 and not n%2
   if all(allowed(x) for x in short):out+=1
 return out

def main():
 assert not any(all(any(((a+e*x)%7,(b+e*y)%7) in {(u%7,v%7) for u,v in diag} for e in (-1,1)) for a,b in axis) for x,y in product(range(7),repeat=2) if x or y)
 total=0;survive={};pre=0
 for D in permutations(diag):
  r=[(a-c,b-d)for (a,b),(c,d)in zip(axis,D)];cases=[]
  for h in sorted(planes):
   if any(sum(h[i]*r[i][j]for i in range(3))%7 for j in range(2)):continue
   pre+=1;n=check(h,r)
   if n:
    assert h==(1,1,0) and D[0]==tuple(-a for a in D[1])and D[2]==tuple(-a for a in D[3]);total+=n;cases.append(n)
  if cases:survive[D]=tuple(cases)
 assert len(station)==85 and len(planes)==157 and len(survive)==8 and total==1922
 print('VERIFIED',len(station),len(planes),pre,len(survive),total,sorted(Counter(c[0]for c in survive.values()).items()))
if __name__=='__main__':main()
