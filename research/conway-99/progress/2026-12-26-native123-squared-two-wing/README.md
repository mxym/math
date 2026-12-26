# The two-shore 016 price of independent-shore native 123s

Zhang, Yongxian

These are additional geometric constraints, not a population exclusion by themselves. Fix the rank-38 fourth entry without a true 125. Let Y be a genuine native 123, P its six positive sites, and F an ordinary true 016 with either orientation f. Write a,d for the counts of P in its two respective shores and B(Y,F) for the actual number of F-core edges joining a Y-positive to a Y-negative site, irrespective of the orientation of f.

If Y·f=0, then a,d≤2 and
`
B(Y,F) ≤ 2(a+d)−(a−d)².
`
The exact necessary maximum, as an upper bound on true configurations, is the array [[0,1,0],[1,4,4],[0,4,8]], indexed by a,d=0,1,2. No graph realization of an entry is claimed. If the product is nonzero then 
`
B(Y,F) − (a+d)−2ad ≤1.
`

The included verifier enumerates all disjoint masks P and M on the canonical 16-site core, not only masks at named roots. For the full proof of the exterior capacity bounds and why nonzero inner products have modulus seven see [the preceding 123-root proof](https://github.com/mxym/math/commit/4a56ac8b02b5f9f1fdd35f99ec3739f554288d67). Each color must obey the two global matching caps and the known Y degree equations. Each exterior site covering a second vertex of a given sign cell uses a distinct deficit pair of that cell on its 016 shore; every such pair has exactly one common neighbor on the opposite 016 shore. No acceptance is treated as sufficient for a graph. Run `node verify.js`: 66,065 necessary signed-core colorings across all allowed products. Both signs are included even when the named supports would admit fewer patterns.

## Genuine two-tip deficits

For any physical nonedge p,q write b(p,q) for the number of separating 016 sources, at most 5. Its two common neighbors x each support at most five 016s containing p and q: the pair p,q is not a matching edge inside N(x), and there are ten possible third transversal tips; each such source uses two different third tips without repetition. Let n_x(p,q) be this actual source count and put l_x(p,q)=5−n_x(p,q). Write c(p,q) for the number of F in which p,q are on the same shore. Since a single F can use at most the two common neighbors, 2c(p,q)≥Σ_x n_x(p,q); thus
`
2(b(p,q)−c(p,q)) ≤ Σ_x l_x(p,q).
`
At an actual edge x,p let ε_xp=20−R_xp with R its physical 016 count. In particular Σ_{q in N(x)∖{p,mate(p)}} l_x(p,q)=3ε_xp: each R_xp source uses three such q out of the twelve.

## A weighted real inventory

Assume all fields in a set S of native 123s have independent positive shores and are perpendicular to all 016. Let s=|S| and form P_u and K_uv as in the [N=9 closure](https://github.com/mxym/math/commit/454843083188b11a232c0e59932cd4719c8413d7), now counting this set of s fields. Write l for the sum of l_x(p,q) over every Y, every unordered positive pair of Y, and both its common neighbors. Then
`
Σ_{uv} (K_uv−(P_u+P_v)/4)ε_uv + l ≥ 300s.
`
Indeed sum the core bound over F. With u the positive-shore indicator, the squared term sums to Σ_f(f·u)² = Σ_{p positive}D_p + 2Σ_{p<q positive}(c−b). Also Σ_R B(Y,F) is precisely the sum of R_uv over the 36 physical positive/negative edges of Y. This gives Σ_R B(Y,F)−Σ_{p positive}D_p≤Σ_{p<q positive}Σ_x l_x(p,q). Now expand actual edge counts and root counts as in the cited closure; 20×36−70×6=300. No t=9 or t=−5 pair assumptions are needed. Since every Y has 15 positive pairs and each pair's two l_x values total at most 10, one also has l≤150s and thus the weighted ε term alone is at least 150s.

For example if s=8 and D≥410, then Σε≤740. If every physical edge had K≤2, the coefficient would be at most 3K/4≤1.5 everywhere and therefore at most 1110 in total, contradicting 1200. More precisely, writing (x)_+=max(0,x), one necessarily has
`
Σ_{uv} (K_uv−2)_+ ε_uv ≥ 120
`
since 1200≤(3/4)Σ Kε≤(3/4)(1480+Σ(K−2)_+ε). These are weighted, actual multi-crossing incidences, not 120 distinct edges.

**Rebate not discarded:** equality in the array also saves one beyond the squared bound whenever (a,d) is (1,2) or (2,1). If desired, subtract this actual count from the right-hand supply for l.
Independent cold replay PASS: 66,065 necessary signed core colorings, exact displayed nine-cell maximum array and exceptional excess 1. Exit status 0.
