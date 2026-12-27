# Entire selected physical price E = 212 is impossible

Zhang, Yongxian

**Theorem.** In the rank-42, determinant-49, no-Fano, N333 = 412, (M,S) = (0,1) frame, the true station price E cannot equal 212. No anchor sign, intersection choice, or assumption that the physical price always equals the radial price is being imposed. This does not exclude the full selected N333 = 412 frame, rank 42, rank 38, or the Conway graph.

The [three-row ledger](https://github.com/mxym/math/commit/45754170ab3b6d29705801187c6351dd48d832dc) proves that E = 212 forces radial C = 212 and lists the only three physical possibilities (u,m,n,r). Rows [35,2,37,6](https://github.com/mxym/math/commit/984dd1391876b52b4d42520b582138d4524542af) and [35,1,36,7](https://github.com/mxym/math/commit/e470464571737ac225112dca919f86bdb761bff0) were excluded. On the last row (35,1,36,6) the [whole-inertia screen](https://github.com/mxym/math/commit/d35c1f901e40f1410e83e2c4e0daef8e8e477932), the [cubic proof](https://github.com/mxym/math/commit/3261420cc62668fb8a326d620eec75cb4d37e59f) and the [two-local-block proof](https://github.com/mxym/math/commit/70f1c79d03f662907895da8e6829106b70861045) leave exactly 27 *necessary* nonzero-root polynomials Q (14 quartics, 13 quintics). If r is the degree of Q, the real six-dimensional saturated native Gram determinant is

    D = (-49)^(6−r) Q(7) Q(−7) / 7203.

This follows from LG = B²−49I, det L = 7203. The verifier lists all 27 Q, computes their D with integers, and takes their union, including repeated D. The maximum is 27,659,520. We show no such D supports the physical field.

**Physical consequence.** The [full E = 198 result](https://github.com/mxym/math/commit/9c6744e6cab2f0cfc3ad81b81e0952b971485a65) already proves E ≥ 212, E ≡ 2 mod 14, and 14W = 76,032 + E − 28ab, with a+b = 55. Our exclusion gives **E ≥ 226** and **W ≥ 5,447 − 2ab ≥ 3,935**, using ab ≤ 27·28. Here W = 3D₅+5D₆+7D₇+9D₈+11D₉ counts weighted distinct unoriented 022 pairs; this does not give C ≥ 226.

## A primitive five-section containing a shortest vector

All determinants are **Gram determinants**. The integral primitive native lattice Λ is supported on the same 36 stations; its minimum μ (squared length) is even, at least 22, not 24. The classical sharp Hermite constant γ₆⁶ = 64/3 gives 3μ⁶ ≤ 64D; already 3·30⁶ > 64·27,659,520. Thus μ is 22, 26 or 28.

Choose a shortest vector u, which is primitive in Λ. Let Γ = {y in Λ* : (y,u) = 0}. Completing u to a primitive basis of Λ or taking a Schur complement gives det Γ = μ/D. A shortest primitive y of this rank-five lattice is also primitive in Λ* because Γ is saturated there. Its kernel V in Λ is a primitive rank-five section containing u, with det V = d = D(y,y) and **minimum exactly μ**. The sharp Hermite value γ₅⁵ = 8 gives

    d⁵ ≤ 8 μ D⁴.

Every such section uses at most the same 36 stations, allowing zero rows. The [36-site general primitive-section theorem](https://github.com/mxym/math/commit/9b382455230627bd33ffb797745927639b919e5c) gives d ≥ 2,253,510. Its [minimum-26 extension](https://github.com/mxym/math/commit/22be771e904027a3ab052116a68214922368b7b6) gives d ≥ 2,442,145 when μ ≥ 26 (the cited scan has 49/12/0 prefixes up to 2,442,144). Neither statement requires V to be a transfer image. For each fixed μ and eligible D, enumerate H on V with first diagonal μ, lower bound as above, and d⁵ ≤ 8μD⁴. The unchanged 36-site projected-basis code enumerates every admissible size-reduced, successively projected-shortest basis; see the [original proof of all integer outer ranges](https://github.com/mxym/math/commit/8eefcdb7747ee48d4a49826f4d3b2c8deee5a5be) through d = 3,200,000. Our largest cap is 2,651,705. We identify only signed permutations of bases. The byte encoding is injective for all signed entries encountered, checked before each identification.

## All sixth columns, without a coordinate cutoff

Primitivity gives a basis extending the chosen basis of V by one vector. Write its Gram as G = [[H,w],[wᵀ,a]]. Changing that vector by an integral element of V replaces w by w + Hz. Put A = adj H. Then D = d a − wᵀ A w.

Modulo 7 all station-field pairings factor through an anisotropic binary plane on the selected face. Every subspace is nondegenerate for the restricted pairing. Hence w mod 7 lies in col(H mod 7), even if that column space is zero. Let P be the inverse image of this space in Z⁵; h = rank₇ H can be 0, 1 or 2. The independent pivot columns have an invertible principal h-square submatrix, checked at runtime; use it to give those columns identity at the pivot rows modulo 7. Lift these normalized columns using residues 0..6, and adjoin 7e_i on the nonpivot rows. The resulting C spans P: it lies in P and has the required index 7^(5−h). Put Z = C⁻¹H, an integer matrix. The column Hermite normal form of Z is upper triangular with positive diagonal s_i. Back substitution shows that all t with 0 ≤ t_i < s_i represent the quotient exactly. Thus w = Ct runs through every allowed coset modulo H Z⁵; the verifier checks that the number is d/7^(5−h).

From y = Aw take each coordinate modulo d into a centered interval, obtaining y'. Then w' = H y'/d is integral and differs from w by H times an integral vector. Keep precisely the cosets with D + wᵀAw = 0 modulo d. The diagonal is forced, a = (D + (w')ᵀy')/d; positive definiteness follows from H > 0 and D > 0. Odd a, a below μ, a = 24, modular rank above two or a nonsquare binary principal minor are incompatible with the original field. No arbitrary Gram border bound, floating-point eigentest, lattice solver, or assumption about a canonical sixth short vector is used. The selected section is already primitive, so there is no implicit index of an extension to guess.

## Explicit graph-specific contradictions

For each surviving table test the 364 vectors up to sign in {−1,0,1}⁶ except zero. These need **not** exhaust the small-norm vectors. The proof uses only the existence of a forbidden vector or pair, never absence of all other witnesses. A vector may not have square below μ or square 24. The signed-unit 22/26/30/32 shells, the single-double 28 shell and the modular minor rule are from the [36-site field proof](https://github.com/mxym/math/commit/9b382455230627bd33ffb797745927639b919e5c). For clarity, for two signed-unit fields of squares s,t orient their product to be nonnegative b. If the difference is signed-unit, no oppositely signed overlap is possible; their union uses s+t−b sites. Thus:

* For two distinct square-22 axes, b = 6,7 exceeds capacity 36 by the signed-unit difference. At 10 their difference has forbidden square 24; at 11 the binary minor is nonsquare mod 7; above 11 the difference is below the native minimum.
* For 22/26, b = 8,9,11 gives a signed-unit difference and union > 36, while at 10 the minor is 3 mod 7. For 26/26 the same union excludes 10,11,13. At 12 the difference can have at most one doubled coordinate, so overlap ≤ 14, union ≥ 38.
* The upstream prefix also excludes 28/28 product 14. The aligned difference is then a third square-28 axis. At most one of these three is nonunit, since different nonunit axes have mutual absolute product seven. The two unit fields, oriented to yield the remaining axis by difference, overlap in at least 20 sites. At product 14 this needs at least three opposite overlaps, impossible for a square-28 difference.

| μ | cap on d | five-Gram representatives | six-Gram borders after necessary tests | unexcluded |
|---:|---:|---:|---:|---:|
| 22 | 2,526,842 | 1,766 | 4,830 | 0 |
| 26 | 2,612,692 | 0 | 0 | 0 |
| 28 | 2,651,705 | 1 | 2 | 0 |

At μ = 22, the first violation is below minimum for 2,735 tables; square 24 for 879; 22/22 angle for 878; 22/26 angle for 220; 26/26 angle for 118. At μ = 28 both tables have a vector below minimum. Every candidate is ruled out; this closes the last physical row, hence E = 212 in the stated frame.

**Reproduce.** Use Python 3, NumPy, SymPy and [the unchanged frozen upstream gram36.py](https://github.com/mxym/math/blob/9b382455230627bd33ffb797745927639b919e5c/research/conway-99/progress/2026-12-27-rank42-r7-three-positive-end/gram36.py) (SHA256 672ab69a953ca0c8a622b292f03b683932e8ac89c3c6daaf5c00e9e0cd4c8453).

    for mu in 22 26 28; do
      OPENBLAS_NUM_THREADS=1 python3 -IB verify.py /path/to/gram36.py "$mu" || exit 1
    done

Append --witnesses to emit every six-Gram matrix with its exact forbidden coefficients, squared length or product. New array products are guarded against integer overflow; HNF and determinant thresholds are exact. A non-diagonal positive control outside the selected determinant set verifies that a sixth column with product seven can be formed, survives all residue restrictions, and has no rejection among the tested shell vectors; no graph realization of the control is asserted.
