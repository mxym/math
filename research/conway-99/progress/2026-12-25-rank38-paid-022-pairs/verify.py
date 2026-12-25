from itertools import product,combinations
from fractions import Fraction as F
for i,sg,root in product(range(3),(-1,1),(False,True)):
 if root and sg==1:continue
 z=[sg*(i==j)for j in range(3)]
 sol=[v for v in product((-1,0,1),repeat=3)if all(v[a]-v[b]==z[a]-z[b] for a,b in combinations(range(3),2))and all((v[j]==1)==(root and j!=i)for j in range(3))]
 assert len(sol)==1
 target=[int(j!=i)for j in range(3)] if root else [-int(j!=i)for j in range(3)] if sg==1 else [-int(j==i)for j in range(3)]
 assert tuple(target)==sol[0]
assert 24-22+3<6 and 24-21+3==6 and 3>2
def mn(n,t):q,r=divmod(t,n);return n*q*q+(2*q+1)*r
majorants=[(F(4,3),F(-1,2),F(1,6),0,1),(F(2,3),F(1,3),0,F(2,3),F(1,3)),(F(4,3),F(-1,2),F(1,6),F(1,3),F(2,3))]
for a,b,c,h,l in majorants:
 assert c>=0 and h>=0 and l>=0 and h+l>=1
 assert all(a+b*j+c*j*j-h*(j==3)>=p for j,p in enumerate((0,1,1,1,2,0,0,0)))
for t,targ in [(3,(46,50)),(4,(43,48)),(5,(41,46))]:
 S=204-8*t;Q=808-36*t-4*(mn(5,t)+mn(6,t+4));u=[]
 for d in [0,1]:
  a,b,c,h,l=majorants[0 if not d else 1 if t==3 else 2]
  u.append((55*a+b*S+c*Q+14*d*l)//2)
 assert tuple(u)==targ
 print(t,S,Q,u)
print('PASS no root triangle at 21/22; width-22 real U across all P: 46/43/41 or 50/48/46; no extra factor in pair charges.')
