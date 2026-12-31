from itertools import combinations
from collections import Counter
R=(43,86,89,101,149,172,178,202)
N={i: {8+j for j,m in enumerate(R) if (m>>i)&1} for i in range(8)}
N.update({8+j: {i for i in range(8) if (m>>i)&1} for j,m in enumerate(R)})
assert all(len(n)==4 for n in N.values())
squares=[{a,b,c,d} for a,b in combinations(range(8),2) for c,d in combinations(N[a]&N[b],2)]
assert len(squares)==20
hist=Counter()
for S in squares:
    H={i for i in N if i not in S and not (N[i]&S)}
    wings={i: N[i]-S for i in S}
    assert len(H)==4 and all(len(x)==2 for x in wings.values())
    assert len(set.union(*wings.values()))==8
    assert set(N)==(S|H|set.union(*wings.values()))
    assert H not in squares
    ds=tuple(sorted(len(N[i]&H) for i in H))
    assert min(ds)>=1
    hist[ds]+=1
    for i in H:
        assert all(not set.union(*(wings[z] for z in D))<=N[i]
                   for D in (S & set(range(8)),S - set(range(8))))
print('PASS all 20 labelled root squares; blind-degree shapes:', sorted(hist.items()))
