"""Two ordinary u=016 shores oriented once; no LP or external data."""
from itertools import combinations
from math import comb
B=(53,77,83,106,154,166,169,212)
def transpose(M):
    return tuple(sum(1<<i for i,m in enumerate(M) if m>>j&1) for j in range(8))
T=transpose(B)
def defects(M):
    return tuple((1<<i)|(1<<j) for i,j in combinations(range(8),2) if (M[i]&M[j]).bit_count()==1)
R,C=defects(B),defects(T)
def subsets(m):
    return (i for i in range(8) if m>>i&1)
def sector(r,c,x,e):
    need=max(0,3*x-e)
    def half(mask,other,table,edges):
        pairs=[p for p in edges if (p&mask)==p]
        return any(all(sum(p>>i&1 for p in chosen)<=(table[i]&other).bit_count()
                       for i in subsets(mask)) for chosen in combinations(pairs,need))
    return half(r,c,B,R) and half(c,r,T,C)
for e in (17,18):
    raw=0; kept=[]
    for P in range(256):
        if P.bit_count()!=3: continue
        for Q in range(256):
            if Q.bit_count()!=3: continue
            if 8+sum((B[i]&(255^Q)).bit_count() for i in subsets(P))!=e: continue
            raw+=1
            if sector(P,Q,5,e) and sector(255^P,255^Q,7,e): kept.append((P,Q))
    degree=21-e
    assert all(sum((m&p)==0 for m in R)==degree and sum((m&q)==0 for m in C)==degree for p,q in kept)
    print(e,raw,len(kept),kept,'forced high roots',degree)
    assert (raw,len(kept))==((512,8) if e==17 else (64,8))
