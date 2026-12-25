# Every fifteen genuine sources at the same root pay one short pair per bad source after the third

Zhang, Yongxian

In every rank-38 case, select any fifteen distinct genuine 337s on the same nonadjacent positive root pair P, with b bad (missing one of the two common-neighbor hats). Their short graph has **N ≥ b−3** actual unordered exchange pairs of radius ≤18. No assumptions on 018, 026, a missing radius or native status. The following intermediate limits also apply to **arbitrary** short graphs:

|Number of sources|At least this many bad|At least this many actual short pairs|
|---:|---:|---:|
|11|9|5|
|12|8|4|
|13|7|3|
|14|8|5|
|15|6 / 7 / 8 / 9 / 10 / 11|3 / 4 / 5 / 6 / 7 / 8|

For any whole rooted fiber with m≥15 and b bads, uniform sampling gives **70N_P ≥ (m−1)(5b−m)**. There is also a genuinely typed sampling version. With b bad, g good at one P, sample v≤b bad and w≤g good; for any (v,w) reaching a threshold k in the table,
~~~
  v(v−1) Nbb/[b(b−1)] +  vw Nbg/(bg) + w(w−1) Ngg/[g(g−1)] ≥ k .
~~~
A term with zero numerator is zero even if its denominator vanishes. All three pair counts are physical. Combining these restrictions with an earlier full matching ledger gives separate, uncorrected, all-graph supports
~~~
        2N ≥ B+3H−120582             3N ≥ 2B+4H−195426
        4N ≥ 3B+5H−274428            5N ≥ 3B+7H−316008 .
~~~
H counts the true 026 negative-three-path partners of the bad sources. These four prices are not disjoint charges. No premise forces any particular root or whole-rank population.

## The integer native sieve and its scope

On n selected sources write L=Σ(r−19), W=Σw, where w is the residue of r−19 in {0,…,6}. Long pairs have exactly r=19+w. Any short edge is either late (12…18, contribution w−7 to L), or early (7…11, contribution w−14). An early edge requires w≥3, except radius seven with w=2 and **distinct** oriented native labels: identical labels would have a [native norm-fourteen difference](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). We allow radius seven when eligible, except when specifically charging genuine bad–bad edges, whose endpoints prohibit it. In a matching of s short pairs with e early, L=W−7(s+e). Sums are on actual pairs, never ridge/corner averages.

The attached checker reconstructs all norm-2 label charts in the six-dimensional native quadratic space using the [original exact frame generator](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869): for a maximal four-frame retain every completed coordinate list without quotienting beyond identical sorted lists; for five/six frames use the original full enumeration. Each initial direction and its multiplicity are retained. The number of charts is 585 at n=12,W≤20 and 346 at n=15,W≤34; for n=14,W≤31 it is 2745 (2168/309/268 for four/five/six). For every source chart enumerate every permitted disjoint set of early edges and every disjoint completion by late edges, also allowing eligible early residues to be used late. This is a relaxation of true binary sources, not a sufficiency assertion.

For orthogonality clique number ≤3, the zero-weight graph is K4-free, hence there are at least T_3(n) nonzero weights, the balanced three-part within-pair count. In a low-budget matching with e early edges, at least e further weight units are needed.

