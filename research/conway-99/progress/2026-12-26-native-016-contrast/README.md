# Orthogonal 016 contrasts, their real 123 receipts, and the fourth-entry collision budget

Zhang, Yongxian

Let D,n,T denote the true unoriented 016,018,026 counts, B the true positive-charge 337 count, S the original genuine 123 count, E its total number of positive edges, and C=C028/2 the raw original norm-28 *direction* count. E≤S, since each 123 has at most one positive edge. Its true signed-unit 028 stock is U=C−6S+E. Let z be the number of unordered pairs of true 016 lines over the **same original projective norm-two residue point** (not arbitrary pairs of angular product two).

In rank 38 without true 026, **z≤U+S**, rather than charging all C axes. Across these same-bucket pairs their total number O of opposite-coordinate overlaps is at most S+E. Additionally, let e be the sum of (bucket size minus one) over occupied original projective buckets; this is an actual dimension. Then
```
e ≥ z/21,               19e ≥ 2z − (175/12)(S+E),
tr(G²) ≥ 32tD−44t²+(14−t)²e
```
for every real t, where G is the real Gram of the D physical fields. Under the **whole** fourth entry (n=T=0) the exact original-coordinate certificates give z≤476, and z≤438 if S=0. They also give B≥77799 in the fourth entry. These are necessary conditions, not a branch closure. Independent of absence of 026, S=0 limits each individual original 016 bucket to **19**. The maximum-cut estimate below applies to the hypothetical graph at every rank.

## 1. The real difference system and nonunit invoices

Orient each 016 to its chosen original residue representative. Distinct members in one original bucket have product exactly 2. For all other buckets, if there is no angle three, the congruence mod 7 fixes the ordinary product uniquely (angles 5 through 8 were excluded; the [angle-three theorem](../2026-12-22-angle-three-theorem-121-targets-and-orbit42.md) applies with genuine 026 absent). Thus differences in one bucket are orthogonal to every field in a different bucket. Within a bucket the Gram is 14I+2J; scalar products between two *distinct unoriented* difference axes are therefore 0,±14. This holds across all buckets when T=0, and within one single bucket unconditionally. Every difference has norm 28 and original class zero. The [016 Sidon theorem](../2026-12-24-all-016-sidon) ensures distinct pairs give distinct unoriented axes.

Recall the [physical nonunit 028 inversion](../2026-12-25-rank38-real-nonunit028-short-blocks). Write d_p=(3I−A)e_p. A nonunit original 028 is, up to sign, δ_p=d_p−Y at a positive site p of a native unit 123 Y. A single double gives exactly one label (Y,p); if p and q make the unique positive edge, δ_p has two opposite doubles and the second origin is (Y′,q), where Y′=d_p+d_q−Y. The latter is a fixed-point-free involution on the Y having a positive edge; δ_p(Y)=−δ_q(Y′), δ_q(Y)=−δ_p(Y′). The other four positive sites of these fields are single labels. This part of the inversion is about actual 028s and does not require cost-26 axes to be unit (that additional assumption is used for a different exchange graph in the cited paper). In particular shifting a double cannot produce a mere station: nonzero station differences have costs 42 or 56, not 28.

For different positive sites p,q of a fixed Y one has
```
δ_p·δ_q = (2−7A_pq)−9−9+23 = 7−7A_pq.
```
The mixed products d_p·Y=d_q·Y=9 also follow by squaring the known δ. These axes are distinct even projectively: their product is not ±28. If both are realized 016 differences, the value seven is impossible by the contrast system. So the realized labels on one Y consist of at most one positive site, or exactly the two endpoints of its positive edge. A singleton Y with no edge pays at most one actual direction. A reflected pair {Y,Y′} pays at most two directions: if either uses both endpoint labels, the other already uses both labels for the same two axes; otherwise there is at most one used label in each. Consequently the distinct nonunit axes used are at most S. Counting one charge for each double site instead gives at most (S−E)+2E=S+E; this is exactly the total O of opposite-coordinate overlaps. Unit directions cost at most U, giving z≤U+S. In particular this counts neither unused physical axes nor spurious independent orientations.

## 2. A graph cut of size 444 is impossible

Every cut has even size k since the graph is 14-regular. For a cut sign vector s put t=Σs, orienting it so t≥0. The real spectrum gives k≤18(99²−t²)/(4·99), so k≤444 and at 444 one must have t=1,3 or 5. Put b=(A+4I)s/2, an integral vector. Using A²=12I−A+2J gives
```
Σb=9t,    Ab=3b+t1,    4b²=7(1782−4k)+2t² .
```
At k=444, the integer inequality b²≥Σ|b|≥9t rules out t=3 and 5. For t=1 the sum is 9 and square 11. From Σb_i(b_i−1)=2 either there is one −1 and ten +1s, or one +2 and seven +1s. At the −1 site the required neighbor sum −2 is impossible. At the +2 site every one of the seven +1s must be a neighbor; at each +1 site the required neighbor sum four needs two other +1 neighbors beyond the +2. But that site has at most one neighbor within the neighborhood of the +2, since each neighborhood induces a matching. This proves **k≤442**, without any marking assumption.

