from itertools import product,combinations
from fractions import Fraction as F
assert __debug__
def test(t,sl):
 p=list(range(4))+list(range(4,8))
 # sl specifies how many common labels lie on the first hand
 q=p[:sl]+list(range(8,12-sl))+p[4:4+t-sl]+list(range(12-sl,16-t))
 assert len(q)==8 and len(set(p)&set(q))==t
 sg=[1]*4+[-1]*4
 U=[[22 if i==j else 8 if a==b else 1 for j,b in zip(q,sg)]for i,a in zip(p,sg)]
 assert sum(map(sum,U))==288+14*t
 assert sum(u*a*b for a,r in zip(sg,U) for b,u in zip(sg,r))==224+14*t
for t in [0,1,2,8]:
 for sl in range(max(0,t-4),min(4,t)+1):test(t,sl)
assert (288+14)%4!=0 and 3*84-6*56<0 and 2*84-2*63==42
assert 28**2>42*F(154,9)
for signs in product([1,-1],repeat=6):
 edges=dict(zip(combinations(range(4),2),signs))
 def e(i,j):return edges[tuple(sorted((i,j)))]
 if all(e(i,j)*e(j,k)*e(i,k)>0 for i,j,k in combinations(range(4),3)):
  g=[1]+[e(0,j) for j in range(1,4)];assert all(g[i]*g[j]==e(i,j) for i,j in edges)
for i,j,s,t in product(range(2),range(2),[1,-1],[1,-1]):
 if i==j and s!=t:continue
 u=22 if i==j else 8 if s==t else 1
 assert 2*(9*u-44)==7*(36*(i==j)-1+9*s*t)
assert 18-F(35,2)>0 and 3*8-3*2==18
print('PASS: all 7 permitted overlap/color count charts, 64 orientation tests, exact Gram and exterior gap',28**2-42*F(154,9))
