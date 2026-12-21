# Unconditional norm-18/20 prices for the positive-edge cost-21 population

Zhang, Yongxian · December 2026

At every rank, with **no marking-type absences, no graph symmetry and no assumption on negative triangles**, for every integer j≥1,
```
j N121 ≤ 1386j(j+1) + 11 N018 + 31 N020.
```
Here N121 counts positive charge-one cost-21 fields, and the neutral counts take both orientations. The same statement holds for the subset eligible in each fixed maximal extension. The proof below is independent of the strengthened 4-edge lemma. If that separate lemma is used, 11 may be replaced by 4. These are tangent inequalities, not a claim that every eligible field is neutral.

At whole-graph rank 38 the 11-edge theorem yields **N018+N026+N337≥2546** unconditionally, or ≥2616 using the separate 4-edge estimate. Both improve the previous 2473 threshold. Without any 018 or 337, the neutral N026 population must be ≥60742. With 020 and 127 both absent the even N018+N026 must be ≥464, or ≥1012 with the 4-edge estimate. The uniform 11-edge theorem also yields the unconditional four-way alternative N018+N020+N026+N127≥193. No full nonexistence, no rank-wide exclusion.

## The new charge for a same-edge angle three

Start from the cost-21 edge-reflection description in the norm-20 excess theorem. Same-parity distinct directions can have only positive aligned dot two or three: d=0,1,5 force odd Hamming distance, and d=4 is unconditionally excluded by the separate 152-system certificate. Angle two is charged to a neutral squared-norm-20 line; at most 31 physical edges are charged per such line, and at most one pair per edge as previously proved.

At d=3, t=z−w is a signed-unit neutral norm-18 field. Its support S has size 18. With k the six-bit Hamming distance and h the number of common far vertices, 3=6−2k+h. In particular k≠0. The common triangle cap of the physical positive edge pq lies outside S, and its two endpoints are exterior, each with 2k neighbors in S, with no common supported neighbor. The induced support has minimum degree at least four. At most k edges lie among the 2k neighbors of p in S since N(p) is a matching. Thus there are at least 6k incidences from those neighbors to the rest of S. Since the 18−2k support sites outside N(p) each have two common neighbors with p, and q accounts for another 2k occurrences besides those 6k, it follows that 8k≤2(18−2k). Therefore the even k equals 2, and h=1.

Fix a line and an edge. Once a participating direction is oriented with z·t=9, the partner is z−t. Two different charged pairs would be disjoint; use representatives z,w both paired by subtracting the same oriented t. Then z·w and z·(w−t)=z·w−9 would be in [−5,5]. Consequently either z·w=4 or z·(w−t)=−4. Both are unconditionally impossible same-edge angles. Thus one line is charged at most once at each edge, across both parity bins.

## Eleven-edge bound for a single norm-18 line

Let D be its charged-edge graph, Y the b endpoints, Z the a exterior vertices with no S-neighbor, f=e(Z), E=|D| and L=e(Y,Z). The support shores have nine sites each. For an exterior v write k_v for its common number of positive and negative neighbors; k_v=2 on Y. Set s=e(S+)=e(S−)≥0. Counting from the two shores, their number of cross edges is 36+2s. Each p in Y is the unique cap of two cross edges, so b≤18+s. The sum over the 81 exterior vertices is Σk_v=90−4s. The common-neighbor budget of the positive pairs leaves Σ_out binom(k_v,2)≤2binom(9,2)−9binom(4,2)−8s=18−8s. Therefore b≤18−8s, a≤81−(90−4s)+(18−8s)=9−4s; in particular s≤2.

Application of A²=12I−A+2J to 1_S at p∈Y gives its ten exterior neighbors total k_v≤8 (the four supported neighbors contribute at least 16 to the full sum 32). This gives deg_D(p)+2≤deg_Z(p), hence L≥2E+2b. At z∈Z the fourteen neighbors have total k_v=18, giving L≤4a+2f and L≤9a. Also 2E≤4b since any D neighbor uses two of the eight total exterior k_v at p. Counting common neighbors of Z pairs through Y and Z gives
```
M(b,2E+2b)+M(a,2f) ≤ a(a−1)−f,
```
where M(n,u) is the minimum of Σbinom(x_i,2) for n nonnegative integer entries totaling u. Convexity gives the balanced split. Exhausting the small integer box with 0≤b≤min(18+s,18−8s), b≤2E and E≤binom(b,2) bounds E by 11,3,0 for s=0,1,2. No further graph restriction is assumed.

The 1386 parity bins total N121/2. Charge each unordered pair in a bin by angle two or three. Distinct neutral lines mean antipodal pairs, so the total charges are ≤31N020/2 +11N018/2. Sum binom(n,2)≥j n−j(j+1)/2 to obtain the inequality. Any fixed H is closed under the neutral differences used to charge its eligible fields.

## Certificate scopes

Run `python3 verify.py` with `duals.json.gz`. Entries labeled 11 use only the elementary 11-edge budget proved here, the norm-20 budget 31 from its companion note, and the unconditional same-edge angle-four exclusion. Entries labeled 4 explicitly additionally require the independent sharper norm-18 edge lemma; arithmetic replay for that column does not itself prove that separate lemma. The rank-38 global bounds use actual populations =344 times the folded coordinates. The proof of N026≥60742 does not change when the 018 price is sharpened because all 018 are absent in that case.

Separate source for cap 4: [four-edge norm-18 bound](../2026-12-21-cost21-angle3-018-tax.md). Archive 22313 bytes, SHA256 2bed8b9fe80b2926b218df7377100efa45d64a50e5880418bc3b8fc44e9e8dc0.
