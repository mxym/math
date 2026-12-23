from itertools import combinations
from collections import Counter
C = (53,77,83,106,154,166,169,212)
V = range(8)
N = lambda p,n: (C[n] >> p)&1
pairs=list(combinations(V,2))
S=[]
for A in pairs:
    counts=[sum(N(p,n) for p in A) for n in V]
    if counts.count(2)!=1: continue
    assert counts.count(0)==1
    y=counts.index(0)
    for B in pairs:
        if sum(all(N(p,n) for n in B) for p in V)!=1: continue
        if any(sum(N(p,n) for p in A)!=1 for n in B): continue
        if any(sum(N(p,n) for n in B)!=1 for p in A): continue
        S.append((set(A),set(B),y))
assert len(S)==32
H=Counter()
for (A,B,y),(D,E,z) in combinations(S,2):
    if y not in E or z not in B: continue
    assert y!=z and A.isdisjoint(D) and B.isdisjoint(E)
    K={n for n in V if sum(N(p,n) for p in A|D)+(n in B)+(n in E)>=3}
    K |= B-{z}
    K |= E-{y}
    H[len(K)]+=1
assert H=={4:32}
print("PASS",len(S),"signatures;",sum(H.values()),"unordered mutual pairs; forced high histogram",dict(H))