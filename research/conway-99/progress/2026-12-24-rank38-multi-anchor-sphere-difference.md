# More than one genuine mixed receipt per surplus 337 endpoint at a multiply anchored slot

Zhang, Yongxian

Work in the original, untrimmed four-family ledger. Use one and the same cross-root basis of 0a22abc2, with its surplus field set C. At each anchored slot s=(p,Q), take X_s to be the subset of actual C-fields that use this anchored endpoint, n_s=|X_s|; disregard n_s=0 slots. Let A_s comprise all actual 016/018 anchors and one actual 026 anchor if any (at an all-026 slot take just this one). We may and do choose that original single baseline from A_s before constructing the basis; other baselines and nonanchor physical comparisons are unchanged. Write a_s=|A_s|. The 016 slots never have a second 016 or any 018. If there are at least three anchors, at least two are actual 018s. Split X_s into connected components of its own graph joining pairs with half distance at most 19, component sizes n_{si} and count c_s. Using the ambient short graph is also safe but potentially weaker.

For each component count genuine rooted charge-two keys
```
 (K,p),  K=f−b+d_p+D_Q,  f∈A_s, b∈X_{si},  D_Q=Σ_{q∈Q} d_q .
```
The key has p=−1 and reads its exact four positive neighbors Q, so different s never share a key (49f09a31). Keys from distinct indicated components of X_s are disjoint. Indeed equality gives f−g=b−c. If f=g then b=c. Otherwise f,g have five shared signs on p,Q and at most two opposite sites: opposite signs in f,g give difference ±2 so are also opposite in b,c, only possible at their secondary positive sites. One of f,g has cost ≤18 and the other ≤26 because we retained only one 026. Hence r(b,c)≤(18+26−2·3)/2=19, contradiction. This proves a physical separation, not merely a numerical distance heuristic.

For integers a,n≥1 use the following unified lower bound (terms with an unmet condition are omitted):
```
P(a,n) = max({a+n−1}
            ∪ {ceil(3n/2)+a−2 : a≥2}
            ∪ {2n+a−3 : a≥3}).
```
Let M+ be the distinct physical keys selected from these anchored ends using all these anchors, counting their *union* including the original n_s mixed keys (not a second inventory). Then M+≥Σ P(a_s,n_{si}), M(original)=Σ n_{si}, and
```
Δ=Σ [P(a_s,n_{si})−n_{si}]≥0,    M+−M≥Δ.
```
This is an additive improvement on precisely the same source-end baseline. For instance, it also gives M+≥Σ_s (n_s+(a_s−1)c_s). All reached keys are genuine; if j_T is the available rooted charge-two polarity shelf at cost T from 49f09a31, then Σ_T j_T≥M+. Neither count is added to another charge on the same (K,p). Short baseline–surplus unordered 337 pairs E and neutral long keys J are different physical types; nothing new is charged to E or J in this argument.

In particular the full-domain inequality d0c9806333ad61f73f31d5cc6c777bd12ae92cf7 strengthens, with its precise physical conventions for E≤27 (distinct selected unanchored short pairs), A (all actual PZZ triangles) and oriented N, to
```
877270 (E≤27+M+) + 23492223 N018 +1398176 N026 +1754540 A
  ≥ 41761714828 + 877270 Δ .
```
It is also legitimate to replace M+ on the left by the full physical shelf Σj_T. In the foundational cross-root upper bound its RHS E+J+Σj_T can thus be **decreased by Δ**. No full-rank contradiction follows without additional caps; conditional absence results of d0c98063 do not change when there is only a single anchor.

## Proof of the difference-set prices

Within one component drop the common translate d_p+D_Q. All n different b are vectors on the same real squared sphere 37. An additive total order (generic projection to R, breaking any chosen finite ties) gives at least a+n−1 different differences by the usual increasing staircase, from f_min−b_max through f_min−b_min to f_max−b_min.

For the first two anchors in increasing order, two translates of −X meet in as many pairs b,b+δ as occur for their fixed nonzero displacement. They form a matching: no three equally spaced distinct points can lie on a real sphere, since a line meets a sphere in at most two points. Thus the two-anchor union has at least 2n−floor(n/2)=ceil(3n/2) elements. Each further anchor adds its strict new extremum f−b_min. This proof does not require equal anchor norms.

