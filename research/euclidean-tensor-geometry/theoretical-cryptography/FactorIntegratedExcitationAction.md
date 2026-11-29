# Full-state simulation with bounded integrated excitation action

**Theorem.** Fix a local dimension bound and consider a finite product of bounded-dimensional sites. The initial state is a supplied pure product \(\bigotimes_i u_i\). Let \(M=\sum_i (I-|u_i\rangle\langle u_i|)\), and let \(P_m\) be the projector onto exactly \(m\) relative excited sites. Allow a polynomially described sequence of arbitrary, possibly dense, two-body Hermitian Hamiltonians with nonnegative segment durations. The reference, and therefore \(M\), is fixed throughout; no commutation between segments is assumed.

Remove the number-preserving block
\[
 H_{\parallel}(t)=\sum_m P_m H(t)P_m,\qquad H_\perp(t)=H(t)-H_{\parallel}(t).
\tag{1}
\]
As below, both operators are still two-body. Center \(H_\perp(t)\) in the **initial** product, writing
\[
 H_\perp(t)=\sum_i D_i(t)+
 \frac12\sum_{i\ne j,a,c}J_{ia,jc}(t) A^0_{ia}(t)A^0_{jc}(t)
\tag{2}
\]
with the conventions of [the dense two-body sector bounds](FactorBosonicDefectDenseCLT.md): local Hermitian directions of norm at most one, a bounded number per site, \(A^0\) shifted by its reference expectation, \(D_i\) centered, and \(J\) real symmetric with zero onsite blocks. Put
\[
 \lambda(t)=\|J(t)\|_{\rm op}+\max_i\|D_i(t)\|_{\rm op},\quad
 f(t)=\sqrt{\operatorname{Var}_{u}H(t)},\quad
 L=\int_0^T\lambda(t)\,dt,\quad S=\int_0^T f(t)\,dt .
\tag{3}
\]
The variance agrees with that of \(H_\perp(t)\).

Uniformly over such evolutions, for \(0<\epsilon<1/4\), a truncation to at most
\[
                 m=\left\lceil C e^{C L}
                    (1+S^2+\log(2/\epsilon))\right\rceil
\tag{4}
\]
relative excited sites suffices to approximate the **entire final state** in vector norm by \(\epsilon\). If this exceeds the site count, use the whole space. The truncated evolution uses the compression of the *full* Hamiltonian, not only \(H_\perp\). The same cutoff also suffices uniformly along the trajectory. There is no action charge for \(H_\parallel\) and no separate restriction on the physical duration.

For fixed supplied upper bounds on \(L,S\) and a fixed target additive accuracy, this gives deterministic polynomial-bit-time preparation of an explicit classical product-superposition description of the state. In particular one can deterministically estimate any specified product-effect probability. For full readout in rationally specified product POVMs, sequential randomized sampling gives total variation accuracy \(\epsilon\) (adjust internal constants); a deterministic arbitrary classical predicate of the readout is not claimed. Local mixed product inputs are covered by local purifications as explained below. Thus specified binary product readout at bounded promise gap lies in P for this family; no claim about general BQP is made.

## 1. Number-changing action

Every two-site term changes the number of excited sites by at most two. Consequently (1) is explicitly the three-point phase average
\[
        H_\parallel=\frac13\sum_{k=0}^2
           e^{2\pi i k M/3}H e^{-2\pi i k M/3}.
\tag{5}
\]
Each phase is a product of local phases; (5) can be formed term by term in fixed local dimension. Equivalently retain just the blocks of each one- or two-site term that preserve its local excitation count. The latter involves only orthogonal projectors, not algebraic roots of unity. Equation (2) follows by expanding the resulting two-body terms in bounded-size local Hermitian bases and centering, including the induced local fields. One can use canonical local traceless bases so that coefficients for an identically zero \(H_\perp\) actually vanish. The vacuum \(u=\otimes_i u_i\) spans \(P_0\), so \(H_\parallel u=\langle u,Hu\rangle u\), \(H_\perp u=(H-\langle u,Hu\rangle)u\), and the common variance is \(\|H_\perp u\|^2\).

