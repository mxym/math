# True far full triangles are disjoint and have limited reuse at a positive-grid triangle

Zhang, Yongxian

Let F be any triangle in an SRG(99,14,1,2), k its number of far full triangles (six-grid triangles disjoint from F and with no edge to it), and e the number of matched pairs among these k. Then
```
the k full triangles are vertex-disjoint;     k+e≤16;
g(F)=1 implies k≤4;      g(F)≥2 implies k≤2.
```
In particular, with n full triangles and N_j triangles on j grids,
```
20n ≤16 N_0+4 N_1+2 N_2+2 N_3 .
```
There is no hypothesis on rank. This is a whole-graph restriction, not a complete contradiction.

Use the [full-triangle local geometry and matching-component theorem](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c) and the [far homogeneous-prism bound](https://github.com/mxym/math/commit/2ed26f06aa13e0aee412297ae442d2d998ee7f66). For any full C its 60 far points split into exactly 20 disjoint far triangles; a disjoint triangle never has just two cross edges to C. Its near neighbourhood is six disjoint prisms, and its matched triangles are precisely their twelve rows. The full-to-full matching graph consists of isolated vertices, pairs and triplets. Two full matched triangles have just one common matched neighbour, the third parallel triangle in their grid. A triangle matched to two full triangles necessarily has them in the same prism component and these two fulls are themselves matched.

First two full triangles C,D through a common point v have **no common far triangle**. Write these as directions a,b of the seven pairs about v. The points far from C are exactly the fifteen four-site tiles whose labels avoid a. Among them the points near D are precisely the five tiles B_bj with j≠a,b, twenty points. A far triangle of C is disjoint from D and may not have two cross edges to full D. Nor can it have three, since every prism row matched to D contains one of v's neighbours (in R_j) and hence is not wholly far from C. Thus each of C's twenty far triangles contains at most one of these twenty near-D points, and the partition of far sites forces exactly one in each. This proves the first assertion.

For v_E=7P1_E, P=(3I−A+J/9)/7, all triangle fields have squared norm 28, with inner products 7 on far triangles, −14 on matched triangles, zero on intersecting triangles. Two distinct full triangles are never far and have no two-edge contacts, so their products are zero except for matched pairs. The actual squared norm of 4v_F−Σ_{C far full} v_C is 28(16−k−e) and cannot be negative.

Now fix one of F's prisms (if it has any); write its two row triangles A,B. A far full C must be matched to exactly one of A and B. F together with this component forms a genuine nine-point grid X, with 1+3·1_X−A1_X=0. Every vertex outside X therefore sees precisely one site of X; being far from F, each C-site sees one in the six-component. These three chosen sites are distinct by the cap of each C-edge. They cannot split 2+1 between the rows as full C has no two-edge contacts, so one row is matched. Consequently k≤4 if there is one grid (each row has at most two full matched neighbours).

If F has at least two prisms, give each far full C its binary choices of rows. Two fulls in different matching components must choose opposite rows in every prism, since choosing the same row forces them to be matched. Two in the same component can choose the same row in at most one prism since they are matched and have just one common matched neighbour. Nor can three members of one component all be far from F: three matched full triangles are the three parallel lines of a true grid, with their centered fields summing to zero, incompatible with inner product +7 each against v_F. Now three far fulls in three components cannot be pairwise complementary even on one prism. If instead two are in one component and a third in another, the first two must agree everywhere to be complementary to the third, contradicting the one-agreement limit on at least two prisms. This proves k≤2.

Finally each full C has twenty far triangles, each with g(F)≤3 by the cited homogeneous-prism theorem. Summing these upper bounds on k gives the displayed global count. For example, for D=N_3+2N_2+3N_1+4N_0 one obtains 8N_0≥20n−2D+2N_1+2N_2; the right-hand side need not be positive unconditionally. Reproduce the finite portion with `python3 -I -B verify.py`.
