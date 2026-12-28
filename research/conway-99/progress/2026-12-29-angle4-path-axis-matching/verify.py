from itertools import product
A=((1,),(0,2),(1,3),(2,))
F=(2,-2,2,-2)
def d(i,p):return 3*(i==p)-int(p in A[i])
for pol,sg,want in (([1,3],1,[1,1,0,1]),([0,2],-1,[1,0,1,1])):
 V=[sum(d(i,p)for p in pol)+sg*F[i]for i in range(4)];assert V==want
 e=[p for p in range(4)if V[p]and any(V[q]for q in A[p])];assert len(e)==2 and sum(p in e for p in pol)==1
for s,want in [(5,{(3,1,0):2,(1,2,0):1}),(6,{(4,1,0):2,(2,2,0):2,(1,1,1):1})]:
 got={(i,k,p):min(i,2*k)for i,k,p in product(range(7),repeat=3)if i+2*k+3*p==s and k*i}
 assert got==want and max(got.values())==2
print('two receipts, opposite roles; all five-/six-positive profiles; single-double cap; PASS')
from itertools import combinations
# Coordinates s,p,q,t ; E=sp.
G=[[23 if i==j else -5 if {i,j}=={0,1} else 2 for j in range(4)]for i in range(4)]
v=[1,-1,1,-1]
assert sum(v[i]*G[i][j]*v[j]for i,j in product(range(4),repeat=2))==98
assert (98-80)//2==9 and 16+4+4-4>9
assert 7*sum(x*x for x in v)==28 and 28-20==2*4
for s,want in ((5,[1,1]),(6,[1,1,2])):
 rates=sorted(min(i,k)for i,k,p in product(range(7),repeat=3)if i+2*k+3*p==s and i*k);assert rates==want
print('two-receipt orientation, norm98, cross sum9, angle-four contradiction; degree-one genuine026 bound; PASS')
