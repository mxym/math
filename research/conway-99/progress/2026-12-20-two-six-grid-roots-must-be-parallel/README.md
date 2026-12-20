# Two six-grid roots must be parallel in one complete grid

Research progress, 2026-12-20. Zhang, Yongxian.

**Theorem.** In a hypothetical SRG(99,14,1,2), any two distinct triangles lying in six complete 3-by-3 rook grids each must be parallel lines of a common complete rook grid. Earlier results already give at most two such triangles globally. Hence if there are two, the parallel case is the only remaining arrangement. The parallel case itself and the overall graph existence question are not resolved here.

## The last corner matching

Assume instead that the roots are separated. The preceding [23-site/deep-36 chart](../2026-12-20-two-separated-roots-deep36.md) and the integer certificates for [corner translations](../2026-12-20-two-separated-corner-translations/README.md) and [the double flip](../2026-12-20-two-separated-double-flip/README.md) show that, among the 24 matchings between the four corners in slice 0 and the four in slice 1, only the simultaneous flip of both coordinates can remain. Use its corner label i=(i1,i2) in binary coordinates, and let bar(i) flip both bits. Write P_i and Q_i for the two slices' corners. Then P_i is adjacent to Q_bar(i) but **not** to Q_i. They have no common neighbor among the 31 chart anchors: this follows directly from the guaranteed grids and the matching, and is also checked from all 31 adjacency rows in the replay.

Only outside vertices with one of the deep36 word types C or F can see both P_i and Q_i. A type C also sees the distinguished core site c. Two C vertices for this same pair would therefore have the three distinct common neighbors P_i,Q_i,c, impossible whether or not they are adjacent. Since P_i,Q_i need two common neighbors, at least one must have type F. Each type F site has just one P and one Q contact, so the four pairs need four different F sites. There are exactly four F sites overall. Define F_far as the number of type F sites with coincident corner labels P_i,Q_i. We have proved F_far=4. Here “far” describes an unmatched pair of opposite corner labels under transport across the grid matching, not a graph-distance assertion about arbitrary vertices.

## A short integer obstruction in the existing site quotas

For the 448 possible contact words w of the remaining 68 vertices, let Q(w)=1 for the F_far words just defined and 0 otherwise. Let Mx=b be precisely the nonnegative word-count constraints of two-separated-corner-translations. No unknown edge constraints are needed here. Any realization can be averaged over the 32 coordinate relabelings that preserve this chart, so with the averaged real variables x* we still have Mx*=b, Qx*=F_far. The 16 relabelings from the earlier edge proof flip either bit-axis and flip the label s independently on either I-diagonal family. Root interchange doubles this group: swap coordinates, exchange slices 0,1, and send I_(u,v,s) to I_(v,u,s xor (u-1)) for physical tip values 1,2. This last shift interchanges the two prism pairings (one originally preserved s, the other reversed it). The 448 words have 29 orbits. The checker verifies the entire input equation set with right sides is invariant under every one of the 32 relabelings. We do not posit an automorphism of the 99-graph.

Multipliers on eleven rows of M (zero-based row numbering of the preceding reproducible chart) are:
```
row:       1  72 118 119 170 171 172 180 247  249 351
weight:  -16   1  -1  -2  -4   4   8 -16   4  -12   4
```
Their weighted right side is 8. For each of the 29 word orbits O, the sum over O of the weighted column entries is at least 3 times the number of its F_far words. Multiplying by the nonnegative orbit occupancies and summing proves **3 F_far <= 8**, contradicting F_far=4. No optimizer or floating-point equality is needed. Run `python3 replay.py`. This standard-library replay rebuilds the rows and checks all the displayed assertions, yielding: `words 448 word orbits 29 weights 11 minimum orbit slack 0 3 F_far <= 8`.

Earlier 68-site integer witnesses for the double flip concern Mx=b without the cap that at most one C vertex can occupy the same (P_i,Q_i) pair. They remain genuine witnesses for those weaker quotas and are not 99-graphs. No enumeration of the 24 ways to place the F sites or the 64 choices for their internal edges enters the proof.