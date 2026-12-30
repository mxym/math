# Across all native two-pin pencils, product-two type-three triangles are line-disjoint

Zhang, Yongxian

Assume the [fixed native C, J=1 two-pin pencil](https://github.com/mxym/math/commit/37d0a9c85d3a28bb1ee2d05fae81dbabfc524400). In particular the available distinct signed 018 products have absolute value 0,1,2,3,4,7, there is no genuine 024 or 226, the positive and negative traces on C have the same size t≤3, and an exterior vertex has exactly four neighbors on C. We strengthen the [single-pencil matching and three-source identity](https://github.com/mxym/math/commit/e0dc393c4998c0017fd2c9e2e18f5cdfc4dc7349). Its triangles, obtained from two type-three sources oriented positively at a C-pair and having signed product 2, are **vertex-disjoint on the unoriented 018 lines, even when their pencils differ**. In particular there are at most ⌊n3/3⌋ such triangles, and at most 3⌊n3/3⌋ actual pair marks across the 231 pencils rather than 3n3. This does not exclude a single triangle, a different product-two type or J=1 itself.

Suppose two triangles use the same line. Choose the same sign of f in both, with C triples P and M of signs plus and minus. By the three-source formula and its cyclic symmetry, each triangle admits the following description:
~~~
                C plus               C minus
f               P                    M
g_i             P−r_i +s_i           W_i +r_i
h_i             M−s_i +r_i           W_i +s_i
f−g_i+h_i = d_(r_i)−d_(s_i).
~~~
Here r_i∈P and s_i∈M; W_i is a pair outside P∪M. The common positive key for f,g_i is P−r_i, and for −f,h_i it is M−s_i. Each such key of f has at most one partner by the previous matching theorem and the determined third field. Consequently different triangles have both r_i distinct and s_i distinct. The auxiliary lines of different triangles are also distinct: their C positive triples are different even up to reversal, as read from this table. All products below are between different lines.

Put a=g_0·g_1. For i≠j, g_i·f=2, g_i(r_j)=1, g_i(s_j)=0, so the signed cross product g_i·h_j=a+5 (use d_x·g_i=7g_i(x)). The C traces of these two fields have exactly two common positives r_j,s_i and no opposite contacts. There are at least two further agreements at the two common neighbors of their common positive pair. No exterior opposition is possible: each exterior negative of either type-three field sees at least one of these two anchors (it sees two of that field's three positives), and each of the other field's exterior positives is blind to both. Therefore a+5 is 4 or 7.

The value 4 gives a=−1. The neutral difference g_0−g_1 is −2 at r_0 and +2 at r_1, both on the coclique C. Correct by d_(r_0)−d_(r_1). The squared norm is 38+42−56=24. The entire neutral 024 shell is empty here: a double shifted by the corresponding signed station gives charge ±1 norm ≤24+23−28=19 below 21, and the unit case is absent by hypothesis.

Thus a=2, and the same correction gives a genuine 018, since its norm is 32+42−56=18 and a double corrects below the charge-one minimum. Its C positive trace consists of r_0,s_0 and W_1 minus W_0; hence has size 4−|W_0∩W_1|≤3. If the W pairs were identical, g_0 and h_1 would also share their two C negatives W_0; both common neighbors of W_0 are positive in both fields. Together with the two common C positives and their two common neighbors and the two C negatives, at least eight agreements, no opposition. This contradicts their product 7. Thus the W's intersect exactly once.

Relabel P=012, M=345, (r_i,s_i)=(0,3),(1,4), W_0=67, W_1=78. Every exterior vertex x has a subset B of at most four of these nine named neighbors, all options included in verify.py. For a type-three field with named C triples p,q, the exterior value is +1 precisely when x sees two of q, and −1 precisely when it sees two of p: its six exterior vertices of either sign are precisely the distinct pair caps of the opposite triple. Hence |B∩(p∪q)|≤2 (no cap can touch the same signed shore as itself); the field value is zero in all other cases. Retain the two displayed triangle identities at x. Of all subsets of size at most four, 55 survive these necessary conditions; the only one where g_0(x)g_1(x)=1 is {6,7,8}. Consequently the exterior dot is at most the number of common neighbors of vertices 6,7,8, at most one: two distinct such neighbors would share three neighbors in a graph with λ=1 and μ=2. But the C product of g_0 and g_1 is zero, so the exterior product must be 2. Contradiction.

Finally each triangle has exactly three marks: the positive pair of f,g_i, of −f,h_i, and of −g_i,−h_i. Each signed pair of these lines has just the indicated shared C pair in the appropriate orientation; reversing both only leaves the single common same-sign pair counted where its orientation is positive, as in the preceding source theorem. No claim of a global matching is made for mixed type-2/type-3 pairs.

Run `python3 -IB verify.py` (standard library only).
