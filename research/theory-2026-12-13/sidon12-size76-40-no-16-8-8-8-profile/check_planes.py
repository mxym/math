"""Standalone witness checker: needs only aligned.txt and plane-certificates.txt."""
from collections import Counter
from itertools import combinations

data={}
for l in open('aligned.txt'):
    i,*v=map(int,l.split())
    assert i not in data and len(v)==46
    data[i]=v[-40:]
assert len(data)==16
with open('plane-certificates.txt')as f:
    for line in f:
        tag,i,*pts=line.split()
        P=list(map(int,pts))
        assert tag=='points' and P==data.pop(int(i)) and len(set(P))==40
        planes={idx for idx in combinations(range(40),4)
                if not (P[idx[0]]^P[idx[1]]^P[idx[2]]^P[idx[3]])}
        assert len(planes)==26
        deg=Counter()
        for k in range(12):
            t,j,a,b,c,d=next(f).split()
            idx=tuple(map(int,(a,b,c,d)))
            assert t=='plane' and j==i
            planes.remove(idx)
            deg.update(idx)
        assert all(deg[t]%2==1 for t in range(40))
        print(i,sorted(Counter(deg.values()).items()))
assert not data
print('END 16')
