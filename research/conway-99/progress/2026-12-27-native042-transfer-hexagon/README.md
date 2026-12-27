# No hexagon in the physical 042 transfer graph

Zhang, Yongxian · 2026-12-27

At every rank, the physical 042 transfer graph has **no six-cycle**. By the [no-Petersen and girth-six theorem](../2026-12-27-native042-transfer-no-petersen/) it therefore has girth at least seven. In particular a cubic component needs at least 22 distinct lines, since the disjoint breadth-first levels through depth three contain 1+3+6+12 vertices. We do not exclude every transfer component or an entire rank here.

Use the centered triangle image E_T=(3I−A)1_T+1/3 and let triangle letters denote the images. Their identities, dot-product normalization (squared norm 28, 7 for an anticomplete pair and −14 for prism mates) and the physical four-triangle square associated to a transfer edge are as in the [five-cycle argument](../2026-12-27-native042-transfer-pentagon/). Suppose there is a six-cycle. All its vertices have degree three, i.e. three true representations. Adjacent axes are perpendicular; axes with one intervening vertex have inner product of absolute value 21 (the middle vertex’s three neighbors form an A2 triple, the three differences between its three like-shore triangle images).

### No signed subwalk closes

Split the six axes into two parity triples e_1,e_2,e_3 and o_1,o_2,o_3, indexing so e_i and o_i are **opposite** around the hexagon. In either parity triple the three mutual dot products have absolute value 21. If their sign product were negative, after signing the axes one would be the sum/difference of the other two (the 3×3 Gram divided by 21 is singular; its null vector has coefficients ±1). At the middle cycle vertex between that other pair the third neighbor is exactly their sum-or-difference line of squared norm 42. Hence this neighbor would be the opposite vertex, producing a chord and a forbidden four-cycle. We may therefore orient each parity triple so all off-diagonal entries are +21.

In units of 7 the Gram has two diagonal blocks 3(I+J) and a diagonal cross block with entries c_i. These are integers: each direction is a difference of two actual triangle images, whose pairwise inner products are multiples of seven. Also |c_i|≤4. The part of o_i orthogonal to the other two odd directions has squared norm 4 in these units, by projecting with their Gram [[6,3],[3,6]]; e_i already lies in their orthogonal complement and has squared norm 6. Therefore |c_i|≤√24<5.

In fact no nonzero linear dependence with all coefficients in {−1,0,1} is possible on the six axes. Write its coefficients u_i,v_i and sums U,V. Scalar products with each parity triple give
```
 3(u_i+U)+c_i v_i=0,     c_i u_i+3(v_i+V)=0     (i=1,2,3).
```
The tiny exhaustive integer check below (equivalently list 27² possible coefficient pairs, allowing each c_i any integer from −4 through 4) leaves only U=V=0 with the **same two positions** nonzero in both triples. Each pair of nonzero coefficients has opposite signs. Thus the difference line of two even axes would equal the difference line of the two corresponding odd axes. Since the axes within each parity triple have been oriented with +21 inner products, each difference line is the third neighbor at the middle vertex between its respective pair. These two middle vertices are themselves **opposite** around the cycle (they have the remaining index). Their common third neighbor cannot be one of the cycle vertices by the previously proved girth bound, and would form a five-cycle together with a three-edge arc between the opposite vertices. This contradiction proves signed-subwalk independence. The integer test is only a necessary equation check and never treats an indefinite Gram as realizable.

### The physical corners force two shared prism mates

As in the five-cycle argument, the consecutive transfer squares at each h_i use two different pairs of its three representation edges, and share one physical representation edge. In the square for h_i,h_(i+1), the shared edges at those two vertices meet at a physical triangle T_i. Along the ith shared representation edge the difference T_i−T_(i−1) belongs to {0,+h_i,−h_i}. Their cyclic sum vanishes; the preceding signed-subwalk independence forces all T_i to equal a single actual triangle T.

Orient the cycle axes now as h_i=T−U_i, with U_i the other endpoint of the shared edge. In every square the remaining physical corner is V_i=U_i+U_(i+1)−T = T−h_i−h_(i+1). All six V_i are distinct: equality from adjacent squares repeats an axis; equality from nonconsecutive squares is a forbidden signed dependence, invariant under the newly selected orientations. The U_i are likewise distinct. We have T·h_i=21, and all cycle-distance-two products h_i·h_j equal +21: the other sign would give U_i·U_j=−35, which is impossible for norm-28 vectors.

For each i, direct pairing now gives
```
 U_i·V_(i+1)=U_i·V_(i+4)=−14,
 U_(i+3)·V_(i+1)=U_(i+3)·V_(i+4)=−14 .
```
For example U_i·V_(i+1)=28−3·21+h_i·h_(i+1)+h_i·h_(i+2)=−14. Thus the two different triangles U_i,U_(i+3) have **two distinct common prism partners**. The [all-rank common-prism-mate theorem](../2026-12-20-common-prism-mates.md) permits that only for disjoint anticomplete triangles: intersecting triangles have no common mate, and disjoint pairs with 1, 2, 3 crossing edges have at most 1, 0, 1 respectively. It follows U_i·U_(i+3)=7, hence h_i·h_(i+3)=21 for all i.

Finally h_i+h_(i+1) and h_(i+3)+h_(i+4) have all four cross dot products 21. Consequently V_i·V_(i+3)=28−4·21+4·21=28. Both vectors have squared norm 28, so they coincide, contrary to their established distinctness. This rules out the entire hexagon without a cycle-label search in the host graph.

Reproduce the coefficient and physical Gram calculations with `python -IB verify.py` (standard library only).
