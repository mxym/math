# Deterministic corrected readout from a constructible aligned syndrome

This result isolates a genuinely deterministic output-specific step. For the supplied Bell-pair source from [FactorUniformBellReadout.md](FactorUniformBellReadout.md), a particular attainable syndrome can be picked from the Pauli label alone, at which every nonzero Fourier summand of the **unnormalized** readout has the same sign. If a compiler preserves the answer at every attainable syndrome up to a known efficiently evaluable sign, one can decide that answer in deterministic polynomial bit time, without exact probability evaluation, sampling, or reading an exponentially small numerator. A separate bounded-spectral-norm lemma proves a more general deterministic implication without exact sign alignment. The essential global compiler premise is not established for arbitrary BQP.

## One aligned syndrome in a Bell-pair source

Use the Bell coordinate pair amplitude table φ(00)=1/2, φ(01)=i/2, φ(10)=1/√2, φ(11)=0. Let μ be its product over m pairs. The checks are a supplied d-row independent binary matrix A, with Π_b projecting onto Bell labels x satisfying Ax=b; signed checks translate the b coordinate and can be incorporated in the notation. The selection probabilities p_b=<μ|Π_b|μ> need not be uniform. Let the actual output Pauli in the Bell basis be O=i^κ X^f Z^z. If Af≠0 all projected expectations are zero, so they cannot satisfy the decision premise below. Assume Af=0, and let n(b)=<μ|O Π_b|μ>.

For a local pair i write g_i(x)=conjugate(φ(x+f_i))φ(x). We use an explicit representation of its parity transform:

    sum_x g_i(x) (-1)^(y·x) = u_i (-1)^(y·c_i) k_i(y)
    with |u_i|=1 and k_i(y)≥0.

When f_i=0 take c_i=10 and u_i=1. Its probability is the mixture of the two lines through 10, so k_i(y) is the half-sum of the two nonnegative annihilator indicators. When f_i≠0 the two surviving x form one affine line through either of its points c_i, of direction f_i. Let g_i(c_i)=ρ_i u_i with ρ_i>0. The other value has the same modulus and is conjugate to the first; the ratio is ±1 because the amplitude phases are 1 or i. The two-term transform is therefore the displayed common factor times either zero or 2ρ_i. Every c_i lies in the actual source support. Choosing either endpoint in a flipped block is valid.

Let c concatenate the c_i and put b_* = A c. This syndrome is attainable, with probability at least ∏_i |φ(c_i)|²>0, and both b_* and the following phase are computed directly:

    σ_* = i^κ (-1)^(z·c) ∏_i u_i.

In the expansion 2^d n(b)=sum_h (-1)^(h·b) <μ|O Z^(A^T h)|μ>, the h term's local transform uses y_i=(z+A^T h)_i. Thus at b=b_* the linear signs cancel, and

    2^d n(b_*) = σ_* sum_h ∏_i k_i((z+A^T h)_i).

Whenever this sum is nonzero, σ_* is real and is exactly the sign of the normalized conditional Pauli expectation at b_*. Reality follows because O commutes with all checks and is Hermitian. If the computed phase is imaginary, every product must vanish, not give an imaginary readout. In the uniform-syndrome case b_* also maximizes the absolute normalized expectation by the triangle inequality. In the nonuniform case the maximum assertion concerns n(b), not n(b)/p_b.

### Precise deterministic decision premise

Assume there exists an unknown decision sign a∈{−1,+1}, and a supplied polynomial-time correction s(b)∈{−1,+1} not using a, such that

    a s(b) · <O>_b ≥ γ > 0

for every attainable syndrome b. No equality of magnitudes across b is required. Then the deterministic answer is s(b_*)σ_*. The positivity theorem alone computes no numeric probability and does not certify the all-syndrome premise for arbitrary inputs. The theorem in fact only uses the premise at the constructively aligned b_*. This explains the difference from a compiler which proves a gap at one predetermined b and gives no transport to other outcomes. The triangular #P-hard exact-bias examples of the preceding note face no contradiction: they provide exact tiny biases in a particular syndrome, not a computable corrected sign guarantee at all attainable syndromes.

Without being restricted to the Bell pairs there can be genuine sign obstruction. For example take three product magic qubits with generators ZZZ, ZYY, YZY. They commute, but their product is −YYZ, so the three generator expectations are positive while the product's is negative. No linear syndrome character straightens those signs. If a uniform example is desired, tag each of the three generators with XX on its own fresh pair. Every nonzero check word now has an X-only factor and hence all syndromes are uniform. Read O=ZZ on each of the fresh pairs and identity on the original three qubits. This O commutes with all checks. The tags multiply the surviving Fourier signs by a common linear character and the magnitudes by 1/8, so the sign obstruction remains. The normalized q(b) nevertheless has a strictly positive constant minimum (1−1/√2)/8. This demonstrates why simple sign alignment is an additional property of the Bell model, not a consequence of uniform checks by itself.

