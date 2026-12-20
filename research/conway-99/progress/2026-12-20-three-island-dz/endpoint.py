"""Input: complete generator output double14-A2uni28.tsv; zero-based vertex labels."""
from itertools import permutations
from collections import Counter
from sys import argv
P=list(permutations(range(7)))
low=[0,1,0,1,1,1,2]  # matchings 14,15,23,26,35,46,56; lows are 5 and 6
out=Counter()
for ln in open(argv[1]):
    p,q,e,*mask=map(int,ln.split())
    if e!=3:continue
    a=[s.bit_count()for s in mask]
    if max(a)>1:
        out['not-matching']+=1; continue
    k=[low[i]+low[P[p][i]]+low[P[q][i]]for i in range(7)]
    v=[2*a[i]+k[i]-4 for i in range(7)]
    assert sum(v)==2
    if min(v)<0:
        out['negative-single-count']+=1; continue
    out['two-same'if max(v)==2 else'two-distinct']+=1
print(dict(sorted(out.items())))
assert out=={'not-matching':27,'negative-single-count':226,'two-same':22,'two-distinct':32}
