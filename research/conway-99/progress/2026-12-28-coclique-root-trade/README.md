# All 22-coclique flags: exact rooted 230/228 exchange and blue-blue-red pencil triangles

Zhang, Yongxian

In either remaining rank-38 fourth-branch support (no genuine 018/026), fix **any** Hoffman 22-coclique h, not necessarily a Fano endpoint. Its indicator is also denoted h. For an oriented ordinary 016 l write m=h·l and x_l=l−h. At levels m=4 and 5, call R₄(h),R₅(h) the number of true ordinary-016 root flags on the resulting 230 and 228 fields, respectively. Then
```
                        R₅(h) = 2 R₄(h).
```
This extends the previously published [Fano-only identity](https://github.com/mxym/math/commit/4c950d7de85fc1a5c829bea1580a76903cfb94ef) to the whole graph. If 228 is absent, **every** true 230 having the [previously defined ordinary-016 coclique flag A=1](https://github.com/mxym/math/commit/b41637df) is rootless. This excludes these fields from payment of *any* genuine 230 root, including the b20 pure roots. It does not say every true 230 has a coclique flag.

Let D₄,D₅ count all physical level-four and level-five flags (summing over all h and oriented lines l). A physical 230 of the relevant kind has at most one level-four flag, a physical 228 at most one level-five flag. Thus D₄≤V₀, D₅≤U₀ where V₀,U₀ are the corresponding independent-positive inventories. Each rooted level-five image is a separate actual 228, so using V genuine 230 fields and r total true roots, T doubly rooted fields, we have
```
                   D₄ + r − T − V ≤ floor(D₅/2).
```
The [15-row population restriction](https://github.com/mxym/math/commit/034b6fb2eaf4d78b5091a59586da591e8a0b3e92) applies to **all** D₄ flags: its proof only uses the 22-coclique, ordinary 016 and resulting 230, never a second Fano endpoint or a Fano support. In particular each D₄ field has at least two isolated negatives, at least one triple-positive negative, and no b22-type root with two negative agreements. None of these inventory inequalities by itself closes a fourth-branch support.

## Direct exchange without a Fano assumption

For m≥4 the charge-two field x_l has norm 38−2m≤30. It is unit: l−h has no positive double by definition, and a negative double translated up by its station d_i would give charge three, norm at most 33, with a positive coordinate, impossible for an integral field of sum −33. In particular h contains exactly m positives of l and none of its negatives. Its 8−m independent positive stations outside h are the whole positive shore of x_l. For m=4 or 5 these give at least three common positives for any two ordinary 016 sources of the same x_l. The established [same-sign overlap bounds for distinct ordinary 016s](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-26-all-rank-016-angle-five-independent-339/README.md) prohibit this, so l is unique; h=l−x_l follows. The D₄ case was also proved via the coclique gap in the earlier flag theorem.

At a true root on x_l write x_l=d_a+d_b−p−q. The distinct sites a,b are positive in l,p,q and outside h, hence nonadjacent. Since a,b each see four h sites, the equivalent equality d_a+d_b=l+p+q−h gives
```
                (h·l)+(h·p)+(h·q)=14 .
```
Each of the three products is at most six: every mother has eight positives and at least a,b outside h. Conversely, for any one of these mothers with product m_i the **other** two have dot product 6−m_i. Indeed their sum equals d_a+d_b−(l_i−h), of squared norm 50+(38−2m_i)−44, because the latter field has charge two and value +1 at each of a,b. This calculation does not require that field to be unit at other sites. Coincident parents cannot arise here: all the relevant h-products lie from 3 through 6, so their fellow pair has product at most three, not 16.

At level four the candidate triples are (4,4,6) and (4,5,5). In the former the two product-four 016s have **mutual scalar product zero** and both are positive at a,b. This is ruled out by the [all-rank no-copositive-pair theorem for orthogonal genuine 016s](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-26-zero-016-no-copositive/README.md). Thus only (4,5,5) is possible. At level five the other possible triple is (3,5,6); the two mothers opposite the level-three one would have scalar product +3, forbidden for ordinary 016s in the no-026 branch. This leaves (4,5,5) from either direction. Every exchanged field here is genuine, with root at a,b from its other two mothers. The two level-five fields are distinct, and each is paid as a blue 016 root (pair of scalar product +1), not as a formally available abstract count.

Given a level-five receipt, recover h and its generating mother from its three positive sites and the unique-flag observation. Recover the unique positive root pair by the [all-rank shared-root exclusion for genuine 228s](https://github.com/mxym/math/commit/0870c0841863ffec1b4dc9b813b26b06c21f8c72); three positives mean distinct pairs would necessarily overlap. At the fixed a,b, the unordered two parents of this blue root are unique: their sum is prescribed; dotting with either parent gives 17, whereas a different pair omitting it contributes at most 4+4. The two mothers have different h-products, four versus five, so they recover the original level-four field, its marked root, and the mate receipt uniquely. Hence the rooted pair correspondence counts exactly two 228s per marked 230 root for each h. A doubly rooted D₄ image supplies two such pairs. Unrooted images are not identified. Summing this exact relation and counting the potential unrooted fields V−(r−T) gives the stated inequality.

## Equivalent physical pencil triangles

At a fixed nonedge a,b orient all ordinary 016 sources containing the same-shore pair positively there. If a triple l,p,q has mutual products 1,1,2, put h=l+p+q−d_a−d_b. Its charge is minus two, coordinate sum +22, and square 48+2(1+1+2)+50−84=22. Therefore h is zero or one everywhere; the charge equation guarantees its support is an independent 22-set. Moreover its product with a mother l_i is 2 plus the sum of the two mutual products incident to that mother, so the opposite-2 mother is at level four and the others at level five. This inverts the preceding construction. **Every 1,1,2 triangle at every actual pencil is one of the rooted level-four flags; each blue edge is in at most one such triangle**, by the unique level-five receipt and its root. Every such triangle also uses two distinct blue-rooted 228s globally, not simply at its own pencil. This does not prohibit red triangles.

No triple at this pencil can have products (1,2,2): its analogous d_a+d_b−l−p−q would be a charge-two field of norm 14+2·5=24, an [impossible shell](https://github.com/mxym/math/commit/b41637df). Nor can it have three products one, which gives norm 20 below the charge-two mass floor. The statements are about physical triples taking the same sign at the same two sites throughout.

Run `python3 -IB verify.py` to check the finite norm/angle possibilities and incidence counting.