## 3. Opposite-sign disagreements and a paid bucket size

Fix a bucket of m fields and orient them to its common residue. Let O_m be the total number of opposite-sign shared sites of unordered source pairs. Each pair has a common-site number 2+2b where b is its opposite count; in fact b≤2. To see the last assertion, no three same-sign sites can belong to two distinct oriented 016s. For their common positive independent triple U the integer vector f+g−(3I−A)1_U has sum 33, square 29+2f·g and takes value −1 on U. Summing x(x−1) gives f·g≥5, impossible by the [angle exclusions](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0). Apply this to either sign; at most four sites can agree, hence b≤2.

For site multiplicities h_i, Σh_i=16m and Σh_i²=14m+2m²+4O_m. With 16m=99q+r, 0≤r<99, integer convexity gives the lower bound 99q²+(2q+1)r for the latter sum. For another lower bound choose at each site the majority sign of the m fields nonzero there (arbitrary on ties and empty sites). At most O_m total occurrences have the minority sign, since min(a,b)≤ab. Each costs at most 4 field-edge occurrences outside the resulting graph cut. All retained edges lie among at most 442 actual cut edges. For a pair of fields with b disagreements, agreements (2+b sites) and disagreements (b sites) are separate for any edge in both supports; each group induces a bipartite graph, with at most floor((2+b)²/4)+floor(b²/4) common edges. For b=0,1,2 these maxima are 1,2,5, in particular ≤1+2b. Counting repeated edges by pairs gives
```
32m−binom(m,2)−442 ≤ 6O_m.
```
The previously proved [fixed extension cap](https://github.com/mxym/math/commit/8ac5126cd1652482e2c387cf7dcc8466f22fac6d) gives m≤42 (a single original norm-two residue is eligible in some fixed maximal extension, and all pairs have angle two). Alternatively the single-bucket Gram already gives m≤44, and the numerical inequality below can be checked identically through 44. The two displayed lower bounds imply O_m>0 for all 20≤m≤42 and
```
12(m−1)(m−19) ≤ 175 O_m .
```
The elementary checker enumerates every integer m. Thus a bucket all of whose differences are signed unit has m≤19; this includes S=0 independently of T. Summing and using O≤S+E gives 19e≥2z−175(S+E)/12 since 2z=Σm(m−1). Also 42e≥2z directly.

## 4. Orthogonal dimensions and the original-coordinate checks

For the whole-family Gram, the e=Σ(m−1) disjoint bucket-indicator contrasts each have eigenvalue 14: zero-sum coefficients on their own bucket kill every constant cross block. In particular e≤44. Remove those eigenvalues, and pad the remaining ordinary physical eigenvalues by zeros to a list of length 44−e; their sum is 16D−14e. Summing (λ−t)²≥0 on this list proves the claimed trace price. In ledger terms tr(G²)=256D+2Σ_j j² b_j with b_j the number of unordered genuine 016 pairs at absolute ordinary product j. No finite-field multiplicity is used for this trace.

The original 221-coordinate ledger, [source.zip and base.py digests and prior physical rows](https://github.com/mxym/math/commit/20124dd72fdec10b14e756ca84b4747938fd1cce), are unchanged. The 432 bound used is the [rank-free deficient-vertex theorem](https://github.com/mxym/math/commit/f43afaf33147c2745303c7c0146a3d0286e42f72); no-026 leaves the nonunit 121 translates in raw cost 26. U is the genuine native norm-28 stock, never the whole C. In the certificate coordinate zmax=2000−z is an exact offset, not an assumed bound.

Run each included certificate separately, for example:
```
python3 -IB check.py source.zip base.py cert-NT-zmax1.json
```
NT means both n=T=0; NTS additionally S=0; TB means T=B=0 and permits genuine 018s. The checker rebuilds the raw public inputs, multiplies the following positive row combinations and requires identity on all original 221 columns. It uses no optimizer.

On T=B=0 the two further original-coordinate certificates force the true unoriented 024 inventory to be at least 258 and true unoriented 018 inventory at least 3056. These do not assume S=0. The five proofs use 114,58,130,116,93 nonzero terms in the order fourth z, fourth z with S=0, fourth B, noT/noB 024 and noT/noB 018.

Independent cold replay: all five exact original-coordinate certificates PASS, 114/58/130/116/93 terms, no residuals; exit zero. The separate maximum-cut 442 argument was independently checked.
