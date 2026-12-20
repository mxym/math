# Two distinct genuine A2 components share at most ten sites

Research: Zhang, Yongxian.

Under rank 38 of the original F7 Seidel matrix assume two orthogonal A2 root components. Use the signed decomposition into three disjoint seven-site blocks per component and the eight remaining labelled 21-site form types cited in [TWELVE.md](TWELVE.md). The previous papers exclude union intersections ≥12. We now exclude 11.

If n is the joint support size, let t_ij be the support intersection of the two roots omitting blocks i,j, and d_ij=(6−t_ij)/2. Those are nonnegative integers ≤3 by the earlier orthogonal-root packing lemma. Each shared site enters four t's, so Σd=27−2n. For row sum r_i and column sum c_j of d, the number of sites identified between these two blocks equals n−12+r_i+c_j−2d_ij; each row and column of that count table is between 0 and 7. For n=11 the up-to-row/column-permutation-and-transpose inventory gives twelve canonical d tables. For every block cell, distribute its multiplicity into the four actual sign pairs with nonnegative counts. For each omitted i,j require orthogonality (signed product over its four cells sums to zero); if t=6 keep only the established (1,1,2,2) sign-intersection inventory, equivalently abs(signed first margin)+abs(signed second margin)=2. The code restores both orders of the 8×8 form types and all 6×6 row/column labels for each shape, so the quotient discards no relative labellings.

For each allowed profile build an injection on the n sites of the first form and an injection on the n sites of the second; require the induced adjacencies agree on all pairs. Repeated identical label pairs are ordered by the first-form site number only to delete redundant permutations. On a full identification include the union of the two forced edge sets, with every other edge unspecified. Even allowing all omitted edges, any forced adjacent pair can have at most one forced common neighbor; any other distinct pair at most two. All 248 labelled maps completing the induced-graph check across the twelve shapes violate this last upper bound (3,721,491,854 visited recursion nodes before the cap, no depth or node limits). This is exactly the already published general `double14_cross_joint.cpp` algorithm with n=11; the reflection lemma is **not** used. The exclusion proves at most 10 shared sites, not realizability at that value.

Run in the previous packet directory, with `double14-A2forms.tsv`, `double14_graph_overlap_shapes.py` and `double14_cross_joint.cpp`:
```
c++ -O3 -std=c++17 double14_cross_joint.cpp -o cross
python3 double14_graph_overlap_shapes.py 11 | while read row; do ./cross $row 11; done
```
ELEVEN.tsv fields: shape index; nine d entries (row-major); number of sign profiles; total nodes over all 64 ordered pairs; number of full induced identifications before the forced-neighbor test. All 64 outcomes for every shape reject.