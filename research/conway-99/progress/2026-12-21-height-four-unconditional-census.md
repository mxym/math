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

Given a genuine234 u and one of its positive edges e, put τ=u−D_e. As ||D_e||²=36 and u·D_e=22, it has charge zero and squared norm 26. The two endpoints are −1 and no negative double is possible: exterior coordinates can only increase. A positive coordinate ≥3 would shift to charge −1 cost at most 7, below 21. Two +2 sites would subtract two stations to yield charge −2 and norm at most 26+50−56=20, below 22. Thus τ is either genuine unit026 or has exactly one positive double z. In the latter case v=D_z−τ has charge one and norm21, hence is a true121 with five positives, one positive edge, and independent negative shore.

If τ is genuine 026, reversal τ+D_e is unit234 precisely when e is an isolated edge of its negative sign graph and its unique cap is positive in τ. At its endpoints τ=-1, D_e=2; an exterior negative neighbor creates a double, and at the cap the station shift is −2. These conditions suffice at all the other sites as well. This gives a bijection on genuine026 flags. Write E026 for the number of eligible flags on oriented true026 (isolated negative edge, positive cap); it is at most 6 U026 because each negative shore contains thirteen sites.

If τ=D_z−v has one positive double and no negative double, z must be one of v's three isolated positives: a positive v-neighbor of z would become a negative double. For a reverse edge e at least one endpoint meets z to reduce its double; that endpoint must be a zero neighbor of z in v (it has τ=-1). Its partner is either another zero-neighbor of z or one of the other v-positives. The isolated positive z has six negative and eight zero neighbors, with its six negative neighbors independent; the neighborhood matching thus leaves exactly one zero–zero mate edge. The total P-pair common-neighbor incidences involving z are eight, with six supplied by its negative neighbors (each sees exactly two positives since the negative shore is independent). Exactly two of the incidences therefore join a zero neighbor of z to some other positive. Hence for fixed v,z there are at most three reverse edges; there are at most 9 per true121 v. This is only an upper bound and does not claim every listed edge reverses. All the maps preserve maximal-extension eligibility.

## The unconditional rows

Let J count charge-four norm44 fields (all negative units). The established flag balance is 11J=Σ_135 t+Σ_234 t with t≤6 on true135. Combining the preceding budgets yields, graph-wide or within any single fixed maximal seven-extension,
```
12H + 4W + 3Σ_234 t ≤ 24U234 + 9U121 + E026,
12H + 4W + 33J ≤ 24U234 + 9U121 + E026 + 18U135,
E026 ≤ 6U026.
```
These hold even with unit026 present. The exact stock E026 can be kept instead of the looser replacement 6U026. The source injection/paired-image budget is from the preceding height-four note. Ordinary t≤9 on a 234 (isolated triangles among 28 negatives), while its h4 images have t≤4. Thus unconditionally 5H+11J≤9U234+6U135. If unit026 is absent, the earlier upper t≤8 and analogous 4H+11J≤8U234+6U135 apply. The latter also holds if unit228 is absent: nine triangles force e(Pos u)≥3 because e(N)=24+e(P); and a three-edge positive shore yields genuine228 by the same station transfer: $D_P-2u$ has charge two and cost $70-14e(P)$, so a fourth edge is already impossible and three edges give genuine 228. No inequality here forces any h4 input or proves a graph exists.
