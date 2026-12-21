# Unconditional height-four 020 stock and square/triangle census

Zhang, Yongxian

This strengthens the scope of the height-four 020 → unit234 injection and paired-image budget in the [prior injection and pair-price note](2026-12-21-height-four-020-234-injection.md). There is no rank assumption and no absence of 026 or 228 for the unconditional rows below. Orient every neutral field, so f and −f count separately. Positive-charge fields each count in the sign convention with positive charge.

## The independent-shore hypothesis follows from height four

Any neutral norm20 is signed-unit: a coordinate of magnitude at least 2 yields after its oriented station shift an absolute-charge-one cost at most 20+23−28=15, below 21. Write the signs as S,R of size ten. Equal same-sign edge counts m on both shores follow from the eigen-equation. Each signed vertex has 4+d opposite neighbors where d is its own-shore degree. On the 79 exterior vertices let h be their equal left/right height, and put U=Σ_(S∪R) C(d,2). Subtracting the degree and pair witnesses inside the shores gives
```
Σ h=100−4m,   Σ C(h,2)=30−9m−U,
Σ (h−1)(h−2)/2=9−5m−U.
```
For the pair moment, all same-sign pairs supply 90−m common-neighbor incidences, the opposite shore uses 60+8m+Σ_R C(d,2), and the own shore uses Σ_S C(d,2). By A² on 1_S, the contribution to a height-h exterior site's two-walk sum from its signed neighbors is at least 4h, out of the total 20−h; hence h≤4. For a height-four site these signed neighbors exhaust the sum, so each of its six exterior neighbors has height zero. Height four itself accounts for three units of the last moment, and the six height zeros account for six more. Hence m=0 (and U=0). The independent-shore condition of the preceding injection and paired-image theorem is therefore automatic for every oriented neutral norm20 with a height-four site. Let H count all such oriented 020s.

## Ordinarily counted square flags are also unconditional

Use the established square switch [234/337 square switch](2026-12-21-234-337-negative-squares.md), with W the number of marked negative squares in actual 337s meeting both positive roots. The reverse in that note was stated in a no026 paragraph, but for just this flag balance a weaker fact suffices. A negative triangle T of a 337 b cannot share an edge of a negative square Q: the field −b−1−D_T has charge three and squared norm 37, hence is genuine, and the other two (adjacent) Q corners both become positive. Each touches exactly one T point, because an exterior site cannot meet a triangle twice. Genuine 337 positives are nonadjacent, a contradiction. Thus Q has no exterior negative site with two contacts (which would be a cap of its adjacent corners). When both roots meet Q, the reverse −b−1−D_Q consequently has no positive double (no negative cap) and no negative double (neither root misses), and is genuinely unit234. The forward direction and roots hitting Q were already unconditional. Hence W=Σ_234 w(u) unconditionally.

