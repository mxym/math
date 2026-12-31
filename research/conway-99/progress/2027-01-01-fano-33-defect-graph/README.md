# At 33 Fano axes there are at most three pairs of absolute product four

Zhang, Yongxian

For any putative station-rank-38 SRG(99,14,1,2) with 33 genuine unoriented Fano axes, the number h of unordered four-contact pairs is at most **three**. No further palette hypothesis is used. This does not rule out 33 axes.

Write S_f,W_f for the 14-site support and 15-site blind set of f, and U_f=S_f∪W_f. Use the formulas of [the five-per-site bound](../2027-01-01-fano-five-at-a-vertex-33-total-510/). Thus k≤5 and w count support and blind incidences, δ=5−k has sum 33, w=3−δ+Aδ/2, and Σ_{U_f}δ=3−2d_f where d_f is the four-contact degree. Hence d_f≤1 and 2h axes have charge budget one, the others three. All vertices have δ in {0,1,2,3,5}; Z={δ=5} is independent, w=0 and Aδ=4 there. Write n_i for the number of vertices with deficit i, and z=|Z|.

**The induced graph of positive deficits.** Since Σδ(k+w)=99−4h and k+w=8−2δ+Aδ/2, substitution of Σδ=33 gives
```
Σ_{uv edge; 1≤δ(u),δ(v)≤3} δ(u)δ(v)=33−4(n₁+n₂+h).
```
Indeed edges incident to Z contribute 20z to the full weighted edge sum. In particular n₁+n₂+h≤8. Each member of Z sees positive deficits summing to four, of type 31,22,211 or 1111. Enumerate the 6 integer edge counts on deficit classes 1,2,3 with exactly the displayed weight, and the 4 counts of Z-types. Let x_ab count oriented edges from positive class a to positive class b; it counts internal edges twice. Set T_a=Σ_b b x_ab. Every Aδ is even, so T_a is even. With I_a=(8−2a)n_a+T_a/2 (a=1,2,3), let R=33−2h−I₂−I₃. The degree-zero axes have exactly one of three trace patterns on U_f: deficits 3, 2+1 or 1+1+1. Their respective counts are I₃, I₂ and R. Thus R≥0, R=0 if n₁<3, and I₁=2h+I₂+3R.

Two additional necessary tests are used. For O the odd-deficit stations, each station has even O-degree t, hence Σt(t−2)=2(|O|(|O|−8)−e(O)) is nonnegative and divisible by eight by A²=12I+2J−A. For any class C, Σ binom(deg_C,2)=2 binom(|C|,2)−e(C). Minimize the left contribution separately on each class, including the complement of all positive deficits, by dividing its total C-degree as evenly as possible.

For every retained table start with empty labeled color classes, add each prescribed lower edge in turn and each Z-star as a whole. Stop a construction only when two stations have more than 2−adjacency common neighbors. Quotient after each step by color-preserving permutations: refine cells by the sorted neighbor counts to each current cell, individualize any remaining non-twin cell and take the lexicographically minimum resulting adjacency matrix. Vertices interchangeable within a twin cell give the same matrix. Discard full graphs where a vertex has odd degree into O. This gives 14 colored graphs in the combined h=4..8 range, all at h=4: the populations (n₁,n₂,n₃,z)=(3,0,5,3),(3,1,6,2),(4,0,3,4) give 8,2,4 graphs respectively.

**Axial traces.** For each graph enumerate every subset of distinct positive-deficit vertices of total weight 1 or 3. Mark each member blind, positive or negative on its potential axis, up to simultaneous sign change. All other core sites must be bright. Blind points are independent and have no neighbors on the support; each bright station sees one site of either sign and three blind stations. Indeed A1_S=2+2·1_S−2·1_W and the SRG equation gives A1_W=3(1−1_S−1_W). Same-shore pairs have both common neighbors in the other shore by the Fano incidence. Apply only these necessary tests.

The column counts would be nonnegative, sum to 33, with exactly 2h of weight one. At every core vertex of deficit a there must be exactly 8−2a+(Aδ)/2 axes marked and 5−a axes marked nonblind. A physically adjacent pair can be marked nonblind together on at most [two axes](../2027-01-01-fano-coedge-at-most-two/); for other pairs the trivial minimum of their support counts suffices. The 14 stored integer row combinations (76 nonzero coefficients total) have nonnegative values on every one of 395 possible columns, nonnegative prices for upper bounds, yet negative target. Thus none of the actual graphs is possible.

**Replay:** `python3 -IBu verify.py` with standard Python and local `prices.json`. No solver, cached graph, or floating-point verdict is needed.
