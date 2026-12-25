from fractions import Fraction as F
from math import ceil,comb
from itertools import product, combinations, combinations_with_replacement
# For an arbitrary number (up to five here) of nonempty orthogonal coherent groups,
# lower bound the total Q-support squared sums from the exterior-75 identity.
def support(ms):
 L=2*(sum(m*(10-m) for m in ms)-75);n=sum(ms)
 W=[[F(1,4)] if m==1 else [0,1] if m in (2,4) else [F(1,4),F(9,4)] for m in ms]
 vals=[sum(w) for w in product(*W) if 36*sum(F(s,7-m)for m,s in zip(ms,w))<=203-9*n]
 return L,24*max(vals,default=-1)
res=[ms for k in range(1,6)for ms in combinations_with_replacement(range(1,5),k)if support(ms)[0]>support(ms)[1]]
assert set(res)=={(2,4,4,4,4),(3,4,4,4,4),(4,4,4,4,4)}
assert [support(ms) for ms in res]==[(74,72),(84,54),(90,24)]
# Subquartic tangent graph: no two nonneighbors of both ends of an edge can themselves be nonneighbors.
# Check the only candidate N=6..7 equality-underflow templates up to relabeling.
def forbidden(N,E):
 E={frozenset(s) for s in E}
 return any(frozenset([i,j]) in E and all(frozenset(r) not in E for r in ((i,k),(j,k),(i,l),(j,l),(k,l)))
            for i,j,k,l in __import__('itertools').permutations(range(N),4))
def cycle(*V):return [(*V[i:i+1],V[(i+1)%len(V)])for i in range(len(V))]
assert forbidden(6,[(0,1),(2,3),(4,5)])
assert forbidden(7,cycle(*range(7)))
assert forbidden(7,cycle(0,1,2)+cycle(3,4,5,6))
u=F(2239139,2160231);v=F(289429,8640924);w=F(11867800,213862869);b=F(843941271446,71287623)
lam=F(182255500,2160231)*16*99/(17200*140);assert lam==F(39963,720077)
# Recompute actual scoped histogram price with above three forbidden orthogonal inventories,
# using match, orthogonal-neighbor degree <=4 and the physical support frame.
M=0
for h in product(range(39),range(20),range(14),range(6)):
 s,t,j,k=h;N=sum(h);n=s+2*t+3*j+4*k;d=t+3*j+6*k
 if not 1<=n<=38:continue
 if k>=2 and N>5 or (k==1 and N>8) or j+k>5 or (j+k>=2 and t+j+k>5) or (j+k==1 and t>7):continue
 if j+k==5 and N>5:continue
 if k>=5 or (k==4 and j+t>=1):continue
 D=[]
 for i in range(1,5):
  if not h[i-1]:D.append(0);continue
  other=sorted(l for l in range(1,5)for _ in range(h[l-1]-(l==i)))
  need=max(0,N-5)
  if need and (other[need-1]+i>4 or sum(other[:need])>6*(4-i)):break
  D.append(min(6*(4-i),sum(l for l in other if l+i<=4)))
 if len(D)<4:continue
 z=min(sum(i*h[i-1]*D[i-1]for i in range(1,5))//2,9*n-6*d,s*D[0]+min(2*t*(t-1),t*D[1]))
 if 63*n*n>1440*n+80*(d+z):continue
 M=max(M,u*d+v*z)
assert M==24*u
assert ceil((b+1772*w)/(M-4*lam))==485
c=v-w/24-4*lam/48;assert c>0 and ceil(b/c)==445760 and ceil(b/(48*c))==9287
# Norm-three census independent of the abstract formula: diag(1^6) has square determinant.
# Since 7=3 mod4 its six-dimensional form is minus.
hist=[1,0,0,0,0,0,0]
for _ in range(6):
 hist=[sum(hist[(k-a*a)%7]for a in range(7))for k in range(7)]
assert hist[24%7]//2==8428 and 9287-8428==859
print('PASS: rank-free exterior-75 obstruction for 44442 / 44443 / 44444; scoped rank38 L024>=485, and if T0=0 actual T1>=445760,L024>=9287,at least 859 repeat occurrences.')

