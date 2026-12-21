# At least 2,956 excess rooted 026 incidences above seven, via 444 bowties

Zhang, Yongxian

Assume rank38 and no signed-unit markings 018 or 337. There are no other shell or triangle assumptions. A seed is an actual vertex p and four of its fourteen neighbors T; its occupancy m is the number of distinct oriented signed-unit 026 fields u whose value is +1 at p, −1 precisely on T in the link of p, and zero on its other neighbors. All those fields thus agree on the **whole closed neighborhood**, not just on the four signs. Then
```
X = Σ_(p,T) max(0,m−7) ≥ 2956.
```
In particular at least 2,956 distinct pairs of a root/seed and an unordered eight-field set have this exact common closed-star pattern, as binom(m,8)≥(m−7)_+. One eight-field set need not have just one root.

Let U be the true oriented 026 population and J the charge-four actual raw norm-44 population. The latter consists of genuine negative-indicator 44-sets since its signed sum is −44. The graph-theoretic bridge below is rank-free. By the [026/337 transfers](../2026-12-20-unit-26-37-transport.md), under no337 each 13-shore has at most four edges and they form a matching. Every positive not on one of these edges has exactly four negative neighbors and no positive neighbor. Therefore at least five roots of each field give seeds. There are 99·C(14,4)=99099 seeds; writing I for their total actual incidence gives 5U≤I≤693693+X.

A double-pair seed has its four T neighbors forming two complete edges in the seven-edge link. Take one occupied such seed, put S={p}∪T and D_S=(3I−A)1_S. The five-set has exactly six edges. Since u sums to −3 on S and u is neutral of norm26, its translate g=u+D_S has charge five and squared norm 26+21·5+2·25−14·6−42=55. Its signed sum is −55, so g consists of zeroes and −1 only. It is zero on S (degrees four and two there). The field w=−1−g is therefore a genuine 444, and its 44 negative sites induce a 4-regular graph H by the charge-four equation. All five S belong to H. Knowing w and p retrieves T=N_H(p) and recovers u=−1−w−D_S. Both triangles through p in H occur, so this is an injection of doubly paired incidences, not a postulated converse.

If H contains t triangles, there are 88−3t graph triangles with exactly two sites in H (its 88 edges have unique caps), 132+3t with one (44·7 triangle flags), and therefore 11−t with zero. Hence t≤11, and at most floor(3t/2)≤16 vertices of H belong to two H-triangles. This proves I_double≤16J. The remaining 99(1001−21)=97020 seeds give I−I_double≤679140+X. Together
```
5U≤693693+X,                  5U−16J≤679140+X.
```

Run `python3 verify.py rank38-135040-transfer-reduced.json.gz public-unrestricted-colored-cover/replay.tar.gz` (or the second source's certificates.json.gz). Same two public canonical inputs and digests as in the 138,160-shell calculation. The 33-positive/28-equality rank38 fraction certificate gives, identically modulo the two absences and unrestricted color equalities,
```
5U−16J ≥ 68191800683/99335 + (147449/99335)(693693−5U).
```
Here the residual (beyond the displayed term) uses only physical nonnegative public original rows, the universal N121≤2772 cap and the no018 rank38 norm20 collision budget. The affine row 693693−5U is **not assumed to be nonnegative**, as the checker keeps its coefficient explicitly. The two necessary bounds now yield (1+147449/99335)X≥68191800683/99335−679140, equivalently X≥729428783/246784. No numerical rank or edge-count assumption beyond those explicitly stated is used.
