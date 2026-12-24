"""Enumerate the binary polar incidence data. Standard Python 3; no dependencies."""
from itertools import product,combinations
from collections import Counter
def canonical(v):return next((z for z in v if z),0)==1
def form(x,y):return (x[0]*y[1]+x[1]*y[0]+x[2]*y[3]+x[3]*y[2]+2*x[4]*y[4]+2*x[5]*y[5])%7
Q=[v for v in product(range(7),repeat=6)if canonical(v) and form(v,v)==0]
p=(1,0,0,0,0,0); pp=(0,0,1,0,0,0); p0=(0,1,0,0,0,0)
def col(x):return {v for v in Q if v!=x and form(x,v)==0}
Cp,Cq,C0=map(col,(p,pp,p0))
assert (len(Q),len(Cp),len(Cp&Cq),len(Cp&C0))==(2752,350,6,50)
for nu in range(1,7):
 x=next(v for v in product(range(7),repeat=6)if form(v,v)==nu and form(p,v)==0)
 hit={q for q in Q if form(q,x)==0}
 assert len(hit)==400 and len((Cp|{p})&hit)==57
# Triad representatives y,z noncollinear to e, split by y~z versus not.
for yz,expected in [(True,1),(False,8)]:
 z=next(z for z in Q if z!=p0 and form(p,z)!=0 and (form(z,p0)==0)==yz)
 assert len(Cp&C0&col(z))==expected
# In a four-space minus model, its 50 singular points and 350 anisotropic projective sites.
def g(x,y):return sum(i*j*k for i,j,k in zip(x,y,[1,1,1,3]))%7
V=[x for x in product(range(7),repeat=4)if canonical(x)]
O=[x for x in V if not g(x,x)];D=[x for x in V if g(x,x)]
M=[sum(1<<i for i,p in enumerate(O)if g(p,x)==0)for x in D]
assert (len(O),len(D),len(set(M)))==(50,350,350)
assert all(m.bit_count()==8 for m in M)
assert max((a&b).bit_count()for a,b in combinations(M,2))==2
# A five-circle odd dependency exists even if all five normals have the same square type.
for sq in (1,6):
 I=[i for i,p in enumerate(D)if pow(g(p,p),3,7)==sq];assert len(I)==175
 P={M[i]^M[j]:(i,j) for i,j in combinations(I,2)}
 assert len(P)==175*174//2
 i=I[0];triples=0
 for h,ab in P.items():
  cd=P.get(h^M[i])
  if cd is not None and ab<cd:
   assert len(set((i,*ab,*cd)))==5
   triples+=1
 assert triples==294
# Number of totally isotropic projective lines in a nondegenerate four-space, either Witt type.
# Split model xy+zw; minus model diag(1,1,1,3).
for split in [False,True]:
 def d(x,y):return (x[0]*y[1]+x[1]*y[0]+x[2]*y[3]+x[3]*y[2])%7 if split else g(x,y)
 P4=[x for x in V if d(x,x)==0]
 assert sum(d(x,y)==0 for x,y in combinations(P4,2))//28==(16 if split else 0)
assert 2752*5>34*400 and 350*8-2752==48
print('PASS: 2752/350/6/50; six norm classes 400 and 1+7*8; triads 1/8; 350 distinct circles, max two intersections, 98 sharp pentads/point/type; maximal section 16')
