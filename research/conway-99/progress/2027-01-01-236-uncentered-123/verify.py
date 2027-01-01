from itertools import combinations,product
from collections import Counter
from math import comb
def n(m):return m.bit_count()
masks=[sum(1<<k for k in c) for c in combinations(range(6),3)]
res=Counter()
for a,b,c,d in product(masks,repeat=4):
    if n(a&b)>1 or n(c&d)>1:continue
    q=[n(a&c),n(b&d),n(a&d),n(b&c)]
    if max(q)>2:continue
    assert sum(q)>=4
    cap=4-max(q[:2])-max(q[2:])
    assert 0<=cap<=2
    res[cap]+=1
assert res[2]>0
pops=[(e,e+1) for e in range(16) if 17+4*(e+1)<=30-e]
assert pops==[(0,1),(1,2)]
assert 17+4*2==25
def normS(k,e):return 21*k+2*k*k-14*e
assert normS(4,2)==88
assert 99+23-22==100 and 100+88-2*64==60 and 60+88-2*60==28
assert 60-44==4*(4-2)+4*(1+1)
assert 28+23-2*(7*2)==23 and 28+23-2*(7*3)==9
assert 23+23+2*(-14+2)==22
# The two possible pairing types on a,b | c,d, retaining multiplicities.
match=(((0,2),(1,3)),((0,3),(1,2)))
patterns=[]
for m1,m2 in combinations(range(3),2): # (0,1),(0,2),(1,2): same0 / different / same1
    j1,j2=[(0,0),(0,1),(1,1)][len(patterns)]
    E=[(0,1),(2,3),(4,5),(6,7)]
    for i,q in enumerate(match[j1]+match[j2],4):
        E.extend((a,i) for a in q)
    g=[set() for _ in range(8)]
    for a,b in E:g[a].add(b);g[b].add(a)
    assert all(len(u)==3 for u in g)
    assert all(sum(v>=4 for v in g[a])==2 for a in range(4))
    assert all(sum(v<4 for v in g[a])==2 for a in range(4,8))
    assert all(len(g[a]&g[b])<=2-int(b in g[a]) for a,b in combinations(range(8),2))
    patterns.append((j1,j2))
assert len(patterns)==3
print('PASS negative/positive edge populations',pops,'endpoint rows by cap',sorted(res.items()),'duplicate pairing registers',patterns)