* n=12,s=3,L≤−22: e≤2 would give W≤13<T_3(12); e=3 costs at least T_3(12)+3=21>20.
* n=13,s=2,L≤−8: W≤20<T_3(13)=22.
* n=14,s=4,L≤−25 and eight bads: e≤3 gives W≤24<T_3(14)=26; for e=4 at least three edges are bad–bad since [eight bads need three shorts](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f). Each such early weight is ≥3, so W≥26+7>31.
* n=15, s=3,L≤−8 or s=2,L≤6: W≤34. Whenever T_3(15)+e alone does not suffice, there are strictly more than 71 zero edges by the early weight surcharge. The [Kang–Pikhurko theorem](https://matstud.org.ua/texts/2005/24_1/24_1_012_020.pdf) makes the zero graph tripartite. For each class-size triple with the base within-part cost at most W, the block Gram I+J has rank sum over nonempty sizes v of v−[v≡6 mod 7]. Each added weight unit affects at most one symmetric pair and loses at most two ranks. Checking all triples with W≤34 leaves rank >6. The two cases use exactly the same small-orthogonality proof as the published chart generation at the previous cutoff.

For n=12,13,14 the indicated matching budgets leave no table with the requisite disjoint edges. Physical upper bounds on L for 13/7 and 14/8 are respectively −8,−25 by the [four-zone price](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02). At 12/8 use the true field S−6D_P−2D_H+2·1, where S sums all twelve and H denotes the two hats. Its charge is two and norm −16−2L, at least 28, independently of the split of the eight bads. Thus L≤−22. These arguments apply when there are exactly the asserted short edges. If fewer occur, a matching has still smaller total discount; any such matching can be extended formally to the tested size by marking more disjoint late pairs among free indices (for a frozen configuration this decreases its formal L by seven per extra pair). At n=14 one only needs to test fewer edges with W≤24<T_3(14), so no assumption on the added pair's status enters the k≤3 case.

## Fifteen, seven bads: one singleton is impossible on either hat

With seven bads the four-zone L upper bound is −8 (≤−10 unless hats split 4+3); the native sweep with three matched short pairs returns only two charts, both W=33 and L=−9. In either one, the nine singleton positions outside the matching have **actual row cost** l_i=Σ_(k≠i)(r_ik−19)=4. All three short pairs have radius eight in one chart, ten in the other. Seven bads force at least one bad singleton c.

Write h for the four-source hat and j the other. The physical integral field V=−S+8D_P+3d_h+2d_j−3·1 has charge three, norm 23−2L=41, and boundary values +1 on both roots, +1 on h, −1 on j. For c we have S·c=37+14·18−4=285. If c misses h then V·c=38, and (V−c)²=2 is below the positive neutral minimum fourteen. If c misses j then V·c=31 and (V−c)²=16; but (V−c)(h)=2. Subtracting the station field d_h from this neutral field gives charge −1 of norm 16+23−28=11, below 21. Both hats are impossible. With eight or more bads the four-zone bound is already at most −23 (it decreases further); the crude W≥24 gives L≥24−3·14=−18 instead. With fewer than three actual edges when b≥7, the [preceding physical price](https://github.com/mxym/math/commit/0b66cd67426519a2ee975a05d882e6d80a022337) 2N≥m+3b−30 suffices.

## Fifteen, six bads: the last two 121s cannot coexist

For hats 3+3 the balanced integral field U=S−7D_P−2D_H+3·1 has charge zero, values +1 on P and −1 on H and norm 26−2L≥14: hence L≤6. If split imbalanced use S−7D_P−2d_h−d_j+3·1 for the larger hat h: its charge is one; combine the charge minimum 21 with the exact square on the four fixed coordinates and minimum aggregate square for the 95 others. This gives L≤0 for all imbalanced splits. In the indexed sweep all candidate matchings below the larger cutoff have L in {2,4,5,6}, so only 3+3 remains. Counts at these four L are 1,3,13,107.

For any selected source x use its actual row cost l. Since S·x=289−l and D_P·x=26, one has U·x=12−l for a good source or −2−l for a bad one. A good x satisfies (x−U)²=39−2L+2l≥33, forcing **l≥L−3**. For a bad x, x+U−D_P has charge one and norm 29−2L−2l≥21, forcing **l≤4−L**. Selecting six actual bad coordinates must satisfy both rules. In all 124 native candidates together **only one choice survives**, with W=30,L=2. The four paired endpoints are bad; the two singleton bads c,d have actual l=2 each and are physically at radius 21 on the same oriented line.

The two integral fields C=c+U−D_P and D=d+U−D_P have squared norm 21 and equal −1 at both positive roots. Their difference c−d is a signed-unit difference, as c and d have identical positive pair and only 0 or −1 elsewhere. Therefore C,D cannot have opposite signs on any coordinate and C·D≥2. But their squared difference is 2·21=42, which gives C·D=0. This eliminates the final matching. It does not use a classification of pairs of 121s or confuse original and non-native fields.

## From matchings to arbitrary graphs and all b

If a purported low-edge graph is not a matching, deleting a vertex of degree at least two removes at least two true short edges but at most one bad source. The following transitions justify the intermediate rows without assuming isolated pairs:

* 11/9 with ≤4 edges: nine bads alone require four. Thus the other two are mutually long and long to the nine, [already impossible](https://github.com/mxym/math/commit/0b66cd67426519a2ee975a05d882e6d80a022337). For ten or more bads use [six shorts per ten](https://github.com/mxym/math/commit/6b70da609a490a363bafccf9ec98bf0fa9c12728).
* 12/8 with ≤3 nonmatching edges leaves 11/≥7 with ≤1. Eight bads alone need three. At seven bads the one short must lie inside them; deleting one of its endpoints leaves a long bad six and four long goods, contrary to [at most two such good extensions](https://github.com/mxym/math/commit/8c26005efcce9df6ed6a2c1a782ce67d86c9e8f1). The case with more than eight bads also follows from 11/9 by selection.
* 13/7 with ≤2 nonmatching edges leaves 12/≥6 all long, whereas W≥12 exceeds the physical L≤9. For 14/8 with ≤4 nonmatching edges delete to 13/≥7 with ≤2; with more than eight bads use 11/9. For 15/7 with ≤3 nonmatching edges delete to 14/≥6 with ≤1, whereas W≥20 implies L≥6>3. These four-zone maxima are computed over every split.
* With exactly six bads among fifteen, two nonmatching edges leave 14/≥5 long; even thirteen long with five bads are [impossible](https://github.com/mxym/math/commit/b87a726a3fc8aec53b5f62eb712495c8f3557849). Zero or one edge would also leave fourteen long with at least five bads, by deleting a suitable endpoint.

The bound N≥b−3 is trivial through b=3. At b=4 use [no 15-long four-bad](https://github.com/mxym/math/commit/9b4ca104df1882930b1df362ccd0730d7e6147c3). At b=5 a sole short with a good endpoint leaves fourteen long with five bads. If both ends are bad, swapping between them would give two fourteen-long, four-bad sets differing only by a bad endpoint, [strictly impossible](https://github.com/mxym/math/commit/224cd1345532b08033c483a08158b0732f174848). At b=6,7 use the new arguments. At b=8 select fourteen including all eight, hence N≥5. At b=9, if N≤5 then all edges must lie among the nine since **any** selection of the nine and two of six goods needs five. Five edges on nine cannot form a matching. Delete a degree-two-or-more bad and apply 14/8. At b=10 equality N=6 would put all shorts among those ten; delete a bad of degree ≥2 to violate 11/9. At b=11, if N≤7 the ten-source bound forces every bad to have total degree at most one (delete it). That allows at most five bad–bad edges, fewer than six. For b=12,…,15 the ten-subset average Nbb≥ceil(b(b−1)/15) suffices.

## Whole-graph transfer and reproduction

For each permitted matching/isolated-vertex remainder in the [earlier actual-color chart](https://github.com/mxym/math/commit/b832945c8c8518c15ba0179085727d5a79f790c1) keep the six-bad/nine-bad and eight-bad exclusions from [the previous package](https://github.com/mxym/math/commit/0b66cd67426519a2ee975a05d882e6d80a022337). Consider every typed selection with n sources, s doubled groups. If i,j,l of the doubles are bad–bad, mixed, good–good, then s=i+j+l. Among the n−2s singleton groups maximize actual bad representatives before filling with goods. The checker drops any remainder yielding a subset with too many bads for its s short edges. The new intercept maxima in dN≥am+cb−I are I=29,47,66,76. In all four cases a+c=2d, so restoring any deleted degree-at-least-two vertex cannot lower slack. Sum over 4158 roots. These are general genuine-price consequences, not an exclusion of all candidate graphs.

Reproduce with standard Python 3:
~~~
python3 -I -B verify.py SHORT_CIRCLE/verify.py FULL_FIBER_PRICE/verify.py BROAD_COMPONENT_PRICES EIGHT_FOR_ELEVEN/anchors.py NINE_BAD_GOOD/verify.py BAD_PARTNERS/verify.py CHARGED_EIGHT/verify.py
~~~
First four predecessors: [a50b041a](https://github.com/mxym/math/commit/a50b041aa7a2253bdd49ec5bc718e6e24c953869) and its three original support paths. The three final ones, from [b832945c](https://github.com/mxym/math/commit/b832945c8c8518c15ba0179085727d5a79f790c1), [d845e985](https://github.com/mxym/math/commit/d845e985a457be92befd426165933189fe999fa9), [26b0b4ca](https://github.com/mxym/math/commit/26b0b4cab0a6bac56fec6c6816c30e611d569983), supply the whole-root enumeration; passing the first four only runs the local population proof. No commercial or numerical solvers.
