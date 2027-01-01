"""Small exact spectra and planar counts used in the coorthogonal invoices."""
from itertools import product,combinations
from math import comb
def dot(x,y,t):return sum(a*b*z for a,b,z in zip(x,y,t))%7
def canon(x):return any(x) and next(a for a in x if a)<=3
L=[0,1,2,-4,4,-2,-1]
def mm(x,y):return [[sum(a*b for a,b in zip(r,c))for c in zip(*y)]for r in x]
def test3(e,roots,mults):
 t=(1,1,e);v=[x for x in product(range(7),repeat=3)if canon(x)and dot(x,x,t)==2]
 C=[[L[dot(x,y,t)]for y in v]for x in v];k=len(v);I=[[int(i==j)for j in range(k)]for i in range(k)];h=I
 for a in roots:
  h=mm(h,[[C[i][j]-a*I[i][j]for j in range(k)]for i in range(k)])
 assert not any(map(any,h));assert sum(mults)==k and sum(a*n for a,n in zip(roots,mults))==sum(C[i][i]for i in range(k)) and sum(a*a*n for a,n in zip(roots,mults))==sum(x*x for r in C for x in r)
 return k
assert test3(1,(-14,7,14),(7,8,6))==21
assert test3(3,(-14,-7,14),(6,8,14))==28
for t in ((1,1),(1,3)):
 v=[x for x in product(range(7),repeat=2)if canon(x)and dot(x,x,t)==2]
 print('binary',t,[ [L[dot(x,y,t)] for y in v] for x in v])
assert len([x for x in product(range(7),repeat=3)if any(x)and next(s for s in x if s)==1 and dot(x,x,(1,1,1))==0])==8
assert len([x for x in product(range(7),repeat=3)if any(x)and next(s for s in x if s)==1 and dot(x,x,(1,1,3))==0])==8
# All populations in the four-line norm-2 plane, with no coherent-size cutoff.
def planar(n):
 pos=z=0
 for a in range(n+1):
  for b in range(n-a+1):
   for c in range(n-a-b+1):
    d=n-a-b-c;p=lambda k:14+2*k;l=p(a)*p(b)
    s=16*(a*p(b)+b*p(a));t=16*(a*p(b)-b*p(a))
    x=p(c)*l-c*s;y=p(d)*l-d*s;det=x*y-c*d*t*t
    if min(x,y,det)>=0:pos+=1;z+=not det
 return pos,z
assert planar(41)==(352,0)
print('four independent real/finite anchors: 13,244 populations, 352 PSD, none singular')
print('triple-inertia 41+7=48 or 41+14=55; pair/single heavy-free 49/50')
