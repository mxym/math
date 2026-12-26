# Five independent real minus-four eigenfields cannot be supported on 29 vertices

Zhang, Yongxian

For any putative strongly regular graph Γ(99,14,1,2), every five-dimensional subspace of the real −4 eigenspace has support on **at least 30 vertices**. This improves the [previous 29-site threshold](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651). No rank, native extension, or symmetry is assumed. The conclusion does not assert existence at 30, nor nonexistence of the entire graph.

## Both sides of the same cut see the very same four-cycle inventory

Suppose a 29-site induced subgraph C carries five dimensions; write B for its adjacency. By the cited 28/5 and 29/5 cases it must be triangle-free, and the five-dimensional space is active on every one of the 29 sites (otherwise delete one). The graph C is connected: each active component has bottom eigenvalue −4 and hence spectral radius at least four, whereas at most one eigenvalue of B exceeds three. Let e count its edges, M=sum d², c its four-cycles. Its fourth moment is 2M−2e+8c by the closed-walk formula. Let r count its unordered nonadjacent vertex pairs with an odd number of common neighbors inside C; this number can only be one. Every two with two common neighbors are the opposite pair of a unique induced four-cycle, and each such cycle has two opposite pairs. Thus
```
r=(M−2e)/2−4c.
```

The complementary 70-point subgraph has e'=693−14·29+e edges and t'=231−7·29+e triangles. The total number of outside neighbors of the 29 sites is h=14·29−2e. The outside degrees into C have squared sum q=12·29−2e+2·29²−M, so the complementary degree squares sum to M'=196·70−28h+q.

Every nonadjacent graph pair lies on exactly one induced four-cycle as an opposite pair; all four-cycles are chordless, since a chord would have two common neighbors. The whole graph has 2079 four-cycles, 84 per vertex and 12 per edge (for an edge xy its other 12 neighbors at x away from y and their shared tip determine the other opposite corner and hence the cycle). The number of C-triples contained in a four-cycle is (M−2e)/2, since each induced P3 extends uniquely. Inclusion-exclusion on the four vertices gives
```
c'=2079−84·29+binom(29,2)+11e−(M−2e)/2+c
```
four-cycles in the complement. Its actual fourth trace is therefore 2M'−2e'+8c'.