For each \(r=1,2\), the size-\(j\)-to-\(j+r\) block satisfies by the sector bound (6) of the companion note
\[
 \|P_{j+r}HP_j\|
   \le C_0 \bigl((j+1)\lambda(t)+\sqrt{j+1}\,f(t)\bigr).
\tag{6}
\]
Only this inequality and its adjoint will be used for leakage. Thus any independently supplied measurable nonnegative \(\lambda,f\) satisfying (6), with fixed \(C_0\), can be substituted in the analytic statement. No corresponding estimate of the preserving block is needed.

## 2. Exponential excitation tail with two resources

Write \(\psi(t)\) for the exact unitary solution, \(F(t)=\langle\psi(t),e^{\theta(t)M}\psi(t)\rangle\), and abbreviate expectation in this state by brackets. Let \(0<\theta(t)\le1\). A pair of sectors \(j,j+r\) contributes to the commutator a term bounded in absolute value by
\[
 2[e^{\theta(j+r)}-e^{\theta j}]
       \|P_{j+r}HP_j\|\,\|\psi_{j+r}\|\|\psi_j\|.
\]
Here \(r\le2\), so \(e^{r\theta}-1\le 2e^2\theta\). Apply \(2ab\le a^2+b^2\); when collecting the terms at \(j+r\) use \(e^{\theta j}\le e^{\theta(j+r)}\) and \(j+1\le j+r+1\). Each sector meets at most four neighbors. Thus, almost everywhere,
\[
 F'\le \theta'\langle M e^{\theta M}\rangle+
    C_1\theta\bigl[\lambda\langle(M+1)e^{\theta M}\rangle+
                    f\langle\sqrt{M+1}\,e^{\theta M}\rangle\bigr].
\tag{7}
\]
Preserving terms drop from the commutator exactly even if their action on a populated sector is large.

Let \(x=(1+S)^{-1}\). For \(j\ge0\) and \(0<x\le1\),
\(\sqrt{j+1}\le xj+2/x\), for example by completing the square. Choose
\[
 \theta(t)=\exp\!\left(-C_1\int_0^t (\lambda(s)+xf(s))\,ds\right).
\tag{8}
\]
Then \(\theta(t)\ge\theta_*=\exp[-C_1(L+1)]\). In (7) the coefficient of \(\langle M e^{\theta M}\rangle\) cancels and
\[
 F'\le C_1\theta(\lambda+2f/x)F,\qquad
 \int_0^t C_1\theta\lambda\le 1-\theta(t)\le1.
\]
Since \(F(0)=1\), this proves \(F(t)\le\exp[1+2C_1 S(1+S)]\) for the whole time interval. In particular
\[
       \|(I-P_{\le m})\psi(t)\|\le
       \exp\bigl(C_2(1+S^2)-\theta_* m/2\bigr).
\tag{9}
\]
All derivatives are on finite spaces, and the bound integrates across segment boundaries since the state and \(\theta\) are continuous. The slope loss depends exponentially on \(L\) alone, not on \(S\).

## 3. The compressed dynamics and bit complexity

Let \(P=P_{\le m}\) and let \(\widetilde\psi(t)\) be the unitary evolution inside its image under \(PHP\), starting at \(u\). The equation for \(P\psi(t)-\widetilde\psi(t)\) has forcing \(PH(I-P)\psi(t)\), up to a factor \(-i\). It receives input only from excitation levels \(m+1,m+2\). By the adjoint of (6), the forcing norm is at most \(C_3(m+3)(\lambda+f)\) times (9). Unitarity of the compressed evolution therefore gives
\[
 \|\psi(t)-\widetilde\psi(t)\|
 \le \bigl[1+C_3(m+3)(L+S)\bigr]
       \exp\bigl(C_2(1+S^2)-\theta_*m/2\bigr).
\tag{10}
\]
This proof is not an accumulation of one cutoff error per segment: the forcing is integrated against the number-changing action. The elementary bound \((m+3)e^{-\theta_*m/4}\le C_4/\theta_*\) gives (4) after increasing \(C\). In particular \(\log(1+L+S)+\log(1/\theta_*)\) can be absorbed by \(Ce^{CL}(1+S^2+\log(2/\epsilon))\).

