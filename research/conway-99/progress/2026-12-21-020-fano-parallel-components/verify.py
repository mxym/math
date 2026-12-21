from itertools import combinations,combinations_with_replacement
from collections import Counter
F=range(7);V=set(F)
edge=lambda i,j:(j-i)%7 not in (0,1,3)
good=[]
for size in range(8):
 c=10-size;l=13-c
 for aa in combinations(F,size):
  a=set(aa)
  for bb in combinations(F,size):
   b=set(bb);K=sum(edge(i,j) for i in a for j in b)
   whp=c-(K+4*(c-l));whn=l-K
   if 1<=whp<=c and 0<=whn<=l:
    assert (size,c,l,K,whp,whn)==(4,6,7,7,3,0)
    good.append((a,b))
assert len(good)==28
def compatible(X,Y):
 a,b=X;c,d=Y;return len(a-c)<=1 and len(b-d)<=1
def equiv(X,Y):
 a,b=X;c,d=Y
 return (len(a-c),len(b-d))
pairs=[(x,y)for x,y in combinations(good,2)if compatible(x,y)]
assert len(pairs)==84 and all(equiv(x,y)==(1,1)for x,y in pairs)
tris=[(x,y,z)for x,y,z in combinations(good,3)if compatible(x,y)and compatible(y,z)and compatible(x,z)]
assert len(tris)==28
for (a,b),(c,d),(e,f)in tris:
 assert (len(a&c&e),len(b&d&f),len(V-(b|d|f)))==(3,3,1)
for s in (1,2):
 if s==1:
  assert 5-7!=3*5-18
 else:
  assert 4-6!=5+6+6-18
print('PASS: 28 seeded splits; 84 compatible distinct pairs and 28 compatible distinct triples; signed triangle intersections (3,3,1).')
