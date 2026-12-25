from itertools import combinations,product
from collections import Counter
S=list(range(8))
edges=[(2*j,2*j+1)for j in range(4)]
outside=[(u,v)for u,v in combinations(S,2)for _ in range(1 if u//2==v//2 else 2)]
assert len(outside)==52
fields=[]
for k in (1,2,3):
    y=[1 if i//2 in (0,k) else -1 for i in S]
    f=y+[-(y[a]+y[b])//2 for a,b in outside]+[0]*39
    assert Counter(f)=={1:14,-1:14,0:71}
    fields.append(f)
for x,y in combinations(fields,2):
    assert sum(a*b for a,b in zip(x,y))==0
    assert sum(bool(a and b)for a,b in zip(x,y))==12
prod=[a*b*c for a,b,c in zip(*fields)]
assert set(prod[:8])=={1} and Counter(prod)=={1:8,-1:4,0:87}
for ww in product((0,1),repeat=4):
    W={2*i+s for i,s in enumerate(ww)}
    splits=[]
    for tt in product((0,1),repeat=4):
        T={2*i+s for i,s in enumerate(tt)}
        if len(W&T)==2:
            splits.append(min(tuple(sorted(T)),tuple(sorted(set(S)-T))))
    assert len(set(splits))==3
assert [2*u//3 for u in (466,452)]==[310,301]
print('PASS: 52 two-hit sites, 39 blind, 3 orthogonal signed-unit 028 axes, 8+4 inverse, 3 admissible complementary splits; stock 310 / 301')
