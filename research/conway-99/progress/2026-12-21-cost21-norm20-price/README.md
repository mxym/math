# Excess cost-21 fields force norm-20 fields; rank-38 lower counts

Zhang, Yongxian · December 2026

**Theorem.** Let N121 denote positive-charge cost-21 fields and N020 all oriented neutral norm-20 fields, counting both neutral signs. If no neutral norm-18 signed unit occurs, then for every integer j≥1,
```
j N121 ≤ 1386 j(j+1) + 31 N020.
```
The theorem applies to the whole graph under global absence, or to the eligible fields in any particular maximal extension H under absence only there. It makes **no rank, symmetry, 016-absence or 026-absence assumption**. Thus N020=0 gives N121≤2772, and in general N121≤min(2772+31N020, 4158+(31/2)N020, …).

**Rank 38, no 018 or 026 globally, with arbitrary other types.** Four rational certificates give N020+N127≥193; if 127 is absent then N020≥194 (by sign parity); if 020 is absent then N127≥6461. Independently, N337≥26003, increasing the previous ordinary 25064 lower bound. The last bound uses the published genuine N234 ≥6N121 bridge, not the excess inequality. No triangle-count assumption enters any of these results.

## Physical edge pairs

Use the published [six-cycle and edge reflection](../../unpublished-neighbor-sieve/shared-norm-18/cost21-cycle-edge-cap.md), the positive-edge parity geometry, and the independently certified **unconditional same-edge angle-four exclusion** (152 incompatible station-pair systems). For a cost-21 field, the unique positive edge pq pairs it with its reflection. Put z=u−(d_p+d_q)/2; reflection replaces z by −z, z²=12. On the six mate axes in the p-wing the nonzero entries are opposite halves; there are 12 more halves on the q-wing, determined by the p-wing via the matching. The remaining nonzeros are six ±1 entries on the far six-cycle. For two distinct reflection pairs choose orientations z,w so d=z·w≥0. Their sum and difference are actual neutral fields (eligible if starting in H), with norms 24±2d; the neutral minimum 14 gives integral 0≤d≤5. Let k be the Hamming distance of the six-bit wing words and h the number of common far vertices. Since z−w has norm ≤24 and is signed unit, no common far signs are opposite; hence d=6−2k+h. Complementing a word does not affect parity.

At d=0 both z±w are signed unit, so h=0 and k=3. At d=1, z+w has norm 26. Its only possible doubles are common far sites, and h is odd, so it is automatically nonunit, even when unit 026 fields exist elsewhere. Every norm-26 field has at most one double per sign: subtracting the site column at a positive double gives, up to charge sign, a cost-21 unit, in which any other positive double would persist; negate for the other sign. Thus h=1 and k=3. At d=5 the difference has norm 14. An exterior site of its Fano support sees at most one of each sign, so the p-wing readout gives k≤1; k=0 is impossible by the formula, so k=1. Angle 3 would give a forbidden norm 18, while angle 4 is unconditionally impossible by the cited separate theorem. Consequently every pair of distinct projective words of the **same parity** has d=2, and gives a norm-20 line {±t}, t=z−w. The projective words faithfully distinguish reflection pairs (equal six-bit words oriented alike have dot at least zero, and the signed-unit difference then gives d≥6).

Let S=supp(t), size 20, with ten points of each sign and induced minimum degree at least four (At=−4t). At a counted edge pq the two endpoints and their unique triangle cap are outside S. Both endpoints see exactly 2k sites of S, the ends of k wing mate pairs; these neighbors have disjoint supports at the two endpoints since the cap is outside S. Because the p-neighborhood is a matching, at most k edges lie in its 2k-element intersection with S. Those 2k sites have at least 8k−2k=6k incidences into S outside N(p). Every site of S outside N(p) has exactly two common neighbors with p. These 2(20−2k) slots must accommodate the preceding 6k and, additionally, 2k distinct slots through q. Thus 2k≤40−10k. The even k is nonzero by the dot formula, so k=2.

