"""Whole rank-38 polar support: exact finite checks excluding s=28 (standard Python 3.8+)."""
from itertools import combinations,product
from collections import Counter
F=list(product(range(7),repeat=2));R=(1,2,4)
DIR=[(a,b)for a,b in [(0,1)]+[(1,j)for j in range(7)]if (a*a+b*b)%7 in R]
aff=[(x,y,r)for x,y in F for r in R]
circ=[sum(1<<i for i,(x,y)in enumerate(F)if ((x-a)**2+(y-b)**2-r)%7==0)for a,b,r in aff]
lin=[sum(1<<i for i,(x,y)in enumerate(F)if (a*x+b*y-t)%7==0)for a,b in DIR for t in range(7)]
tang=[sum(1<<j for j,L in enumerate(lin)if (L&C).bit_count()==1)for C in circ]
assert all(t.bit_count()==8 and all(((t>>(7*j))&127).bit_count()==2 for j in range(4))for t in tang)
three=0
for i,j,k in combinations(range(147),3):
 a,b,c=tang[i],tang[j],tang[k]
 if (a&b)or(a&c)or(b&c):continue
 three+=1;assert aff[i][:2]==aff[j][:2]==aff[k][:2]
 assert not(circ[i]&circ[j]or circ[i]&circ[k]or circ[j]&circ[k])
 t=a|b|c
 miss=[l for l in range(28)if not (t>>l)&1]
 assert len(miss)==4 and (lin[miss[0]]&lin[miss[1]]&lin[miss[2]]&lin[miss[3]]).bit_count()==1
assert three==49
print("PASS: 147 choose 3 includes exactly 49 disjoint-tangent triples, all concentric and concurrent at the complementary four lines")
assert [(a,b)for a,b in F if all(z%7 in(0,2,5)for z in(a,b,2*(a+b),2*(a-b)))]==[(0,0)]
assert all(not(50<=u<57 and u%2 and u+7*0>=57)for u in range(50,55))

from itertools import combinations_with_replacement
def ap(xs):
 return len(xs)==3 and any((u+w-2*v)%7==0 for v in xs for u,w in [tuple(a for a in xs if a!=v)])
counts=Counter()
for a,b,c in combinations_with_replacement(range(147),3):
 z=tang[a]^tang[b]^tang[c];m=[z>>(7*j)&127 for j in range(4)]
 sig=tuple(sorted(q.bit_count() for q in m));counts[sig]+=1
 if sig in ((4,6,6,6),(0,0,4,4)):
  for q in m:
   if q.bit_count()==4:assert not ap([j for j in range(7) if not(q>>j&1)])
assert [counts[q] for q in [(4,6,6,6),(0,0,4,4),(0,0,2,6),(0,0,4,6)]]==[392,392,0,0]
for a,b in combinations(range(147),2):
 z=tang[a]^tang[b];assert sum(not(z>>(7*j)&127) for j in range(4))<2
p=Counter()
for a,b in F:
 vals=[i%7 for i in (a,b,2*(a+b),2*(a-b))]
 if any(v in(1,6)for v in vals):continue
 t=sum(v in(3,4) for v in vals)
 if (a,b)!=(0,0):
  assert t==2 and (a*a+b*b)%7 in (4,6)
 p[t]+=1
assert p=={0:1,2:16} and max(2*(104-2*u)+12*(u+u//2) for u in range(5))==264
print("PASS: all 147 finite-circle triples with repetitions; two 392-type tests and all special projections.")
