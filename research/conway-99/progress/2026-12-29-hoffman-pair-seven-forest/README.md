# Two Hoffman cocliques: local critical groups and the cost of external rows

Zhang, Yongxian. Let C,D be distinct actual independent sets of size 22 in an SRG(99,14,1,2). No marker assumption and no native-residue assumption is made. Write p=|C∩D| and m=22−p. The two sides C−D,D−C induce a connected four-regular bipartite graph H with square incidence matrix R (rows on the first side). Every nontrivial singular value of R is at most three.

Writing h for the dimension of ker(16I−RᵀR) over F7, and K=27I+J−9A, one has exactly
```
rank_7 K[C∪D] = 43−p−h.
```
If the whole K has rank r over F7, the evaluations of *all* outside sites on this harmonic kernel span a space of dimension at most floor((r−43+p+h)/2). In particular at r=38, for p=0,1,2,3 the critical group of H has at least 4,3,2,1 independent factors divisible by seven respectively. Its number of spanning trees is divisible by 2401,343,49,7 respectively. These are necessary conditions, not exclusions of those intersections.

## Real geometry

Hoffman equality gives A1_C=4(1−1_C), and likewise for D. Thus H is four-regular on both sides, with no internal edges; the p common sites are isolated in the induced union. The two nonconstant adjacency eigenvalues of the full graph are 3 and −4 (A²=12I−A+2J). By principal-submatrix interlacing, the second adjacency eigenvalue of H is at most three. A disconnected four-regular H would have second eigenvalue four. Its remaining positive eigenvalues are precisely the nontrivial singular values of R. Equivalently, block-constant vectors on two components could have zero global sum and Rayleigh quotient four. The familiar blind-set proof that a seven-by-seven Fano difference uniquely completes to a pair of Hoffman sets is not needed for this connection argument.

## A rank identity, including the trivial direction

Write A0=A[C∪D]. Over F7, K0=M+J with M=−I−2A0. On the two nonisolated shores, multiplying the coordinates on one side by −1 takes M by congruence to −2 times the Laplacian 4I−A_H. The p remaining coordinates are nonsingular. The Laplacian kernel has dimension h by eliminating one invertible diagonal block 4I. Explicitly the kernel of M consists of vectors (−2Rv,v,0) for v in ker(16I−RᵀR); these have zero sum.

Put x=3 on the symmetric difference and −1 on the common sites. Mx=1 and 1ᵀx=6m−p=132−7p=−1 modulo seven. Thus ker(K0)=ker(M) ⊕ span(x): each solution of (M+J)y=0 satisfies y+(1ᵀy)x∈ker(M), while K0x=0. The displayed identity follows. For a connected graph the Smith form of the integral Laplacian has one zero and its nonzero invariant factors have product equal to the spanning-tree count (matrix-tree theorem). Thus exactly h−1 of the nonzero factors are divisible by seven.

Alternatively make a multigraph on the second shore by adding the six edges of a K4 for each first-shore neighborhood, with multiplicities. Its integral Laplacian is 16I−RᵀR. Its tree count is one quarter that of H: if the singular values of R are 4,s₂,...,s_m the eigenvalue products for the two cofactors give 8 product(16−sᵢ²)/(2m) and product(16−sᵢ²)/m. Their seven-primary invariant counts agree; eliminating 4I is valid over the integers localized at seven.

## The actual outside evaluation space

For an outside site, let a,b denote its 0/1 incidence columns in the first and second asymmetric shores. Its row of K evaluated on (−2Rv,v,0) is −9(b−2Rᵀa)ᵀv. The factor −9 is a unit. Its pairing with x vanishes globally: x=3(1_C+1_D) on the union mod seven, and K1_C=63·1_C−14·1. Each a,b has exactly 4−t ones, where t is the number of its neighbors in the common p-set.

Over any field of odd characteristic, if a symmetric principal submatrix has rank r0 and the off-block evaluations on its radical have rank e, the entire matrix has rank at least r0+2e. Indeed eliminate the nonsingular principal part by congruence, then the remaining principal kernel coupled to e independent outside columns contains a nonsingular 2e-block of shape [[0,U],[Uᵀ,*]] with U invertible. Apply this with r0=43−p−h. In particular when h=43−p−r or one more, every outside site separately has (b−2Rᵀa) perpendicular to the entire harmonic kernel. In all cases one must use a *single common* evaluation space for the outside population, of the stated bounded dimension.

In addition their actual union-incidence matrix B (rows outside, columns in C∪D) satisfies exactly BᵀB=12I−A0+2J−A0² over the integers. All these constraints are simultaneous. They do not imply that any admissible local H or external population extends to a graph.

Arithmetic cross-check: `python3 -IB verify.py` (standard library, no external data; randomized-looking samples use a fixed seed, they check the algebra and are not used to infer generality).

