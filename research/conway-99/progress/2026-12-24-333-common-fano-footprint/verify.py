"""Exact checks for a shared equitable-33 footprint. Python standard library."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product

B = lambda p,n: (p & n).bit_count() % 2
V = range(1,8)
for k,answer in [(2,{266:168}),(3,{399:28})]:
    h=Counter()
    for P in combinations(V,k):
        for N in combinations(V,k):
            dp={p:sum(B(p,n) for n in N) for p in V}
            dn={n:sum(B(p,n) for p in P) for n in V}
            if sum(dp[p] for p in P)!=3: continue
            if max(dp[p] for p in P)>2 or max(dn[n] for n in N)>2: continue
            lower=0
            for p,n in product(V,repeat=2):
                r=(-12*k+9*((p in P)+(n in N))+3*(dp[p]+dn[n]))%7
                lower+=(2-B(p,n))*min(r,7-r)**2
            h[lower]+=1
    assert h==answer
    print('3-host remote energy, k=',k,dict(h))

C=[(x,y) for x,y in product(range(7),repeat=2) if (x*x+y*y)%7==5]
D=[[ (25-4-3*(a*c+b*d))%7 for c,d in C] for a,b in C]
assert len(C)==8 and D[0]==[6,2,2,0,0,5,5,1]
stages=Counter()
for L in combinations_with_replacement(range(8),6):
    stages['all']+=1
    h=Counter(L)
    if max(h.values())>2 or sum(n==2 for n in h.values())>1: continue
    stages['one doubled at most']+=1
    mincost=min(8*len(S)-2*sum(D[L[i]][L[j]] for i,j in combinations(S,2))
                for m in range(1,7) for S in combinations(range(6),m))
    assert mincost<0
    stages['negative subset']+=1
assert stages=={'all':1716,'one doubled at most':308,'negative subset':308}
print('6 host sector lists',dict(stages))
