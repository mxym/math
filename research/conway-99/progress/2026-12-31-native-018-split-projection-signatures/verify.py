"""Exact finite checks for native contact pair projections and the joint price."""
from fractions import Fraction as F
from itertools import product,combinations
from math import comb
from collections import defaultdict
def rank(rows):
 p={}
 for r in rows:
  v=list(map(F,r))
  for i in sorted(p):
   t=v[i];v=[a-t*b for a,b in zip(v,p[i])]
  if any(v):
   i=next(i for i,a in enumerate(v) if a);t=v[i];p[i]=[a/t for a in v]
 return len(p)
# C,D indicators uncentered; b,b' have sum zero and C-D is unchanged on centering.
gram=((18,7,-7),(7,22,8),(-7,8,22))
def dot(a,b):return sum(a[i]*b[j]*gram[i][j]for i,j in product(range(3),repeat=2))
b=(1,0,0);bp=(1,-1,1);X=(0,1,-1);H=(2,-1,1)
assert dot(X,X)==28 and dot(H,H)==44 and dot(H,X)==0
assert dot(b,bp)==4 and dot(b,b)==dot(bp,bp)==18
assert F(2*dot(X,X),4*18)==F(7,9)
for i in (1,2):
 v=[0]*3;v[i]=1
 assert dot(H,v)==0
other=[(s,t) for s,t in product((1,8),repeat=2)if s-t==0]
assert other==[(1,1),(8,8)]
for j,z in [(22,22),(1,-5),(8,4)]:assert F(j)-F(22**2,99)==F(7*z,9)
assert 27-9==18 and F(7,2)*F(2,18)==F(7,18)
# All graphs on a grounded vertex + 4 further labels: compare row rank and components.
nodes=5;pairs=list(combinations(range(nodes),2));ct=0
for mask in range(1<<len(pairs)):
 roots=list(range(nodes))
 def root(i):
  while roots[i]!=i:i=roots[i]
  return i
 rows=[]
 for k,(a,b)in enumerate(pairs):
  if not mask>>k&1:continue
  roots[root(a)]=root(b)
  w=[int(i==a)-int(i==b)for i in range(1,nodes)]
  rows.append(w)
  if a:rows.append([-x for x in w])
 assert rank(rows)==nodes-len({root(i) for i in range(nodes)})
 ct+=1
alpha=F(7,44);cnt=0
for p,q,g0,s,t,x in product(range(4),range(5),range(3),(15,16,18),(0,300,620),(0,20,31)):
 d=44-s;z=F(44*t,s);g=g0+p+2*q;m=p+4*q;tau=p+F(7,9)*q
 for n in (2500,3000):
  A0=n-d*x-z
  if A0<0:continue
  actual=2*n*tau-F(44,s)*tau**2+2*d*x*(alpha*m-tau)
  relaxed=z*t+2*(A0+d*x*alpha)*g+2*(2*d*x*alpha-F(11,9)*A0)*q
  assert relaxed-actual==F(44,s)*(tau-t)**2+2*(A0+d*x*alpha)*g0
  if A0>=F(18,11)*d*x*alpha:assert relaxed<=z*t+2*(A0+d*x*alpha)*g
  cnt+=1
print('PASS exact reciprocal projection 7/9; native true-twin Gram mode 18; grounded incidence ranks',ct,'; signed coupled checks',cnt)
