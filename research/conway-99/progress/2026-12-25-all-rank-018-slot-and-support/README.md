# Actual support intersections, short-shell prices, and repeated 018 slots

Zhang, Yongxian

This is a graph-level result at **all ranks**, with no marking type assumed absent. Take two different genuine unoriented 018 lines; sign them to product j≥0. They are unit integral neutral fields on nine positive and nine negative sites, with independent shores and four opposite neighbors at each signed site. Denote by P(j,k) the number of unordered such pairs of absolute inner product j whose ordinary, unsigned supports intersect in k vertices. Write a_j = sum_k P(j,k). These physical pairs are not rooted tickets. Their source lines, unlike their support intersection, initially carry signs.

| j | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| upper bound on k |8|7|6|7|8|7|6|7|8|10|

Thus intersection 9 is impossible; intersection ≥9 must be exactly 10, at angle 10 with five common positives and five common negatives. At j=8 there are four of each sign or five and three, up to exchange. The maximal column values are upper bounds, not existence claims. Three expensive types have actual inverse prices
```
P(0,6) + 2P(0,8) ≤ 6 G230,
P(1,7) ≤ 9 G228,
P(3,7) ≤ G339[independent-three-positive genuine units].
```
The G's here count charge-oriented fields and are not raw, sign-doubled or single-extension stocks.

## Signed intersections

For D=3I−A, d_p=D e_p satisfies f·d_p=7 f(p) for neutral f, and D²=21I−7A+2J. If h is a signed sum of the two 018s and P is any t of its +2 stations, P is independent. The charge-t field y=D1_P−h has coordinate sum −11t and y(p)=+1 on P. For an integral field the sum of its entries times their successors is nonnegative termwise, and costs at least two per displayed +1. Therefore
```
||y||² = ||h||²+2t²−7t ≥13t, i.e. ||h||² ≥20t−2t².
```
It holds for every subset and either sign. Write a,b for the same-sign overlap sizes (--,++) and c,d for opposite-sign overlaps (-+,+-). Then j=a+b−c−d and k=a+b+c+d. For a,b use ||h||²=36+2j, for c,d use 36−2j. For j≥6 the difference costs at most 24 and is signed-unit (a coordinate ±2 would translate to a charge-one field of norm at most 19 below the established floor 21), so c=d=0. The [actual angle theorem](../2026-12-24-joint-high38/README.md) gives j≤10 with nine forbidden. Sorting a,b and c,d independently is harmless by simultaneous sign and interchange of fields. At j=0 one may also swap the two unordered pairs of quadrants. The resulting small integer table gives the printed intersection bounds.

At a common signed site, reorient each source so both are positive there. Let w be the number of their common negative neighbors, necessarily an independent set Q. Their signed product is j' = j or −j. For H=f+g+D1_Q, its squared norm is 36+2j'+2w²−7w, its sum −11w, and it takes +1 at the w members of Q and 2−w at the root. Thus 2j'≥−30+15w−w², including 4-neighbor slots only when j'≥7.

To rule out the seven imbalanced angle-8/10 profiles, use all nine colors C=(f_i,g_i) of the 99 actual sites, in row-major order for signs (−1,0,1) in each field. The populations are determined from a,b,c,d and the 9/81/9 marginals. At a signed site the three neighbor marginals for each individual field are (0,10,4) or their reverse, and at an exterior site (u,14−2u,u), u≤3, with at most one height-three exterior site per field ([height theorem](../../unpublished-neighbor-sieve/shared-norm-18/height-three.md)). Generate all nonnegative three-by-three tables with those two margins, respecting the actual available populations and the w inequality above. For every admissible column representing a site i and its neighbor counts v, enforce the nine population totals; symmetry of the 36 color-to-color edge counts; and 45 full-graph two-step identities, from A²=12I−A+2J:
```
sum_over_sites(v_r v_s + [i=r]v_s) = 12 [r=s] |C_r| + 2|C_r||C_s|.
```
The final two columns-of-equations are the height-three inequalities, each with upper end one. In each of the seven tables the supplied signed combination has nonnegative coefficient at *every* allowed physical site and strictly negative total; the two upper-bound multipliers are nonnegative. Replay checks all 427 local columns in exact rational arithmetic. This proves the angle-8 and angle-10 balance claims, not feasibility of the other tables.

## Real inverse stocks

