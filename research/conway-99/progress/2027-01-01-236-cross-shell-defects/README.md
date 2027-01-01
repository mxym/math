# Elimination of both raw 137 half-edge moments into 123 and 339 stocks

**Zhang, Yongxian.** These are graph-wide changes of inventory in any SRG(99,14,1,2), without rank or shell-absence assumptions. The signed integral field notation, d_t and the marked 137 defects a,b are those of [the opposite-double half-edge ledger](../2027-01-01-236-137-halfedge-ledger/README.md). In particular M counts ordered (+2,−2) edges in raw 137, A₁=Σa, B₁=Σb and I counts *unordered* isolated positive edges on genuine 236. A path is unoriented. We count actual fields and actual physical flags; one can also track their station residues, taking opposites at a reflection.

Write U for the genuine 123 count and E for their positive-edge count. On raw 339 let C count triangles with one positive single and two zeros, V count induced 3-vertex paths with positive-single ends and zero middle, K count 3-element subsets of positive singles inducing exactly one edge, and D count unordered nonadjacent positive-single pairs. Then
```
A₁ = 36U − 12E,                B₁ = 2(C + 2V + K).
```
All four 339 counts are ordinary at-most-three-station motifs. The 123 side U is the **genuine** stock. If only raw original coordinates are available, the nonunit raw 123s either have one positive double or are the literal station vectors: a negative double shifted by +d_t contradicts the minimum mass 22 (at equality the pivot is positive), a positive triple shifted by −d_t gives neutral norm zero (hence the field was d_t), larger values give negative norm, and a positive double shifts to a unit 014. Thus U is raw 123 less its positive-double count and its positive-triple count (99 literal stations in the graph-wide inventory), and E equals the unrestricted positive-single edge count of raw 123s, as proved below.

In particular, with A=36U−12E and B=2(C+2V+K),
```
max(0,M−A−B) ≤ 2I ≤ min(M−A, M−B,
                         M−A−B+4E+8V, M−A−B+4E+8D).
```
The last two bounds retain the correction for simultaneous defects instead of simply clearing it. None of the alternative stocks for the same edges are added as independent demand.

### Positive-double inversion

From the preceding paper, T₊ (respectively T₋) marks an unordered raw-236 positive-single edge pq and a positive (respectively negative) double t. Every marked positive double misses both endpoints. An edge-bearing 236 has at most one double of either specified sign, and if it has a positive double, every positive-single edge is isolated.

From a T₊ flag on Y take R=Y−d_t. It has charge one, cost 36+23−2(14+4)=23, values +1 at p,q and −1 at t. If a raw 123 has a positive double at j, subtract d_j to obtain a neutral 014. A neutral 014 is unit: any double or larger gives a charge of absolute value one with cost at most 9. Its two independent seven-point shores can be seen directly: if e is the positive edge count, the negative shore also has e edges by the cross-degree equation. Its seven sites have 4+d₋ positive neighbors; these consume at least 42+8e positive-pair common-neighbor incidences, but the total is only 42−e. Thus e=0. Re-adding d_j to this 014 cannot make any new positive singles away from j, and j becomes a double, so all positive singles of a nonunit 123 are independent. The other nonunit possibility, a literal station, has no positive singles at all. Since pq is an edge, R is genuine.

By the [all-rank 123 negative matching](../2026-12-22-123-negative-edge-339-446-link-identity.md) the 17 negatives of R induce a two-edge matching in this case, and pq is its unique positive edge. Both positive endpoints have seven negative neighbors and their unique common neighbor is negative (the cap lemma of the half-edge paper). Exactly four negatives miss both. Conversely choose any of these four as t and form Y=R+d_t: the cost is 23+23+2(−7+2)=36, the pivot is a positive double and pq survives as positive singles. This recovers precisely the marked flags in either direction, not four arbitrary fields per positive pair of the graph. Consequently T₊=4E. The previous A₁=2T₊+4(9U−5E) gives the displayed value.

### Negative-double inversion

For a T₋ flag take H=Y+d_t, a raw 339 with H(t)=+1. The inverse requires only a raw 339 and a positive-single pivot: Y=H−d_t has cost 39+23−2(7+6)=36 and its pivot is −2. The remaining positive singles of Y are precisely
```
A_t = {H-zeros adjacent to t},   B_t = {H-positive singles nonadjacent to and distinct from t}.
```
This is the literal exterior coordinate rule Y(v)=H(v)+[v~t]; no purity assumption on H was used. Each AA edge gives a (+00) triangle, once; each AB edge an induced (+0+) path with an orientation of its positive ends, twice per unoriented path; each BB edge gives a positive triple inducing exactly one edge, once with t the isolated site. This proves T₋=C+2V+K and B₁=2T₋. A 339 with three positive singles is automatically genuine by cost−mass=6, but those with only one or two must not be omitted from C,V.

### Upper bound on the overlapping defects

For an edge counted by T₊ the original Y=R+d_t also has a negative double exactly when t has a negative mate in R. Each of the two negative edges in this R has at most one endpoint missing both p,q: otherwise its endpoints, each with three positive neighbors among the remaining four positives, would have at least two common neighbors despite being adjacent. Thus at most 2E of the T₊ flags also have a negative double.

Let L count all raw-236 *positive-single path components* on fields having a negative double. Root each such field at its unique negative double and use the above 339 inverse. The A_t part of its positive graph is a matching (the link of t consists of seven mutually disjoint edges), and the B_t part has at most two vertices (at most three positives in H including t). Each path component therefore needs at least one AB edge and at least one B_t vertex. Different components use disjoint vertices, hence distinct AB edges. Across all fields and marked pivots we have L≤2V and L≤2D, without counting these two bounds twice. By the binary-defect ledger, each simultaneous positive/negative-double edge gives two oriented 137 marks with a=b=1; and each of these whole paths gives four. These are the only possibilities and are disjoint. The overlap is therefore bounded by 4E+8min(V,D). Substitution in the exact half-edge formula gives the claim.

**Check:** `python3 -IB verify.py`. The finite check includes negative-endpoint neighborhoods, signed coordinate switches, all three-site color and edge counts, and the overlap charging on graphs of up to six positive singles of the nonunit path sources. The mathematical inequalities do not assert that a selected candidate spectrum is empty.