## A deterministic lemma using only bounded Fourier mass

Let q:F₂^d→[-1,1] be any real function with character expansion q(b)=sum_h c_h(-1)^(h·b), known spectral norm ||q||_A=sum_h|c_h|≤M for a constant M≥1. For any fixed positive threshold τ suppose all |c_h|≥τ can be listed in deterministic polynomial bit time, with sufficiently accurate values. Again suppose a known polynomial-time sign correction s obeys a s(b)q(b)≥γ for all b, for a constant γ>0 and unknown a. Then a can be determined deterministically in polynomial bit time. Exact pointwise q evaluation, or Fourier coefficients of the correction itself, are not assumed.

Keep the terms |c_h|≥τ in q_τ. Their number is at most M/τ. Orthogonality and Cauchy–Schwarz give

    | E s q − E s q_τ | ≤ ||q−q_τ||_2 ≤ √(τ M).

For any odd k let P_k(x) be the expected majority of k independent ±1 variables with mean x. It is a polynomial in x. For |x|≥γ a Chernoff or Hoeffding bound makes it uniformly δ-close to sgn(x) for k=O(γ^-2 log(1/δ)). In particular s(b) is δ-close pointwise to a P_k(q(b)); knowing the unknown sign is not needed to choose this polynomial. The Fourier algebra norm is submultiplicative, so

    ||P_k(q)||_A ≤ (1+M)^k,
    ||P_k(q) q_τ||_A ≤ M(1+M)^k.

These bounds follow by writing the majority polynomial in terms (1±q)/2; each factor has norm at most (1+M)/2 and the binomial coefficient sum is 2^k.

Let S be an ε-biased explicit multiset in F₂^d, meaning each nonconstant parity mean over S has modulus at most ε. An elementary construction enumerates t,u∈F_(2^j) with field size at least d/ε and uses coordinates Tr(u t^i), i=0,...,d−1. Averaging over u kills a nonzero linear form unless t is a root of its nonzero coefficient polynomial, giving the claimed error. Its size is polynomial in d for fixed ε (choose a degree-j irreducible by bounded-field deterministic search). A spectral algebra norm bounds the expectation error on S by ε times that norm. Thus

    | E_S s q_τ − E_uniform s q |
      ≤ √(τ M) + 2M δ + ε M(1+M)^k.

Choose τ,δ,ε as constants in terms of γ,M to make the right side <γ/2. The left estimate is evaluated explicitly using only s and the listed coefficients. Sufficiently fine constant coefficient accuracy can be accommodated since there are at most M/τ terms, or by keeping all terms above a slightly smaller threshold. This works even when q_τ is wrong at a specified single point. For example q(b)=(1−2·1_[b=0])/3 has norm at most one and a 1/3 modulus gap; dropping every individually small Fourier coefficient changes the sign at b=0 for large d. Only the corrected global average and the bounded sign-approximation norm justify the deterministic sample estimate.

For illustration, [the uniform Bell rank bound](FactorUniformBellReadout.md) also supplies M≤1. Expand the unflipped mixtures, leave each flipped coordinate on its overlap line, and in a fixed branch let the affine map rank be r. The Fourier support of its linear signed expectation on the syndrome is empty or a coset of the kernel of the map's transpose, of size 2^(d−r), each coefficient rescaled by the product of the local flipped masses. Since replacing light–light columns reduces rank by at most their count, that product times 2^(d−r) is at most one in every branch. Averaging does not increase the spectral norm. Furthermore any nonzero Pauli expectation of modulus ≥τ on the original product of one-qubit magic states is supported on at most floor(2 log₂(1/τ)) physical sites. For a fixed O one enumerates these sparse Pauli labels and solves an affine binary equation for h in O H(h). Each h is unique if present, and the expectation and sign are exact. Thus the heavy-list premise is a true deterministic polynomial-cost step here, not a promise that a sparse list can be found without search. The aligned-syndrome argument is more direct for this particular source; the bounded-mass lemma can apply to other models without alignability.

All assertions keep the genuine conditional gap. Neither a uniform Bell-pair source for arbitrary standard BQP circuits, nor an efficient correction with the stated all-syndrome property for those circuits, has been proved. Hence this is a positive deterministic restricted bridge, not P=BQP.

Exact replay: normal `python3 verify_factor_aligned_syndrome.py` checks 140 direct coefficient tables (60 with nonzero readout, and 60 with nonuniform syndromes), independently verifies the tagged Mermin obstruction and its uniform conditional gap, and runs a finite-field small-bias estimate on two explicit sign-table families. This includes a case where truncating small coefficients reverses the sign at an individual syndrome.