We only need **edge-disjointness**, not vertex-disjointness, of 234 negative squares. Their established forward argument proves edge-disjointness unconditionally: sharing an edge would produce adjacent positive 337 corners in the other square. Negative triangles in a unit234 are isolated components unconditionally by the [135/234/444 switch](2026-12-21-135-234-444-triangle-switch.md). Thus for all true234,
```
                  3t(u)+4w(u)≤24+e(Pos(u)).
```
The independently proved paired-image cap for height four is that the sum of 3t+4w over the two distinct images of ±f is at most 24 (the common H2 graph has twelve edges, and each one-anchor square uses a whole H2 three-path that can close to only one sign's anchor). Both positive graphs are independent. Substitution saves 12 units per oriented input H without **any** marking absence.

## Positive edge stock with 026 present

The exact edge identity below was already established in the [234 positive-path census](2026-12-21-234-positive-path-switch.md); it is reproduced to specify the source stock used in this budget.

Given a genuine234 u and one of its positive edges e, put τ=u−D_e. As ||D_e||²=36 and u·D_e=22, it has charge zero and squared norm 26. The two endpoints are −1 and no negative double is possible: exterior coordinates can only increase. A positive coordinate ≥3 would shift to charge −1 cost at most 7, below 21. Two +2 sites would subtract two stations to yield charge −2 and norm at most 26+50−56=20, below 22. Thus τ is either genuine unit026 or has exactly one positive double z. In the latter case v=D_z−τ has charge one and norm21, hence is a true121 with five positives, one positive edge, and independent negative shore.

If τ is genuine 026, reversal τ+D_e is unit234 precisely when e is an isolated edge of its negative sign graph and its unique cap is positive in τ. At its endpoints τ=-1, D_e=2; an exterior negative neighbor creates a double, and at the cap the station shift is −2. These conditions suffice at all the other sites as well. This gives a bijection on genuine026 flags. Write E026 for the number of flags on oriented true026 (isolated negative edge, positive cap).

If τ=D_z−v has one positive double and no negative double, z must be one of v's three isolated positives: a positive v-neighbor of z would become a negative double. Conversely each such v,z gives exactly one raw τ, with its sole positive double at z. The following facts make the count of its reverse edge flags exactly three.

* A 121 zero x cannot see all three isolated positives S of v. In that event D_S−v would have charge two and cost 48, with value −3 at x. Adding d_x gives charge three and cost 48+23+2(−21+4)=37, while all three sites of S go from +2 to +1, impossible in a true337.
* Every pair of isolated positives of v has exactly one zero common witness, by the pair multiplicities proved in [026/337 transport](2026-12-20-unit-26-37-transport.md). The preceding exclusion makes the two zero witnesses x,y for pairs through z distinct. Suppose the mate w of x within N(z) is zero, and a is the other isolated positive seen by x. The triangle T={z,x,w} has v-values (1,0,0), so D_T−v has charge two, cost34 and value −2 at a. (It sees x and cannot touch any other node of T.) Add d_a to obtain a genuine337 with positives a,w and zero common neighbor x. The established unconditional common-zero transport at {a,x,w} would therefore make (D_T−v)+d_a−D_{a,x,w}=D_z−v genuinely unit026. This contradicts its +2 at z. The mates of x,y in N(z) are consequently both negative in v.
* A reverse edge must reduce the +2 at z, so one endpoint is adjacent to z and is a zero of v. The other endpoint belongs either to the eight zero neighbors of z or to the four other positive sites of v, precisely the negative single entries of τ. Exactly two cross contacts are possible (x–a and y with the remaining isolated positive): the eight P-pair common-neighbor incidences at z are six negative witnesses and these two zero witnesses. The six negative neighbors of z are independent, so the neighborhood matching gives exactly one zero–zero mate edge. It misses x and y by the preceding mate result. All three candidate edges are therefore isolated in the negative shore of τ. The zero–zero mate is capped at z, making its +2 become zero. The cap of a cross edge x–a sees a positive and is adjacent to a zero x having two positive neighbors; it is negative in v by fact 2 of the unit transport note (the four negative neighbors exhaust x's positive two-step quota). This cap misses z by the common-neighbor bound for its adjacent pair with x, so its τ-value is +1 and the shifted value is −1. Thus all three candidates reverse to genuine234.

Consequently Σ_234 e(Pos)=9U121+E026 exactly, without an absence assumption. By the 026 shape theorem and the two exact transfers in [026/337 transport](2026-12-20-unit-26-37-transport.md), each sign has e≤4 and consists of isolated edges, isolates and at most one P3, whose two edges are both opposite-sign capped. Write B1 for the number of 337s with a common zero at their positives, and B2 for the population of marked 337 triangles with values 1,0,0. They count, respectively, negative P3 components and isolated zero-capped negative edges across oriented true026s. All other negative edges counted by the stock are exactly E026, so
```
             E026 = Σ_(oriented 026 τ) e(Neg τ) − 2B1 − B2 ≤ 4U026−2B1−B2 .
```
All translations preserve maximal-extension eligibility. These statements take every count in the same graph-wide or fixed-extension convention.


## The unconditional rows

Let J count charge-four norm44 fields (all negative units). The established flag balance is 11J=Σ_135 t+Σ_234 t with t≤6 on true135. Combining the preceding budgets yields, graph-wide or within any single fixed maximal seven-extension,
```
12H + 4W + 3Σ_234 t ≤ 24U234 + 9U121 + E026,
12H + 4W + 33J ≤ 24U234 + 9U121 + E026 + 18U135,
12H + 4W + 33J + 2B1 + B2 ≤ 24U234 + 9U121 + 4U026 + 18U135.
```
These hold even with unit026 present. The exact stock E026 or the exact sign-edge mass can be kept instead of the 4U026 replacement. The source injection/paired-image budget is from the preceding height-four note. Ordinary t≤9 on a 234 (isolated triangles among 28 negatives), while its h4 images have t≤4. Thus unconditionally 5H+11J≤9U234+6U135. If unit026 is absent, the earlier upper t≤8 and analogous 4H+11J≤8U234+6U135 apply. The latter also holds if unit228 is absent: nine triangles force e(Pos u)≥3 because e(N)=24+e(P); and a three-edge positive shore yields genuine228 by the same station transfer: $D_P-2u$ has charge two and cost $70-14e(P)$, so a fourth edge is impossible and three edges give genuine 228. No inequality here forces any h4 input or proves a graph exists.
### Sharper triangle-only and factorial budgets

The [sharpened triangle-switch moments](2026-12-21-triangle-switch-moments-sharpened.md) give $t\le6$ for ordinary 234 and two disjoint exceptional classes, each of size $3U_{121}$, with $t\le3$ and $t\le4$ respectively. Height-four images have independent positives and are in neither exceptional class, so their $t\le4$ saves a further two per image in the first moment and eighteen in the factorial moment. Thus, without any marking absence,

$$2H+11J+15U_{121}\le6U_{234}+6U_{135},\qquad
18H+\sum_{u\in234}t(u)(t(u)-1)\le30U_{234}-126U_{121}.$$

The factorial sum equals the corresponding sum for genuine 135 by the triangle-switch bijection. A further [overlap-weighted refinement](2026-12-21-444-unconditional-overlap.md#price-the-matching-234-stock-in-the-triangle-census) includes the matching 234 stock.
