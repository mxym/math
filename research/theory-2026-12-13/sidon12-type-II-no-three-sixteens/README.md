# A cubic obstruction to three cross weights sixteen in Type II

Assume a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at the nonzero radical element, the 36+40 split, projected 40-side rank two, λ=1/8, Z empty and nonconstant L. We work in **Type II** of the [two-partition theorem](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md).

**Claim.** The three cross weights cannot all be sixteen. This holds for physical sizes 16,8,8,8 and 12,12,8,8 and 4,12,12,12. It thus excludes the double-twelve profile in Type II by [the previous exclusion of its 24 case](https://github.com/mxym/math/blob/3e237370e330c18323f1b2a62d64a5d80d8198db/research/theory-2026-12-13/sidon12-type-II-double-twelve-no-twenty-four/README.md). It does not settle the 24 case for the four-cell profile, other charts, or the overall size-76 question.

We derive a common identity here. Its two cases are proved separately in INDEPENDENT.md and DEPENDENT.md. All polynomial calculations over the binary field use square-free representatives, so x²=x.

## 1. A single ordinary character family, including the origin

Use the notation of [the cross-histogram dichotomy](https://github.com/mxym/math/blob/86de2499a8b75823746b47c7189dfe37b23e8ef6/research/theory-2026-12-13/sidon12-type-II-cross-dichotomy/README.md). Project to X/W=K⊕B, with dim K=6, dim B=2 and the labels H,N,C,D in order 0,1,2,3. Use the **trivial** character on W and the **zero** label frequency in B* throughout. Thus for θ∈K* the unnormalized ordinary sum is

    S(θ) = ∑ᵢ Fᵢ(θ) = ∑ⱼ (−1)^θ(Yⱼ),

where Yⱼ is the K coordinate of the j-th of all forty indices. By the [positive chart, §2](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md), at nonzero θ this is 0,8 or −8. At θ=0 it is 40. Define the binary function

    U(θ)=1+S(θ)/8 modulo two.                                            (1)

This is well-defined also at negative values and at zero: U(0)=1+5=0 modulo two. It has degree at most three. In fact each summand of S has ordinary integer multilinear expression ∏_{k:(Yⱼ)ₖ=1}(1−2θₖ). Every degree-d coefficient is divisible by 2^d. All coefficients are also divisible by eight by inclusion-exclusion from the values of S on the cube. Thus after dividing by eight all coefficients of degree at least four vanish modulo two. This argument uses no deletion or replacement of the principal value.

For d∈{1,2,3}, let j,k be the other two nonzero labels. Use the normalized integer transform

    E_d=(F₀F_d+FⱼFₖ−192 δ₀)/16.

By §§1–2 of the dichotomy, E_d has values in {0,±1}, with disjoint binary supports f_d. We assume each support has weight 16. Write E_d=(−1)^η_d on that support, with no meaning required for η_d elsewhere. Let V be the indicator of the **nonprincipal** positions where all four ordinary coefficients vanish. By (4) of the dichotomy

    wt(V)=30−2ρ−48/2=6−2ρ ∈ {0,4},                                     (2)

since the total number ρ of coincident pairs is 1 or 3. In particular V vanishes on all three supports. We have the binary function identity

    U = V + ∑_{d=1}^3 f_d η_d.                                          (3)

Indeed at a nonprincipal position:

* Four zeros give U=1. A single magnitude eight gives U=0.
* Four magnitudes four have negative sign product, so S=±8 and U=0.
* Two magnitudes four give U=1 precisely for opposite signs. There is exactly one active f_d, for their label difference, and η_d is one precisely for opposite signs.

At the principal position V=0. For 16,8,8,8 or 4,12,12,12 all E_d(0) vanish. For 12,12,8,8 the matching of equal sizes gives E_d(0)=(12²+8²−192)/16=+1, so its exponent is zero; the other two E values vanish. Thus there is **no principal exception to (3)** in any profile.

## 2. Two defining quadratics and the sign criterion

By §§2 and 4 of the dichotomy use

    A=q_H+q_N,        R=q_H+q_D,        qᵢ=Fᵢ/4 modulo two.

In the first four frequency variables the quadratic parts of A,R are respectively Q=xy+zt and yt. Their dependence on the last two variables is affine with linear parts α,β. These last two variables will be called b,c below, not the original frame parameter. Both A and A+R have weight 32, so α≠0 and α+β≠0: their rank-four quadratics in the first four variables cannot be balanced on those variables alone. Hence α,β are either independent or β=0. No independent change of frequency coordinates is made on different labels.

The supports f₁,f₂,f₃ are respectively the fibers (A,R)=(0,1),(1,1),(1,0), since A=f₂+f₃ and R=f₁+f₂. In particular

    F := f₁+f₂+f₃ = A+R+AR,

and V is supported in (A,R)=(0,0). In this identity F is the indicator of the union, not a Walsh coefficient.

For each support the actual sign exponent must satisfy

    |∑_{θ:f_d(θ)=1} (−1)^(η_d(θ)+θ(u))|=4      for every u∈K.            (4)

Indeed its signed sum is four times the cross count minus twelve, and at weight 16 each such count is 2 or 4 by (3) of the dichotomy. There are exactly 128 possible signings on a single support satisfying (4) alone by §4 there. Additional sign constraints, including the principal sign, may only reduce this number.

In each case we will give **one common polynomial η** satisfying (4) separately on all three fibers, and prove each fiber has full affine span. The 128 affine functions on six variables then restrict to 128 distinct functions on each fiber. Adding any such affine function to η only modulates the signed sum by a character and a possible overall sign, so preserves (4). This exhausts the 128 choices. Consequently the unknown signs in (3) necessarily have the form η_d=η+ℓ_d on the d-th fiber, with arbitrary affine ℓ_d. In particular

    V = U + η F + ∑_{d=1}^3 ℓ_d f_d.                                    (5)

This is an identity on the **same six variables**. It holds even if we enlarge the admissible signs by using arbitrary ℓ_d without imposing their principal values separately.

A coordinate detail is important here. For an invertible linear reindexing θ′=Tθ, each term in (3), including U and V, is simply composed with T⁻¹. The new sign on the new fiber is the transported old sign; the dual variables in (4) vary over all of K. A translation of a physical cross histogram multiplies its E_d by a character and thus adds a linear function to its exponent. A global sign flip adds a constant. These operations are used to describe the entire set of solutions of (4), **not** to replace the signs in (3) while holding U fixed. Equation (5) retains the actual three affine corrections representing the actual signs. No freedom to choose different frequency bases or to translate different cells independently is assumed.

The two short contradictions in the accompanying proofs use only (2), (5), the support condition on V, and deg U≤3. Both normalizations are invertible linear changes that fix the origin; the constants in A,R are retained. Such changes preserve all polynomial degree bounds, weights, and the Walsh magnitude condition (4) by dual transport.

Cases: [independent](INDEPENDENT.md) and [dependent](DEPENDENT.md). Proof archive: `sidon12-type-II-no-three-sixteens.zip`, SHA-256 `94c59f388ccd083acc89d36dfb344b92aa201367596c761e8ba8d5c9e43694ae`.
