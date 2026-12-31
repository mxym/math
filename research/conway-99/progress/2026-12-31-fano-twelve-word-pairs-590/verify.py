"""Integer checks; the counting arguments are proved in README.md."""
from itertools import product,combinations
from math import comb
from collections import Counter
if not __debug__:
    raise RuntimeError("assertions required")
P=range(1,8)
def dot(a,b): return (a&b).bit_count()%2
def mismatch(x,y,c):
    return sum((dot(i,x)^dot(j,y)^c)*(2-dot(i,j))for i,j in product(P,repeat=2))
for x,y in product(range(8),repeat=2):
    w=mismatch(x,y,0)
    if x*y==0: assert w==(40 if x+y else 0)
    else: assert w==32+4*dot(x,y)
    assert mismatch(x,y,1)==70-w
Q=[(x,y)for x,y in product(P,repeat=2)if not dot(x,y)]
def perp(a,b):return not (dot(a[0],b[1])^dot(a[1],b[0]))
def add(a,b):return (a[0]^b[0],a[1]^b[1])
def cliques(c,q):
    yield c
    for i,a in enumerate(q):
        yield from cliques(c+[a],[b for b in q[i+1:]if perp(a,b)])
counts=Counter();best=0
for C in cliques([],Q):
    counts[len(C)]+=1
    lines=[(i,j,k)for i,j,k in combinations(range(len(C)),3)if add(C[i],C[j])==C[k]]
    for v in product((1,2),repeat=len(C)):
        if all(v[i]+v[j]+v[k]<=4 for i,j,k in lines):
            best=max(best,sum(v))
assert len(Q)==21 and max(counts)==6 and best==8
print('five-blind label cliques',sorted(counts.items()),'max weighted',best)
# With two special rows used on the fixed pair of blind points.
for a,b in combinations(P,2):
    c=[0]+[2-(i==a or i==b)for i in P]
    for g in P:
        assert sum(min(c[i],c[i^g]) for i in P)<=10
# U of size four, three complementary pairings.
for choices in product(range(3),repeat=3):
    m=sum(choices)
    assert 3*(m*m//4)<=2*m+5*choices.count(2)
# Local 14-unit bounds; cap applies separately to each color group.
def price(k,term):
    v=[0]
    for n in range(1,15):
        v.append(max(v[n-j]+term(j)for j in range(1,min(k,n)+1)))
    return v[-1]
def total(term,a,b):
    assert (price(10,term),price(7,term))==(a,b)
    return (14*a+b)//2
R2=total(lambda m:m*m//4,29,24)
R6=total(lambda m:comb(m,2)-max(0,2*m-13),44,40)
assert (R2,R6)==(215,328)
vertices=15*comb(14,2)-2*comb(15,2)
R4=(2*vertices+5*R6)//3
q=(2*R2+R4)//3
assert (vertices,R4,q,best+q)==(1155,1316,582,590)
print('actual R2 <=',R2,'balanced R6 <=',R6,'actual R4 <=',R4)
print('PASS: 8 five-blind + 582 one-blind <= 590 exterior supports')
