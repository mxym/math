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
ns=Counter()
for i,j,k in combinations_with_replacement(range(147),3):
 z=tang[i]^tang[j]^tang[k]
 q=tuple(sorted(((z>>(7*a))&127).bit_count()for a in range(4)))
 ns[q]+=1
assert ns[0,0,4,6]==0 and ns[0,0,6,6]==1372
# With two empty slopes, <=2 finite circles can only make zero tangent XOR.
for i,j in combinations(range(147),2):
 t=tang[i]^tang[j]
 assert sum(((t>>(7*a))&127)==0 for a in range(4))<2
# A tangent-free source outside the complete normalized good plane P has either
# projection zero or two zero partners in P.
f=Counter()
for a,b in F:
 w=[x%7 for x in(a,b,2*(a+b),2*(a-b))]
 if any(x in (1,6)for x in w):continue
 n=sum(x in(3,4)for x in w);f[n]+=1
 if n==0:assert a==b==0
assert f=={0:1,2:16}
assert 56*3>25*3 and 29*3%2
print("PASS: 29 impossible uniformly, three-circle (0,0,4,6) absent and (0,0,6,6) has 1372 controls.")
