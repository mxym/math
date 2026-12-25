"""Finite physical short-field witnesses. Python standard library."""
from itertools import product
from collections import Counter
def test(k,e,j,u,v,a,b,co,expect):
 cap=j is not None;n=k+cap;m=u+v
 assert len(co)==n and (not v or k==4)
 ed={(2*i,2*i+1)for i in range(e)}
 if cap:assert e==1;ed.update((i,k)for i in range(j))
 def adj(i,l):return (min(i,l),max(i,l))in ed
 sig=[1]*k+[-1]*cap;mark=[-1]*k+[0]*cap
 qt,qu=(-8*m,-8*m)if k==5 else(-7*u-8*v,-8*u-7*v)
 A=3*(a+b)+sum(co);sh=(A+4)//9
 t=8*m*m+14*m-2*u*v+33*(a*a+b*b)+2*k*a*b+2*(a*qt+b*qu)
 for i,c in enumerate(co):
  t+=2*c*((a+b)*(7*mark[i]+6)+7*m*sig[i])
  for l,d in enumerate(co):t+=c*d*(2+21*(i==l)-7*adj(i,l))
 t+=-22*A*sh+99*sh*sh;A=abs(A-9*sh)
 assert (A,t)==expect and(t<[22,23,28,33,46][A]or(A,t)in((0,24),(1,25),(1,27),(3,35),(3,37),(4,44)))
# Core hand certificates: (orientation u,v, coefficients t,t',constant on B, excluded field).
w4=[(2,4,2,2,-1,(1,27)),(3,3,2,2,-1,(1,25)),(1,8,2,2,-2,(4,34)),(0,10,2,2,-2,(4,44))]
bad=set()
for u,v,a,b,c,r in w4:
 for x,y in ((u,v),(v,u)):test(4,0,None,x,y,a,b,[c]*4,r);bad.add((x,y))
g={(u,v)for u,v in product(range(11),repeat=2)if not any(u>=x and v>=y for x,y in bad)}
assert {p for p in g if(p[0]+1,p[1])not in g and(p[0],p[1]+1)not in g}=={(9,0),(7,1),(3,2),(2,3),(1,7),(0,9)}
test(5,0,None,4,0,1,1,[-1]*5,(1,27));test(5,1,None,3,0,0,0,[-1]*5,(4,34))
test(5,2,None,1,0,-1,-1,[-1]*5,(2,24))
for u,v in ((1,0),(0,1)):test(4,2,None,u,v,-1,-1,[-1]*4,(1,21))
for j in (2,3,4):
 for u,v in ((1,2),(2,1)):test(4,1,j,u,v,0,0,[-1]*4+[0],(4,44))
 m=4 if j==2 else 5
 for u,v in ((m,0),(0,m)):
  if j<=3:test(4,1,j,u,v,1,1,[-1]*4+[1],(3,35))
  else:test(4,1,j,u,v,1,1,[-2,-2,-1,-1,0],(0,24))
test(5,1,5,1,0,-1,-1,[-1]*6,(3,27))
assert [list(x).count(5)for x in [(3,3,5),(3,4,4)]]==[1,0]
assert [list(x).count(4)for x in [(3,3,5),(3,4,4)]]==[0,2]
print('PASS actual intersections k=5: prices 3/2/0; k=4: 9/4/0 (one edge cap-degree 2: 3); complete orientation staircase; joint marked multiplicities')
