# Weighted short 337 pairs in all marking combinations and with arbitrary negative triangles

Zhang, Yongxian

There are no absent-shell, rank, or negative-triangle assumptions in the main inequality. Let B count all true 337 fields, T the sum over the fields of their negative-triangle counts, E the number of unordered physical 337 pairs at ordinary half-distance r≤19 (shared positive or triangle not required), and H8,H9 the numbers of such pairs with identical positive pairs and half-distance 8,9. Let G121 denote the number of actual charge-one cost-21 fields. Put
```
L=max(16B,28B−2T), D=124*13860, W=max(0,ceil(8700*(L²/D−L))).
```
For any real x between 106400 and 155232 one has
```
W ≤ x E + (184184−x) G121
        + max(0,155232−x) H8 + max(0,129360−x) H9.
```
In particular x=155232 requires no H8/H9 supply; x=129360 retains only H8; at x=106400 the two coefficients are 48832 and 22960. If there are no true 016 or 018 one may take x=106400 with neither payment, whether or not there are true 026. In fact any same-positive r=9 pair must have both difference shores independent: the symmetric same-pair midpoint has charge 3, norm 43−14e, and integral norm at least its absolute sum 33, forcing e=0 (cf. the Dec 20 common-pair midpoint theorem). Thus H9 only needs the independent-shore 018 stock. Absence of either shell only cancels its own payment.

**Truncated bins.** The universal [remote-triangle bound](https://github.com/mxym/math/commit/01c20b03f23454948baaece0a7e8fceef64ec6be) gives f_b≥max(8,14−t_b). Retain *any* min(14,f_b) distinct remote-zero triangles on each physical field b instead of requiring 14 on every field. The total memberships n across all genuine bins (positive p, retained triangle S) are at least L; each such triangle supplies two distinct memberships. The exact [physical moment inequality](https://github.com/mxym/math/commit/2798927ef718122ba20270268ec206fdfcef0106) explicitly holds for any subset in each individual bin. Summing it with Cauchy bounds the unordered short-flag weight from below by 8700(n²/D−n). For L≤D the stated W is zero by nonnegativity; for L>D the quadratic increases on [L,∞). This justifies all B,T, not merely the high-B region. The weight is integral.

**Upper price and reused midpoints.** An r-pair carries at most 28 copies of q_r=(20−r)(29−r)(30−r), or 14 if it shares only one positive. The minimum possible r is 7. A pair with at most one shared positive contributes at most 92092. For same positives the upper prices at r=7,8,9,10 are respectively 184184,155232,129360,106400, and decrease thereafter. Every same-positive r7 edge lifts to a unique actual 121 f; all such edges form a [global matching](https://github.com/mxym/math/commit/998773d701e1ca98061b302847fe150025719db5). Let k_f count its edges at f. Each edge's endpoints are f minus two physical Hoffman indicators. Its Fano blind set contains the three positive sites complementary to its old positive pair in the five positives of f. Two distinct such edges at one f have distinct Fano lines; their blind sets meet because two triples in a five-set intersect. This holds even if their old positive pairs agree.

In the [physical cross-table theorem](https://github.com/mxym/math/commit/a72f90bce7a837f28b3e0e7d4e54479a7d7dc748), the small all-ones and 0,0,2,2 tables both require blind intersection zero, not merely small entries. The 7,9,9,14 table is forbidden by the independently established bound w≤5 (2026-12-20-norm14-all-intersect-orthogonal-ten.md), since that table requires w=6; equivalently the independent rank-free exclusion of Hoffman intersection 14 suffices. In either event, three tables suffice: sorted intersections (3,6,6,10), (4,4,5,5) and (7,7,9,9). For each pair of exchanges the four **different actual** cross edges all have distance 22 minus their corresponding intersection. Their total weights are at most 28 times the sum of four respective q values, hence ≤165424 across all three tables. These quadruples are disjoint from each other because each ordinary endpoint belongs to at most one same-positive Fano edge, whose lift f is unique. Their distances are ≥12, so no quadruple includes a priced r7,8,9 edge. A nonflagged pair still counts toward E and contributes zero weight. In particular one does not subtract the generic prices for nonflagged pairs from a count of flagged pairs alone.

Relative to x times the four cross-edge count, each quadruple saves ≥4x−165424. Thus the residual premium charged to one actual f is at most
```
(184184−x) k_f − (4x−165424) binom(k_f,2) ≤ 184184−x,
```
including k_f=0, since 4x−165424≥260176>184184−x≥0 throughout the stated interval. Summing proves the result without bounding the multiplicity k_f or assuming unique payment by 026. Example of an *if-then* bound: if B=89608, T=0, G121≤2772, then E≥64152 regardless of all marking stocks; if no 016, E≥76428; if also no 018, E≥92323. The last number was established for the pure face in commit 596034d0 and here also applies in the presence of 026. Such lower bounds do not settle nonexistence.

Arithmetic replay:
```python
from math import ceil
from fractions import Fraction
q=lambda r:(20-r)*(29-r)*(30-r)
assert [28*q(r) for r in (7,8,9,10)]==[184184,155232,129360,106400]
assert [28*sum(q(22-k) for k in row) for row in [(3,6,6,10),(4,4,5,5),(7,7,9,9)]]==[112392,40992,165424]
n=28*89608
w=ceil(8700*(Fraction(n*n,124*13860)-n))
assert [ceil(Fraction(w-(184184-x)*2772,x)) for x in (155232,129360,106400)]==[64152,76428,92323]
```
