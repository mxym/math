# Fixed-spectrum signed sparse positive inverses and an absolute-walk boundary

This is a matrix formulation of a quantum simulation obstruction, not an algorithm against any actual target. An exponentially large matrix is specified by a polynomial-size classical program that outputs one row's at most six nonzero entries at any given binary row index. The matrix is never given as a truth table or materialized by the reduction.

**Result.** Estimating a specified inverse diagonal entry to an inverse-polynomial additive gap remains PromiseBQP-hard for rational symmetric positive definite matrices A with at most six nonzeros per row. In the constructed family, for each fixed input shape (including its starting basis string), both the complete eigenvalue multiset and every individual entry magnitude |A_ij| are the same for all programs of that shape. All program dependence is in signs. The spectrum is explicitly known, the condition number is Θ(T²) for a polynomially bounded clock length T, and the matrix has diagonal 1. A rescaling can make the additive gap constant without affecting the sign/magnitude or spectral invariance. The general sparse positive matrix task with a polynomial condition bound is in PromiseBQP.

Two comparison points make the restriction significant:

* A polynomial of degree less than T in the constructed A has the same marked diagonal entry for every sign program of that shape, even though A⁻¹ there separates the two decisions. This is an obstruction only to low-degree matrix-function evaluations, not a classical time lower bound.
* If B=I−A has ||B||₂≤1−δ and an explicitly evaluable positive diagonal scaling makes |B| substochastic by rows, that inverse diagonal has a classical randomized polynomial-time estimate for inverse-polynomial δ and error. Our hard family has ρ(|B|)>1 with a fixed margin, so not even a nonconstructive positive scaling of this kind exists. This condition is sufficient for the walk simulation, not necessary for all classical simulations.

## Sign-only real orthogonal programs

