# The last two 35-site edge levels are excluded: closure of the selected physical E=C=212, u=34, m=1, seven-mode face

Zhang, Yongxian

On the selected determinant-49 rank-42 N333=412, no-Fano, (M,S)=(0,1) face, **a physical E=C=212, u=34, m=1 defect of real rank seven is impossible**. In particular the last remaining 35-site internal edge/triangle levels (117,0) and (118,1) are both excluded. This does not eliminate rank 42, all N412 frames, or other defect ranks / costs / station patterns. It does not settle the Conway graph problem.

Let Λ be the saturated rank-seven lattice of integral graph fields in the real defect and put D=det Λ, always the **Gram determinant (squared covolume)**, not covolume. We need three previously proved inputs:

1. The [35-site native primitive hyperplane certificate](../2026-12-26-rank42-native35site-hyperplane/) proves that on this very face **every primitive rank-five sublattice obtained by a rational rank-five section of Λ has Gram determinant at least 2,496,354**. The bound permits zero station rows, so it also applies when the proper sublattice has fewer than 35 active vertices. A second saturation cannot enlarge it in the full native lattice: Λ itself is primitive there.
2. The [genuine transfer kernel](https://github.com/mxym/math/commit/e59ea760be43a716c1edbc16b61c48f3a804141f) supplies an integral w∈Λ of squared norm 28. It is primitive: any nontrivial integral divisor would have squared norm at most seven, below the true graph minimum 22.
3. On either remaining edge level the [physical two-prime endpoint theorem](https://github.com/mxym/math/commit/5e409ef7182b4084a54e1ad0426c29421b143178) leaves char B=x²q(x) where q=x⁵−5x⁴−265x³+c x²+d x−5488 and (c,d) is (721,2156) or (1113,980). We also have B²−49I=LG with G the Gram of Λ and det L=−33614.

Use the established six-dimensional Hermite–Rankin value γ₆,₂=3^(2/3), [Sawatani, Watanabe and Okuda, *A note on the Hermite–Rankin constant*, Corollary 3.1, p. 214](https://doi.org/10.5802/jtnb.712). In their convention (see p. 215), on any rank-six Euclidean lattice H there is a rank-two sublattice P with **det P ≤ γ₆,₂ · (det H)^(2/6)**, both determinants Gram. Saturating P can only reduce its Gram determinant. This is an application of an existing low-dimensional theorem to the graph, not a conjectural seven-dimensional extremum.

For clarity, if N is a Euclidean lattice and P is a primitive sublattice of its dual N*, then
```
det(N ∩ P^⊥) = det N · det P .
```
Indeed, choose a basis for N* extending a basis for P. In the corresponding dual basis of N, the complementary vectors span the entire indicated integral kernel: pairing with the basis for P simply reads the first coordinates. The determinant of the complementary principal minor of the inverse full Gram is det P divided by det N*, by the block determinant identity. Since det N*=1/det N, the formula follows. The kernel is primitive by construction (evaluation goes into a free abelian group).

Apply this first with N=Λ* and P=Zw. We get the primitive six-dimensional H=Λ* ∩ w⊥ with det H=28/D. Inside H choose a primitive minimum-area P of rank two by the above published bound. Primitivity is transitive since H is primitive in Λ*; equivalently an integer multiple lying in P first forces the vector into H, then into P. Apply the dual-section identity now with N=Λ. The resulting primitive rank-five graph-lattice section K₅=Λ∩P⊥ is supported on at most the same 35 vertices, and
```
(det K₅)^3 ≤ [D · 3^(2/3) · (28/D)^(1/3)]³ = 252 D².
```
Input 1 consequently forces **D≥248,461,434**, with the integer ceiling verified by adjacent integer squares. This bound actually only needs a primitive norm-28 vector and the preceding five-plane support bound; no spectral assumption is required to obtain it.

By input 3, 33614 D=|det(B²−49I)|=49² |q(7)q(−7)|. Evaluate exactly:

| c | d | required D | integer upper bound for det K₅ |
|---:|---:|---:|---:|
| 721 | 2156 | 225,886,080 | 2,342,752 |
| 1113 | 980 | 224,810,432 | 2,335,309 |

Both required determinants are strictly too small. Equivalently each produces a native primitive five-plane below 2,496,354, contradiction. This closes both remaining edge levels simultaneously.

Run `python3 -I -B verify.py` (integer arithmetic, standard library). The verifier evaluates both polynomial determinants and the cubed section bounds, and checks both neighbors of the rounded thresholds. The earlier five-plane and spectral checks are separately reproducible at the cited entries.