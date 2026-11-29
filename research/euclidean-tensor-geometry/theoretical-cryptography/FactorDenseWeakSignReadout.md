# Weak Pauli words: deterministic readout of dense sign mixtures and a sharp rarity barrier

Many small Pauli rotations can reproduce an ordinary BQP circuit on one coherent sign branch while the **joint syndrome probabilities** are almost globally flat. This does not make the selected **conditional output** generic across the branches. We prove two quantitative facts about the weak-word step in [the calibrated compiler](FactorWeakAngleCalibration.md).

* For any stabilizer input and fixed stabilizer postselection, a mixture of sufficiently dense sign assignments has a deterministic classical readout algorithm. It computes only explicitly bounded low-degree sign characters and approximates the true conditional Pauli expectation, even when the probability of the postselection is exponentially small. Affine sign constraints of logarithmic codimension furnish one fully specified polynomial-time example in the weak regime.
* An opposite constant-gap readout with calibrated mass, starting from a known stabilizer Pauli eigenstate on the projected input, can only occupy an exponentially rare set of signs once the total squared sine of the rotations is small. This exponent has the correct order even with exact probability calibration.

The second fact explains why simulating the common branches of the weak-word compiler is not enough to solve its stipulated arbitrary-BQP branch. Neither statement proves P=BQP.

## 1. Projection of a Pauli orbit

Use n physical qubits, a specified pure stabilizer input |ψ⟩ with unsigned stabilizer space K, and a specified signed check projector Π of unsigned rank r space L. The signs are part of the input and the checks commute. Let O be a prescribed Hermitian Pauli commuting with the checks. A readout anticommuting with any check is zero on the projected space and is not needed here.

For t independently sign-labelled rotations, let the fixed Hermitian Pauli axes be P_i and write the word in its given order as

    U(σ) = product_i [cos(θ_i) I + i σ_i sin(θ_i) P_i],
        with σ_i ∈ {−1,+1}.

Angles need not agree. Put h=dim(L∩K), p_*=2^(h−r), and λ=sum_i sin²(θ_i). For a subset S of indices, let W_S be the ordered Pauli product of the corresponding axes, including its exact phase. The probability ⟨ψ|W_S†ΠW_S|ψ⟩ is either zero or p_*: in the Pauli expansion of Π only labels in L∩K can contribute, and their signed expectations on the Pauli-shifted stabilizer state are a binary character. Its sum is zero or 2^h. In particular the scaled conditional amplitudes have the Walsh expansion

    F(σ) = ΠU(σ)|ψ⟩ / sqrt(p_*) = sum_S a_S v_S σ^S,
    a_S = product_(i∉S) cos θ_i · product_(i∈S) i sin θ_i,
    v_S = ΠW_S|ψ⟩ / sqrt(p_*),       ||v_S|| ∈ {0,1}.

Here σ^S is the product of the signs in S. The desired mixed physical postselection gives the ratio

    m = E_D⟨F(σ), O F(σ)⟩ / Q,       Q=E_D ||F(σ)||²

for a specified sign distribution D. This is the ratio of the averaged true unnormalised numerator and mass. It is not the average of individually normalised expectations of branches selected with equal post-measurement weights.

Computing a pair of coefficients does not require constructing any amplitude vector. For A=I or O, compute

    ⟨v_T, A v_S⟩
      = 2^(-h) sum_(ell in L) ⟨ψ|W_T† A C(ell) W_S|ψ⟩,

where C(ell) is the actual signed check group element (Π accepts its plus state). The labels that can contribute are solutions of ell+label(W_T† A W_S)∈K, an empty set or an affine coset of L∩K. At ell=ell_0+z in that coset use C(ell)=C(ell_0)C(z) and commute C(z) past W_S. The resulting relative factor is a character of z, obtained from the Pauli commutation sign and the prescribed stabilizer eigenvalue on ψ. Test it on a basis. If it is nontrivial the sum vanishes; otherwise all 2^h terms are equal and the answer is exactly their common fourth-root-of-unity phase. This is polynomial bit time by binary elimination and signed Pauli multiplication, including when the physical p_* is exponentially small or when many logical qubits remain.

