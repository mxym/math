"""Integer census of the three necessary sign populations; no graph search."""
from itertools import combinations, product
from collections import Counter
from math import comb

pops = ("01121220211111112111111111111112",
        "01122111211102202111111111111112",
        "01212102210211202111022011111112")
pairs = [(x,y) for x in (1,8,15) for y in (1,8,15) if x <= y]
assert {x+y for x,y in pairs} == {2,9,16,23,30}
for w in (2,9,16,23,30):
    choices = {y-x for x,y in pairs if x+y == w}
    print("w",w,"absolute column heights",sorted(choices),
          "anchor/T counts allowed by the common 125",
          [t for t in range(4) if w+7*t-12 in (-3,4,11) and (w<23 or t==0)])
    for a,b in combinations(sorted(choices),2):
        assert max(a+b, abs(a-b)) <= 14
assert not any(30+7*t-12 <=17 for t in range(4))
for ix,digits in enumerate(pops,1):
    n = list(map(int,digits))
    assert len(n)==32 and sum(n)==36
    assert all(sum(n[s] for s in range(32) if s>>i&1)==18 for i in range(5))
    assert all(sum(n[s] for s in range(32) if s>>i&1 and s>>j&1)==9 for i,j in combinations(range(5),2))
    cnt=Counter(); centers={o:set() for o in range(37)}
    for s in range(32):
        for f in product((0,1),repeat=5):
            for o in range(1,37,2):
                arms=tuple((o-7)//2+x for x in f)
                center=o-sum(arms)
                if not 0<=center<=n[s] or not all(0<=x<=n[s^(1<<i)] for i,x in enumerate(arms)):
                    continue
                cnt[o]+=1;centers[o].add(s)
    assert all(o in (7,9) for o in cnt)
    print("population",ix,"ordered masks by odd load",dict(sorted(cnt.items())),
          "distinct centers with odd load 9", len(centers[9]))
    assert len(centers[9])==(0,1,11)[ix-1]
print("single 14:",[(u,14-2*u,(16-(14-2*u))//2) for u in (0,1)])
print("PASS")