Begin with the standard PromiseBQP-hard explicit circuit acceptance task. Amplify the input circuit to probability at most 1/6 or at least 5/6. Use the real universal Hadamard–Toffoli gate set (see [Shi](https://arxiv.org/abs/quant-ph/0205115) and [Aharonov](https://arxiv.org/abs/quant-ph/0301040)), writing Toffoli as a CCZ with a Hadamard before and after on its target. The resulting logical list consists of H, CCZ and identities, acting on a known computational basis string |w⟩. Inputs and basis-state ancillas can also be hardwired by retaining two fixed |1⟩ bits to implement Z through CCZ, and X via HZH. Fix the number of wires n, the padded logical list length L₀, the output wire and w as the *shape*. The positions of the logical gates within their candidate lists may depend on the actual input.

Choose a rational u with |u−tan(π/16)|≤1/(200 max(1,L₀)), and put

    c=(1−u²)/(1+u²),  s=2u/(1+u²),
    R₊=[[c,−s],[s,c]],   R₋=R₊ᵀ.

These are exactly orthogonal and have the same entry magnitudes. The rational approximation can be obtained using elementary binary bisection on the fixed algebraic constant and needs O(log(2+L₀)) bits. Choose it close enough also that c,s>0 and c+s>5/4. In each logical time slot use a predetermined sublist with three elementary steps for each possible H location: apply Z if this location is enabled, otherwise I; apply R₊ on that wire; then apply R₊ if enabled, otherwise R₋. When disabled it is exactly I. When enabled it is R₊²Z, which approximates H since R_{π/4}Z=H for the positive real rotation. The operator norm error is at most 4|u−tan(π/16)| by the derivative of 2 arctan u and the two-rotation product bound. For each potential CCZ triple allocate another diagonal slot, CCZ if enabled and I otherwise. Only the intended gate at that logical time is enabled.

Thus every elementary step has a fixed support and entry magnitudes determined by its shape, with at most two nonzeros per row and column. Products of the intended enabled steps give a rational orthogonal circuit C whose distance in operator norm from the desired logical circuit is ≤1/50 by telescoping. For any projective acceptance event on a fixed input the probability changes by at most twice the state-norm error. Hence its actual acceptance p satisfies p≤1/4 or p≥3/4. This fixed shape schedule is polynomial in n,L₀ and unlike the logical gate program it does not use input-dependent sparsity patterns.

Use as the overall work evolution

    D = Cᵀ (−Z_out) C,

with −Z_out diagonal, so ⟨w|D|w⟩=2p−1. The circuit list for D consists of the steps for C, −Z_out, and the transposed steps for C in reverse order. Insert a common identity portion before this computation: an I step, four steps R₊,R₋,R₊,R₋ on one fixed wire, and another I step. This preserves D and fixes a useful five-site inner portion of the clock, untouched by the endpoint mixing below. Pad by identical identities if necessary. Write U_t for the step from clock t−1 to t, for 1≤t≤T, and V_t=U_t⋯U_1 with V_0=I and V_T=D.

## An exactly solved open clock

Use basis indices (t,z) with 0≤t≤T, z a computational basis word, and form

    W = Σ_{t=1}^T |t⟩⟨t−1| ⊗ U_t,
    B₀ = (W+Wᵀ)/2,    A₀=I−B₀.

Conjugating by the block diagonal matrix with blocks V_t turns A₀ into the scalar Dirichlet path matrix K=I−Adj(path)/2, tensored with the work identity, because V_tᵀ U_t V_{t−1}=I. The eigenvalues are

    1−cos(jπ/(T+2)),   j=1,…,T+1,

each with work-space multiplicity 2^n; the sine vectors with zero boundary at the two ghost sites give these values. Thus A₀ is positive definite, bounded above by 2, with condition Θ(T²), and the eigenvalues are independent of the work program.

Let a=(0,w), b=(T,w). For the scalar inverse G=K⁻¹,

    G_00 = G_TT = 2(T+1)/(T+2),       G_0T = G_T0 = 2/(T+2).

For instance the first column G_{t0}=2(T+1−t)/(T+2) solves Kx=e₀: it is affine in the interior, zero on the right ghost site, and its contribution at the left endpoint is 1. In the full work matrix, the a,b inverse submatrix has this same diagonal and instead G_0T⟨w|D|w⟩ in its off-diagonal.

Use one *fixed* orthogonal change of basis Q on the span of a,b, with Qe_a=(3e_a+4e_b)/5, Qe_b=(−4e_a+3e_b)/5 and Q=I elsewhere. Set A=Qᵀ A₀ Q. This preserves the entire eigenvalue multiset and gives the promised exact relation

    (A⁻¹)_aa = 2(T+1)/(T+2) + (48/[25(T+2)])(2p−1).               (1)

Therefore the mean value 2(T+1)/(T+2) separates both cases by at least 24/[25(T+2)]. Alternatively A/(T+2) rescales the inverse gap to at least 24/25, with explicitly known recentered threshold 2(T+1).

The two original endpoint supports in B₀ lie at clock 1 and T−1, disjoint since T≥3. Its a,b diagonal block is zero. Rotating those two indices mixes each nonzero with a zero in its row or column, never combining two different signed contributions. Thus |A| is fixed entrywise across every varying sign program of given shape. Each mixed endpoint has ≤4 off-diagonal neighbors. Any other row originally has ≤4 off-diagonal neighbors, and can acquire at most one additional neighbor: at clocks 1 and T−1 the originally connected special endpoints are different. Hence diagonal included, every row has ≤6 nonzero entries. A uniform row program computes the two candidate work transitions and, if required, the two known endpoint replacements, from (t,z) and the polynomial-size program description. All numerical entries are rationals of polynomial bit length. An unused clock label, if one insists on a power-of-two dimension, may instead be padded at construction by adding identity time steps up to the predetermined size.

This is PromiseBQP-hard in an explicit-input model. In particular, if one could estimate all these entries by a uniform deterministic polynomial-time algorithm, one would get P=BQP for total languages. The converse does not follow just by appealing to promise completeness. For BQP membership of the usual general sparse positive inverse estimation with inverse-polynomial lower spectral bound, apply sparse Hamiltonian simulation to the reversible row circuit and perform spectral phase estimation of A on the specified basis vector. Clip the computed eigenvalue to the known interval [λ_-,λ_+]. The reciprocal is λ_-⁻²-Lipschitz there and bounded by λ_-⁻¹, so inverse-polynomial spectral error and failure probability, followed by bounded sample averaging, suffice. This is the standard matrix-function algorithm; see [Cifuentes–Wang–Silva–Berta–Aolita, Lemma 15 and Theorem 36](https://arxiv.org/abs/2410.13937). Neither explicit row circuits nor the reduction require access to a real external oracle.

## Spectral approximation and what it misses

For any polynomial f of degree d<T, the a,b block of f(A₀) has no cross contribution: a product of fewer than T clock nearest-neighbor steps, including the diagonal step, cannot go from time 0 to time T. Its two single-clock diagonal blocks are fixed scalar multiples of the work identity by the same path conjugation. Therefore (f(A))_aa is independent of the signs. There exist both signs of the decision for some common shape (e.g. pad an identity program and an X on the output with fixed ancillas as described above), so eigenvalues, all entry magnitudes, and all the first T−1 marked polynomial moments by themselves cannot decide the predicate. A general classical algorithm is permitted to inspect the actual signs and use other methods.

For comparison, let a separate sparse positive A have a known interval [λ_-,λ_+] containing its spectrum, 0<λ_-≤λ_+, κ=λ_+/λ_-, and row sparsity at most s₀. A standard explicit polynomial approximation gives deterministic evaluation of one inverse entry with arithmetic cost s₀^{O(sqrt(κ) log(2+1/(ελ_-)))} times a polynomial in the input size and the degree; when s₀=1 use the diagonal directly. Write T_d for the Chebyshev polynomial. For λ_+>λ_-, use

    r_d(x) = T_d((λ_++λ_-−2x)/(λ_+−λ_-)) /
             T_d((λ_++λ_-)/(λ_+−λ_-)),
    f_{d−1}(x) = (1−r_d(x))/x.

Since r_d(0)=1, f_{d−1} is a polynomial. The scalar error is at most (2/λ_-) [(sqrt(κ)−1)/(sqrt(κ)+1)]^d on the spectrum, by the standard elementary formula for T_d(y) outside [−1,1]. This also bounds the corresponding operator error. Evaluate each monomial by enumerating the at most s₀^d paths from the specified basis index. With polynomial-bit rational input values and rational spectral bounds, the exact rational arithmetic has polynomial bit cost in the number of enumerated paths, their degree, and the encoding length: common denominators can be taken as the products of the finitely many input denominators used, with multiplicities bounded by d. If λ_+=λ_- the matrix is that scalar times I. In the sign-program family κ=Θ(T²); thus small-degree matrix polynomials are provably on the wrong side of at least a linear-in-T degree requirement, even though the spectrum is explicit. This observation is narrower than an algorithm lower bound.

There is also an exact attenuation check on this construction. If A_γ=I−γQᵀ B₀Q for 0<γ<1, set θ=arcosh(1/γ), so the quadratic recurrence for the scalar Green function with zero ghost boundaries has solutions sinh(tθ). Solving the first-column recurrence with the left source gives

    G_γ(0,0)=(2/γ) sinh((T+1)θ)/sinh((T+2)θ),
    G_γ(0,T)=(2/γ) sinh(θ)/sinh((T+2)θ).

Indeed the column entries are (2/γ) sinh((T+1−t)θ)/sinh((T+2)θ); the interior recurrence and the value 1 at the source follow from 2 cosh(θ) sinh(sθ)=sinh((s+1)θ)+sinh((s−1)θ). The only input-dependent diagonal term is (24/25)G_γ(0,T)(2p−1). At fixed γ it is exponentially small in T, while the condition number is now uniformly bounded; the original case γ=1 is the elementary θ→0 limit. This is an exact separation between conditioning and interpretation of this clock signal at fixed precision, not a limit on all reductions.

## A classical walk when positive absolute scaling is available

Let A=I−B in possibly a different sparse family, with B a real symmetric matrix and ||B||₂≤1−δ. Suppose a positive function w_i on the index set is supplied via polynomial-time evaluation of the weights |B_ij| w_j/w_i for each enumerated neighbor, to the requested dyadic bit accuracy, and each row sum of these weights is ≤1. Use these numbers as transition probabilities, with the remaining probability assigned to a killed absorbing state. Along each path multiply the signs of B entries. If a t-step path starts and ends at i without being killed, the ratios w_j/w_i telescope to one. It follows that

    (B^t)_ii = E_i[ indicator(return to i alive at t) × product of signs ].

The summand is bounded by one regardless of how many paths there are. The Neumann series A⁻¹=Σ_{t≥0} B^t has diagonal tail at most (1−δ)^{J+1}/δ. Truncate at J=O(δ⁻¹ log(2/(εδ))) and sample a uniform t≤J, multiplying the signed return indicator by J+1. Polynomially many samples give an ε-additive estimate with high probability if δ and ε are inverse polynomial. Sampling finite-precision probabilities causes only a polynomially controllable bias: round numerical row weights down (using certified lower intervals), and couple the approximating killed walk to the exact one. The coupling discrepancy accumulates at most the sum of the per-step rounding errors, multiplied by J+1 for the signed variable. This result is in BPP rather than P; the weights need not be bounded as numbers if their transition ratios are supplied to sufficient accuracy.

In the fixed-magnitude hard family, B=I−A is the endpoint conjugation of B₀. Restrict |B| to the five interior clock sites of the four planted R transitions. The restriction is unchanged by the endpoint rotation; on the invariant subspace of constant work vectors at each of these sites, it acts as (c+s) Adj(path_5)/2. Indeed each |R₊| or |R₋| has all row and column sums c+s. The spectral radius of the full nonnegative symmetric |B| is therefore at least the positive Rayleigh quotient (c+s) cos(π/6)>5sqrt(3)/8>1. If a positive scaling satisfied |B|w≤w, the matrix diag(w)⁻¹ |B| diag(w) would have nonnegative entries and maximum row sum ≤1, forcing its spectral radius ≤1, a contradiction. This obstruction holds on the constructed family irrespective of the actual decision, so it is not a characterization of hard individual inputs.

## Related work and reproducibility

[Janzing–Wocjan](https://theoryofcomputing.org/articles/v003a004/) and [Cifuentes–Wang–Silva–Berta–Aolita, Theorem 36 and Proposition 63](https://arxiv.org/abs/2410.13937) already establish closely related circuit-to-clock hardness for sparse moments and inverse diagonal estimation, respectively. Their cyclic clock also has a spectrum closely controlled by a final reflection; isospectrality alone is not the claimed novelty. This note uses the *open* clock for a rational strictly positive spectrum, an exact endpoint Green function, a change of basis that keeps one marked diagonal, and a gate compilation ensuring that every absolute entry is common to all programs simultaneously. The existing inverse theorem is more broadly applicable and gives other norm/access regimes. Positive sparse matrices also allow familiar Chebyshev acceleration unavailable in the same form across positive and negative eigenvalue intervals. The following exact checks demonstrate the algebra of the new constrained statement:

    python3 theoretical-cryptography/verify_factor_signed_sparse_positive_inverse.py

The checker compares exact dense rational inverses and moments on tiny cases with the formula, checks support/magnitude invariance under repeated signs, and verifies the planted-region absolute spectral obstruction, attenuated clock Green functions and the elementary walk path identity. It does not run a quantum eigensolver or show any unconditional classical time separation.
