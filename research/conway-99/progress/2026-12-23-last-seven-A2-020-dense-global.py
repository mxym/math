#!/usr/bin/env python3
from itertools import combinations,permutations,product
from collections import Counter
def pop(x):return x.bit_count()
def tr(cols,n):return [sum((s>>i&1)<<j for j,s in enumerate(cols))for i in range(n)]
patterns=[sum(1<<z for z in seq)for seq in combinations(range(5),3)]
def connected8(M,x,y):
    # degree-4 leaders x (row) and y (col) are nonadjacent; regular crossings C8.
    R=tr(M,5)
    ir=next(i for i in range(5)if i!=x);a=1<<ir;q=0
    while 1:
        b=0
        for j,m in enumerate(M):
            if j!=y and (a&m): b|=1<<j
        a2=0
        for i,m in enumerate(R):
            if i!=x and (b&m):a2|=1<<i
        if a2==a:return pop(a)==pop(b)==4
        a=a2
n=0
for C0 in product(patterns,repeat=4):
    C=(15,)+C0;R=tr(C,5)
    if sorted(map(pop,R))!=[3,3,3,3,4]:continue
    if any(pop(a&b)>2 for a,b in combinations(C,2))or any(pop(a&b)>2 for a,b in combinations(R,2)):continue
    x=next(i for i,r in enumerate(R)if pop(r)==4)
    assert not C[0]>>x&1 and connected8(C,x,0)
    n+=1
assert n==72
M=(15,28,26,21,19); perms=list(permutations(range(4)))
# rows U_0,V_1; cols V_0,U_1. In each M: row leader 4, col leader 0.
r=tr(M,5);cmasks=[sum(1<<j for j in s) for s in combinations(range(10),5)]
amasks=[s for s in cmasks if s&1]
counts=Counter();checks=0
for P,Q in product(perms,repeat=2):
    rows=[r[i] | ((1<<(5+P[i]))if i<4 else 0) for i in range(5)]
    rows += [(M[j]<<5) | ((1<<(1+Q[j-1]))if j else 0) for j in range(5)]
    cols=tr(rows,10)
    assert all(pop(x)==4 for x in rows+cols)
    assert all(pop(a&b)<=2 for a,b in combinations(rows,2))
    assert all(pop(a&b)<=2 for a,b in combinations(cols,2))
    hits=0
    for A in amasks:
        deg=[pop(A&x)for x in cols]
        # If even the five largest miss 16, no omitted B can work.
        if sum(sorted(deg)[-5:])<16:continue
        hits+=sum(sum(deg[j]for j in range(10)if B>>j&1)==16 for B in cmasks)
    assert hits==1
    counts[sum((a&b)==0 for a,b in combinations(rows,2))]+=1
    checks+=1
assert checks==576 and len(amasks)*len(cmasks)==31752
assert counts=={1:8,3:64,4:128,5:176,6:128,7:64,9:8}
print(n,checks,31752,sorted(counts.items()),'PASS')