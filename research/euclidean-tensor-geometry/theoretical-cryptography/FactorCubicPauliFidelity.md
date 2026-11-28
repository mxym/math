# Classical Pauli-fidelity sampling for two cubic phase layers

A modulus-square estimate is easier here than a signed amplitude. Given two explicit flat affine cubic phase states and an arbitrary intervening Clifford, their fidelity has a classical randomized polynomial-time additive estimator, with no small cubic slice or joint-rank assumption. This follows by making both parts of direct fidelity estimation classical: exact Gaussian evaluation of the Pauli responses and exact sampling of the associated squared-response distributions. The same method handles a rank-K stabilizer acceptance projector after the second cubic layer with O(K) rather than K² variance scaling. These are BPP-style estimates, not deterministic P, and not a solution of P versus BQP.

## 1. Inputs and Pauli calculations

Work over a fixed prime field F_p and let d=p^n. For odd p a cubic phase is ω^f(x), where f is a given F_p-polynomial function of degree at most three and ω=exp(2πi/p). For p=2 we also allow the weighted cubic phases ζ^f(x) in Z/8 of the [path note](./FactorPathGowersAcceptance.md). In both cases first additive differences are ordinary Clifford-quadratic phases, including after restriction to affine coordinates. A flat affine phase state has constant magnitude on an explicit affine subspace and one of the stipulated phases there.

Use orthogonal Weyl representatives W(u,v), labeled by displacement u and frequency v; phases can be chosen in the usual way, and for qubits take Hermitian Pauli representatives. Define χ_ρ(u,v)=tr(W(u,v)† ρ). The basis satisfies
```
tr(ρ σ) = d^(-1) Σ_w overline(χ_ρ(w)) χ_σ(w),
Σ_w |χ_ρ(w)|² = d tr(ρ²).
```
Conjugating a state by a given Clifford permutes the labels and multiplies the coefficients by known phases, computable by a signed tableau. Consequently it suffices to evaluate and sample before this permutation.

It is useful to do the pure and mixed cases at once. Let P_0 be a stabilizer-code orthogonal projector of rank K=p^k, with an explicit signed stabilizer group of dimension n−k in its label space, and let
```
σ = D_f P_0 D_f† / K .
```
The generator phases are part of the input; the projector uses their consistent common eigenvalue condition. The shift image of the group is a subspace L of dimension ℓ. Its diagonal subgroup has dimension n−k−ℓ, and its signed eigenvalue equations specify an affine computational support A of dimension k+ℓ. This follows either by tableau elimination or directly from the identity
```
P_0/K = d^(-1) Σ_(S in stabilizer group) S .
```
For any fixed shift u not in L, the corresponding matrix band is zero. For u∈L choose any Pauli representative in the signed group with that shift. Multiplying it by the diagonal subgroup enumerates all representatives of the shift. Their sum, in one column x, is zero off A and is a known linear phase times p^(n−k−ℓ) on A, by character orthogonality. Thus the nonzero band entries of P_0/K are an explicitly prescribed phase times 1/|A|. The space L preserves A under translation, by commutation with the diagonal subgroup. Applying D_f multiplies this band by a phase difference of f, which is Clifford-quadratic in affine coordinates on A.

It follows that, up to known Weyl phases, χ_σ(u,v) for u∈L is the normalized finite Fourier transform of a supplied Clifford-quadratic phase on A, restricted to the frequency v|_dir A. It can be evaluated exactly using quadratic Gaussian elimination, and is zero for all other shifts. The same assertion for a pure flat affine cubic phase state is the K=1 case: the unphased flat support state is stabilizer. A Clifford phase already present on that stabilizer state does not spoil the degree of the differences.

For clarity, the Gaussian calculation here has a particularly useful shape. If the quadratic polar form has rank r, split off its radical. Summing over the radical imposes affine conditions on the Fourier frequency; on a complementary nondegenerate subspace the sum is a complete square times a fixed Gauss scalar of magnitude p^(r/2). This leaves an affine support of size p^r in the restricted dual, with every nonzero squared Fourier magnitude p^(−r). In binary mod-four phase convention the bilinear polar form is extracted from the difference divided by two and need not have zero diagonal. The formulas with repeated directions are the same as in the [Gaussian reduction note](./FactorCubicGaussianReduction.md). For odd p this is ordinary symmetric quadratic elimination over F_p (diagonalize the nondegenerate block and use its one-dimensional Gauss sums). The required scalar is always in a fixed-size cyclotomic field together with a power of p or its square root. Bit lengths and exact comparisons are polynomial for fixed p.

## 2. Exact classical sampling of squared responses

The normalized squared-response distribution is
```
ν_σ(u,v) = (K/d) |χ_σ(u,v)|² ,
```
since tr(σ²)=1/K. Its shift marginal is exactly uniform on L. Indeed for each u∈L, Parseval on A gives
```
Σ_v |χ_σ(u,v)|² = p^(n−dim A) .
```
Each dual coordinate on dir A has p^(n−dim A) lifts to v, and the normalized sum of squared Fourier coefficients of the unimodular quadratic phase is one. The conditional v distribution is uniform on a single explicitly computable affine space: impose the Gaussian support condition on its restriction to dir A, and select freely among its ambient lifts. Thus a sample requires only a uniform shift in L, linear algebra to construct and solve the Gaussian support conditions for that shift, and uniform bits or base-p digits for the affine frequency. A Clifford transform just permutes the resulting labels.

