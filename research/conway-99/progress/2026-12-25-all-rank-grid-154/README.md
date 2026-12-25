# A true six-prism footprint obstruction and a 154 bound for all grids

Zhang, Yongxian

For any SRG(99,14,1,2) the number of distinct 3×3 rook grids is at most **154**, and at most **153** if even one triangle is on six grids. Equality at 154 requires **each of the 231 triangles on exactly four grids**. No rank, mark or symmetry hypothesis is made. The bounds do not assert that such a graph exists, or exclude every candidate.

Use the notation in the [full-triangle packing proof](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c). For a full (six-grid) triangle C, its near set L is six disjoint six-point triangular prisms. The remaining 60 vertices R partition into twenty actual triangles, exactly the triangles far from C. In each prism each far triangle E meets, by three cross edges, three **different** near sites. Call the prism *homogeneous* for E if those three form one whole row. The previous Bessel bound gave at most four homogeneous prisms. We exclude the entire four-homogeneous case, so **there are at most three**.

## The complete footprint on the 39 sites Y=C∪L

In each prism name its sites (label,row bit) with label 0,1,2 and row bit 0,1. Any r in R chooses just one site in each prism, with each of the three centre labels chosen exactly twice. The three r of E choose 18 distinct sites X: no site can see two members of E. Across all 18 sites, each centre label occurs six times. If four prisms are homogeneous, permute prisms and swap their rows independently so these are the first four even rows. In each other prism a three-site subset of mixed row bits either uses each label once, or uses labels in multiplicities (2,1,0). The two last prisms have aggregate label counts (2,2,2). There are exactly 60 possibilities after the first four rows are fixed. The symmetries here are only relabellings of Y, not assumed automorphisms of the full graph.

Let P=(3I−A+J/9)/7, W=63P, and v_E=7P1_E. This centered field is 1/3 plus the raw vector taking 1 on E, −1 at its exterior neighbours, zero elsewhere. Let p be its orthogonal projection on span(Pe_y : y∈Y), and w=v_E−p. Write W_Y for the actual principal block, b=W_{Y,*}1_E=3·1−9·1_X, and solve exactly W_Y z=b (any solution). Then
```
||w||² = (7/9)(36−bᵀz),      p_r = (1/9) W_{r,Y} z.
```
Indeed p=7P 1_Y z, with the coefficient vector z extended by zero; the parent norm is 28. These quantities do not depend on the choice in the kernel. For all 24 choices of a mixed multiplicity (2,1,0), the residual square is **−91/60**, impossible. On the other 36 choices it is **7/20**. Each now has one odd minority row letter after independently swapping the two last row bits. Permuting all three centre labels reduces to exactly two cases: their minority labels agree or differ.

The projector Π onto the −4 space vanishing on Y has diagonal 13/60 at each r in R: it has rank 13, vanishes on Y, and the permutations of the six prisms and their independent row swaps are transitive on the permitted single-vertex words, which determine the diagonal by the Schur formula. The rank is also directly checked as rank(W_Y)=31, subtracting from 44. Hence |w_r|²≤(13/60)(7/20).

## Every actual remote word, and the two integer contradictions

Enumerate the 5,760 six-letter words (label counts 2,2,2; six independent row bits). Let u_y be the indicator that this word chooses y∈L and h=Σ_{y∈X}u_y. The raw value d at the site is −1,0,1. A member of E has h=6. An exterior neighbour of E has h≤3: the sum of its common-neighbour counts with the three E sites is 5, and its unique neighbour in E already supplies two witnesses inside E for the other two. For each remaining column compute
```
V=20(d+1/3−p_r)
```
and retain it if the displayed diagonal bound holds. The checker verifies its integrality. No genuine vertex has been discarded: all conditions hold on the full graph. We allow any multiplicities of the columns until imposing the following genuine 688 aggregate equations on the 60 remote vertices.

* Exactly 18,39,3 have d=−1,0,1. In fact E has 36 exterior neighbours and eighteen in L, none in C. Also ΣV²=400||w||²=140 because w vanishes on Y.
* For each of the 36 sites y in L, Σu_y[d=1]=1_X(y), Σu_y=10 and Σu_yV=0; the latter is the −4 eigen-equation for w at y. Moreover Σu_y[d=−1]=6−3·1_X(y)−(A_Y1_X)_y. For this last equation write B for adjacency from Y to R, K=A_R. The SRG relation gives BK=2J−B−A_Y B; multiply by 1_E, noting that K1_E=2 on E and 1 exactly at its R-neighbours.
* For each two L sites y,z in different prisms, Σu_yu_z is 2 minus the indicator that their centre labels agree. They are nonadjacent with no L common neighbour, and have a C common neighbour exactly when labels agree.

Each of the two supplied integer price vectors has nonnegative dot product on **every** labelled retained column (3,420 or 3,600). Its dot product with the required full right hand side is respectively **−212 or −53**. No floating point or solver is needed to replay the contradiction. Thus the four-homogeneous case never occurs.

## Charging genuine geometry over all graph triangles

Write t(F) for the number of genuine three-edge-matched triangles to F. We have t(F)≥2g(F) because each grid on F contributes two distinct prism rows. For a full C the twelve matched neighbours F are its prism rows. Fix one such F. In L_F there is a whole prism on C and the parallel partner F' of F. Thus exactly t(F)−2 matched neighbours of F lie outside that prism and are far from C: any such matched neighbour lies wholly in another component of L_F. They are exactly the far triangles E picking F as a homogeneous row. Therefore
```
Σ_{F matched to C} (t(F)−2) ≤ 20·3,       Σ_{F matched to C} g(F) ≤42.
```
In addition **every far E has g(E)≤3**. Every one of its g(E) prisms must yield a whole row matched to C, because C's three vertices choose distinct sites there and C admits no triangle with exactly two cross edges. The row lies in L_C too, so gives a different homogeneous C-prism for E.

For an ordinary (non-full) triangle let δ(F)=4−g(F)≥0. For each full C with b full matched neighbours the preceding sum forces total δ≥6+2b on its ordinary matched neighbours. Use the previous disjoint closed matching-neighbourhood packing, with u isolated, v edge and w triangle components on full triangles. For an isolated component the total deficit is at least 6. For an edge the two sets of ordinary neighbours share exactly one member, their third parallel triangle, whose g≥1 implies δ≤3; thus the union deficit is at least 8+8−3=13. For a triangle component the three sets of ordinary neighbours are disjoint and pay at least 10 each. These deficits are never charged across different components. Hence with n=u+2v+3w full triangles,
```
6G ≤ 924+2n−(6u+13v+30w) = 924−4u−9v−24w.
```
This proves the bounds and equality condition. Run `python3 -I -B verify.py` next to `prices.json` (Python standard library only).
