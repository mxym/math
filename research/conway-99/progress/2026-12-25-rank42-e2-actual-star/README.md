# Actual angle-nine stars: two leaf directions, physical collisions, and a six-leaf incidence budget

Zhang, Yongxian

Work on the selected rank-42 determinant-49, no-Fano, G333=412, unique-extra-123 endpoint. A star is centered on a genuine 022 **axis** q: orient each distinct leaf axis u so that q·u=9. No angle-nine requirement is imposed between leaves. In fact they cannot have that angle, by the existing [anisotropic residual plane and angle bound](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe). This note uses actual allowed angle patterns, rather than hypothetical angle-nine triangles. It gives necessary restrictions and does not prove any star size is attained.

## Leaf types and exact payment for a repeated signed position

Fix the reduction of q as (1,0) in the norm-one basis of the residual plane over F7. Leaf reductions are (2,2) or (2,−2), since q·u≡2 and u²≡1. A same-direction leaf pair has product 1 modulo seven, a different-direction pair product zero. The absolute product of two distinct 022s is at most nine on this endpoint. The two negative candidates −6,−7 would give the true neutral field u+v−q square 30+2u·v=18 or 16, impossible. Hence:
```
same residual direction:       low 1   or high 8;
different residual directions: low 0   or high 7.
```

Both u and v agree in sign with q on their nine-point overlap with q, because q−u and q−v are true unit 026. Set c=|Z_q∩Z_u∩Z_v|. Off Z_q let l,o count their common nonzero sites of equal and opposite sign, respectively. Then d=u·v=c+l−o.

* Low pair: u+v−q is a unit field. Its square is 30 or 32; an entry of magnitude 2 gives, after orienting and subtracting its station, the absent charge-one square 25 or 27, and magnitude ≥3 is below the charge-one floor. Thus l=0 and o=c−d.
* High cross-direction (d=7): u−v is unit by the same square-30 argument, so o=0 and l=7−c.
* High same-direction (d=8): u−v has square 28. If unit then o=0 and l=8−c. Otherwise it is (up to sign) the exceptional difference d_p−s with exactly one double, by the [nonunit-028 matching theorem](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). Hence o=1 and l=9−c. These exceptional pairs form a matching on the leaf axes, and the double is necessarily outside Z_q.

For m leaves let H_7,H_8 count the two high pair types, and e the number of exceptional high pairs. The exact same-sign collision count on physical sites is
```
sum_(v outside Zq) [binom(m_+(v),2)+binom(m_-(v),2)]
   + sum_(high pairs) |Zq∩Zu∩Zv| = 7 H_7+8 H_8+e,    e≤floor(m/2).
```
Here m_± count signed leaves through v, so each repetition contributes exactly once per participating pair and site.

## Seven leaves force a high pair

Let B=binom(n_1,2)+binom(n_2,2), with n_1,n_2 the two leaf direction populations. For any integer k the genuine neutral field F_k=sum u−kq obeys
```
F_k²=22m+2B+14(H_7+H_8)+22k²−18mk,      F_k·q=9m−22k.
```
At m=7, k=3, no high pair would give F_k²≤16 despite F_k·q=−3. Thus any seven leaves contain a high pair. At m=6, k=2, a split over the two directions gives B=10,7,6 and without a high pair the forbidden squares 24,18,16 respectively. **Six mutually low leaves must all have the same residual direction** and every pair has product 1. F=F_2 then has square 34 and F−q square 36. An entry of magnitude three in either gives absolute charge one of square below 23 by station subtraction. At a root site let a(v) be the number of those six leaves containing v. Since F(v)=q(v)(a(v)−2) and (F−q)(v)=q(v)(a(v)−3), every root site is covered between one and four times.

## Six low leaves with the same blank center

Now additionally assume q and all six leaves are actual two-matching-edge 022s sharing blank center x. For each spoke let p_i∈{12,13,14} be the [intrinsic 4/5 edge incidence](https://github.com/mxym/math/commit/ab2358729ca123f4ec90912bcfce8361df387d4c), P its sum, and t_i=+1 or −1 according as five or four common sites are positive (relative to the *fixed* q and u orientation). Put T=sum t_i.

On each shore of q the four matched endpoints can have total coverage **at most 13** from six low leaves. Orient F to be positive at sites of coverage four on this shore. If two such sites p,r are adjacent, F−d_p−d_r has square 34+36−56=14 in charge −2, impossible. For a nonadjacent pair, g=d_p+d_r−F has charge two and square 50+34−56=28. Every such 228 is unit: a +2 gives charge one of square 15 (below 23) by station subtraction and a −2 gives missing 331 (below the charge-three floor 33) by station addition; larger magnitudes are below those floors. In particular no third positive double of F exists, and at any vertex other than p,r adjacent to either, F≤0 since g_v=−[v~p]−[v~r]−F_v≥−1. If two of the four endpoints have coverage four they must therefore belong to different edges and their two matching partners have coverage at most two; the total is at most 12. If at most one is covered four times the total is at most 4+3+3+3=13. The argument is symmetric in the shore signs.

Only 18 high sites of q lie outside Z_q and are far from x. All leaves vanish at x and its neighbors, and no two low leaves can use any one of those 18 sites with the same sign. The actual [34-site set](https://github.com/mxym/math/commit/ab2358729ca123f4ec90912bcfce8361df387d4c) J_q consists of the eight matching endpoints and all 26 exterior high sites. Its signed overlap with u_i equals −3t_i: indeed G_q=Z_q−2J_q+2e_x=D_Zq+2·1 satisfies G_q·u_i=7t_i and u_i(x)=0. Its unsigned overlap with Z_ui is 2p_i−17. Thus
```
|J_q∩P_ui|=p_i−(17+3t_i)/2,
|J_q∩Q_ui|=p_i−(17−3t_i)/2.
```
For either sign the six incidence totals cannot exceed 13 on the matched sites plus 18 on the exterior high sites. The resulting exact budget is
```
P + (3/2)|T| ≤ 82.
```
Consequently six p=14 spokes necessarily contain a high leaf pair. The same holds for five p=14 spokes and one p=13 spoke. If five spokes have p=14 in a low sextet, the last must have p=12 and the six signs t_i are three of each. These are restrictions on the pair *between leaves*, not an exclusion of all top spokes or all pairs at one center.

For other populations one can price physical repetitions directly: for each of the 18 far high sites use the actual sign counts m_± and the collision identity. For example, each leaf at p=14 uses at least four remote high sites of the minority common-shore sign and at least one of the other sign: each root shore can share at most three of its four matched endpoints with another axis since the four determine the original field uniquely ([endpoint uniqueness](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe)). Thus repeated coverage cannot be charged to an imaginary slot outside the graph.

Run `python3 -I -B verify.py` (standard Python only). The proof does not exclude all two-edge axes, the N=412 endpoint, rank 42, or the Conway graph.