For three noncollinear anchors A0={x,y,z}, the union of their three translates of −X has at least 2n elements. Split X into cosets of U=span(y−x,z−x); modulo U the image of A0−b is x−[b], so different cosets give disjoint keys. The sphere section in a given parallel two-plane is empty, a point, or a circle. On a section with k≥2 points, consider the three displacement directions represented by xy,xz,yz (all different even as unoriented directions). The three pairwise translate intersections count unordered two-point pairs of the circle points having the specified signed displacement up to reversal, once per pair. Each given displacement occurs at most twice: its chord midpoint must lie on the perpendicular bisector through the circle center, at one of at most two signed distances, and if both are present their four endpoints form two antipodal pairs. Let I be total pair-intersections and T the triple intersection. Inclusion-exclusion gives 3k−I+T.

* k=1,2,3: I≤k(k−1)/2, hence respectively at least 3,5,6 keys.
* k≥6: I≤6 so 3k−I≥2k.
* k=5: at most two antipodal pairs exist. Any displacement attained twice hence uses exactly the same four antipodal points (if two pairs exist). Those four form a rectangle: only its parallel opposite sides can yield two equal displacements; its diagonals have different directions. Consequently at most two of the three displacements double, I≤5.
* k=4: again I≤5. If I=5 it is 2+2+1 on that same rectangle, so the anchor displacements are its two side displacements and one diagonal. Join an anchor at the common end of its two side displacements to the two other anchors: A0 is a translate of three rectangle corners, choosing signs of the two side vectors, which still selects three corners of the same rectangle up to translation. Thus there is some k0 with A0−k0 contained in the four circle points. In particular k0 belongs to all three translates A0_i−X, so T≥1, giving at least 8 keys.

The constant 2 on this purely geometrical lemma is sharp: take three vertices A0 of an equilateral triangle and X a translate of −A0; its three translates of −X give exactly six distinct unordered self-sums. A normal shift can put that example on any sufficiently large sphere. The two-anchor coefficient 3/2 is likewise sharp for two points in each set with the appropriate common step. Neither witness purports to realize any SRG fields.

For applying the three-anchor lemma if a≥3, choose a generic projection that places an optional 026 last (its own dot product with itself exceeds its product with every shorter field). Three different 018s are noncollinear on their sphere. In the only remaining case, two 018s f,g and a 026 h, the difference f−g has squared cost 16,20,22 by the proven true rooted 018 products 10,8,7 (the common-slot dot nine case is impossible). It is a signed-unit difference. If h were collinear with f,g, the line parameter in steps of f−g is an integer because one coordinate changes by 1. For three distinct unit-vector points in the coordinate cube, this requires three consecutive parameters and the middle point zero on all the changing coordinates, the two endpoints having the same norm. The two equal-norm 018s must then be the endpoints, contradicting the unit (not even) difference. Thus the first triple is noncollinear. Each later ordered anchor adds a new extremum to the ≥2n union.

## Cost-resolved collisions are even more restricted

For a true 2m-anchor f and same-slot 337 b put D_f(b)=m−1+f·b, as in 49f09a31. This is nonnegative by the true near signatures: shared +1 at p, near neighbors contribute zero, at most m−1 far positives of f can face negative b and at most the single far positive b can face negative f. The mixed field has cost 4m+18−2D_f(b). If two keys agree, f−g=b−c, with f cost 2m and g cost 2l, r=||f−g||²/2. Thus
```
D_f(b)−D_f(c)=2m−f·g=m−l+r .
```
In an all-018 anchor pool, an occurrence with D≤7 cannot coincide with any key from another anchor, even at a different b in its component. At D=8 or 9 only j10 (actual 016 physical difference) can cause equality; at D=10 also j8, at D≥11 also j7. The D≤7 tickets are high-cost, not low-cost: for 018 their cost is 54−2D≥40. When the optional 026 is included, the unconditional neutral minimum r≥7 gives for an 018 versus 026 equality D018≥3 and D026≥11; for an 016 versus 026 equality D016≥2 and D026≥12. These thresholds are not claimed to be sufficient. All inequalities are about the physical key union, not optimized yet against a sufficient global shelf upper bound.