For the bit assertion, one can take rational or fixed-dimensional algebraic local data with polynomial bit representations, or other uniformly polynomial-bit approximable local entries, provided binary descriptions give a polynomial bound on the logarithms of Hamiltonian coefficients and segment durations. It suffices to know the promise bounds in (3) and choose \(m\) from them; no exact verification of the promise is needed. Use an adapted orthonormal basis at each site with first vector \(u_i\); Gram--Schmidt on projected coordinate vectors with maximum-norm pivots is stable in bounded dimension. The dimension of the compressed space is
\[
             D_m=\sum_{j=0}^m
                  \sum_{|S_0|=j}\prod_{i\in S_0}(d_i-1)
                  \le (2+n\max_i d_i)^{m+1}.
\]
List its product basis vectors, and compute the compressed matrix entries of each segment from the listed one- and two-site terms with the untouched factors equal to Kronecker deltas. Approximations to local basis entries, durations and Hamiltonian terms yield a Hermitian matrix with any desired operator-norm error: bound entrywise error first, divide the budget by \(D_m\), and use the known logarithmic magnitude bounds on coefficients and durations to set intermediate precision. For Hermitian \(A,B\), \(\|e^{-iA}-e^{-iB}\|\le\|A-B\|\) by unitary Duhamel. This controls rounding even for a large fast preserving term.

For completeness, if \(A\) is a segment's duration-scaled compressed matrix, choose \(s\) such that \(\|A/2^s\|\le1\), using an elementary bound from its entries. Then \(s\) is polynomial in the description bit count and \(\log D_m\), regardless of whether its *norm* is polynomially bounded. Approximate the small unitary by a Taylor sum, followed by \(s\) rounded squarings. An operator error \(e\) against a unitary grows to at most \(2e+e^2\) on squaring, plus at most \(D_m\) times the entry rounding; keeping \(O(s+\log D_m+\log(K/\epsilon))\) fractional bits suffices for error \(O(\epsilon/K)\) for \(K\) segments. The Taylor remainder at norm at most one is bounded by \(e/(k+1)!\), so its needed degree is polynomial in the same bit count. Matrix products, all segment errors and finite-precision coefficient-vector output then cost \(\operatorname{poly}(D_m,K,\text{input bits},\log(1/\epsilon))\). The resource need not hide an exponentially accurate or exponentially long classical simulation step. This procedure keeps the global phase if the input specifies it. If only probabilities matter a scalar can be removed.

A specified product effect \(\otimes_i E_i\) is evaluated by the double sum over the explicitly represented product vectors, multiplying the corresponding local matrix elements. A sum of polynomially many such products with controlled coefficient norm can also be evaluated. Norm error between pure states changes the expectation of a norm-one effect by at most twice that error. For sampling rational product effects, approximate the adapted local basis matrices by rational matrices \(R_i\) with \(\|R_i-U_i\|\le\delta\). It is not necessary for \(R_i\) to be unitary: replacement of their whole tensor product costs at most \((1+\delta)^n-1\) in norm, so take \(\delta=O(\epsilon/n)\). Together with rational approximations to the coefficient vector this defines an explicit, not necessarily normalized, rational product superposition. Its squared norm and all readout prefix probabilities after normalization are exact rational contractions of size \(O(D_m^2n)\) up to local and bit costs. Only prefixes of positive probability are sampled; exact conditional cumulative probabilities can be rounded down to a binary grid preserving their order and assigning zero mass to zero-probability outcomes. With a polynomial number of random bits per site and grid error \(O(\epsilon/n)\) in total variation per site, sequential errors add to \(O(\epsilon)\). The state approximation contributes \(O(\epsilon)\) more for the whole readout, not per outcome.

