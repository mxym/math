# When the PRSD Gaussian sample interface is automatic on supplied q-ary ideal lattices

The classical step of [Peikert–Regev–Stephens-Davidowitz (PRSD), Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) is given Gaussian draws on an ideal \(I\) at a spherical baseline \(r\ge\sqrt2\,q\,\eta(I)\) and a family of ellipses of no smaller axis width. We show that, at this very baseline, these draws are already available classically from the supplied lattice basis for **every \(q\)-ary additive sublattice in a prime-power cyclotomic integer ring**, not just for the two trace lattices or for ideals stable under a particular tower. We also give a polynomial-time, optimal-within-scope ordering criterion for a broader set of given lattices.

This is an elimination of a sampling input on a specified class of supplied lattices. The other requirements of PRSD, including the average-case decision oracle and its outer quantum step, are not eliminated; the unrestricted arbitrary-ideal sample requirement is not resolved. No unknown observations or labels are used.

## 1. Statement

Let \(M\) be an effective full cyclotomic conductor, \(K=\mathbb Q(\zeta_M)\), \(R=\mathbb Z[\zeta_M]\), and \(n=\varphi(M)\). For \(K=\mathbb Q\) one may take \(M=1\). All Euclidean norms use all embeddings. Take any explicitly supplied full-rank additive sublattice \(\Lambda\subset K_{\mathbb R}\) which is a rational scale of an integral sublattice \(J\subset R\); an ideal is not required for this theorem. Compute
\[
       g=\exp(R/J)=\min\{g'>0:g'R\subset J\},\qquad
       C_M^2=\prod_{p\mid M}2(1-1/p).
\]
Here \(\exp\) denotes the additive exponent of a finite group. \(J\) can be taken to be the primitive integral lattice on the rational scaling line of \(\Lambda\), as described below. Fix a rational integer \(q\ge2\), a smoothing error \(0<\epsilon\le1/(32n)\), and a spherical baseline \(r>0\) satisfying
\[
              g C_M\le \sqrt2\,q,\qquad
                 r\ge \sqrt2\,q\,\eta_\epsilon(\Lambda).
            \tag{1}
\]
Then for each known width-square matrix \(S\succeq r^2 I\), and each known center (in particular zero), there is a classical randomized polynomial-bit algorithm to sample the lattice Gaussian with masses proportional to
\[
         \exp[-\pi(x-c)^{*}S^{-1}(x-c)],\qquad x\in\Lambda ,
             \tag{2}
\]
to total-variation error \(2^{-P}\) for any given \(P\ge1\). Input data consist of the explicit lattice basis, a center rational in those coordinates, and rational metric for (2), or a certified bit-computable metric with binary spectral bounds as in §3; \(\log q\) counts as input bits. There is no invocation of a decision oracle to **generate** these samples. In the abstract exact-real sampling model the Gaussian rejection correction used below is exact. The field conductor and the ordinary lattice description are public mathematical inputs.

Every full prime-power field has \(C_M\le\sqrt2\), so \(g\le q\) suffices there. In particular **all** \(qR\subseteq J\subseteq R\) meet the first part of (1), with no primality, splitting, or factorization assumption on \(q\). Both ordinary \(q\)-ary sublattices and those that become \(q\)-ary by rational scaling are included. For other cyclotomic conductors (1) is an explicit sufficient condition, not a claim that every \(q\)-ary sublattice satisfies it.

## 2. A geometric proof of the certificate

