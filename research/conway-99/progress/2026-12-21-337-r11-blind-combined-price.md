# Combined price of the two blind shared-positive distance-eleven routes

Zhang, Yongxian

Work in an SRG(99,14,1,2) with no genuine 026. Fix an unoriented physical true022 direction F that comes from a shared-positive true337 pair at exchange eleven. Count only the two branches of the true335 midpoint: (D) both old positive roots are F-blind, or (S) one positive root p is F-blind and its shared near-zero quartet has a blind neighbor t. The combined number of physical unordered pairs is at most **23**, and their combined rooted count is at most **42**, with two rooted flags in D and one in S. This is a combined cap for one fixed F, not a count of pairs without the indicated positive double of the midpoint.

Use the [double-blind](2026-12-21-337-q26-shared-positive-335-transfer.md) and [single-blind](2026-12-21-337-r11-single-blind-cap14.md) proofs: both imply independent F shores, no exterior F-height four, and a unique source for each fixed double-blind positive pair. In the single-blind branch each fixed ordered (p,t) admits at most two sources. Put K for the total height-three population and n=11−K for the number of blind vertices. D is empty for K≤1.

## Shared blind-pool bookkeeping

In D, at any other blind vertex x the 335 midpoint has value b_x+1+[x~p]+[x~u], where p,u are the two positive roots. Any such neighbor of either root must therefore be the unique 335 positive, and cannot neighbor both roots. Thus a D pair has at least one isolated vertex in the blind graph, and its other endpoint has blind degree at most one. Each height-three site must be covered by the two roots. Take any two height-three sites, choosing an adjacent pair if there is one. Let A,B be their blind-neighbor sets. Each such site has eight exterior neighbors with height total seven, so |A|,|B|≤5 and |A∩B|≤2. If the chosen sites are adjacent, |A∩B|≤1. If the height-three set is independent, every nonzero exterior neighbor of either chosen site has height at most two, so |A|,|B|≤4.

For K=2 with the two sites adjacent, the following refinements apply.

1. If a D pair uses an endpoint in A∩B, its partner must be in A\\B or B\\A. Otherwise the adjacent height-three sites would both be the exclusively covered zero neighbors of the same old positive, contrary to the independent quartet. A partner in B\\A is possible only if |A|≤4, with the symmetric rule for A\\B. Indeed the exclusively covered H3 site v would otherwise have five blind neighbors and two H2 neighbors in addition to the other H3 site w. It is w-negative, as are the common blind root and w. The common cap of vw is that blind root. At w its three known negative neighbors (both roots and v) force the unique positive s to neighbor w, so s misses v by the unique cap. Thus v cannot have another negative neighbor. Neither of its two H2 neighbors can see the common root (the cap of that edge is w), and at most one sees the second root (which already shares w with v). A far H2 site would necessarily give a third negative neighbor of v, impossible.
2. If A∩B is empty and, say, |A|=5, at most one vertex of A is isolated in the blind graph. The H3 site has five blind neighbors, the other H3 site, two H2 neighbors, and six F-support neighbors. In its link matching, a blind neighbor can pair only to another vertex of A or to one of the two H2 sites: it misses F-support and, by A∩B=∅, the other H3 site. Parity therefore leaves exactly one A vertex paired outside A, so at most one is isolated.
3. If |A|=5, a single-blind eligible edge cannot have both endpoints in A. Its unique cap is the corresponding H3 site; this cap sees the other H3 and two H2 sites. The two H2 sites cannot neighbor either endpoint of the blind edge, since each edge joining a root of that edge to the H3 cap already has the other blind endpoint as common neighbor. They therefore both become negative in the 335 midpoint. The cap itself is negative in that midpoint and would see those two negatives, the other H3 negative, and the negative endpoint t, four negative neighbors. A negative site of true335 has at most three.

For S, a usable edge is either an isolated edge or joins a leaf to a degree-two vertex of the blind graph. Thus in any connected blind component on c≥4 vertices, at most min(l,c−l) edges are usable, where l is its number of leaves. In a P3 component there are just two usable edges. For K≤2 all directions are unique. For K=3 every branched direction is unique and an isolated edge costs at most three sources across the two orientations. If all the nonisolated blind vertices miss one of the chosen H3 sites, then for any single-blind source this H3 is far and fixes u; an isolated edge costs at most two in that circumstance by the K=3 equality analysis (two candidates in one direction require no far H3). For K=4 the bounds are four for an isolated edge, five for a P3, and three per usable edge in a larger component.

