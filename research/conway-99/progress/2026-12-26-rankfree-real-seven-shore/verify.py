from itertools import combinations,permutations,product
from math import comb
from collections import Counter
V=range(7); triples=list(combinations(V,3))
pairs=set(combinations(V,2))
def designs(rem,blocks):
 if not rem:
  yield tuple(sorted(blocks));return
 p=min(rem)
 for t in triples:
  q=set(combinations(t,2))
  if p in q and q<=rem:yield from designs(rem-q,blocks+[t])
d=set(designs(pairs,[]))
seed=next(iter(d))
orbit={tuple(sorted(tuple(sorted(s[i] for i in t))for t in seed))for s in permutations(V)}
assert d==orbit and len(d)==30
for blocks in d:
 C=[set(V)-set(t)for t in blocks]
 assert all(len(s)==4 for s in C) and all(sum(i in s for s in C)==4 for i in V)
 assert all(sum(set(p)<=s for s in C)==2 for p in pairs)
 assert all(len(x&y)==2 for x,y in combinations(C,2))
assert min(d for d in range(15)if comb(d,2)>=6)==4
assert 7*6*2==3*28
for z in product([-1,0,1],repeat=6):
 a,b,c,d=(sum((x,y)==p for x,y in zip(z[:3],z[3:]))for p in [(1,1),(1,-1),(-1,1),(-1,-1)])
 s=z[:3];t=z[3:];diff=[x-y for x,y in zip(s,t)]
 assert sum(x>0 for x in diff)==s.count(1)+t.count(-1)-a-d-b
 assert sum(x<0 for x in diff)==s.count(-1)+t.count(1)-a-d-c
print('PASS: 30 labeled equality designs, one isomorphism orbit; all positive/negative overlap signs and numerical equality steps.')
