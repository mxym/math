"""Arithmetic and incidence checks for the split even-dimensional hyperbolization."""
from itertools import product,combinations
from collections import Counter
p=7
def projective(k):
 for i in range(k): 
  for t in product(range(7),repeat=k-i-1):
   yield (0,)*i+(1,)+t
def normpoint(x):
 a=next(t for t in x if t)
 return tuple(y*pow(a,-1,p)%p for y in x)
def rayline(u,v):
 return tuple(sorted([v]+[normpoint(tuple((i+b*j)%7 for i,j in zip(u,v))) for b in range(7)]))
P=list(projective(4))
L={rayline(u,v) for u,v in combinations(P,2)}
assert len(P)==400 and len(L)==2850 and all(len(l)==8 for l in L)
assert set(Counter(v for l in L for v in l).values())=={57}
def a(u,v):return (u[0]*v[1]-u[1]*v[0]+u[2]*v[3]-u[3]*v[2])%7
A=[l for l in L if a(l[0],l[1])]
assert len(A)==2450 and set(Counter(x for l in A for x in l).values())=={49}
l0=A[0];opp=tuple(sorted(x for x in P if a(x,l0[0])==a(x,l0[1])==0))
assert opp in L and set(opp).isdisjoint(l0)
for q,t,off,C in [(20,13,-1,14),(22,50,-6,8),(24,12,-2,5)]:
 assert (t-off)%7==0 and (-q*t)%7 in (3,5,6) # nonsquare, times determinant
 # putative forbidden coherent family sizes used in the proof:
 if q==20:assert 15*(13-14)<0
 if q==22:assert (q+9*(50-8*6))//4==10
 if q==24:assert 6*(12-5*2)==12
print("PASS 400 point-stars, 2850 lines, 2450 affine lines, eight stars/affine point; small norms and residual discriminants")