If h²=36 and two of its same-sign double sites are p,q, take the sign + and form g=d_p+d_q−h. This has cost 30, charge two and g(p)=g(q)=1. It is a genuine 230 by the [charge-two small-shell classification](../2026-12-21-337-high-angle-double-prices.md). Its four positives contain the marked unordered pair, which recovers h. For each orthogonal 018 pair choose a **distinct** such h among its two sums by the [036 parity pseudoforest](https://github.com/mxym/math/commit/a18550458bc26e2bace64ba478434d446dd93ee4). Each possible choice has k/2 double sites; positive and negative double populations are individually at most two. Intersection six or eight consequently incurs at least one or two tickets, each determined by a true 230 and two of its four positive sites. The chosen representatives are unsigned and a sign change of h merely interchanges the two sides. A fixed g and positive pair reconstruct one signed h, so no factor two is lost.

At j=1 and k=7 the short h has squared norm 34 and three doubles, so some two have the same sign, yielding a genuine 228 in exactly the same way. There are three choices of the marked positive pair on a genuine 228. A fixed short h has at most three such decompositions: orient all 018 summands to product 17 with h. Two different decompositions have no common unsigned line. For any two decompositions their cross-products consist of a matching of tens and one of sevens, because the two partners' products must sum to 17 and nine is forbidden. Among four decompositions, write ± signs for whether these six matchings preserve the chosen order on each two-set. The products around the three quadrilaterals of K4 multiply to +1, so one of them lifts to an actual angle-ten four-cycle, forbidden by the [physical C4 theorem](https://github.com/mxym/math/commit/67c8c1a98fc222639ef01d9afb6f4de0818de38a). This proves the nine multiplier. At j=3 and k=7 the long h²=42 has five double sites and at least three of one sign. Orient them positively as S. The field D1_S−h has cost 39, charge three, and takes +1 on S. Equality in its signed-sum bound forces *exactly* these three positives and only negative units elsewhere on the support. The charged field therefore reconstructs S and h without a mark. This long h uniquely reconstructs the pair by the [high-output theorem](../2026-12-24-joint-high38/README.md).

## The actual four-neighbor ledger

A pair of unoriented 018s sharing a root/four-neighbor slot contributes once for each degree-four vertex of its common signed support graph with matching relative orientation at that vertex. Indeed the positive-root orientation is determined, and the four neighbors determine the slot. Such an incidence requires signed j'≥7. For j=7 the old [equality analysis](../2026-12-24-unrestricted-slot-018-pairs-four-differences.md) forces three common positives and four common negatives in the rooted orientation, hence one root at most, even on considering the other sign (the latter offers only three opposite sites). At j=8 and j=10 the two common sign groups both have size at most five by the certified balances. Two degree-four vertices in one group would have at least three common neighbors among the opposite group, against μ=2. Thus the total number C of all 018/018 pairs **with their actual common slots**, before any thinning, satisfies
```
C ≤ a7 + 2a8 + 2a10 .
```
The old 016/018 mixed same-slot prohibition remains unchanged.

There is also an improved unconditional inverse bound specifically on C8, the j=8 term of C. In the [actual fixed-020 light-ticket proof](../2026-12-24-unrestricted-018-slot-d20-private-center-price.md), four putative marked midpoints of square 13 have squared mean at least 3073/461. Two different midpoints have product f_i·f_j−5≤5. The intervening value 4 is impossible because product nine is forbidden for different actual 018s; the lines f_i are distinct (the fixed signed difference and identical f_i would fix the whole pair and its slot at p). If at most four of the six midpoint products are five, the mean square is at most (4·13+2(4·5+2·3))/16=13/2<3073/461. At least five must therefore be five. The genuine angle-ten graph on those four 018 lines would contain at least five edges, hence a four-cycle. This contradiction unconditionally reduces every such marked center to at most **three** light tickets, formerly conditional on at most three available 016s. In the same fixed-line ledger, 3L≤3(24−9e) and 4M−2L≤100, with e same-shore edges, M tickets at one blind root and L light ones. Thus M≤37/32 for e=0/1; the actual root budget 9−5e gives **333/128 per physical 020**, not an added charge on top of the two-root bound. E.g. C8≤min(2a8, 333 L20[e=0] + 128 L20[e=1]), where the second term means 333 times the e=0 stock plus 128 times the e=1 stock, not 333 times all 020s.

If O sites-of-the-ledger (root, four-neighbor set) host at least one 018, n=G018/2, then for every integer l≥1
```
binom(l+1,2) O ≥ 18 l n − C .
```
This is the integer tangent inequality on the actual multiplicities at each occupied slot. Since genuine 016s occupy 16D different slots disjoint from these O, D=G016/2, at least 16D+O slots were already occupied before adding any 026/337. The repeats introduced *by these last two families* are at least the original repeat lower bound minus the neutral-only excess 18n−O. This is a scoped capacity, not a complete upper bound on all slot repeats. In particular with n=0 it adds no new 018 constraint, and the whole Conway problem remains open.

Reproduce: `python -I verify.py`. Python standard library; no optimization solver required.