By restriction of the 44-dimensional global minus-four eigenspace, at least 15 dimensions are supported on the 70-set. The global plus-three eigenspace has dimension 54. Evaluation of this latter space on the 29 sites has rank at most 24, because the five supported minus-four vectors are orthogonal to every such restriction. Thus at least **30 plus-three** dimensions are supported on the 70 sites. These two eigenvalue multiplicities and the top root are removed simultaneously in its moment test. Apply the [integer Hankel and bounded-moment test](https://github.com/mxym/math/commit/bd1df341a5f7c5cffc498367d474ea1e97b13651) separately on each shore, now with the *actual* fourth moment determined by c, not independently chosen upper traces. The two largest roots need not be the same. No common automorphism or local feasibility from another face is assumed. The complete surviving outer domain is
```
(e,M,c,r) = (87,1070,112,0), (87,1072,112,1),
            (88,1080,113,0), (88,1082,113,1), (88,1084,113,2),
            (89,1096,113,7), (89,1096,114,3).
```
The two-shore script checks all nonnegative eligible integral e, all even M under the degree bounds, and all c up to floor((M−2e)/8), including exact outward bins at resolutions 1,8,64,512. All rejected quadruples have an impossible necessary polynomial moment inequality on at least one shore. Equality is retained.

## No odd pair

Let S have the r odd pairs as its edges on C. Write D for the diagonal of degree parities. Over F₂,
```
 B² = D+S,    B(D+S)=(D+S)B .
```
If r=0, connectedness forces all degrees to have the same parity by the second identity. They cannot all be odd on 29 vertices. Thus M≡0 (mod 4), rejecting 1070. At e=88,M=1080 we have B² even entrywise; the integral matrix B²/2 forbids the eigenvalue −1, since 1/2 is not an algebraic integer.

For f(x)=(x+1)(x−2), the matrix f(B)²/2 is integral too, as (B−2I)²/2=B²/2−2B+2I is integral. Take out the five known −4 eigenvalues and the Perron root λ. Here λ≥sqrt(1080/29)>61/10 and λ≤56/9. The sum of f(x)² over the 23 remaining eigenvalues is 856−f(λ)²<9, by the first four traces. Among those 23 let m be the number with f(x)≠0. The product of the nonzero eigenvalues of f(B)²/2 is a nonzero integer. The five removed −4 values contribute 162 each; their removal still leaves an integer product (divide the monic integer characteristic polynomial by (X−162)⁵, and remove all zero roots). The product *including the Perron factor* is consequently at least one. For m≥11, arithmetic-geometric mean bounds it above by
```
(f(λ)²/2) (9/(2m))^m ≤ 512·(9/22)^11 < 1 .
```
The right-hand factor decreases for m≥11, and f(λ)<32. Thus at least 13 residual eigenvalues equal 2 (−1 was impossible). Removing 13 twos, five minus fours and λ leaves ten reals of sum −6−λ and squared sum 44−λ². Cauchy gives 10(44−λ²)≥(6+λ)², impossible even at λ=6. Both r=0 rows are excluded.

## One, two or three odd pairs

Let H contain the active vertices of S. For u outside H the row z=B(u,H) satisfies z(D_H+S_H)=(deg(u) mod two) z. It cannot have just one nonzero coordinate inside any connected component of S_H, since that vertex has an S-neighbor. More particularly if i is a leaf with S-neighbor j, every u outside H adjacent in B to j must also be adjacent to i, by the eigenvector relation at i. Since i,j have exactly one common neighbor, j has at most one neighbor outside H. Its inside degree is at most |H|−1−deg_S(j), since S-pairs are not B-edges.

For r=1 this makes both degrees at most one. For the two entries at r=1, sum(d−6)²=M−24(e−87)−1044 is at most 28, whereas two such degrees require at least 50. For r=2, two disjoint edges make four degrees at most three, costing at least 36, while the available sum is 16. A two-edge path gives middle degree at most one, costing at least 25. For r=3 the degrees of C are all six or seven (four sevens), because sum(d−6)=sum(d−6)²=4 forces d−6∈{0,1}. If there is any leaf, its neighbor has degree at most |H|−deg_S(j)≤5. If there is no leaf, S is a triangle on three vertices. These are pairwise nonadjacent in B, and every outside neighbor of that triple uses at least two of them. The three pairs have only one common neighbor each, so the three vertices have at most six total incidences rather than at least eighteen. This exhausts the three small positive odd-pair counts.

## Seven odd pairs

The last row again has four degrees seven, the other 25 six. The following finite argument uses only the mod-two commutation, triangle-freeness and actual common-neighbor capacities.

1. Generate all 177 simple unlabelled seven-edge graphs without isolated vertices as possible S_H. For a connected component, grow it by adding a missing edge or a new leaf; deleting a leaf or a cycle edge in any nontrivial connected graph proves this covers all of them. Canonicalization tries all permutations within ordered degree classes. Assemble multisets of connected components totaling seven edges. The vertex-size multiplicities are checked in the replay.
2. On H select up to four odd degree sites, reducing only by genuine automorphisms of S_H. All remaining vertices of C have known even/odd populations. For any outside vertex, its H-neighbor mask belongs to the 0- or 1-eigenspace over F₂ of D_H+S_H according to its degree parity. Every pair of H vertices has at most two common neighbors, and S-edges exactly one. These cap how often a mask can occur. A component-level bound from integer weights on pairs first limits total outside incidences: every allowed nonempty mask must spend at least its size in weight. The checker verifies every weight inequality directly, not optimality. The inside incidence count is at most twice floor(|H|(3+|H|/9)/2). On a fixed parity, also bound outside incidences at each i: if all possible masks through i use j, pay the (i,j) capacity; if they all use j or k, pay the sum of those capacities. Always intersect with the actual population of outside vertices of that parity. These are necessary upper bounds.
3. There are 66 surviving colored graphs after those inexpensive cuts. For each enumerate the actual B_H, a symmetric zero-diagonal binary adjacency, zero on S-edges. It must commute over F₂ with D_H+S_H (off-block terms vanish there). Gaussian elimination parametrizes the whole space; Gray traversal visits every possible upper-triangle assignment in that kernel. Altogether there are **2,209,466** binary matrices in these full spaces. Reject a matrix if its degrees cannot supply the missing counts from step 2, if its inside edge count exceeds the same spectral bound, or if any pair has too many common neighbors in H: zero for an actual B-edge, one for an S-edge, two otherwise. **None** passes. This last rejection does not assume any completion on the other 29−|H| vertices.

All seven possibilities are impossible. In particular any selected N412 defect of real rank at least five cannot be contained on 29 sites, whatever its physical or radial price. Larger supports and the Conway graph itself remain open.

Replay with Python's standard library: `python3 -I -B two_sides.py` and `python3 -I -B seven.py`. There is no graph input, graph library, numerical solver, sampling or floating point in either verifier.
Independent cold replay: both scripts exit 0. Exact seven mother rows; 177 unlabelled seven-edge graphs, 66 colored graphs, 2,209,466 binary kernel candidates, zero survivors. The zero- to three-pair cases use the displayed direct proof.
