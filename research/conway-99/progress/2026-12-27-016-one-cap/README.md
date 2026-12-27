# A single-cap 016 on a same-shore diagonal cannot share its blind site twice

Zhang, Yongxian. Work in either of the rank-38 fourth-entry supports with genuine 125 and without genuine 230 (so no genuine 018 or 026). All counts below refer to ordinary physical 016 lines in one graph, not to labelled sign orientations.

Fix a graph nonedge p,q. It has two distinct actual common neighbors A,B. Orient every 016 with p,q on the same shore positively there. Inside the standard 8+8 ordinary core, this pair has one or two negative common neighbors; indeed its row intersection is one or two, never zero. Write a,b,s for the number of these lines using only A, only B or both. The two-center occupancy ceiling for *opposite* shores (45acf65a21103cce468b31d2e2a4758f2f6f47eb) is independent of this same-shore partition.

Consider an A-only field f. Among its eight negatives exactly one, z(f), is adjacent to neither p nor q: each root has four negative neighbors and their intersection has one. If a second source g in the A-only or double-cap class makes a four-product with f, the four agreements are the positive roots and two negatives. One negative is A. The fourth must be blind to both roots: in this palette the only induced common graphs at product four are one edge, a two-star, or a square; adding just one edge to the two edges at A is not permitted and adding both would give f two common neighbors. Thus g contains z(f) negatively. Both f and g now occupy the nonedge p,z(f) on opposite shores, so at most one such g is possible. A B-only field has the identical property.

**No 228.** All other fields in this same-cap group are four-products with f: three agreements already include p,q and A, zero has at most one site per sign cell, two and four are pure, two has exactly two agreements, and a one-product sharing this triple can only be an acute K2 (three agreements and two oppositions), forbidden here by the actual 228 invoice. The orientation cannot give a negative one-product since the three shared sites are agreements already, while at most two oppositions are possible in the acute orientation. Hence
```
a>0 implies a+s<=2;       b>0 implies b+s<=2.
```
In particular s>=2 excludes all single-cap sources. Two A-only fields have the very same unique blind negative and nobody else may join their A group.

**With 228.** Let k(p,q) count the same-cap exceptional K2 pairs just used. The unique same-sign agreement diagonal in each such pair fixes p,q, its third agreement the common cap, so the population sum is at most the single published K2 stock, with no duplication. More specifically it uses only the independent-positive 228 subtype, disjoint from the K1s part of its existing joint payment (93aaccdd86bb0b1eb705932c91d7e4bb995c30e6). Put
```
g(x,s)=binom(x,2)+xs−(x if s>0 else floor(x/2)).
g(a,s)+g(b,s) <= k(p,q).
```
For each cap there are binom(x,2)+xs unordered pairs involving a single. The good four-pairs have maximum degree one at a single, so there are at most x good pairs when double-cap fields exist and at most floor(x/2) otherwise. Each pair tested contains a single, hence is charged at only one cap. In particular two caps on a physical square are not two extra independently spendable 228 populations.

**An actual one-edge/second-star coupled fee.** At this diagonal, if a four-pair agrees on its positive roots and has *one* edge on its full common four sites, the two fields must be A-only/B-only (no common cap, as that alone would give two common edges). They share a negative blind to p,q. The same p,z(f) ceiling used above applies to these partners and the good same-cap partners *together*. One-edge pairs contribute at both same-shore diagonals. For two-star pairs, the two endpoints sharing its middle vertex are a single distinguished diagonal; both custodians cannot be double-cap there or the common graph would be a square. Write Tss,Tsd for two-stars with respectively two or one single at that diagonal. Summing the single seats over the graph gives the new physical relation
```
4 B_one_edge + 2 Tss + Tsd <= 16 D,         Tss+Tsd=B_two_star.
```
There are 16 single-cap same-shore incidences per ordinary 016. This relation is simultaneous, not to be added to the older 3B_one_edge+2B_two_star<=16D. It also holds when 228 is present, since these terms count only genuine four-pairs.

The small replay checks all single-/double-cap diagrams inside the ordinary 016, the root intersections and the complete set of possible fourth vertices when a single shares its cap. Its optional all-slot corollary sums s+3(a+b)/4 <= 3+(s−3)_+ + k(p,q)/2, checked over both root-cap capacities a+s,b+s<=5. Since sum s=40D, sum(a+b)=16D, each physical square is counted at its two diagonals, and only s<=5 can occur, this gives 4N4+8N5+K2>=104D−24948, where N4,N5 are physical squares carrying exactly 4,5 full ordinary lines. This last coarse consequence is not claimed to improve every prior square price; the local cap is the useful new information. Neither support is excluded. Replay with `python3 -IB verify.py`.