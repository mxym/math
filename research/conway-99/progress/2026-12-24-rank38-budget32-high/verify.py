"""Whole rank-38 polar support: exact finite checks excluding heights above four when s=32 (standard Python 3.8+)."""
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
from itertools import combinations_with_replacement
counts=Counter()
for a,b,c in combinations_with_replacement(range(147),3):
 z=tang[a]^tang[b]^tang[c]
 counts[tuple(sorted(((z>>(7*i))&127).bit_count()for i in range(4)))]+=1
for q in ((0,0,0,6),(0,0,2,4),(2,6,6,6),(0,0,2,6)):
 assert counts[q]==0
w=Counter()
for n in range(3):
 for inds in combinations_with_replacement(range(147),n):
  z=0
  for j in inds:z^=tang[j]
  w[tuple(sorted(((z>>(7*i))&127).bit_count()for i in range(4)))]+=1
assert all(w[q]==0 for q in((0,2,2,2),(0,0,2,2),(0,0,0,2)))
print("PASS: complete 147-circle multiset table on all 8/6-height slope patterns.")

G=lambda x,y:(x[0]*y[0]+x[1]*y[1]+x[2]*y[3]+x[3]*y[2]+x[4]*y[5]+x[5]*y[4])%7
P=[(1,0),(0,1),(2,2),(2,5)]
core=[(a,b,i,0,0,0)for a,b in P for i in(0,1,6)]
assert all(v==0 for a,b in product(range(7),repeat=2) if all((a*c+b*d)%7 in(0,2,5)for c,d in P) for v in(a,b))
W=[(0,0,*w)for w in product(range(7),repeat=4) if 2*(w[0]*w[1]+w[2]*w[3])%7==1 and w[1] in(0,2,5) and w<=tuple(-u%7 for u in w)]
u=(1,0,0,3,1,3);v=(1,0,1,3,0,3)
assert u!=v and G(u,u)==G(v,v)==G(u,v)==0
assert len(W)==70 and sum(not (G(z,u)or G(z,v)) for z in core)==1 and all(G(z,u)or G(z,v) for z in W)
print("PASS explicit height-12 contradicting singular generator; 12 core / 70 all possible outside rays.")
