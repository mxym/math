# Coarse Gaussian readout at the original reduction grids: slack and reversible equivalence

**Scope.** This checks the public Gaussian preparation and readout parameters in the Regev–LPR quantum reduction, not a method for carrying out its oracle. The weaker terminal measurement interface has substantial numerical slack at the source grids. In a natural reversible implementation model, however, a public short representative in each retained-input class makes its cleanup condition equivalent to full cleanup. Both statements are about a given forward state and its work register.

## 1. Original scales and a nontrivial certified divisor

Write M for the period lattice, L=M* for its Euclidean dual, and take a specified positive r. Set

    D = sqrt(n)/r,       s_in = 1/(sqrt(2) r),       u = r/sqrt(2).

In [Regev, Lemma 3.14](https://cims.nyu.edu/~regev/papers/qcrypto.pdf), scaling to D=sqrt(n) gives r=1. The initial amplitude on short points of M/q is exp(-pi r²||x||²), hence its squared-amplitude law before the short cutoff is D_(M/q,s_in). Its eventual unwrapped target is D_(L,u). The short theorem premise is lambda_1(M)>2D. In these units the source chooses an integer fine grid

    q >= 2^(3n) r lambda_n(M).                                   (1)

It may be chosen to be a power of two without changing a bound in the original proof; Regev's Lemma 3.12, used for its initial Gaussian state, also requires a large grid and is not replaced here. We use QFT grid size q, unrelated to a Ring-LWE instance modulus. [LPR, Lemma 4.2](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf) invokes the same Gaussian step. [PRSD, Lemma 6.7](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) uses an appropriate rescaled instance of the GDP version: for its isotropic substep the quantities are r=1/(sqrt(2)g), D=sqrt(2n)g and u=1/(2g). The condition and proof below concern the prescribed ideal Gaussian input, not the probability of success of a GDP oracle.

Choose a (3/4)-LLL basis b_1,...,b_n of M, let B=max_i ||b_i||, and use its dual basis for L. The standard length bound is

    B <= 2^((n-1)/2) lambda_n(M).                                (2)

For clarity, if g_i are Gram–Schmidt lengths, then g_i²<=2^(n-i)g_n² by the Lovasz condition and size reduction. A shortest independent set has a point outside the span of the first n-1 basis vectors, hence g_n<=lambda_n(M). Now ||b_i||²<=g_i²+(1/4)sum_{j<i}g_j²<=2^(n-1)lambda_n(M)². This is the usual [LLL successive-minimum estimate](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Lovasz/LovaszLenstraLenstrafactor.pdf). The choice of a public lattice basis does not change the lattice grid or Euclidean preparation; it only fixes the reversible coordinates. For the bit-time statements assume a supplied rational Euclidean Gram description (as in the canonical cyclotomic CM chart) and rational r². An exact rational basis description of M suffices as well. The geometric identities themselves do not require rationality. Any application on an irrational chart needs a separately certified finite-precision metric.

Let P>=n be a required tail/anchor accuracy in bits, put K=P+ceil(log2(2n))+4, and choose the smallest power of two q' at least

    2 r B sqrt(K).                                               (3)

The known number rB is bounded below by r lambda_1(M)>2 sqrt(n), so this q' is larger than 2. With (1)–(2),

    q/q' > 2^((5n-3)/2) / sqrt(K).                               (4)

For polynomial P and sufficiently large n, q' is therefore a proper divisor of the source power-of-two grid, not merely q-1 or a choice using artificial padding beyond (1). The ratio is a volume-independent lower bound. Computation of q' in the rational model uses a comparison of squared rational quantities and binary powers. The basis and q of the source can be given, or a suitable q can be chosen from its usual public length upper bound B; no successive minima need be computed.

The coordinate tail at q' for D_(L,u) is at most 2n exp(-2pi K) by the Chernoff bound of [the coarse readout note, Eq. (8)](https://github.com/mxym/math/blob/64bc28478b38a951f1f6f6d7534ea22582ff3acb/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-coarse-fourier-uncomputation.md). The separate fine-grid alias error is at most 2^{-P}: q/(sqrt(2)r)>=sqrt(2)B sqrt(K), which exceeds the standard Gram–Schmidt upper bound B sqrt(log(2n(1+2^P))/pi) for eta_(2^-P)(M). Apply the [finite alias calculation](https://github.com/mxym/math/blob/746fe0edbe243959479b61a971af17a34f06009f/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-periodic-gaussian-fourier-readout.md). This does not remove the original preparation/truncation errors, which in the source are negligible in n, not asserted to have arbitrary prescribed 2^{-P} precision.

Thus a terminal readout in L/q'L suffices for the unwrapped specified target, with negligible coordinate and alias losses. It preserves only the frequency character on H=(q/q') (Z/qZ)^n. In the earlier exact criterion the work may retain the input coset C mod H, of which there are (q/q')^n. The number of retained input-tag bits is at least (5/2)n²-O(n log(P+n)) in the indicated regime. That is a strict weakening of the *terminal readout requirement*, not yet of the cost of producing the required state.

## 2. Public representatives and exact reversible equivalence

Let t=q/q'. For each coset C mod H, take the centered coordinate vector a_C modulo t, and form the known point

    x_C = (1/q) sum_i (a_C)_i b_i.

It belongs to M/q, has residue in C, and obeys

    ||x_C|| <= nB/(2q') <= D/4 < D                            (5)

by (3) and P>=n. Thus every coset has a publicly **given-form short representative** in the preparation domain. It is not obtained by solving a closest-point task. Any two points of norm < D in M/q with the same full residue modulo M coincide: their difference would be a nonzero member of M shorter than 2D. On this abstract preparation domain each active residue s therefore has a single short lift x_s, already present as an input register.

Suppose one has a reversible partial cleanup operation U with the following stipulated action on these given short-input basis states:

    U |s,x_s,0> = |s>|w_s>.                                      (6)

The residue register is preserved. All other working registers are included in w_s, so U† is defined with the same register layout. For an exact coarse interface, w_s is the identical unit vector throughout each coset of H on its active support, by the preceding coarse readout theorem. The vector itself need not be efficiently describable.

Apply this specified U to the given short-input superposition. For each output residue s reversibly compute the anchor residue s_C of x_C using (5), but keep the original residue s. Run U† with s_C in the residue slot and the **actual** work register |w_s> in the other slot. It gives precisely |s_C,x_C,0> in those slots since w_s=w_{s_C}. Erase these known anchor data by reversible integer arithmetic controlled by the original s. This leaves the fully cleaned |s> and zeroed work, coherently across the whole original superposition. No work vector is cloned, measured or independently synthesized. The construction takes one additional inverse call and polynomial public arithmetic. Conversely, a full cleanup is already a partial one (and may append a publicly computable coset tag).

For the source grids and this reversible interface, **exact partial cleanup and full cleanup are computationally interconvertible**, despite the exponential reduction in what the terminal measurement requires. The job uses an already supplied U and its reversible inverse; it constructs neither U nor a BDD/GDP oracle. The elementary act of reversing a computation with known data is standard [Bennett uncomputation](https://www.cs.princeton.edu/courses/archive/fall04/cos576/papers/bennett73.html). The point here is that the very same certified q' supports a short, easy anchor for **every** possible workspace class in the original Gaussian preparation.

## 3. Approximate reversible equivalence in the natural squared-amplitude metric

Let mu be the law of X~D_(M/q,s_in) conditional on ||X||<D, indexed by its injective residue labels. Write mu_C for its conditional law within C and p_C for the coset probabilities. For the work vectors in (6), define

    E_2 = sum_C p_C [1-|| E_(s~mu_C) w_s ||²].

This is the weighted within-coset error, not a statement about basis measurement probabilities or a claim that every workspace is close to the same vector. A deterministic anchor could be at a rare exceptional label, so the exact proof alone would not imply an E_2 approximation.

There is instead a public randomized anchor with the appropriate average law, still at the same q'. Before truncating, the conditional Gaussian in C is exactly D_(x_C+(1/q')M,s_in). It has a deterministic bounded-time sampling design fed by a uniformly chosen finite random tape, with uniform TV error at most alpha=2^{-P} for every C; see below. If the draw lies outside ||x||<D, replace it by the safe x_C from (5). This keeps the anchor valid on all branches. For a fixed random tape, the anchor and its residue are deterministic functions of the coset; they can be computed and cleared reversibly on superposed cosets. The tape is chosen externally independently of the input and kept fixed throughout each reversible execution. In particular this operation is **not** measuring the quantum coset to choose classical randomness.

Let tau=Pr[X outside the short ball] for the untruncated D_(M/q,s_in). The exact untruncated conditional law inside the ball pushes to mu_C when conditioning. Replacing a bad draw by x_C has TV at most Pr[bad|C] from mu_C, and approximation adds alpha by data processing. Averaged with the truncated coset probabilities p_C, this is at most

    alpha + tau/(1-tau).                                         (7)

Indeed p_C=Pr[C](1-Pr[bad|C])/(1-tau). The mass tau is exponentially small on the actual stated short scale, independently of the lattice: on the tail, split its Gaussian weight into two factors, one of which is at most exp(-pi n), and use rho_(sqrt(2)s_in)(M/q)/rho_(s_in)(M/q)<=2^(n/2) by Poisson and monotonicity. This gives tau<=2^(n/2)exp(-pi n).

Now use the anchor residue and U† as in §2. For a fixed tape, compare with the same inverse call fed the ideal anchor vector w_(anchor(C)). This comparison returns known anchored data, which the arithmetic clears. Unitary invariance of vector distance gives the squared norm discrepancy within the branch labeled s as exactly ||w_s-w_(anchor(C))||². Branches for different original s are orthogonal. With an exact independent mu_C anchor, the average squared discrepancy is

    sum_C p_C E_(s,a iid mu_C) ||w_s-w_a||² = 2 E_2.

The function being averaged is in [0,4], so (7) adds at most 4[alpha+tau/(1-tau)]. For each tape, trace distance of the pure outputs is at most their vector norm discrepancy. Convexity and Cauchy–Schwarz for the tape mixture yield a trace error bound

    sqrt( 2 E_2 + 4 alpha + 4 tau/(1-tau) ).                       (8)

Any extra specified error in the initial forward state is added by contractivity. Thus negligible E_2 gives a negligible full cleanup error at the same source truncation precision, with one additional inverse call. This proof does **not** replace E_2 by a bound on only the coarse Fourier law; such a replacement would require a separate within-coset flatness estimate. It also does not apply to an irreversible terminal sampler, a noninvertible measurement channel, or unspecified access to a reported classical outcome.

**Why the anchor sampling is an ordinary classical routine.** A supplied basis of (1/q')M has all Gram–Schmidt lengths at most B/q'. Its one-dimensional conditional widths at s_in are therefore at least q'/(sqrt(2)r B)>=sqrt(2K). Use the sequential shifted sampler with that supplied basis (the [GPV shifted Gaussian method](https://web.eecs.umich.edu/~cpeikert/pubs/trap_lattice.pdf)). In each coordinate its exponent is the corresponding orthogonal Gram–Schmidt square, with a center determined by the already drawn higher coordinates and the given shift x_C. Its scalar normalizer, divided by its scalar width, is 1±epsilon_0 uniformly in the center, by Poisson, with epsilon_0<=2 exp(-2pi K)/(1-exp(-2pi K)). Summing the unnormalized mass successively gives the same product bounds for the target normalizer. The resulting density ratio is in [exp(-4n epsilon_0),exp(4n epsilon_0)], enough for TV well below alpha/2 with the stated K.

For completeness each scalar draw can be capped with negligible failure in bounded bit time. Its conditional center is rational in the supplied basis. Restrict to an integer interval of radius O(width sqrt(P+log(n+2)+1)+1). Gaussian tails and the mass on the central width interval bound the relative truncation error uniformly; uniform integer proposals on that interval with Gaussian acceptance have inverse-polynomial expected count. Use sufficiently many capped trials, round each acceptance probability with guard bits, and allocate TV alpha/(O(n)) per scalar call. Integer interval sizes only enter through their bit lengths. For an LLL basis the recurrence has size-reduced Gram–Schmidt coefficients, so every capped center and sampled coordinate has polynomial bit length in the given data; the same follows by bounding a finite triangular recurrence. This provides a finite random tape with a polynomial bit bound, so the classical arithmetic can be used reversibly with a fixed tape. No sampling at the unknown small original lattice scale or access to the partial-cleanup work vectors is needed to draw the anchor.

## 4. A parameter conflict for making all within-coset cleanup vacuous

The public anchor per class does not make those classes singleton on the short support. At q' in (3), the zero class alone contains (1-1/(4K))2^n or more short input points, up to the integer rounding of this bound. In fact take x=(1/q')sum_i sign_i b_i. These points all belong to that class; their residues are distinct since q'>2. The mean squared length under uniform signs is sum_i ||b_i||²/(q')²<=D²/(4K), so Markov gives the claim.

