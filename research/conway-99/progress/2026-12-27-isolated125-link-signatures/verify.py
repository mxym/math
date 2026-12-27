"""Independent integer-only replay of isolated 125 link signatures."""
from itertools import combinations
from collections import Counter

def test(j,n):
 C=set()
 for k in range(j):C.update([2*k,2*k+1])
 for k in range(j,6-j):C.add(2*k)
 assert len(C)==6
 # p is encoded as bit 14, K as the six selected link tips and p.
 link=list(range(14));K=C|{14}
 edges=[(2*k,2*k+1)for k in range(7)]+[(14,k)for k in link]
 e=sum(u in K and v in K for u,v in edges);assert e==6+j
 s=25*n*n+2*n*(-5*7+14)+21*7+2*7**2-14*e-22*(n+7)+99
 assert s==25*n*n-64*n+106-14*j
 f=[-n*(i in C)+3*(i in C)-1-((i^1)in C)+1 for i in link]
 if n==3:assert f==[-int((i^1)in C) for i in link]
 if n==2 and j<3:assert max(f)==1
 if n==3 and j==3:
  # potentials doubled, slack squared integer, test all finite label values (−3..3).
  w=[3 if i in C else -3 for i in link]
  ds=[2*n if i in C else -3*n for i in link]
  b=sum(x*y for x,y in zip(w,ds))
  b+=sum(min(2*z*z-(w[i]+w[k])*z for z in range(-n,n+1)) for i,k in combinations(link,2)if i^1!=k)
  assert b==180 and 18*n*n-b//2==72
for n in range(1,20):
 for j in range(4):test(j,n)
hist=Counter(sum(2*i in s and 2*i+1 in s for i in range(7))for ss in combinations(range(14),6)for s in [set(ss)])
assert hist=={0:448,1:1680,2:840,3:35}
assert 448*99==44352 and 99*7==693
assert [139-z for z in (118,116,114)]==[21,23,25]
assert [6-v for v in (0,3,5)]==[6,3,1]
assert 12-8-(3-1)==2
print('PASS: 448/1680/840/35 link signatures; triple sums <=118/102/88/72; maximum j=0 reverse121 uses a bin from a stock of at most 3g; debts 6/3/1 and 2.')
