# A forty-site, five-regular spectral test at every square under rank 38

Zhang, Yongxian · 2026-12-20

Assume a putative SRG(99,14,1,2) has mod-seven Seidel rank 38. The associated mark Gram over F7 is G=3I−A+4J, of rank 38 and square nonzero discriminant (it is a unit multiple of the conventional Seidel form). Every 4-cycle gives the following test; it is not restricted to a symmetric graph, a Fano triangle or a six-prism root. The necessary tests here do not exclude either of the two selected square types.

**How many anchors?** Write the square vertices v_0,v_1,v_2,v_3 cyclically; subscripts are mod 4. All four are distinct, the diagonals are nonedges (an adjacent diagonal would have two common neighbours). Let h_i be the unique common neighbour of v_i,v_{i+1}. The four hats are distinct, and no hat sees the other two corners. Two consecutive hats are nonadjacent: they belong to the matching N(v_{i+1}), in which they have existing different mates. Let k∈{0,1,2} count the edges h_i h_{i+2} between opposite hats. At any square its two opposite-side pairs specify two pairs of disjoint triangles, joined by 2 or 3 edges according as the associated hats are nonadjacent or adjacent. Conversely a pair of disjoint triangles with exactly two cross edges has independent matching endpoints on each side and determines its unique square; a third cross edge could only join the two omitted vertices. Thus, writing n for the number of such unordered two-crossing triangle pairs,
```
sum_squares (2-k) = n.
```
In particular at least ceil(n/2) squares have k≤1. The [established n≥1626 bound](https://github.com/mxym/math/commit/0c3fdd8399b9980e185742a025eb6213f7a38f38) gives at least 813 (already n≥1614 implies 807). There are 2079 squares in total (each of the 99 vertices has 84 nonneighbours, hence 84 incident squares; divide by 4). This anchor is independent of the four earlier 15-site marked clean pentagons: no corner or missing adjacency of a pentagon is being assumed.

**The full 48-site boundary.** X_i consists of the vertices adjacent to v_i alone among the four corners. Each corner has two neighbouring corners, two incident hats and ten distinct other (singleton) neighbours. The only common neighbours of opposite corners are the other two corners, and adjacent corners have only their own hat, so these X_i are disjoint. Each X_i induces 5K2. All other 51 sites are nonadjacent to the four corners. Write e_i=[h_i~h_{i+2}]. A hat h_i has no adjacency to X_i or X_{i+1} (its N(v_i) mate is already v_{i+1}, and conversely). In *each* of X_{i+2},X_{i+3} it has exactly 1−e_i neighbours: counting common neighbours with the corresponding remote corner accounts for one root corner and the opposite hat if linked. Write u_i∈{0,1}^40 for the incidence of this hat in the four X groups; if e_i=1 this vector is zero; otherwise it has two ones, one in either indicated group. Different hats may share a singleton when not otherwise ruled out: do not silently force them distinct.

For x∈X_i, the degree into X_{i+1} is 1−[x~h_{i+1}] and into X_{i−1} it is 1−[x~h_{i+2}]. Into X_{i+2} it is 2−[x~h_{i+1}]−[x~h_{i+2}]. These are just the common-neighbour count with the respective other corners, subtracting previously counted corners/hats. Hence adjacent groups are a perfect matching or a matching of size 9, and opposite groups a bipartite graph with 20−(2−k)=18+k edges and at most two missing degrees from 2-regular.

**Repair for analysis only.** Let H be the actual 40×40 singleton adjacency and d=2−k. For each of the d unlinked opposite hat pairs {i,j}, add the symmetric matrix u_i u_jᵀ+u_j u_iᵀ to H, obtaining H*. This adds a K2,2 across the two disjoint two-element supports. Multiplicity is allowed on a pre-existing opposite-group edge. It changes no within-group edges. The above degree identities show H* has degree five everywhere, exactly one neighbour (counting multiplicity) in each adjacent group, two in the opposite group, plus its one within-group mate. The four-group constant space W over F7 is nondegenerate (each group size 10 is a unit), H*|W has matrix I+C4+2P_opp with eigenvalues 5,1,−1,−1, none 3 modulo 7. Its orthogonal complement Z is the 36-dimensional subspace of vectors whose sum in each group is zero.

**Eliminate the eight marked vertices.** The four corner marks add no rank to the four hats and 40 singleton marks: the full identity GA=−4G gives (4I+C4) times the four corner marks as the negatives of their incident hats and the four sums over X_i. Its determinant is a 7-adic unit (eigenvalues 6,4,4,2). Conversely these equations express the group sums using the eight corner/hat marks. Therefore the 48 marks are spanned by those eight marked vectors and Z, forty-four coefficient dimensions in all.

Order the 8-core as four corners then four hats, with a present opposite-hat edge chosen as {0,2} if k=1. Its 8×8 Gram is
```
G8=3I-A8+4J,     r=rank_F7(G8)=6+k.
```
The first r rows/columns are a principal basis, determinant 4,4,2 for k=0,1,2. The missing-pair radicals, listed only when that pair is absent, have corner/hat coefficients
```
pair 0,2 : ( 2, 2,-2,-2 ; -1, 0, 1, 0)
pair 1,3 : (-2, 2, 2,-2 ;  0,-1, 0, 1).
```
Their pairing with z∈Z is, up to sign, (u_i−u_j)ᵀz. These d functionals on Z are independent. Global independence does not depend on whether flags coincide: modulo group constants a linear relation among the two flag differences would be zero on unflagged coordinates in each group (there are at least eight), hence be an actual linear relation of 40-vectors. For d=2, the totals of u_0−u_2 by groups are (−1,−1,1,1), and those of u_1−u_3 are (1,−1,−1,1), linearly independent modulo seven. For d=1 the same observation gives a nonzero vector. Put
```
Z0 = {z in Z : u_iᵀz=u_jᵀz for every unlinked opposite pair};
dim Z0=36−d,     t_ij(z)=u_iᵀz=u_jᵀz on Z0.
```
For z∈Z0 its pairing with the old eight marks is zero on corners, and −t_ij on both hats of each missing pair. Subtracting its projection to the nonsingular r-coordinate basis makes it orthogonal to the entire core. The Gram on Z0 after this projection is
```
Q(z,w) = zᵀ(3I−H*)w + t(z)ᵀ E_k t(w),
E_0 = [[1,2],[2,1]],     E_1 = [[4]],    E_2 empty.
```
Here missing pairs are in order (0,2),(1,3). Indeed before projection the repair term is +2Σt(z)t(w). If L is the matrix whose columns are the indicator vectors of the two hats of each missing pair, and B the r-coordinate principal basis, the projected-away correction is L_Bᵀ(G8_BB)^{-1}L_B, equal to [[1,5],[5,1]], [5], or empty. These are tiny computations over F7, not spectral estimates.

The eight-mark core has d radical vectors, and independent pairings with Z realize their d dual partners. Standard block elimination of the nonsingular principal part, followed by these d hyperbolic pairs, gives
```
rank G_48 = r + 2d + rank(Q|Z0) = 10−k + rank(Q|Z0).
```
For clarity, after the first elimination and choosing Z=Y⊕Z0 with the radicals pairing into Y by an invertible d×d matrix, the remaining block order is radicals | Y | Z0 with zero radical self-block and zero radical-to-Z0 block. Eliminating radicals+Y does not change the Z0 Gram, since the Y,Y block in the inverse of the first 2d block is zero. This argument concerns the coefficient Gram rank and does not require every radical of the whole 48-mark system to vanish globally.

**Rank-38 tests.** On every such square, Q on dimension 34+k must have radical dimension at least six (rank≤28+k). If the 48 marks attain rank 38, their nondegenerate quotient must have the ambient square discriminant, furnishing a further necessary check once Q is known. Even ignoring where the exceptional hats attach, H* on the 40 singleton sites must satisfy
```
dim ker_F7(3I−H*) ≥ 6−2d = 2+2k.
```
Indeed restriction of a symmetric form from Z to a codimension-d Z0 raises its nullity by at most d; adding the d×d correction raises it by at most d more. The four group constants cannot contribute to the eigenvalue 3. All statements above are necessary for a real graph, not sufficient. No assertion here excludes an entire four-cycle type or proves that 38 is impossible.


The [standard-library replay](2026-12-20-rank38-universal-four-cycle-shell.py) compares the direct 48-site Gram with the reduced form on nine constructed inputs. These inputs control the rank and square-class identities only; they are not claimed to satisfy every physical SRG constraint.


## Physical comparison inputs

Two [explicit partial 48-site inputs](2026-12-20-rank38-universal-four-cycle-physical-controls.json) (one for k=0, one for k=1) satisfy the known degree and common-neighbour upper bounds, all four corners' exact two-step requirements, and both exact real PSD tests, with ranks 44/44. Their repaired adjacency 3-kernel dimensions modulo seven are respectively 0 and 1, below the required 2 and 4; direct full 48-site finite ranks are 44 in both. Thus these are exact obstructions beyond the listed physical and real checks, not claims of an advantage over direct full mod-seven elimination. The [standard-library checker](2026-12-20-rank38-universal-four-cycle-physical-check.py) verifies the comparison from the stored adjacency. Neither example is a real 99-graph or proves an entire anchor type impossible.
