from collections import Counter
from itertools import combinations
rows=(53,77,83,106,154,166,169,212)
P=tuple(range(8));N=tuple(range(8,16))
def adj(i,j):
    if i in N:i,j=j,i
    return i in P and j in N and bool(rows[i] & (1 << (j-8)))
cases=Counter()
for p in combinations(P,2):
    for n in combinations(N,2):
        if not all(adj(i,j) for i in p for j in n):continue
        Q=set(p+n);Z=[i for i in P+N if i not in Q and not any(adj(i,q) for q in Q)]
        zp=[i for i in Z if i in P];zn=[i for i in Z if i in N]
        assert len(zp)==len(zn)==2
        dp=sorted(sum(adj(i,j)for j in zn)for i in zp)
        dn=sorted(sum(adj(i,j)for i in zp)for j in zn)
        assert dp==dn and dn in ([1,1],[1,2])
        cases[sum(dp)]+=1
assert cases=={2:12,3:8}
assert 3*23+3*4+32-2*6*7==29 and 2*23+4+32-2*4*7==26
print('PASS all 20 genuine signed-deck squares:',dict(sorted(cases.items())))