## 2. Deterministic estimation of the true readout

Let U_c be the uniform distribution on the full sign cube, and suppose D has density at most κ relative to U_c. For the truncation F_≤s to subsets of size at most s, orthogonality of Walsh characters gives

    E_(U_c) ||F−F_≤s||²
      ≤ Pr[sum_i B_i > s]
      ≤ λ^(s+1)/(s+1)!,

where B_i are independent Bernoulli variables of respective means sin² θ_i. The last step is the factorial-moment bound. The same mean-square error under D is at most κ times this bound, irrespective of what affine or nonlinear correlations D imposes.

Suppose a lower bound Q≥q_0>0 is given. For 0<δ≤1 take s so that κ λ^(s+1)/(s+1)! ≤ (δ/32)² q_0, or include all degrees if s reaches t. Put G=F_≤s. Then ||F−G||_(L²(D))≤ε sqrt(Q) with ε=δ/32. Consequently, for A=I as well as A=O,

    |E_D⟨F, A F⟩ − E_D⟨G, A G⟩| ≤ (2+ε)ε Q.

Here the operator norm of either A is one. Also E_D ||G||²≥(1−ε)²Q. These bounds and |m|≤1 give an exact truncated ratio of error at most 6ε/(1−ε)²≤8ε.

Both truncated quadratic forms are obtained by summing over pairs of low-degree subsets, using the kernel in §1 and sign moments

    E_D σ^(S symmetric-difference T),     with degree at most 2s.

There are at most N_s² pairs, N_s=sum_(j≤s) binom(t,j). If D is uniform on {x∈F₂^t : Mx=b}, σ_i=(−1)^x_i, a sign moment is zero outside the row space of M, or is the sign of its value at any solution inside that row space. The density bound is κ=2^rank(M). We require the system nonempty and compute rank and a solution, rather than assuming a promise about the availability of a sampling oracle.

For uniform bit complexity, approximate each sine and cosine and sign moment within 2^−B, clipping absolute values to at most one. Each a_S has t factors, so its error is at most t·2^−B by telescoping. The error in either total sum is at most (2t+1)N_s²·2^−B. Choosing B=O(log((t+1)N_s²/(δ q_0))) with a sufficiently large constant makes each additive error at most δ q_0/64. Together with the preceding denominator bound this gives total ratio error below δ. Exact dyadic arithmetic on such products uses polynomially many bits in t and B. Explicit angles of the form π/(8L) with L in unary, for example, have ordinary polynomial time sine and cosine evaluation at this precision. More generally the claim includes the actual cost of obtaining these bit approximations of the angles and the sign moments. For λ≤t^−a and κ, q_0^−1, δ^−1≤t^c, with fixed a>0 and c, a constant s suffices, and the entire computation is deterministic polynomial time if those accesses are. In particular a true promised gap is preserved by choosing δ smaller than that gap. This applies to a dense sign mixture, not automatically to a specified sign assignment, whose κ is 2^t.

## 3. Exponential rarity of an opposite high-gap output

Let B_-=(I−O)/2 on the check space. Suppose B_- v_empty=0, as when the nonzero projected stabilizer input is a known +1 eigenstate of O. The following statement also applies to any orthogonal projection perpendicular to v_empty. For every q≥2,

    ||B_- F||_(L^q(U_c))²
      ≤ sum_(S≠empty) (q−1)^|S| |a_S|²
      ≤ (q−1) λ exp((q−1)λ).

