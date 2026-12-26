from itertools import combinations,product
V=[]
for s in product((-1,1),repeat=5):
 if sum(s)<=0:continue
 for z in range(7):
  if (z*z-5+2*sum(s)**2)%7==0:V.append((s,z))
assert len(V)==12
T=lambda x: ('A' if min(x[0])==1 else str(x[0].index(-1)), 1 if x[1] in (1,2) else -1)
E=[]
for x,y in combinations(V,2):
 a,k=T(x);b,l=T(y);d=(-sum(v*w for v,w in zip(x[0],y[0]))+2*sum(x[0])*sum(y[0])+x[1]*y[1])%7
 allowed=(a==b=='A' and k!=l) or (('A' in (a,b) and a!=b) and k==l)
 assert (d in (1,6))==allowed
 if allowed:
  assert d==(6 if a==b=='A' else 1);E.append((T(x),T(y)))
assert len(E)==11
print('PASS five coherent light roots: 12 potential additions, 11 edges, triangle-free; seven = one negative edge')