There is also a lattice-wide obstruction to a simple alternate way of avoiding all within-coset interference. If the coarsening satisfies lambda_1(M)/q'>=2D, each H class has at most one input point in the radius-D open ball, so the coherence requirement is vacuous there by geometric separation. But then **no deterministic representative set** of L/q'L can contain more than 2^{-n/2} mass of the unwrapped D_(L,u). To see this, any such set has at most (q')^n points, each with unnormalized weight at most one, while Poisson gives rho_u(L)>=u^n det M. Balls of radius lambda_1(M)/2 pack modulo M, so det M>=v_n(lambda_1(M)/2)^n, where v_n is the unit ball volume. In this separation regime,

    D_(L,u)(representative set)
       <= [(v_n)(u D)^n]^{-1}
       <= 2^{-n/2}.

The last inequality uses uD=sqrt(n/2) and the inscribed cube bound v_n>=(2/sqrt(n))^n. This obstruction is about trying to ignore all genuine folding by fixed representative selection, not about another sampler with different resources. It locates a precise conflict in that proposed shortcut without declaring an impossibility for all quantum or classical algorithms.

The conclusions are therefore separate: the source grid has exponential coarsening slack for the terminal measurement; under reversible access that suffices to interchange the actual cleanup interfaces with public anchors; and there is no new way to implement either oracle or classicalize the original reduction. The companion checker exercises representative/annihilator arithmetic and the exact two-weight norm identity on generated rational models.