The first step is [Bonami–Beckner hypercontractivity](https://aif.centre-mersenne.org/articles/10.5802/aif.357/). Its Hilbert-vector version here follows from the scalar 2-to-q form: T_ρ is a nonnegative averaging operator, so pointwise ||T_ρ f||≤T_ρ||f||. Apply that inequality to the Fourier-rescaled vector with coefficients (q−1)^(|S|/2) times those of B_-F, then use Parseval. The second inequality follows by dropping the factors cos² θ_i≤1, expanding the product of (1+(q−1) sin² θ_i), and using e^x−1≤xe^x.

For a nonempty set S_0 of density α in the sign cube, Hölder therefore gives

    E_(S_0) ||B_- F||² ≤ α^(-2/q) (q−1) λ exp((q−1)λ).

If this scaled opposite-output mass is at least β with 0<β≤1 and 0<λ≤β/8, use q=1+β/(8λ)≥2. The right-hand norm bound is less than β/4, so α≤2^(-1−β/(8λ)). If λ=0 the opposite output is identically zero. A calibrated total mass bounded below by a constant and a conditional opposite acceptance probability bounded below by a constant imply fixed β. The estimate also applies to the set of individually calibrated branches with a fixed opposite constant gap: averaging gives the required β. For an arbitrary density-capped mixture one can replace α by κ^−1, using E_(U_c)(dD/dU_c)^p≤κ^(p−1) for p≥1.

There is a similar bound for a displacement from **any** known baseline expectation, including a balanced one. The same norm proof applies to F−a_empty v_empty, since its constant coefficient is zero. If F_0=a_empty v_empty is nonzero, put m_0=⟨v_empty,O v_empty⟩. In the sign-space Hilbert norm, the normalised vectors F/||F|| and F_0/||F_0|| have distance at most 2||F−F_0||/||F|| by the reverse triangle inequality. Their unit-norm expectations differ by at most twice that distance. Thus if |m−m_0|≥γ and Q≥q_0, the squared remainder norm under that mixture is at least γ²q_0/16. The same exponential rarity bound applies with β=min(1,γ²q_0/16). If F_0=0, use β=min(1,q_0) directly for the whole conditional mass. Merely arranging that the known initial reference is balanced therefore does not enable a dense sign mixture with a new constant decision gap when λ tends to zero.

In the weak-word compile the terminal Hadamards may be moved into the checks, so the fixed special cleanup is projection onto |+⟩ on each data site, Π|0…0⟩ has its retained output in |0⟩, and p_* is the required power of two. There λ=t sin²(π/(8L))=O(G/L) with t=GL. In the [signed flag representation](FactorCalibratedLogicalReadout.md), passing from the full sign cube to the fixed formal flag transversal and all cleanup syndromes just changes the associated data signs by Z-mask conjugation. The full-rank physical X-mask matrix makes this a uniform fibre map; the remaining Z on the output changes only its phase and leaves a Z readout unchanged. Thus the rarity assertion refers to the combined flags and cleanups, or to the uniform full sign cube as written, not to the conditional fraction after fixing an arbitrary cleanup and a transversal restriction. It does not diminish the stipulated coherent branch's gap.

The exponential order cannot be improved without extra assumptions. On one qubit use O=Z, input |0⟩, no check, and t=4L equal X rotations of angle π/(8L). Declaring that all signs agree has density 2^(1−4L). On this set the rotation is exp(±iπX/2), giving opposite mass one, with total probability calibration exactly one on every sign assignment. Here λ=4L sin²(π/(8L)) is Θ(1/L), so that density is exp(−Θ(1/λ)).

## Scope

[Fourier expansion of Clifford-plus-Pauli circuits](https://doi.org/10.1103/PhysRevA.108.032406) and [small-angle surrogate algorithms](https://arxiv.org/abs/2411.19896) already use spectral and small-angle truncation for observables. The point here is the explicitly scaled *postselected* amplitude, its fourth-root pair kernel, the true conditional ratio and uniform low-degree sign access, and the simultaneous rarity bound showing why the dense-mixture result does not extend to the arbitrary compiled sign branch. In particular, replacing all signs by a short pseudorandom list agreeing on low-degree moments is not justified by the error bound unless the omitted tail on that list is also controlled.

Exact replay: `python3 verify_factor_weak_sign_mixtures.py` compares the affine pair-sum to direct independent rational state evolution and sign averaging, verifies the finite Pauli-coset phase kernel and the Walsh tail, and checks the sharp one-qubit example algebraically.
