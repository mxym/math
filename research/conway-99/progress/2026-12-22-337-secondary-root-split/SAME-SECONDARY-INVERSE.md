# Separating the same-secondary-root part of the one-flip 337 short-pair demand

Zhang, Yongxian

This is a typed inverse bound, not a new numerical lower on pairs having different secondary positives. Use the terminal no018/no026/no121/no230 branch, or any branch with the same zero-deck profile and the proved floor 10 on negative exchange between two distinct 337s on the SAME complete positive pair. For the one-flip pressure of 8f14646c0de345d71436afb2f955a0500701f37c, retain the root p and count a pair only when the four zero seats at p in its two fields differ by exchanging the ends of exactly one existing link edge. Distinguish the part with common secondary positive q from the genuinely different-q part. The case in which the four seats are identical has an older, separate price (the previously published common-star high-exchange bound).

**Forward typed raw field.** Suppose b,b′ have the same complete positive pair {p,q}. Let H be their two physical common negative neighbors. If t is the number of shared private zeros on q's 12-site private deck, then 0≤t≤4. The neutral difference has norm 2r, the one-sided negative exchange. In
```
 G=b+b′−d_p−d_q
```
the positive singles consist of three retained common private zero seats A at p and the t-set C at q. G is charge four, squared norm 94−2r. Its negative doubles are exactly the far shared negative sites. Their number is u=22−r−t, since the total shared negatives is 35−r, including two hats, 4+3 private at p, and 4+t at q. All other values are 0 or −1. No other positive singles/double signs occur. If u<0 the type is impossible.

**Recovering the secondary root from (G,p).** At p the G value is −1. Its link values are exactly 3 positive, 4 zero, 7 negative singles. Among the four zero neighbors are the two H (both initially negative in both fields and canceled by the two root stations) and the two exchanged mate seats (each initially zero in one and negative in the other, canceled by one station). The latter pair is an edge of p's link. H are nonadjacent since they already share two positive roots; they are also not adjacent to either member of the exchanged pair within the link, a matching. Hence the unique internal edge on these four zeros reveals the flipped pair; the other two reveal H. Their two common neighbors are p and q, so q is recovered. G+D_{p,q} recovers the two-field sum. At r≤19 there is at most one unordered decomposition: if two different decompositions split the 2r moving sites, comparisons of alternative shores produce nonzero exchanges j,r−j between fields on the same complete P. Both must be ≥10 on this face (≤6 below neutral14, at 7 forcing121 via symmetric midpoint, at 8 forcing230, at 9 giving true018). Thus r≥20, contradiction.

**Bounding possible marked p.** For fixed G and one valid realization, each qualifying root is adjacent to exactly three of the 3+t flagged positive sites. Besides old p and q, any candidate root has at most two neighbors among the old triples at p, and at most two among the t neighbors at q, by the codegree-two cap. Its three must contain a pair drawn from one set. Every such same-set pair already shares the original p or q, hence can be charged by at most one more root (and need not have any if already adjacent). The old q is itself a candidate only when t=3. At t=0 no other vertex can see all three of A. This gives the following safe multiplicities per physical output G, counting the old p marker:
```
t                   0   1   2   3   4
candidate roots k   1   4   5   8  10
```
Do not divide by two when an unordered pair can be flagged at both roots. For example, t=4 refers to a field pair whose *other* root has an identical full zero star; that pair belongs to a different rooted class at that other root, not another one-flip flag there.

Writing N_r^(s,u) for the number of literal graph-wide raw G of charge four, norm 94−2r, precisely s positive singles, u negative doubles and all remaining coordinates 0/−1, the total one-flip same-q ROOTED stock at any r≤19 is at most
```
 Σ_{t=0}^4 k(t) N_r^(3+t,22−r−t),
```
with impossible indices omitted. This upper bound applies to the one-flip part alone (or any one designated pairing as a subset). To compare to W in the published theorem, multiply each r stock by (20−r) and add a separate bound for equal-deck common-P flags if both are present. Rooted bins cannot simply be added to the 30,596 nonnative same-positive-pair count at r≤20; different roots may identify the same physical pair. No typed numerical high-shell census that forces a positive mixed remainder is claimed here.