**A line cannot be charged twice at one edge.** For a participating projective direction choose the orientation z satisfying z·t=10; its unique partner then has representative z−t. If the same line came from a different pair orient a representative w the same way. The two pairs are disjoint by the uniqueness just noted. Both z·w and z·(w−t)=z·w−10 lie in [−5,5], so they equal 5 and −5, respectively. Hence both w and −(w−t) have bit distance one to z by the d=5 Fano argument. Yet w and w−t differ on two axes, so those two words have distance four, a contradiction. Fixing the opposite sign of t negates all representatives and counts no new charge.

## At most 31 physical edges per norm-20 line

For a fixed t let D be the graph with the charged edges, Y their endpoints, and Z the exterior vertices with no neighbor in S. Write b=|Y|, a=|Z|, f=e(Z), E=|D|, L=e(Y,Z). Every exterior vertex v sees the same number k_v of each sign in S. For v in Y this is two, constituting two complete mate pairs. Those two opposite-sign edges of S have v as their unique triangle cap, so different Y vertices use disjoint pairs of edges of S.

Let s=e(S+) =e(S−). The equality follows by counting cross edges from both shores, and e(S+,S−)=40+2s. Therefore b≤20+s. The full support has 40+4s edges, giving Σ_out k_v=100−4s. Positive pairs have at most two common neighbors. Through negative vertices their multiplicity is at least Σ_{w in S−} binom(4+deg_(S−)(w),2) ≥60+8s. Hence Σ_out binom(k_v,2)≤90−60−8s=30−8s. As there are 79 exterior vertices,
```
a = 79 − Σ_out k_v + Σ_{outside k_v>0}(k_v−1) ≤ 9−4s.
```
In particular s≤2, without using any separate bound on edges of norm-20 shores.

Use A²=12I−A+2J on 1_S. For p in Y, Σ_{v~p} deg_S(v)=36. Its four supported neighbors contribute at least 16, hence its ten exterior neighbors have total k_v≤10. Neighbors in D have k_v=2; all outside except Z have k_v≥1. Therefore deg_D(p)≤deg_Z(p), giving 2E≤L. For z in Z, all fourteen neighbors are exterior and Σ_{v~z} k_v=20. A Y-neighbor contributes two and every non-Z neighbor at least one, so L≤6a+2f (also L≤10a).

Any pair of Z vertices has at most two common neighbors, only one for an adjacent pair. Count these through Y and through Z, two disjoint sets. Writing M(n,m) for the minimum of Σ binom(x_i,2) over n nonnegative integers of sum m (the balanced integer split),
```
M(20+s,2E)+M(a,2f) ≤ M(b,L)+M(a,2f) ≤ a(a−1)−f.
```
Here padding with zero bins and lowering the total can only decrease the minimum. Enumerate the tiny integer box s=0,1,2, 0≤a≤9−4s, 0≤f≤binom(a,2), 2E≤min(6a+2f,10a). Its greatest E is 31 for s=0, 18 for s=1, and 3 for s=2. Thus E≤31.

## Sum the charges

There are two word-parity bins on each of the 693 physical edges. If a bin contains n reflection pairs, it yields binom(n,2) distinct norm-20 line charges at that physical edge. Across both bins no charge repeats there by the line argument. The 1386 bin occupancies sum to N121/2. The total number of charges is at most 31 N020/2. For integers n and j, binom(n,2)≥jn−j(j+1)/2. Summing proves the theorem, without falsely identifying the two signs of a neutral field as distinct lines.

The rank-38 corollaries use the ordinary 138-dimensional global chart under global no018 and no026; actual counts are 344 times folded populations. Besides absent-type rows, the exact duals use only j=1 or j=2 above or the independent N234≥6N121 result. For the latter raw W234 contains 16U121+2U337 nonunit fields, so its folded row is raw W234−22U121−2U337≥0. The raw shell is reconstructed by summing both marked coordinates over all signed nonedge-site cells, with the original canonical-pair multiplicities (no deduplication of repeated representatives). Run `python3 verify.py` beside `exact.json.gz`: it verifies all four rational certificates and the three integer edge budgets.

Archive: 41047 bytes SHA256 804b59a02f51fcb0762b1749f9c59639e520a39d6c60d457a599c49203916b06.

The rank-free incidence inequality also holds with absence of unit 125 replacing absence of 018, since [angle three produces unit 125](../2026-12-21-cost21-angle3-unit125.md). The displayed rank-38 corollaries still use their stated absences.
