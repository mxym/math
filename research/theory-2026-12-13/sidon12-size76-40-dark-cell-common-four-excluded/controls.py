"""Small linear and physical controls for a common four-space A."""
from itertools import combinations,product
from functools import reduce
from operator import xor

P=[0,1,2,3,16,20,24,28,32,37,42,47]
planes=[P[i:i+4]for i in (0,4,8)]
T=set(range(16))
directions=[[x^q[0]for x in q]for q in planes]
assert all(set(v)<=T for v in directions)
assert all(set(a)&set(b)=={0}for a,b in combinations(directions,2))
assert len({x>>4 for x in P})==3
pairs={d:[(i,j)for i,j in combinations(range(12),2)if P[i]^P[j]==d]for d in T-{0}}
assert {len(v)for v in pairs.values()}=={0,2}
assert all(len({i//4 for p in v for i in p})<=1 for v in pairs.values())
counts=[0,0]
for h in range(4096):
    if h.bit_count()%2:continue
    x=reduce(xor,[p for i,p in enumerate(P)if h>>i&1],0)
    even=not any((h>>i&15).bit_count()%2 for i in (0,4,8))
    assert even==(x in T)
    if not even:continue
    counts[0]+=1
    for d,v in pairs.items():
        if v:
            Wpairs=sum(((h>>i)^(h>>j))%2==0 for i,j in v)
            assert Wpairs in (0,2)
            counts[1]+=1
assert counts==[512,4608]
print('within-cell even signs and occupied d tests',counts)
# In the five-dimensional common quotient use coordinates 1,2,4 for S
# and 8,16 for a complement. Define the three-form M wedge x as masks.
def wedge(M,x):
    s=set()
    for ij in M:
        for i in (1,2,4,8,16):
            if x&i and not ij&i:s.symmetric_difference_update({ij|i})
    return s
def form(h):
    return [z for j,z in enumerate((3,5,6))if h>>j&1]
cnt=0
for a,b in combinations(range(1,8),2):
    for x,y in product(range(32),repeat=2):
        if wedge(form(a),y)==wedge(form(b),x):
            assert x<8 and y<8
            cnt+=1
print('distinct bivector pairs',21,'compatible lifts',cnt)

