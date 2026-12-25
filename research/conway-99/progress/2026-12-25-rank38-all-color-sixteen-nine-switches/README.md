# 16 cross-long groups have at most nine switches in all four rank-38 entries

Zhang, Yongxian

Fix any nonedge P and any subfamily of genuine co-positive 337 sources in a putative rank-38 Conway graph. Source pairs of exchange radius at most 18 are short; all other pairs are long, with radius 19..25. Among sixteen mutually cross-long groups **at most nine groups switch** (have two or more physical members). No color, positive-pair or hat-pattern restrictions are made. In particular no assumption that genuine 121, 018 or 026 is absent is carried over from the earlier scoped theorem.

Write B for all genuine 337 fields and N for the sum over physical positive root pairs of the numbers of unordered short pairs. Let K29 count the roots whose *entire* short graph is fourteen disjoint edges plus one isolated vertex, K30 those whose graph is fifteen disjoint edges. Then
~~~
             11 N ≥ 14 B − 1,060,290 ,
       3 N + K29 + 2 K30 ≥ 4 B − 303,534 .
~~~
K29/K30 count real roots, not matching embeddings. No tightened term assumes either exceptional fiber exists. In the second line every other fiber satisfies the inequality without any radius-seven correction, even if it has many actual Fanos.

## Conditional faces and a real Fano obstruction

Assume ten switches, fixing other group representatives if necessary. The [mixed-hat mean theorem](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) gives v=4 mean W+Σr_j≤212 for the sixteen-group choice cube, even with genuine 026, while all transversals have W≥28. For two switches with specified physical radii r,s and with the other eight choices fixed, 4 mean W is the sum at the four corners of their square. For one switch the same normalized expression is twice the sum at its two ends. Average the following valid bounds over all other choices:

| Actual radius/radii | Minimum lower bound on 4 mean W |
|---|---:|
| 7; 8; 9 individually | 136; 124; 126 |
| 7+7, 7+8, 7+9 | at least 143 each |
| 8+8, 8+9, 9+9 | 134; 133; 135 |

The last three bounds and the single costs are exact minima of the relaxed digit search, not assertions that a physical minimizer exists. For a 7+7 face, the mixed second corner difference is minus the real inner product of the two Fano switch differences. All these inter-group pair weights lie in 0..6, so the mixed difference has absolute value at most 12. The two norm-14 Fanos therefore cannot coincide up to sign. By the [all-rank Fano pair theorem and transfers](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415), including the [full orthogonal-pair exclusion](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394), distinct Fano lines have absolute real product in {1,2,4}. This physical veto is applied only when **both true specified radii are seven**, never when a radius fourteen might merely have the same congruence. No Fano restriction is applied to a 7+8 or 7+9 face.

To verify the table it suffices to consider a face whose minimum corner W0≤35: if it is ≥36 the normalized price is ≥144. For native orthogonal number k≤3 the 16-label weight floor is T_3(16)=35. Equality forces the zero graph to be complete tripartite and all nonzero weights to be one; the block Gram I+J on 5,5,6 has rank 15 over F7, not at most six. The [existing digit helpers](https://github.com/mxym/math/commit/5df4f8c35bc3189956e6075b4cefde40387d2775) exhaust eighteen four-anchor boxes in 5,070 nodes, 24 five-anchor boxes in 2,315 nodes. With six orthogonal anchors there is at most one outsider. Generating the signed multiplicities and optional outsider gives 26 charts at ceiling 35.

For each chart take all distributions of one or two moving endpoints up to frame symmetry. Each possible alternate is an actual-weight-compatible native label of square four, with specified exchange radius 7,8 or 9; disallow seven between *equal oriented residues* only, since original square-14 is absent at rank 38. Test that the one-flip transversal stays between the chosen minimum corner and 46 (the physical sixteen-source maximum); not testing further restrictions only enlarges the relaxation. Charge the sum of all four corner weights **without adding the radii**; the radii will be charged separately once on the full cube. The integer solver exhausts normalized weights up to 142. The one-switch case had 101 symmetric patterns, 35 retained, 818 branch nodes; the two-switch case 279 patterns, 48 retained, 1,712 branch nodes. The table above lists all surviving pair categories; in particular not a single 7+7/8/9 square remains at weight ≤142.

If any of the ten switches has radius seven and a second one has radius at most nine, then v≥143+70=213. If the seven is the unique cheap switch, v≥136+7+9·10=233. Without seven, two cheap switches force v≥133+80=213; a unique cheap switch forces at least 124+8+90=222. If there is no cheap switch, then v≥4·28+100=212 and equality is necessary. Every radius would be ten and every transversal would have W=28. Such a transversal has six wholly oriented axes, multiplicities 2,2,3,3,3,3, by the original chart. A radius ten flip between two W=28 corners must stay inside the same frame: removal of one entry leaves every line in place, and the two resulting charts have the same axes. Its native pair weight is (10−19) mod 7=5, so it reverses a line with at least one surviving same-sign entry. The flipped chart is not wholly oriented, a contradiction. Thus no ten switches of arbitrary radii exist.

## Graph-scale accounting

For a short graph on m vertices first remove vertices of degree at least two until only isolated vertices and edges remain. If the resulting matching has k edges and t components, it has t+k vertices and the components are mutually cross-long groups. The [whole rank-38 seventeen-group result](https://github.com/mxym/math/commit/8ced405a16f4e97e47d51b5e2bec3d50a3cad8d6) and the prior eighteen-group result give t≤18, k≤1/4/9 for t=18/17/16 respectively. At smaller t simply use k≤t. These bounds imply 14t+3k≤255, hence 11k≥14(t+k)−255. Restoring a removed vertex adds at least two edges and one vertex and cannot hurt this row. Summing over all 4,158 root pairs gives the first assertion.

For the second row we need 4t+k≤73. The only possible matching exceptions are t=15,k=14 or 15, with respective deficits one and two. Restoring even one earlier removed vertex increases 3N−4m by at least two. Consequently *only graphs that were themselves exceptional entire matchings* can need a correction. Sum the corresponding local row over the root pairs to obtain the second assertion. Thresholds in a specific seven-color face may be stronger; this proof does not transfer its special count limits to a different face. Neither physical graph-scale inequality alone settles an entry.

### Independent replay

With Python 3 and a C++17 compiler:
~~~
python3 -I -B verify.py PATH_TO_fourth-short-circle/verify.py PATH_TO_full-fiber-price/verify.py PATH_TO_broad-component-prices
~~~
The source recomputes all charts and face costs, tests every multiset of actual radii grouped as 7/8/9/≥10, and verifies the graph-theoretic prices at every matching endpoint.
