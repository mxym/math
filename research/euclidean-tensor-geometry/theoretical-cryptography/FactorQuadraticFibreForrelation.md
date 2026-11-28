# Deterministic approximation of explicit Forrelation by quadratic-fibre elimination

## Scope

The input consists of explicit descriptions of two binary phase functions, not oracle access, not exponentially long truth tables. The result is an additive estimate of a **signed** two-phase overlap. It is not a sampler, an exact evaluation algorithm, or a resolution of P versus BQP.

All polynomials below are over F₂. Let x,u ∈ F₂^a and y,v ∈ F₂^b, and n=a+b. For Boolean phase exponents F(u,v) and G(x,y), put

    Φ(F,G) = 2^(−3n/2) Σ_{x,y,u,v} (−1)^[F(u,v)+G(x,y)+u·x+v·y].

This is the real overlap ⟨0^n| H^⊗n D_F H^⊗n D_G H^⊗n |0^n⟩ with D_P(z,z)=(−1)^P(z). In particular |Φ|≤1. A Hadamard test can estimate this signed quantity, not just its square.

Suppose an explicit input supplies

    G(x,y) = h(y) + x·π(y) + q(M(y)x+ν(y)),

where q is a single input-specified quadratic polynomial on F₂^t, not depending on y; π(y)∈F₂^a, ν(y)∈F₂^t and M(y)∈F₂^(t×a). There is **no** invertibility, fibre-size or rank hypothesis on π or M(y). The input size L includes a,b,t (in unary, or equivalently here via explicit wire lists), q and all coordinate descriptions. Accuracy and failure parameters can be given as positive dyadics; include their encoding lengths in the bit-time bound. The theorem does not find this representation for a G supplied in another form.

**Theorem.** Write r for the polar rank of q and κ=2^((b−a+r)/2). If F,h,π,ν,M are supplied as monomial lists of fixed bounded degree d, there is a uniform deterministic approximation to Φ within 0<ε≤1 in time poly(L,ε⁻¹,max{1,κ}), with exponent depending on d. In particular, if b−a+r≤C log₂ L for a fixed C and ε is inverse polynomial, the bit time is polynomial. The analogous grammar with explicit arbitrary Boolean circuits for F,h,π,ν,M has a randomized approximation in poly(L,ε⁻¹,max{1,κ},log(1/δ)) bit time with failure probability δ. For this circuit grammar with b−a+r≤C log₂ L for any fixed C≥0, the ±1/3 gap distinction is PromiseBPP-complete under uniform polynomial-time promise reductions; hardness already holds at κ=1.

## Proof: eliminating the x variables without inverting M(y)

Use the normalized Walsh transform

    qhat(w) = 2^(−t) Σ_z (−1)^[q(z)+w·z].

There are an affine r-flat A⊆F₂^t and a quadratic polynomial q* on affine coordinates for A such that qhat(w)=0 outside A and qhat(w)=2^(−r/2)(−1)^q*(w) on A. When r=0 the support A is a one-point affine flat.

For completeness, symplectic Gaussian elimination for the alternating form B(s,z)=q(s+z)+q(s)+q(z)+q(0) gives a basis whose first r vectors occur in mutually orthogonal pairs with pairing 1, and remaining vectors span the radical. One obtains it by choosing any pair e,f with B(e,f)=1, replacing each remaining vector g by g+B(g,f)e+B(g,e)f, then repeating on the orthogonal complement. Write P for this invertible change of basis and ℓ for the linear coefficient vector of q(Pz), so that

    q(Pz) = c + Σ_{j=1}^{r/2} z_{2j−1}z_{2j} + ℓ·z.

In dual coordinates w'=Pᵀw the radical sum vanishes unless w'_i=ℓ_i for i>r. Each pair then contributes a factor 2 times the sign with exponent (ℓ_{2j−1}+w'_{2j−1})(ℓ_{2j}+w'_{2j}); this is the direct sum of the four terms for that pair. Therefore A consists of the solutions of these t−r affine equations and q* is c plus the displayed pair-products. Affine parametrization w=w₀+Wz with z∈F₂^r, the quadratic q*(w₀+Wz), and r all have deterministic polynomial-size constructions over F₂.

Now Fourier-expand the q phase. In the term indexed by y,u,v,w, the remaining x character has frequency u+π(y)+M(y)ᵀw. Summing x cancels it unless this frequency is zero, in which case it contributes 2^a. Thus, with y,v,w chosen independently and uniformly on F₂^b,F₂^b,A respectively, the exact identity is

    Φ = κ E (−1)^[F(π(y)+M(y)ᵀw,v)+h(y)+w·ν(y)+q*(w)+v·y].       (1)

Indeed there remain 2^(2b+r) terms before taking their average, each with magnitude 2^(a−r/2−3(a+b)/2), and multiplying gives κ. Replicated values of u from distinct w are retained with their separate signs; omitting that multiplicity would in general be wrong. This is why no inverse map M(y) or constant rank condition over y is needed.

After substituting w=w₀+Wz, the exponent in (1) is a Boolean polynomial in N=2b+r uniform bits, of degree at most

    D = max(2, deg h, deg F · max(1,deg π,1+deg M), 1+deg ν).

For constants or zero polynomials degrees may be bounded by zero. The bound is only an upper bound, even after reduction to square-free monomials. Evaluation of the polynomial uses the given composition at polynomial bit cost; expansion is not required.