For a mixed product input use the normalized local vectorization of \(\sqrt{\rho_i}\) as a purification on an enlarged site. The reference dimension only squares. The Hamiltonian and final effects are tensored with identities on the purifiers. This reduces to the pure theorem, with \(M,L\) defined in the enlarged pure reference and the same spectral variance. Fixed-dimensional rational density matrices allow polynomial-bit computation of their positive square roots, for example by exact algebraic isolation followed by approximation in dimension bounded independently of input size. No action bound defined using different excitations of the unpurified mixed state is implied.

## 4. Scope, examples and limitations

* For a qubit vacuum reference, add \((g/\sqrt n)\sum_i X_i\) to any two-local \(R\) commuting with \(M\). Per unit time \(f=|g|\) and \(\lambda=|g|/\sqrt n\), using the local-field-only expansion of \(H_\perp\). The preserving part can be arbitrarily fast and different in each segment, including number-preserving hopping between distant sites; its coupling or global norm does not enter (4).
* The quadratic dependence on the source action is not only a consequence of the inequalities. With no \(R\), \((1/\sqrt n)\sum_i X_i\) run for \(S=n^{1/4}\) has \(L=n^{-1/4}\), and its excitation count is exactly \(\operatorname{Bin}(n,\sin^2(n^{-1/4}))\) with mean asymptotic to \(S^2\). The variance is at most the mean, so its mass below half the mean tends to zero. A fixed-reference cutoff \(o(S^2)\) cannot give small vector error.
* Exponential dependence on the number-changing slope action is sometimes needed for this **cutoff**. Start with \(n=2^r\) vacuum qubits and excite one by a local \(X\)-rotation for time \(\pi/2\). Next use \(r\) layers, at each of which the existing occupied qubits are controls matched to fresh target qubits. The Hamiltonian for that layer is a sum on disjoint pairs of \(|1\rangle\langle1|_{\rm control}\otimes X_{\rm target}\); run for \(\pi/2\). All terms kill the vacuum, so \(f=0\) during these layers. The centered coupling matrix can have norm one (disjoint edges in the label space) and \(D_i=0\), and each term changes \(M\) by exactly one. Each step doubles the occupation on the evolving basis state, with an irrelevant scalar phase. Thus \(S=\pi/2\), \(L=(r+1)\pi/2\) in this expansion and the final state has \(M=2^r\) with certainty. All smaller fixed-reference cutoffs miss it exactly. This is not a computational lower bound: these particular states are product basis states readily tracked by another representation.

Tong, Albert, McClean, Preskill and Su [arXiv:2110.06942](https://arxiv.org/abs/2110.06942) develop Hamiltonian truncation by growth of local bosonic-mode or gauge-link quantum numbers for quantum simulation. Wild and Alhambra [PRX Quantum 4, 020340](https://doi.org/10.1103/PRXQuantum.4.020340) use cluster expansions for short-time classical observables, controlled by local interaction structure. Here the counted variable is the **total** excitation number relative to a supplied product, and the dense two-body spectral sector bound yields a full-state classical cutoff controlled by integrated off-block action, even with arbitrarily fast preserving dynamics. The exponential-weight argument and compressed Duhamel are standard types of truncation estimates; no priority for their general use is claimed. The restriction is substantial, as the fanout example shows. This note does not purport to give a result for unrestricted circuit families or for generic simulation at growing \(L,S\).

The companion verifier checks the exact sector-band Fourier selection equivalently by excitation shifts, reference variance identity, two genuinely noncommuting segments and their rational series leakage identities, and the supplied fanout and product-readout examples. It is a structural finite check, not a substitute for the dimension-uniform estimates.
