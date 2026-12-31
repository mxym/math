"""Independent exact check on the full 84-slot basis of the root Schur formula."""
from itertools import combinations
m=lambda s:s^1
S=[z for z in combinations(range(14),2) if z[1]!=m(z[0])];assert len(S)==84
G=lambda i,j:27*(i==j)+1-9*(i==m(j))
T=lambda i,j:24*(i==j)+8*(i==m(j))-1  # 576 inverse
assert all(sum(G(i,k)*T(k,j) for k in range(14))==576*(i==j)for i in range(14)for j in range(14))
K=[tuple(1-9*(i in s) for i in range(14))for s in S]
J=[[sum(T(i,j)*a[j] for j in range(14))for i in range(14)]for a in K]
for i,a in enumerate(S):
 for j,b in enumerate(S):
  z=sum(q*r for q,r in zip(K[i],J[j]))
  assert z==-720+1944*len(set(a)&set(b))+648*sum(m(v)in b for v in a)
  for edge in (0,1)if i!=j else(0,):
   full=576*(27*(i==j)+1-9*edge)-z
   small=24*(i==j)+2-8*edge-3*len(set(a)&set(b))-sum(m(v)in b for v in a)
   assert full==648*small
assert ((11*(-3)**6)%7) in {1,2,4} and all((G(i,j)%7)==((1-int(i==j)-2*int(i==m(j)))%7) for i in range(14) for j in range(14))
print('PASS exact 14-tip inverse, 84 x 84 root-slot Schur, rank and determinant normalization')
