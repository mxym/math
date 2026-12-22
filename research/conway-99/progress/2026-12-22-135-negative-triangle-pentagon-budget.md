# A unit 135 has at most fifteen sites on negative triangles and pentagons together

Zhang, Yongxian

Let v be any genuine signed-unit charge-one norm-35 field of an SRG(99,14,1,2). Write t_3 and t_5 for its numbers of induced negative triangles and pentagons. Then
```
                       3t_3+5t_5 ≤ 15.
```
Equality forces a true unit024 available in the same marked extension. This is independent of rank and of any missing type.

By the [triangle switch](2026-12-21-135-five-triangles-024.md) any negative triangle is an isolated negative component. By the [general induced-cycle inverse](2026-12-21-337-negative-hexagon-exits.md), distinct negative pentagons C,E in the same field v are vertex-disjoint. In fact they are anticomplete. The respective inverses b_C = −v−1−D_C and b_E are true 337s and have squared distance at most 82, since only their two pairs of positive sites can contribute negative scalar products. Each induced pentagon has station norm 85. For the disjoint C,E, D_C·D_E=50−7e(C,E), so their squared distance equals 70+14e(C,E); hence there is no joining edge.

Let X be the union of all these cycles. It has n=3t_3+5t_5 sites and n edges. The [135 edge bound](2026-12-21-337-negative-pentagon-135-flags.md) gives at most nineteen negative edges, so n≤19. Take
```
                      g=3v+2·1+D_X .
```
Its charge is n−15. Since ||3v+2·1||²=579, v·D_X=−5n and ||D_X||²=7n+2n², its squared norm is 579−67n+2n². At n=16,17,18,19 these norms are respectively 19,18,21,28. For n=16 this is below the [established charge-one minimum](2026-12-21-135-five-triangles-024.md) of 21; for n=17,18,19 the absolute signed sums already impose minima 22,33,44. Therefore n≤15.

At n=15 the result g is a neutral field of squared norm 24. A doubled entry of either sign would give a charge of absolute value one and norm at most 19 after choosing the reducing site shift, which is impossible. Thus g is a signed-unit 024. In fact X is then an isolated union of components on the negative shore: every residual old negative x has g(x)=−1−d_X(x), hence misses X. Either X consists of five triangles (the published case) or it consists of three pentagons. In the latter case every old positive meets X four, five or six times, and every old zero meets X one, two or three times. If y old positives meet X four times, the same number meet it six times, and y≤4: the eight old negatives outside X and those y old positives are all negative in g. Unit-field multiplicities and all operations here preserve fixed-extension eligibility.

For the [both-root transfer](2026-12-21-337-negative-pentagon-135-flags.md), assuming no genuine 026, this replaces its old coefficient 19 by 15:
```
      5 C5_both + 3 Σ_(unit135 v)t_3(v) ≤ 15 U135 + 180 U121 .
```
The positive-double cell correction is exactly the same independent upper estimate as before; do not add a triangle statistic for that nonunit cell. If both 026 and 121 are absent, include the [blind-root price](2026-12-21-337-missed-pentagon-135/README.md):
```
      5 Σ_(true337 b) H5(b) + 3 Σ_(unit135 v)t_3(v) ≤ 15 U135 + 60 U234 .
```
In either inequality, if unit024 is also absent, 15 can be replaced by 14. Under this last condition t_5≤2, not three; using the sharper integer hull is possible rather than its scalar relaxation. These are necessary joint constraints, not a graph exclusion.
Substituting the same published identity `11J=Σ_135 t3+Σ_234 t3` and bound `Σ_234 t3≤6U234−15U121−2H` used in the both-root proof also gives
```
5 C5_both + 33J + 6H ≤ 15 U135 + 18 U234 + 135 U121
```
under no026, with 14 instead of 15 if unit024 is absent. With no026/no121 and all pentagons included, the corresponding right side is `15 U135 + 78 U234` (or `14 U135 + 78 U234` under no024).