First take any fixed ordered Euclidean basis \(B=(b_1,\ldots,b_n)\) of an ambient lattice \(L_0\), and \(gL_0\subseteq J\subseteq L_0\). Compute the upper triangular **column** Hermite normal form \(H\) for \(J\) in the integer coordinates of \(B\). Its \(i\)-th diagonal \(h_{ii}\) is the positive generator of the possible \(i\)-th coordinates of points of \(J\) supported on the first \(i\) basis vectors. Thus \(h_{ii}\mid g\) since \(g b_i\in J\). The first \(i-1\) columns of \(BH\) span the same real subspace as the first \(i-1\) columns of \(B\), giving the exact Gram–Schmidt identity
\[
                        \|\widetilde{(B H)}_i\|
                              =h_{ii}\|\widetilde b_i\|.
            \tag{3}
\]
No LLL or finding of short vectors is involved. The observation that a \(q\)-ary Hermite basis has diagonals dividing \(q\) is classical, for example [Alwen–Peikert, Generating Shorter Bases for Hard Random Lattices, §2.4.1](https://web.eecs.umich.edu/~cpeikert/pubs/shorter.pdf); (3) simply retains an arbitrary known ambient metric.

For \(R\), use the powerful monomial tensor basis across the prime-power factors of \(M\). These are products of roots of unity, so every column has length \(\sqrt n\). The tensor identification is integral: the factor roots generate \(R\) by CRT on their coprime orders, and the ranks multiply. The trace-dual lattice likewise tensors. In the \(p^a\) factor a codifferent element is \(w_p=(1-\zeta_p)/p^a\); membership follows from the cyclotomic derivative formula, and
\[
             \operatorname{Tr}(|1-\zeta_p|^2)=2p^a,
             \qquad \|w_p\|^2=2/p^a.
\]
This uses \(\operatorname{Tr}(\zeta_p)=-p^{a-1}\), also for \(p=2\). Tensoring gives a nonzero \(w\in R^*=R^\vee\) of squared length \(2^{\omega(M)}/M\); for \(M=1\) take \(w=1\). The ordinary metric dual agrees with the trace codifferent because conjugation preserves that ideal.

Now let \(\Lambda=tJ\) for a positive rational \(t\). The known Hermite basis has maximal Gram–Schmidt length \(\beta\le t g\sqrt n\) by (3), and \(w/t\in\Lambda^*\). The two distinct dual points \(\pm w/t\) in the smoothing definition give
\[
 \eta_\epsilon(\Lambda)\ \ge\ \frac{t}{\|w\|}
                           \sqrt{\log(2/\epsilon)/\pi}.
\]
Since \(\sqrt n\,\|w\|=C_M\), (1) implies
\[
             r\ \ge\  t g \sqrt n\,
                            \sqrt{\log(2/\epsilon)/\pi}.
            \tag{4}
\]
In the inner product \(S^{-1}\), each Gram–Schmidt length of this same **given** lattice basis is at most its ordinary length divided by \(r\): evaluate the metric distance to the previous span at the ordinary orthogonal projection and use \(S^{-1}\preceq r^{-2}I\). Thus (2) is a width-one sampling problem in a known metric, with every scalar recursive width at least \(\sqrt{\log(2/\epsilon)/\pi}\). This reasoning needs no test of the actual smoothing parameter or shortest vector.

The primitive \(J\) and \(g\) are classical exact input certificates. In ring-basis coordinates clear a common rational denominator of a lattice basis, then divide the resulting integer matrix by the positive gcd of all its entries. This gives \(J\subset R\) not contained in \(aR\) for any rational integer \(a>1\), and the result is independent of the supplied basis and rational scaling choice. Compute \(g\) as the largest Smith invariant, or as the least common denominator of the inverse of its integral basis matrix. The latter formula holds because it is exactly the least integer sending every basis vector of \(R\) into \(J\). All these operations are polynomial bit time without factoring \(q\) or any ideal.

## 3. The classical sampling interface, with precision

The high-width Gaussian sampling ingredient is the known sequential sampler with exact rejection correction; see [Brakerski–Langlois–Peikert–Regev–Stehlé, Lemma 2.3 and Appendix A](https://arxiv.org/pdf/1306.0281). In the metric here, the scalar centers are determined by the supplied center and the higher basis coefficients already drawn. Every scalar normalization \(\rho_\sigma(\mathbb Z-v)\) lies between \((1-2\epsilon)\sigma\) and \((1+2\epsilon)\sigma\): use the Fourier expansion and \(4e^{-\pi\sigma^2}\le2\epsilon\). Multiplying the scalar probabilities gives the exact target weight \(e^{-E(x)}\), where \(E\) is the quadratic exponent in (2), divided by the product of the realized scalar normalizers. Accept with probability equal to this latter product divided by \((1+2\epsilon)^n\prod_j\sigma_j\). The accepted mass is proportional to the target, and the acceptance probability is at least \(((1-2\epsilon)/(1+2\epsilon))^n\), bounded below absolutely. This rederives the needed sampler and shows why one can request accuracy much better than the specific \(\epsilon\) used in (1).

For a rational metric, the basis geometry and scalar centers can be computed by exact rational linear algebra. Scalar normalizers are evaluated by the rapidly convergent Poisson series; standardized continuous sampling followed by a unit-cell rejection envelope implements the scalar sampler, as in the cited appendix. To obtain a capped bit implementation, truncate proposal counts and Gaussian standardized tails at the precision requested for the polynomial number of conditional calls. A cell probability on the retained standardized range is at least \(\sigma^{-1}e^{-O(P')}\) when that range has tail budget \(2^{-P'}\), so the logarithm of the required evaluation precision is polynomial in \(P'\) and the bits of \(\sigma\). The integers generated in each capped draw and in all subsequent rational center updates have polynomially bounded bit length; this follows inductively from Gaussian tail bounds and the bit lengths of the fixed rational Gram–Schmidt coefficients. For details of the same elementary scalar envelope and rounding-boundary coupling, see [the known trace-lattice mass subroutine, §3](ring-lwe-prime-power-full-gaussian-mass.md). Truncating the outer correction likewise costs only a logarithmic number of trials in the accuracy. This yields (2) within any requested \(2^{-P}\).

The same argument works for a given nonrational metric, including a specified canonical ellipse, if the entries have certified polynomial-bit approximations and its eigenvalues admit positive lower and finite upper bounds with polynomial binary logarithms in the supplied coordinates. One may approximate its metric matrix \(G\) by a rational \(\widetilde G\) with
\((1-\delta)G\preceq\widetilde G\preceq G\), for any prescribed \(\delta\in(0,1/8]\). For example, approximate the entries to operator error below a certified fraction of \(\delta\lambda_{\min}(G)\), then subtract that operator-error bound times the identity. This only shortens the Gram–Schmidt lengths. To justify arbitrary TV control, write \(E(x)=\pi\|x-c\|_G^2\) and \(F(t)=\log\sum_x e^{-tE(x)}\). The scalar normalizer comparison above also shows that for all \(t\in[1/2,1]\), the mass is within a fixed factor of the continuous volume expression, proportional to \(t^{-n/2}\). For \(t\in[3/4,1]\), Jensen's inequality gives
\[
 \mathbb E_t E
  \le 4\big(F(t-1/4)-F(t)\big)=O(n),
        \qquad F'(t)=-\mathbb E_t E.
\]
The broadening from \(G\) to \(\widetilde G\) increases each weight, and increases the normalizer by at most a factor \(\exp(F(1-\delta)-F(1))=e^{O(n\delta)}\). Hence the TV error is \(O(n\delta)\), uniformly over the supplied center. This permits any requested accuracy without requiring a spectral margin in (1). PRSD's specified canonical place ellipses have this representation: the embedding arithmetic is known, and the widths themselves are given to sufficient precision with their logarithmic bounds. The feasibility of classical generation does not depend on how large the widened axis is on a numerical rather than bit scale.

## 4. An exact ordering criterion for other supplied lattices

There is a useful broader certificate even when \(g>q\). Take a fixed supplied ambient basis \(B=(b_1,\ldots,b_n)\) with rational positive-definite Gram matrix and any supplied full-index sublattice \(J\) in its coordinates. We can minimize the longest Gram–Schmidt length **among Hermite bases obtained by permuting this particular ambient basis** in deterministic polynomial bit time. Define
\[
 C(S,i)=o(S,i)\operatorname{dist}\bigl(b_i,\operatorname{span}_{\mathbb R}\{b_j:j\in S\}\bigr),\quad i\notin S,
\]
where \(o(S,i)\) is the order of the image of \(b_i\) in \(L_0/(J+\sum_{j\in S}\mathbb Z b_j)\). In the Hermite basis attached to an ordering, its next diagonal is exactly this \(o(S,i)\): the condition for a multiple of \(b_i\) to lie in \(J\) after subtracting earlier basis vectors is precisely the diagonal projection condition from (3). Thus the exact next Gram–Schmidt length is \(C(S,i)\).

Both factors are nonincreasing as \(S\) grows without \(i\), the order by divisibility and the distance by projection. A greedy rule that at each step chooses any minimum of \(C(S,i)\) is therefore optimal for the maximum cost. Indeed in an optimal ordering take the first element not yet in the current \(S\). All its earlier elements in that ordering already belong to \(S\); monotonicity gives a feasible next cost no larger than the optimum bottleneck. Greedy costs no more. Induction proves the claim without enumerating permutations. To compute the costs use the integer lattice \(J+\sum_{j\in S}\mathbb Z b_j\) in basis coordinates and exact quotient-order arithmetic. The squared distance comes from a rational Gram Schur complement, so comparisons of squared costs are exact. Reconstruct the resulting upper triangular Hermite basis once the order is fixed. The same argument uses any supplied rational metric, not just the canonical metric. This optimizes only this explicit class of bases, not all bases of the lattice.

For perspective, the coarse \(g\)-bound can be very loose: in \(\mathbb Z^k\) take the known lattice \(\sum_{i=0}^{k-1}2^i x_i=0\bmod 2^k\). Its quotient exponent is \(2^k\), but descending coordinate order gives every relative order 2, and hence Gram–Schmidt length 2. This familiar gadget-shaped lattice is only an illustration of the certificate, not a claim that this gap must occur for every ideal. For a cyclotomic ideal and the pure power basis all first-order quotient elements are units in \(R\) before passing to \(R/J\), so their additive order is \(g\); the ordering rule alone cannot uniformly solve the unrestricted ideal problem.

## 5. Natural ideal families and exact scope

* **Prime-power conductor.** Besides all \(q\)-ary ideals, every Galois-invariant fractional ideal in \(R=\mathbb Z[\zeta_{p^a}]\) has \(g\le p\) after primitive rational normalization. At each rational prime, invariance means equal exponents over its primes above. Away from \(p\) the ramification index is 1, so the common exponent is a rational prime power and cancels. At \(p\) there is one prime and \(pR=\mathfrak p^n\), so its residual exponent lies in \([0,n-1]\), yielding \(pR\subseteq J\). This includes all powers of that prime, and applies for any reduction modulus \(q\ge p\) even if \(p\nmid q\).
* **General full cyclotomic conductor.** The same valuation argument proves \(g\mid\operatorname{rad}(M)\) after rational normalization for every fully Galois-invariant fractional ideal: every prime's common exponent is reduced modulo its common ramification index, so each ramified rational prime is needed at most once. Thus \(q\ge C_M\operatorname{rad}(M)/\sqrt2\) automatically suffices for all those invariant ideals. Any noninvariant ideal meeting the actual exponent criterion is also covered, without recognizing or assuming invariance.
* **Not arbitrary ideals.** There is no uniform bound \(g\le q\) for all input ideals even in a fixed prime-power field. For example in \(\mathbb Q(i)\) the ideals \((2+i)^j\mathbb Z[i]\) are primitive on their rational scaling lines for \(j\ge1\), because the other prime over 5 does not divide them. Their additive quotient exponent is exactly \(5^j\), as is seen by intersecting with the rational integers. This is a counterexample to automatic satisfaction of the sufficient certificate, not a claim these particular supplied Gaussians cannot be sampled using other methods.

In PRSD the stated sample interface is used at the **pre-shortening** baseline \(r\) and its specified widened ellipses, so (1) supplies that input on the displayed classes with the same geometric width requirement. A negligible smoothing error in the original theorem is eventually smaller than \(1/(32n)\); for the sampling bound one may therefore simply use \(\epsilon=1/(32n)\) and monotonicity of smoothing in its error parameter. Their eventual narrower Gaussian output is a different requirement; it need not satisfy (4). Nothing here provides the average-case predictor or decides or searches Ring-LWE. The intermediate classical sample generation and the reduction's outer quantum step must remain separate.

The prior Hermite and high-width sampler facts, and the powerful/codifferent bases in the [LPR Toolkit](https://web.eecs.umich.edu/~cpeikert/pubs/toolkit.pdf), are used as known ingredients. The added scope is the direct implication at the original PRSD baseline for *all* these specified additive and ideal classes, independent of modulus factoring and tower symmetry, and the exact finite-quotient/metric ordering criterion. The [all-width trace-lattice note](ring-lwe-prime-power-full-gaussian-mass.md) has a different range: arbitrary small width and relative mass for two explicit shapes, not the present broad-width conclusion for general members of a much larger class.
