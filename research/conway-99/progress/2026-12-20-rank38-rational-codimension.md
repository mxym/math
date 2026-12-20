# Codimension one and two in the rational 44-dimensional mark space

Zhang, Yongxian · 2026-12-20

Let E be the 44-dimensional positive rational quadratic space of the (3I−A+J/9)-marks of a rank-38 putative Conway (99,14,1,2) graph. Its determinant is a rational square: the mark lattice M has det 7⁶/9. Here H=27I−9A+J just scales its vectors by three. A smaller even lattice L of determinant 7⁶ spans the same rational space. See [the lattice and its local discriminant form](../maximal-marked-lattice/README.md) and [the determinant and the index-three normalization](../unpublished-neighbor-sieve/triangle-wing-short-field.md). Denote by εₚ a local Hasse invariant, with ε(diag(a₁,…,aᵣ))=∏ᵢ<ⱼ(aᵢ,aⱼ)ₚ and ( , ) the Hilbert symbol.

For odd p≠7 the determinant of L is a p-unit, hence E has a p-unit diagonalization and εₚ(E)=+1. At 7 the mark lattice is U₃₈ ⊥ 7B₆ with both U,B unimodular of square residue determinant, as in [the companion mod-49 note](2026-12-20-rank38-secondary-gates.md). The cross symbol is trivial; the Hasse product of the scaled block contributes (7,7)₇^{15} χ(det B)^5=−1. Positive definiteness gives ε∞=+1. The Hilbert product formula then gives ε₂(E)=−1. These statements concern a quadratic form over ℚ. They do *not* identify the full graph or its integral lattice.

For affinely labeled sites take a nonsingular real-rank r principal subblock of H, with rational quadratic form W and determinant d. If r=43, a complement in E has dimension one and discriminant d modulo squares, so at **every** prime
  εₚ(W) (d,d)ₚ = εₚ(E).
If r=42, its complement C has dimension two and also disc d. At any p for which −d is a nonzero square in ℚₚ, C is a hyperbolic plane: it diagonalizes as (1,−1), its Hasse invariant is +1, and exactly the same equation is forced. At other primes this particular two-dimensional test does not apply. This note establishes actual failures for r=43, not r=42.

**Elementary at a good odd prime.** Suppose p∤2·3·7, r=43, and vₚ(det H)=1 for the independent subset. Write H=XᵀBX using integer p-adic coordinates of the physical marks 3uᵢ in the ambient unimodular 44-space (B has square determinant class). If X had column rank <43 modulo p, all its 43-minors would be multiples of p, and the two-sided Cauchy–Binet expansion of det(XᵀBX) would be divisible by p². Therefore X has column rank 43 mod p. The 43-dimensional image has restricted Gram of rank 42 (valuation one), with a genuinely nonzero isotropic radical vector. Split off its nonsingular 42-space S. Its orthogonal complement in the whole mod-p space is a plane, of discriminant the inverse of disc S up to squares. The plane contains the nonzero isotropic vector, hence **−disc S must be square mod p**. No future mark or graph edge is guessed.

**Two physical prefixes.** Use the first adjacency in the companion JSON, named `secondary-square-but-rational-nonsquare`; from its specified 52 sites delete exactly one:

* Delete site **39**. The two full real matrices are PSD of ranks 43/48, primary form is rank 38/disc 2 and the mod-49 secondary is only rank 5/disc 5 (no six-dimensional saturation). At p=41, the independent determinant has valuation 1 and unit 39; its 42-dimensional nonsingular mod-41 part has determinant 38. But −38=3 mod 41 and 3²⁰=−1. This excludes the entire **specified 51-site prefix** before looking up any completion. Equivalently, ε₄₁(W)=−1, (d,d)₄₁=+1, vs required +1.
* Delete site **49** instead. Again ranks 43/48 real, primary (38,4), secondary (5,5). At 2 its independent determinant has valuation 3, odd unit 1 mod 8; exact Hilbert factors give ε₂(W)=+1 and (d,d)₂=+1, vs required −1. The verification also repeats with the reverse principal flag, which need not select the identical principal basis.

The self-contained pure Python check accepts the same JSON as the mod-49 check. It tests both full real Gram matrices and local physical degrees/common-neighbors, locates both mod-7 layers, derives the independent bases, reports the full integer determinants and valuations, and checks both local obstructions. Exact sample output:
```
deleted 39 physical-real 43 48 finite 38 2 secondary 5 5 basis [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29, 31, 33, 35, 37, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51]
prime 41 det 1839195811702291112188259055902077148188742055853710 valuation 1 unit 39 negative Hilbert factors at basis positions [41, 42, 43] epsilon,cross,required -1 1 1
43-mark reduction: rank 42 discriminant 38 Euler(-disc) 40
deleted 49 physical-real 43 48 finite 38 4 secondary 5 5 basis [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 29, 31, 33, 35, 37, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 50, 51]
prime 2 det 608300734567451502928371604154620129630903419819144 valuation 3 unit 1 negative Hilbert factors at basis positions [2, 5, 6, 7, 8, 9, 15, 16, 19, 20, 24, 25, 27, 29, 31, 33, 36, 37, 38, 42] epsilon,cross,required 1 1 -1
```
Run `python3 2026-12-20-rank38-rational-codimension.py 2026-12-20-rank38-secondary-controls.json`. This eliminates two specifically labeled partial inputs, not every six-prism root, every 51-site graph, or all global rank 38.