## Finite count for K=2,3,4

Use four blind vertex classes A\\B, B\\A, A∩B, neither. Guess their sizes and their numbers of isolated vertices. The allowed D types are the A-only/B-only pair and pairs with an endpoint in the intersection, restricted as above. Count eligible isolated/isolated pairs directly; for a nonisolated vertex its weight is the number of eligible isolated partners. Because a nonisolated endpoint in D must be a leaf, at most the l greatest weights can count. For each possible total l, bound S by partitioning the nonisolated vertices into connected components of sizes at least two, using the preceding per-component rules. This is a necessary count, not a claim that any of the enumerated degree profiles occurs.

The following standard-library checker gives the maxima of D+S and 2D+S separately. Its allowance c−1 on the number of leaves of a connected c≥4 component is only an upper bound, which is sufficient.

```python
from functools import lru_cache
from itertools import product

@lru_cache(None)
def component_bounds(n, K, isolated_unique):
    # dp[v][l]: largest S allowance after v vertices and l leaves.
    dp = [[-1] * (n + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for v in range(n + 1):
        for l in range(n + 1):
            if dp[v][l] < 0:
                continue
            for c in range(2, n-v+1):
                if c == 2:
                    opts = [(2, 2 if K <= 2 or isolated_unique else
                                 (3 if K == 3 else 4))]
                elif c == 3:
                    opts = [(0,0), (2,4 if K <= 3 else 5)]
                else:
                    opts = [(j,(2 if K <= 3 else 3)*min(j,c-j))
                            for j in range(c)]
                for j,s in opts:
                    dp[v+c][l+j] = max(dp[v+c][l+j],dp[v][l]+s)
    return dp[n]

def count(K, adjacent):
    n = 11-K
    best = [0,0]
    for a,b,d in product(range(6),range(6),range(3)):
        other = n-a-b-d
        upper = 5 if adjacent else 4
        if other < 0 or a+d > upper or b+d > upper or (adjacent and d > 1):
            continue
        size = (a,b,d,other)
        types = [(0,1)]
        if K == 2 and adjacent:
            if a+d < 5:
                types.append((1,2))
            if b+d < 5:
                types.append((0,2))
        else:
            types += [(0,2),(1,2),(2,2),(2,3)]
        for iso in product(*(range(c+1) for c in size)):
            if K == 2 and adjacent and d == 0:
                if (a == 5 and iso[0] > 1) or (b == 5 and iso[1] > 1):
                    continue
            live = tuple(c-i for c,i in zip(size,iso))
            m = sum(live)
            fixed = 0
            weights = [0,0,0,0]
            for i,j in types:
                if i == j:
                    fixed += iso[i]*(iso[i]-1)//2
                    weights[i] += iso[i]
                else:
                    fixed += iso[i]*iso[j]
                    weights[i] += iso[j]
                    weights[j] += iso[i]
            w = sorted((weights[i] for i in range(4) for _ in range(live[i])),
                       reverse=True)
            unique = K == 3 and (live[0]+live[2] == 0 or
                                 live[1]+live[2] == 0)
            for l,s in enumerate(component_bounds(m,K,unique)):
                if s < 0:
                    continue
                if K == 2 and adjacent:
                    if (a+d == 5 and m == live[0]+live[2]) or (
                            b+d == 5 and m == live[1]+live[2]):
                        s = 0
                D = fixed + sum(w[:l])
                best[0] = max(best[0],D+s)
                best[1] = max(best[1],2*D+s)
    return tuple(best)

assert [tuple(count(K,a) for a in (False,True)) for K in (2,3,4)] == [
    ((23,42),(22,40)),
    ((22,38),(23,42)),
    ((21,34),(22,36))]
```

When K≤1 the single-blind cap is at most 14 and there are no double-blind sources. When K≥5, n≤6. If there are z blind isolates, D≤binom(z,2)+z(n−z), and S≤2(n−z), so the crude separate maxima already give D+S≤18 and 2D+S≤32. This completes the two uniform bounds. The six maxima were also independently reproduced by an integer implementation of the same recurrence.
