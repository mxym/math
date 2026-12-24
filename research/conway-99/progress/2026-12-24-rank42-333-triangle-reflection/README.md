# How many equitable 33-sets can contain one triangle?

Zhang, Yongxian

Work throughout on the [rank-42 three-type face](https://github.com/mxym/math/commit/6ad3a9280a5985dbae804b68117bade9b9cf786c): the selected unit support is contained in `{026,228,230}`, with the consequent **raw** absences 016,018,020,024,121,125,127,226,337 and the universal 224 exclusion. A true positive 333 is the negative indicator of an equitable 33-set: it induces disjoint cycles, and every exterior vertex sees six members. There need not be a Fano. Write N for the total number of these 33-sets, τ(T) for the number of triangle components of T, and P for the number of unordered triangular prisms in the whole graph.

For each graph triangle C let c be the number of connected components of the induced cubic on the 36 exterior neighbors of C. The number of actual 333s through C is even and **at most 2(7+c) ≤ 26**. In addition
```
 Σ_{T containing C} (τ(T)−1) ≤ 32−p_C,
 Σ_T binom(τ(T),2) ≤ 3696−P,
 4 Σ_T τ(T) ≤ 10N+3696−P,
```
where p_C counts prisms with C as one side. In particular the average number of triangle components is at most 4.743 for N≥412, or 4.264 for N≥524 (the single-Fano lower bound). This does not impose a lower bound on any individual τ(T). These are necessary constraints, not nonexistence.

## Reflection and its exact Gram

Let C be a triangle, L its 36 immediate exterior neighbors, and R the 60 remaining points. Each L point sees exactly one C point. The integral charge-three field D = ∑_{x∈C}(3e_x−1_{N(x)}) is 1_C−1_L. For t=−1_T through C, T=C∪D₀ with D₀⊂R of size 30. The field u=−D−t−1 has charge −3−3+9=3 and exactly the coordinates −1 on C∪(R minus D₀) and zero elsewhere. It is thus another actual 333, in the same native lattice, and applying this map twice gives t. There is no fixed member.

Choose one mark in each complementary pair and put v=(1_{D₀}−1_{R minus D₀})/2, extended by zero off R. This is half the difference of two 33-set indicators; it has sum zero, lies in the real −4 eigenspace, and has norm squared 15. For two representatives from different pairs with intersection j, the other intersection obtained by reversing one pair is 36−j. Both must belong to the [333 distance spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd), and both contain the full triangle. The [common-cycle certificate](https://github.com/mxym/math/commit/84ae95df1f2434d7fe2a0ece84136174943a9ad2) therefore restricts j to 16,17,18,19,20. The two v's have product j−18.

The same distance-spectrum source gives eight signed labels of norm 5 in the anisotropic plane over F₇, and j ≡ 3a·b+4 mod 7. Complement partners have j=3, so (a+b)²=0 and their labels are opposite. Choose the sign in each pair so its label is one of (1,2),(1,5),(2,1),(2,6). For different pairs the dot product of v's is then given, with no choices, by the corresponding entry of
```
 B=((1,-2,-2, 0),(-2,1,0,-2),(-2,0,1,2),(0,-2,2,1)).
```
For a family of m representatives the Gram is 14I+ZBZᵗ, Z having one 1 per row. For y=Zᵗx and S=∑|y_i|, the nonzero off-diagonals of B run across the partition {1,4}|{2,3}. Consequently yᵗBy ≥S²/4−4S_left S_right ≥−3S²/4. Also S²≤m||x||². Every family of at most 14 representatives is linearly independent since 14−3m/4>0 throughout this range.

## Dimension on the actual 60 remote stations

The standard SRG projector is 7P₋=3I−A+J/9; the full −4 eigenspace has dimension 44. The subspace vanishing on C∪L has dimension 44 minus the rank of its 39-station projector principal minor. Partition L into the three 12-point fibers L_i at C_i. Each fiber induces a perfect matching, and each pair of fibers is joined by a perfect matching: an L_i point has, with C_j (j≠i), C_i and exactly one other common neighbor. Compare also the public [triangle-fiber and grid argument](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/proof/). Hence each cubic component α has the same number n_α of vertices from every fiber, n_α positive even, ∑ n_α=12 and c≤6.

For clarity compute the *whole* nullity of the minor. If x belongs to its kernel, write x_i at C_i and b=(sum of its 39 coordinates)/9. The equations on L are (3I−A_L)x_L=x_i−b at y∈L_i. Summing over one cubic component gives ∑ x_i=3b. The particular solution is (x_i−b)/3 on L_i since each L point has one neighbor in each fiber. The whole homogeneous nullspace of the connected cubic Laplacian on α is constant. Thus x_L(y)=(x_i−b)/3+k_α there. The three equations on C all reduce to ∑ n_α k_α=2b; this also enforces the definition of b. We have three values x_i and c constants k_α with one independent equation, b=∑x_i/3. The minor has nullity c+2 and rank 37−c; the remote-only space has dimension d=7+c≤13. If there were more than d complementary pairs, any d+1 of their representatives would contradict the independence just proved, since d+1≤14.

## Pay for two actual triangle components only once

Two triangle components of the same T must be disjoint and anticomplete because T induces a 2-regular graph. Two distinct T cannot contain the same two triangle components: their six common vertices induce six edges, and the certificate for (l,e)=(6,6) in the [common-cycle proof](https://github.com/mxym/math/commit/84ae95df1f2434d7fe2a0ece84136174943a9ad2) uses only l and e, not connectivity.

There are 231 graph triangles since each of 693 edges has a unique triangle. For fixed C, the number of other triangles disjoint from C is 212 (=231−1−3·6). Classify them by their i=0,1,2,3 points in L, writing a_i for the populations. Each near point contributes six such triangles, so ∑i a_i=216. The 36 edges between different fibers in L all lie in triangles disjoint from C, whereas edges internal to a fiber have their unique triangle through C. Thus ∑binom(i,2)a_i=36. The i=3 triangles form prisms with C, so a₃=p_C. Elimination gives a₀=32−p_C. Charging each T through C for its other triangle components uses each of those a₀ triangles at most once. Sum over C and divide by two, observing ∑p_C=2P and 231·32/2=3696. Finally binom(t,2)≥4t−10 for every integer t proves the stated linear bound. The full curvature inequality may be stronger for a known τ distribution. The existing [published crossing-count work](https://itsdavis.com/solved-conjectures/docs/conway-99-crossings/crossings/) gives an **upper** bound on P; it must not be substituted for a lower bound here.


For the arithmetic checks run `python3 -I verify.py` (standard library only). The dimension argument is analytic and the synthetic samples are not graph constructions.