For odd p exact uniform base-p digits are available by simple rejection; to bound worst-case running time in the ordinary randomized model, truncate each digit's rejection after logarithmically many trials, count failure probability in the error budget, and otherwise use the same distribution. No physical copy of a state or Pauli measurement is needed in this computational setting. This is distinct from laboratory direct fidelity estimation with tiny Pauli responses, where resolving those responses can be the main cost.

## 3. Two-layer acceptances, variance and precise scope

Consider a stabilizer input through
```
C₂ D₂ C₁ D₁ C₀,
```
with arbitrary Cliffords and two supplied cubic diagonal phases. More generally the target event is a known stabilizer projector of rank K, not necessarily a computational word. The state just before C₁ is pure affine cubic after absorbing the quadratic phases from C₀. Conjugating the target backward through C₂† gives another stabilizer-code projector, and through D₂† gives K times the normalized σ in Section 1, now in the comparison frame. Absorb C₁ using the Weyl permutation and let ρ be the pure compared state. The acceptance is
```
P_acc = K tr(ρ σ).
```

Let ν_ρ = |χ_ρ|²/d and sample from the equal mixture (ν_ρ+ν_σ)/2. The bounded exact relevance estimator is
```
Y(w) = 2K Re(overline(χ_ρ(w)) χ_σ(w))
             / ( |χ_ρ(w)|² + K |χ_σ(w)|² ).
```
It has mean P_acc and absolute value at most sqrt(K), by 2|a||sqrt(K)b|≤|a|²+K|b|². (Declare zero when both responses vanish; this is outside the sampled support.) Hoeffding therefore gives O(K ε^(−2) log(1/δ)) samples for ε-additive accuracy and failure at most δ. Each term is computable in polynomial bit time even when the responses are exponentially small: the nonzero squared magnitudes are powers p^(−r) with r≤n; the phases are exact fixed-field scalars, so division and rounding to O(ε) accuracy require only polynomial precision. The input code need not be enumerated when K is large.

There is also a useful smaller effective variance when the normalized code spectrum has little support overlap with the pure one. Sample solely from ν_ρ and use
```
Y_0(w) = K Re(χ_σ(w)/χ_ρ(w)).
Γ = Pr_(w~ν_σ)[χ_ρ(w)≠0].
```
Then the mean is unchanged and the second moment is at most K Γ. This follows by cancellation of |χ_ρ|² in the sampled second moment. Given a sound upper bound B on KΓ, median-of-means uses O((1+B) ε^(−2) log(1/δ)) samples. Evaluation can still be exact up to controlled rounding with polynomial bit lengths, since an individual ratio is at most an exponential of O(n) in magnitude. No efficient method to certify small Γ from an arbitrary input is claimed.

In particular arbitrary rank-one return or computational-output probability after two cubic diagonal layers has this randomized polynomial-time estimate, independent of the cubic rank. The same holds for a stabilizer projector of polynomial rank, including when only O(log n) qubits remain unobserved. The result is not a poly-box for general low-width marginals: a single measured bit usually leaves an exponentially large rank K. For two explicitly supplied phase states separated by any Clifford, take K=1 to get their fidelity, as stated above.

As another application, in a qubit one-Pauli expectation after two cubic layers, propagate the Pauli backward across the last phase. Its first phase difference is Clifford, so the remaining signed expectation is ⟨ψ|V|ψ⟩ for a cubic affine state ψ and a Hermitian Clifford V. The result estimates its **absolute value** by fidelity and taking a square root (choose squared precision O(ε²)), not which sign it has. It likewise does not estimate the signed overlap across an arbitrary Clifford, since fidelity is unchanged under any global phase of either state.

One exact symbolic consequence is a coNP verification upper bound for equality up to phase between two pure affine cubic states across a Clifford: inequality has a succinct witness Pauli label with differing computed responses, because the Weyls span all operators. This is only a membership statement, not hardness or an algorithm to find the distinguishing Pauli deterministically.

## Prior work and replay

The relevance-ratio method itself is [Flammia and Liu, *Direct Fidelity Estimation from Few Pauli Measurements*](https://arxiv.org/abs/1104.4695); the two-sided bounded variant here is a simple balance of the two distributions. [Leone, Oliviero and Hamma](https://arxiv.org/abs/2204.02995) emphasize the cost of experimental estimation of small Pauli responses. Here both inputs are explicit descriptions, so the exact conditional Gaussian computation replaces any measurement of a small response. [Zhang and Zhang, Theorem 8](https://doi.org/10.1103/PRXQuantum.6.010337) give additive classical estimates for one arbitrary diagonal magic layer including low-width marginals. That result is different in direction from two cubic layers with a low-rank acceptance projector, and does not by itself supply the conditional squared-response sampler for a cubic-dressed code. The purpose of this analysis is this precise extension of the phase-overlap techniques, not an improvement to experimental direct fidelity estimation or to deterministic signed overlaps.

Run `python3 verify_factor_cubic_pauli_fidelity.py` in normal mode. The verifier uses exact cyclotomic helpers from the neighboring path verifier and checks mixed-code bands, uniform conditional frequency magnitudes, and exact Pauli fidelity and variance identities on finite instances.
