from fractions import Fraction as F
from itertools import product
from functools import cache
# Integer coefficients of an orbital matrix T, in order: diagonal, classes |t|>=p.
ws=(( (168,18,18,-32,-7),(6,0,0,1,-1),(8,2,-2,0,1),(8,-2,0,0,1),(1,1,1,1,1) ),
    ( (40,-7,0,-5),(40,7,0,-5),(6,0,-1,1),(6,0,2,1) ))
def neg(w):return tuple(-i%7 for i in w)
def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,(1,1,1,3)))%7
@cache
def kernels(p,k):
 w=ws[p][k]; W=[v for v in product(range(7),repeat=4)if dot(v,v)==4 and v<neg(v)]; x=(2,0,0,0)
 assert len(W)==175
 def T(u,v):
  if u==v:return w[0]
  if u==neg(v):return (-1)**p*w[0]
  t=dot(u,v)
  return 0 if p and t==0 else ((-1)**p if t>3 else 1)*w[1+min(t,7-t)-p]
 cand={dot(x,v):v for v in W+[neg(y)for y in W] if v not in (x,neg(x))};assert set(cand)==set(range(7))
 a=[T(x,v)for v in W];g=sum(i*i for i in a)
 return [F(sum(c*T(u,v)for c,v in zip(a,W)),g)for u in [cand[j]for j in range(7)]]
def vals(p,k,deg):
 y=kernels(p,k)
 def gb(a):
  v,w=F(1),F(a,18)
  if not deg:return v
  for j in range(2,deg+1):v,w=w,((2*j+40)*F(a,18)*w-(j-1)*v)/(j+41)
  return w
 pair=[2*gb(t)*y[t%7]for t in (0,1,2,3,4,6,7,8)]
 return [*pair,2*gb(3)*((-1)**p-y[3]),2*gb(4)*(1-y[4])]
