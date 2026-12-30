from itertools import product
for j,expected in [(10,[(0,5,45,15,0),(0,4,48,12,1)]),(9,[(0,12,42,10,0),(0,11,45,7,1)])]:
 A=[]
 for a0,a1,a4 in product(range(10),range(20),range(10)):
  for a2 in range(1+55+j):
   a3=55+j-a0-a1-a2-a4
   n=(a0,a1,a2,a3,a4)
   if min(n)<0 or sum(i*x for i,x in enumerate(n))!=14*j or sum(x*(i-2)*(i-3)//2 for i,x in enumerate(n))!=(j-11)*(j-15):continue
   VN=j+sum((2-i)**2*x for i,x in enumerate(n))
   assert VN==2*j*j-39*j+220
   if a4>1 or j==9 and a0:continue
   if j==10 and a0:
    # X=V+W+1, X=0 on I∪E, 3−d on B.
    assert sum((3-i)**2*x for i,x in enumerate(n))==65 and a1>0
    continue
   A.append(n)
 assert sorted(A)==sorted(expected)
 print(j,A)
import itertools
def perfect(H):
 n=max((i for e in H for i in e),default=-1)+1
 R=[{i} for i in range(n)]
 for i,j in H:R[i].add(j);R[j].add(i)
 return [frozenset(k for k in range(n)if S>>k&1)for S in range(1<<n)if all(sum((S>>k)&1 for k in r)==1 for r in R)]
for g,count in [([(2*i,2*i+1)for i in range(5)],32),([(0,1),(1,2),(2,0),(3,4),(5,6),(7,8)],24),([(0,1),(1,2),(2,3),(3,4),(5,6),(7,8)],8)]:
 K=perfect(g);assert len(K)==count and not any(len(a-b)>=4 and len(a-c)>=4 and len(b-c)>=4 for a,b,c in itertools.combinations(K,3)); print('receipt selections',count,'no triple')
for j,a in [(10,(0,5,45,15,0)),(10,(0,4,48,12,1)),(9,(0,12,42,10,0)),(9,(0,11,45,7,1))]:
 assert sum(x*i*(i-1)//2 for i,x in enumerate(a))==j*(j-1)
print('square caps',(10*9//4,9*8//4))
