# Every possible extremal 24-site component of a Conway triangle wing

Zhang, Yongxian · 2026-12-20. This is a finite classification of rooted local inputs in a hypothetical SRG(99,14,1,2); no graph symmetry, prism assumption or transported matching condition is used. It neither closes all rank-38 completions nor assumes a 24-site component must occur. Graph isomorphism below preserves the three fibers up to an indicated permutation, not arbitrary graph presentations.

## Scope and counts

Fix a triangle; its near wing W consists of three fibers of 12. Each site has one native mate in its own fiber and one neighbor in each other fiber. A connected 24-site component A therefore has eight sites per color. Define d = dim_{F7}{h : (3I−A)h=0, Σh=0}. Since 24 is nonzero modulo 7, d is the nullity of the ordinary grounded 23-site Laplacian. The equality follows by elementary row/column operations exploiting zero row and column sums, or by restoring the last centered coordinate after adding a constant.

There are no allowable d≥5 components. With the first native matching in fixed standard labels, the 313,528,560 **labeled** inputs that are connected and satisfy the old-site common-neighbor capacities have d=0,1,2,3,4 counts respectively
```
265689648  46087392  1728480  21984  1056.
```
The 1,056 maximal inputs give eleven color-order-preserving isomorphism types. Each of them remains connected after deleting any two edges; imposing that condition drops none here, so this classification does not need a rank-38 thin-cut theorem as an extra input. Permuting the three root colors merges them to precisely seven types.

## Normal form and completeness

Transport labels from the first fiber across its first two cross-matching bijections. They become the identity, and the third bijection is an arbitrary permutation π of 0,…,7 from the third fiber back to the first. The three native matchings in these labels are (p,q,r); set p(i)=i xor 1. There are 105 choices for each of q,r and 40320 for π, exactly 444,528,000 labeled inputs. Simultaneous relabelings which keep the first native matching fixed form its centralizer, of size 384 = 2⁴4!. Its orbits on the ordered pairs (q,r) number 86. For each representative the scanner visits every π, multiplying counts by the ordered-pair orbit size 384 / |Stab(p,q,r)| to obtain the reported labeled histogram. Only for the final named high-nullity list is π quotient by the common stabilizer. This quotient does not identify different ordered roots.

In a fixed fiber the nonmates already share precisely their root, and all cross-maps are injective. Across two fibers a nonadjacent pair must not have all three possible near common neighbors (one of each color); an adjacent pair cannot have more than the single transversal witness. Roots themselves meet their required old capacities automatically; other components contribute no common near site to two points of A. The bit-sliced scanner tests the exactly three possibilities for the former violation, checks ordinary connectivity, and computes the grounded modular rank. Every retained input of d≥3 is rechecked by scalar Gaussian elimination and a direct intersection of every old neighbor pair. Each of the d=4 types also gets explicit two-edge-deletion tests. The companion Schur scanner instead applies the direct pair test to *every* input and uses an independent condensed rank computation. With the 8 second-fiber rows eliminated, the grounded remaining 15-site matrix, up to an overall sign, is
```
[ p+q                    X+3I+q ]
[ (X+3I+q)ᵀ                r+q ]
```
with last row/column of the third fiber deleted, X_{i,j}=[i=π(j)]. Here we used (3I−q)^{-1}=3I+q over F7. It eliminates one more fixed nonsingular principal block of p+q before scalar reduction.

## Explicit representatives

The following zero-based indices encode q,r,π in order. A seven-digit hex string is a single integer containing the eight values f(0)…f(7) in consecutive three-bit fields, most significant field first; leading zero bits are retained. The middle column is the index among the 86 orbit representatives.
```
index | pair index | q, r, π
0|28|02265dd, 04c1de5, 0bc8794
1|28|02265dd, 04c1de5, 0f48794
2|39|04c1de5, 021ab3e, 09af08b
3|53|04c1de5, 09af08b, 0f74650
4|54|04c1de5, 09bd0ca, 0bf4458
5|56|05063dd, 021ab3e, 0af9c22
6|56|05063dd, 021ab3e, 0be1cc2
7|62|05063dd, 022c6be, 0779c14
8|81|05063dd, 0af9c22, 0de54c1
9|82|05063dd, 0bbc60a, 07cd584
10|83|05063dd, 0de54c1, 07af08c
```

To test interchange of the three root colors, choose its permutation and the image of one vertex of color 0. Each of the three colored neighbors of each known image is then uniquely determined. A traversal either forces a bijection or detects a conflict. The seven unordered types (indicated by their ordered indices above) and the number of such color-permuting automorphisms are
```
0: [0]      12
1: [1]      12
2: [2]      48
3: [3,5,8]  16
4: [4,7,9]   8
5: [6]      24
6: [10]     24
```
The [previously studied coherent-shadow 24+12 charts](../2026-12-20-rank38-coherent-24-one-invisible.md) (4,2) and (2,2,2) map to classes 5 and 2 respectively. In the 27-site subgraph of this 24-component together with the root triangle, the number of triangle-pair prisms is 3,3,0,0,0,0,0 by class; in no case is the root itself one of the two prism triangles. Components 0 and 1 therefore cannot occur in a prism-free whole graph. The other five pass this particular old-site test only.

## Additional uniform contact obstruction

Let C be the 24×60 contact matrix to far sites. Every far point hits the component four times, independently of the remaining wing: the CCᵀ diagonal is 10 and each row sum is 40 by exact common-neighbor counts; the first two moments (240,960) force this. In each of the seven high-nullity cases a two-dimensional subspace of H cannot be invisible (annihilated by Cᵀ). Applying the exact 28×30 integer residue-profile test to separately labeled representatives of all seven classes gives:
```
class | surviving projective rays, among 400 | orbits of surviving rays
0 | 78 | 15
1 | 93 | 18
2 | 132 | 8
3 | 124 | 17
4 | 64 | 16
5 | 150 | 15
6 | 42 | 5
```
Each required pair of independent invisible rays would force the eight rays in their F7-projective line invisible; in no class is a line contained in the surviving set. These are upper bounds on potentially invisible rays, not counts of completions. This establishes dim ker(Cᵀ|H)≤1 **without any hypothesis on the complementary 12 sites**. If they form a connected component with no additional centered F7 harmonic directions, the old nondegenerate rank is 31. In rank 38 at most floor((38−31)/2)=3 independent currents can pair with these old null vectors; thus exactly one ray is invisible. More generally, with a different complementary modular defect one cannot assert existence of that ray just from this argument. Nor can one equate H with the entire kernel of CCᵀ in class 0: its latter dimension is six, not four.

## Reproduction

Compile each C++ source with C++17 (`-O3 -mpopcnt` on the tested x86-64 machine), run without arguments or on shard ranges `0 22`, `22 44`, `44 66`, `66 86`. Summing TOTALBASE rows reproduces the histogram; all unlabelled-proxy claims use the eleven printed HIGH rows, not the TOTALBASE counts. Run `python3 compare-types.py` (standard library) and `python3 invisible-profiles.py` (NumPy and SymPy; no optimizer). The receipt lists every one of the 86 weighted rows before combining. No cutoff, symmetry assumption on an extension, or downloaded graph database enters.

The alternative Schur/direct-pair program completed all four shards. For each of the 86 ordered-pair bases, its complete labeled histogram and high-nullity representatives agree byte-for-byte with the first scanner. The seven contact-profile checks also completed; they are a separate necessary condition rather than an independently repeated full extension search.
