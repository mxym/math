# At most nineteen mutual-eight nonendpoint cocliques with one Fano line

Zhang, Yongxian

In any fixed maximal extension H of a hypothetical SRG(99,14,1,2) having exactly one eligible Fano line, no twenty eligible Hoffman cocliques outside its two endpoints can meet pairwise in eight. The bound nineteen is rank-free; the hypothesis is on the Fano lines eligible in the particular H. It imposes no extra shell absences. A separate short triangle-completion property is given below. No global graph exclusion is asserted.

## Removing the two known pieces

Take Fano shores P,N and their 15-point independent blank set W. The two endpoint cocliques are W∪P,W∪N. Each other eligible coclique C avoids W and selects exactly one vertex from each of P,N; since C is independent these two vertices are nonadjacent. The label is therefore an incident point–line flag of the Fano plane: label (p,l) is allowed when the binary product p·l is zero for nonzero point and line coordinates p,l in the three-dimensional space. Actual signed Fano adjacency is the *complement* of that incidence relation. These are the physical Fano endpoint facts used in [the one-Fano projection](../2026-12-22-rank42-one-fano-rich/README.md).

Center -1_C by (2/9)·1 in the real 44-dimensional minus-four eigenspace with projector Π=(3I−A+J/9)/7. Remove the span of the W-station marks Πe_x (dimension15) and the Fano vector r (orthogonal to that span, dimension1). This leaves a 28-dimensional space, in which the residual w_C of C has norm squared16. Different nonendpoint cocliques give inner product 2 if their ordinary overlap is eight, −5 if one. Indeed the common W projection has squared norm10/9 and each C is perpendicular to r.

For a Fano station x, let p_x be its Πe_x residual in that same 28-space. Its pairing with w_C is 1/7−[x∈C]. The Fano station Gram has diagonal18/49; two different same-shore vertices have product −3/49. Two opposite-shore vertices have product 4/49 if nonadjacent, −3/49 if adjacent. To verify constants directly, the Π entries give 4/9 on the diagonal, 1/63 on nonedges, −8/63 on edges; the W projection subtracts 5/882 for every Fano pair, since Πe_x·Π1_W=5/21 and ||Π1_W||²=10. The r projection subtracts r_x r_y/14. Likewise each w_C applies the common W projection (1/3)Π1_W, and its station pairing at x∈F becomes 2/9−[x∈C]−5/63=1/7−[x∈C].

A given fixed Fano label occurs at most seven times. To see this, remove additionally the whole Fano station span. The projected part of w_C in it is identical for fixed label and has squared norm4. Here is a direct calculation. On the sum-zero part of each shore the Fano station Gram is the block matrix (1/49)·[[21I,−7B],[−7Bᵀ,21I]], where B is the complementary-incidence adjacency between shores, with BBᵀ=2I on the sum-zero subspace. The inverse has blocks [[3I,B],[Bᵀ,3I]]. The pairings on each shore are 1/7−e_p,1/7−e_l, each of squared norm6/7, and their B product is −4/7 because the selected label is nonadjacent. The resulting square is 4. The remaining diagonal is 12 and same-label off-diagonal is −2, since two of these cocliques already share two sites and must meet in eight. The norm of their sum is then u(14−2u)≥0, so u≤7.

## The exact membership and residual rank test

Assume there are m=20 mutually-eight nonendpoints, choosing a subset of size20 if necessary. Their w_C Gram is 14I+2J, positive definite. Removing their span from the 28-space leaves dimension at most 28−m=8.

For each Fano site x let n_x be its membership count in the selected m cocliques. The seven n_x on each shore sum to m. For a pair x,y let t_xy count their simultaneous membership. This is n_x if x=y, zero for distinct same-shore sites or adjacent opposite-shore sites, and a label occupancy in {0,…,7} otherwise. Projection off the m coclique vectors uses the inverse (1/14)(I−J/(m+7)), so its pair product is

    (1/14)[ t_xy −(n_x+n_y)/7 +m/49
                    −(m/7−n_x)(m/7−n_y)/(m+7) ].

Subtract from the known Fano station Gram and multiply by 14(m+7). The remaining same-shore block is exactly

    Q_xy=(m+7)(6−n_x)[x=y]+n_x n_y+n_x+n_y−(m+6).

The opposite-shore block at physical adjacency a∈{0,1} is

    Q_xy=(1−2a)m+8−14a−(m+7)t_xy+n_x+n_y+n_x n_y.

The whole fourteen-station matrix must be positive semidefinite of rank at most 8. These formulas use actual simultaneous membership, not guessed coordinate signs or an assumed automorphism of the full graph.

## Standard-library exhaustive replay

Run `python verify.py`. It starts from all 364 sorted nonnegative 7-part partitions of 20, including components above six. Of these exactly 114 satisfy the same-shore PSD and rank conditions. The first shore is labelled up to the 168 matrices of GL(3,2); these are relabelings of the Fano incidence table and are not assumed to be automorphisms elsewhere. The dual labels receive the contragredient permutation, but the second shore is enumerated completely after the first shore has been fixed. Thus both signed-shore orientations and every actual pair of membership profiles are covered.

For each of the 574 first-shore labelings, each of the seven opposite labels admits nonnegative occupancy at its three incident point labels only. The verifier enumerates these triples with each entry at most seven, and their sum in the allowed shore-profile values. Exact block PSD requires the cross column to lie in the span of the chosen principal basis of the first block; the Schur complement diagonal must be nonnegative. A recursion builds the seven columns respecting both shore totals, and checks exact PSD and rank of each partial Schur complement. All arithmetic uses integers and Fraction. The entire scan has 60,766 locally viable column labels, 88,678 recursion nodes and zero complete tables. The optional `--negative-control` mode exhibits one feasible relaxed label table for m=19; it is not a graph or assertion of attainability.

## A1 triangles through a Fano station

For the nonendpoint family define A1 adjacency by physical overlap one. Fix any x∈P∪N. On the nonendpoint cocliques containing x, the A1 graph consists of disjoint triangles and isolated vertices. Moreover every other nonendpoint coclique which omits x has exactly one A1 neighbor in each such triangle.

Proof: an A1 edge through x together with the unique endpoint through x gives three cocliques with pairwise intersection {x}. Their 21-point parts lie disjointly among the 84 nonneighbors of x. The induced graph there is 12-regular, and each remaining far point has four neighbors in each of the three parts, so the final 21-point part is independent. It completes a fourth coclique through x. The four indicator vectors sum to 1+d_x for d_x=(3I−A)e_x; hence the fourth belongs to the same eligible H. It is not the other Fano endpoint, which omits x. For any nonendpoint C distinct from this quadruple, the sum of its intersections with the four equals 22+3[x∈C]−(A1_C)_x: 25 if C contains x, 18 otherwise. Its intersection with the endpoint is one, and the other three intersections are one or eight. They must therefore be (8,8,8) or (8,8,1), respectively. This proves both assertions, including uniqueness of each triangle inside the x family.

For comparison, the nineteen-coclique cap forces every set of k nonendpoint cocliques to have A1 vertex-cover number at least k−19. In particular any rich 230 with at least 26 nonendpoint middles has at least four vertex-disjoint overlap-one pairs, and a rich field with (1,1) endpoint profile has at least five. This does not assert that a shared 14-coclique family already contains an overlap-one pair.


The [standard-library replay archive](lone-fano-overlap-eight-nineteen.tar.gz) has SHA-256 `0b89804ae8e95c7c87ede9e85ea71c299a31cf4af6aabc59100b422a9c25bfb9`.