Apply [Viola, Theorem 2](https://www.cs.columbia.edu/~viola/papers/d.pdf) to fool this degree-D sign with target additive error η. To make the algorithm uniform without assuming random access to small-bias seeds, a concrete degree-one generator uses uniform α,β∈F_(2^m) and vector coordinates Tr(βα^j), j=0,…,N−1. The mean of each nontrivial parity is exactly the fraction of roots α of one nonzero polynomial of degree≤N−1: for other α the linear functional in β is nonzero, since the field trace pairing is nondegenerate. This bias is at most (N−1)/2^m. Choose m so that the bias is at most (η/16)^(2^(D−1)), then feed D independent copies to Viola's theorem by XORing their vectors. Their at most 2^(2mD) seeds can be enumerated. An irreducible binary degree-m polynomial can be found deterministically by trying the 2^m monic candidates and testing divisibility by every monic polynomial of degrees 1 through floor(m/2); this cost too is poly(N,1/η) for fixed D. The trace, multiplication, and additions have polynomial bit cost in m. If N=0, evaluate the single exponent directly.

Take K=2^(max{0,ceil((b−a+r)/2)}), so κ≤K≤√2 max{1,κ}. It suffices to take η=ε/(4K), then round κ itself with absolute error at most ε/4 and multiply the exact dyadic seed average, rounding the result to ε/4 if desired. Integer square-root arithmetic on O(L+log(1/ε)) bits supplies this approximation to κ (an integral power of two times 1 or √2). This proves the claimed deterministic bit bound uniformly. For arbitrary circuits evaluate the sign in (1) on independent uniform seeds; Hoeffding's bound uses O(K² ε⁻² log(2/δ)) such evaluations. There is no pseudorandomness claim for those circuits.

## Sharp distinction for this explicit description grammar

At a=b, q=h=0 and π(y)=y, let F(u,v)=B(u)+u·v for any explicit Boolean circuit B. Then equation (1) becomes

    Φ = E_u (−1)^B(u).

Encode the reject bit of an arbitrary bounded-error randomized Boolean circuit as B, taking its random bits as u and hardwiring its input. Acceptance probability ≥2/3 gives Φ≥1/3, and ≤1/3 gives Φ≤−1/3. This is a polynomial-time promise reduction from the circuit acceptance problem, which is PromiseBPP-complete by the uniform circuitization of a randomized polynomial-time machine. The randomized algorithm above is membership (indeed this subclass only needs direct sampling of u). Consequently a deterministic polynomial-time algorithm for the entire gap-promised circuit grammar would derandomize PromiseBPP in the promise-problem sense; in particular it would imply BPP=P for total languages. Merely applying the low-degree PRG to arbitrary circuit descriptions cannot establish that.

If B itself is given as an explicit cubic ANF, exact evaluation on this same subclass is already #P-hard, by polynomial-integer postprocessing of the exact dyadic value into #zeros; see [Montanaro, Proposition 6](https://arxiv.org/abs/1607.08473). This is compatible with the additive polynomial-time theorem. At κ=1 and promise Φ∈{−1,1}, every sign in (1) must equal this value, so even for arbitrary circuits in the grammar one evaluation works.

For an illustration with genuinely cubic G on large blocks, take b=k, a=3k, t=2k, and q(z)=Σ_j z_{2j−1}z_{2j}. Choose the two rows of M(y)x for j to be x_{2j−1}+y_j x_{2k+j} and x_{2j}, with h=π=ν=0. Then κ=1 for every k, and G contains k disjoint cubic monomials y_j x_{2k+j}x_{2j}. F can be any explicit fixed-degree ANF, with no bounded-interaction-graph restriction. Replacing the first row by y_j x_{2k+j} makes M(y) drop rank for some y, and (1) still applies.

## Related work and limits

* [Aaronson–Ambainis, Theorems 5 and 25](https://arxiv.org/abs/1411.5729) give the explicit k-fold Forrelation route to PromiseBQP-completeness when k can grow. The present algorithm does not extend to their general input, even if each individual phase has degree at most three. There is no asserted BQP-completeness of our two-phase grammar.
* [Girish–Servedio, ITCS 2026, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol362-itcs2026/html/LIPIcs.ITCS.2026.72/LIPIcs.ITCS.2026.72.html) explicitly eliminate a half-block for matched Maiorana–McFarland phases to prove extremal signs in hard oracle distributions. That is an important q=0 special case of the elimination, with the split supplied here. [Canonne–Chen–Mestre](https://arxiv.org/abs/2602.07503) subsequently strengthen the corresponding nonadaptive oracle lower bound. Neither lower bound applies to an algorithm supplied the full polynomial descriptions and coordinate split.
* [Bravyi–Gosset–Grier–Schaeffer](https://arxiv.org/abs/2102.06963) study general query/time simulation and the graph-based model, with algorithms for specific graph decompositions. This note replaces a graph hypothesis by a supplied quadratic-fibre factor, uses a deterministic rather than sampling-based estimate for fixed-degree coordinate descriptions, and separates additive and exact complexity. It does not improve the unrestricted Forrelation algorithms.
* Compare also the output-fibre and paired-phase notes in this repository, which use different decompositions of amplitudes or observables. The new ingredient here is eliminating x with the **fixed** q Fourier spectrum before accounting for a **varying** M(y), and hence obtaining a bounded-degree sign with a rank-sensitive normalization rather than an exponentially small unscaled bias. If κ is exponential, the stated algorithm has exponential cost, and finding other descriptions of a general pair is left open.

Replay of the finite algebra checks: plain Python 3, without optimization,

    python3 theoretical-cryptography/verify_factor_quadratic_fibre_forrelation.py

The checker evaluates the original four sums and the reduced sum in exact integers, including variable and rank-dropping matrices; independently checks normal-form Walsh signs against direct transform; and checks the explicit BPP embedding on small examples. It is not a benchmark of Viola's generator or a finite check of the asymptotic theorem.
