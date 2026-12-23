# Eliminate the separate unweighted middle stock using only literal five-station charges

In the notation of 4171f83a16d33cbc88217824bcfc4d634b3ea0f8, strengthen the bound 2Σ_v C_v≤d M using the actual direct middle-angle tariff. In each of the 28 split bins on a fixed oriented physical Fano v the (4+3) private core of the first source is X_r∪Y_n, that of the second X_n∪Y_r. Each core has exactly three physical alternating squares, and, counting separately on each square and each corner its additional neighbor in that same core, exactly nine five-station flags. The short enumeration below checks both sides for all 28 real Fano splits, using the complement-of-Fano-plane design. The five sites are genuinely distinct: the tip is outside the square, at its marked corner. The within-bin argument of 4171f83a gives two distinct physical middle-angle pairs for each unordered pair of sources, one on each of the two private cores. All nine flags in each are present in both constituent 020s with the required shared signs. At each the tariff coefficient is ≥6 because the aligned product is 9,10 or 12 and the short difference is unit. For fixed v a named physical pair identifies its two sources uniquely. For different v, v′ every charged five-site flag would have to lie entirely in both fourteen-site Fano supports; their intersection has size four (the two possible Fanos are orthogonal on this face), so no such flag is reused even if the underlying middle pair is the same.

Consequently 108Σ_v C_v ≤ Hmid, independently of d. Substitute into the prior bound 29400d+1806Σ_v C_v on the entire angle-13 part:
 (319/18)Hmid + 9P1mid + 28P2mid ≥ 134783−29400d+72B.
If d=0 the coefficient is simply 1. In particular the *uninflated* actual middle direct/rectangle sum is at least ceil(18(75983+72B)/319) uniformly (and the stronger face-specific right side may be retained). The left side uses only original middle direct and four-line tariffs. This is not a proof that the available middle inventory falls below the demand.

```python
from itertools import combinations
from collections import Counter
X=range(7)
inc=lambda i,j: (j-i)%7 not in (0,1,3)
def flags(x,y):
    d={i:sum(inc(i,j)for j in y)for i in x}
    e={j:sum(inc(i,j)for i in x)for j in y}
    H=Q=0
    for i,k in combinations(x,2):
        for j,l in combinations(y,2):
            if all(inc(p,q)for p in [i,k]for q in [j,l]):
                Q+=1;H+=d[i]+d[k]+e[j]+e[l]-8
    return Q,H
S=Counter()
for x in combinations(X,4):
    for y in combinations(X,4):
        if sum(inc(i,j)for i in x for j in y)==7:
            S[flags(x,set(X)-set(y)),flags(set(X)-set(x),y)]+=1
assert S=={((3,9),(3,9)):28}
print('PASS',S)
```

Independent JavaScript enumeration of all splits reproduces `((3,9),(3,9)):28`.
