# Double 18-site exceptional wings cannot share all three boundary modes

Zhang, Yongxian · 2026-12-20

Research progress. Work in a hypothetical SRG(99,14,1,2) and use M=3I−A+J/9. Suppose the cubic wing of a triangle T consists of two copies of H, the three-shore class (0,4,2,477) from the [preceding 18-site inventory](../2026-12-20-rank38-wing18/README.md). The computation below proves that the two three-dimensional boundary images cannot be equal. It leaves the case of a two-dimensional intersection open at rank 38.

## Set-up

Each of the 60 remote points has a triple on each copy of H by the component identity in the preceding note and exactly two sites on each of the three *whole* shores by counting common neighbors with its center. For one H, use the 3-by-18 basis W of the centered mod-seven harmonic coordinate functions produced by export.py. The signature of a triple X is u(X)=sum of the three basis columns, in F7³. All three functions are independent on the remote set by the 255-direction export proof. If the two three-dimensional boundary row spaces were equal in F7^60, there would be a single invertible linear map such that u(Y)=L u(X) on every actual remote pair (X,Y). No affine translation is needed: the harmonic functions are centered and the pairing of M with a remote point is the negative sum over its triple on H.

For any prescribed permutation of the three shores, the explicitly labelled H admits a graph automorphism inducing it. prepare.py constructs one: try the six labels of the first shore in all orders, propagate over the next two matchings, and verify the full adjacency matrix. (This is only a local change of coordinates.) Hence we may fix the same identification of the shores in both copies. The full GL(3,7), without quotienting basis symmetries, then covers all relative boundary identifications.

## Candidate columns and margins

A single triple X can be discarded if it puts three sites on a shore, uses a pair with zero required remote common neighbors D_ij, or violates
2−[i in X]−|N_H(i) intersect X| ≥ 0
at some i. The last expression is the remaining common-neighbor budget of the remote point and wing vertex i after counting known wing neighbors. After these tests there are 612 triples, not 612 contact pairs. For a fixed L keep every ordered pair (X,Y) of surviving triples with complementary shore counts and u(Y)=L u(X).

In a graph an X cannot occur on two different remote points: those two would have at least its three vertices as common neighbors. The same holds for Y. We can therefore use binary columns, with at most one selected column through each individual triple on either side. There are also 612 positive *equality margins*: 144 distinct within-copy pairs i<j with D_ij>0 in each copy (demand D_ij), and all 18² cross pairs (demand one for equal shores, two otherwise). For a cross pair, the components share no wing neighbor and contribute no mutual edge, so only their common triangle center, if any, is subtracted. These are necessary conditions; they do not presume that a set of columns satisfying them gives an extension.

## Three finite gates

1. Enumerate the 33,784,128 ordered bases (343−1)(343−7)(343−49) giving L. For each fixed left site i, test whether *distinct* allowed left triples containing i cover each required same-copy pair and cross pair through i often enough. On a right site b the relevant contribution from one left triple is 0 or 1, no matter how many right partners of that triple contain b. This is a capacity relaxation, not a choice of actual rows. 352,942 matrices pass all 18 left sites.
2. In each surviving contact matrix, propagate nonnegative integer demands. When the remaining demand equals the number of undecided columns all must be selected; when zero all must be rejected. Selection forbids any other column reusing either triple. Negative demand, too few columns for a demand or incompatible forced choices reject. Only 24 matrices remain.
3. Start afresh from *all* columns of each of those 24 matrices. Reduce only the 612 equalities over F2 (no bounds, no triple-uniqueness constraints). In every case they linearly imply 0=1. parity.txt contains the exact hex bit mask of the involved equality rows in parity.py order; the generator XORs every certificate again and checks all column coefficients vanish while the right-hand side is 1.

## What remains at rank 38

The core G=M[T∪H∪H] has rank 29 over F7 and square nondegenerate determinant (direct symmetric elimination gives 4 in the stated ordering). If h denotes the intersection dimension of the two boundary images, the 6-dimensional centered harmonic space on the two components exports rank 6−h, even without claiming that these are all possible nonzero boundary modes. Orthogonally split the rank-29 part; every independent export forces a hyperbolic pair, as in the preceding note. Thus 29+2(6−h) ≤38, giving h≥2. The preceding computation rules out h=3, so precisely h=2 is necessary and four hyperbolic pairs use 37 dimensions. The remaining one-dimensional form must have square class because both the core determinant and the rank-38 ambient determinant are square and four hyperbolic pairs preserve that class. This is an additional condition on any putative two-mode boundary, not its exclusion. In a chosen frame eliminating those 37 dimensions, residual site norms must be squares or zero and residual pairings must be the products of consistent signed square roots, with the actual allowed 0/1 adjacency bits preserved.

## Replay

First run the preceding 18-site inventory to create its inventory.tsv. Put the files from this note in one directory and give the previous directory as the argument to prepare.py:
```sh
python3 prepare.py /path/to/previous-wing18-directory > instance.txt
g++ -O3 -std=c++17 maps.cpp -o maps
( cat instance.txt; echo 1 343 ) | ./maps > map-rows.txt
python3 parity.py > parity.txt
sha256sum instance.txt map-rows.txt parity.txt
```
Expected SHA-256 in the stated order: df5222fa663b9e7bc786f996250557d1cf274229b3e08b213fe23f9d9530211e, 4efc427b40401c75f313ae928046d272a9a7c091996a78dfc90d1a08f1435d1b, 14b898a24fd05c33b76eec922a038da179f833ed4231ecf4d683d556381b0f9b. The last two files are also supplied for quick exact parity rechecking.
