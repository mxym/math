# Spectral-action simulation of stationary two-site Markov dynamics

This note extends [stationary product Heisenberg branches](FactorStationaryProductHeisenbergBranches.md) from two-site Hamiltonians and free one-site relaxation to genuinely two-site dissipative evolution.

Let the physical system have bounded local dimension. In each binary-duration constant segment a listed one- and two-site Lindblad generator gives a completely positive trace-preserving semigroup and has a full-rank product stationary reference \(\tau=\bigotimes_i\tau_i\). Individual terms need not each preserve the reference. On ordinary Hilbert--Schmidt operator space, represent \(O\) by \(O\sqrt{\tau}\), and write \(\mathcal A\) for the resulting backward adjoint generator. It is two-local on this operator tensor space; equivalently it is the similarity transform
\[
       \mathcal A(X)=
          \mathcal L_{\mathrm{phys}}^*(X\tau^{-1/2})\tau^{1/2}.
\tag{1}
\]
For each Hermitian part
\[
          D=(\mathcal A+\mathcal A^\dagger)/2,\qquad
          K=(\mathcal A-\mathcal A^\dagger)/(2i)
\]
expand its two-site interactions in bounded local Hermitian operator-space directions with zero onsite coupling blocks. Write \(J_D,J_K\) for the real symmetric coefficient arrays in the same \(1/2\) convention as [the dense sector theorem](FactorBosonicDefectDenseCLT.md). The local direction number and dimension are bounded; an explicit fixed local basis may be used. Define the action
\[
                         L=\int(\|J_D\|_{\rm op}+\|J_K\|_{\rm op})\,dt .
\tag{2}
\]
The matrices in (2) can be constructed from the local generators and local reference matrices. This resource is not a sum of the norms of the physical jump operators or of their rates.

**Theorem.** Under the same input pairing, total local intervention support \(s\), instrument norm bound \(\Gamma\), number \(k\) of exceptional branch insertions and initial pairing resource \(P_\tau(\rho)=\operatorname{Tr}(\rho^2\tau^{-1})\) as in the companion Heisenberg theorem, the specified unnormalized branch probability is deterministically estimable at fixed additive error in polynomial bit time when these resources and (2) are bounded. One may take the same cutoff
\[
     m=\min\left\{n,\ 
        \left\lceil C e^{CL}
           \left[1+s+
             \log\!\left(\frac{2(k+1)\Gamma\sqrt{P_\tau(\rho)}}{\epsilon}\right)
           \right]\right\rceil\right\}.
\tag{3}
\]
There is no bound on binary-described one-site generator coefficients or on the local effective fields beyond their polynomial-size descriptions. The interaction graph may be dense, with unbounded coupling Frobenius norms and absolute row sums. This includes nonunital spatially correlated dissipation that actually changes operator support. The truncation is a classical linear approximation in Hilbert--Schmidt space, not a physical channel simulation or a generic assertion about BQP.

References at segment boundaries may also change by explicitly described free product channels, each of which sends the before-site reference to the corresponding after-site reference. All other maps are treated as the prescribed local instrument insertions. The initial pairing resource in that case uses the reference at the earliest physical time.

## 1. Stationary weighted adjoints impose two null vectors

For \(\Phi_t=\exp(t\mathcal L_{\mathrm{phys}})\), complete positivity and unitality of \(\Phi_t^*\) give the Schwarz inequality. Consequently
\[
 \|\Phi_t^*(O)\sqrt\tau\|_F^2
       \le\operatorname{Tr}(\tau\,\Phi_t^*(O^\dagger O))
       =\|O\sqrt\tau\|_F^2 .
\]
The represented semigroup is a contraction, and differentiation at zero yields \(D\preceq0\). Its right vacuum \(u=\sqrt\tau=\bigotimes_i\sqrt{\tau_i}\) is fixed by unitality; the corresponding left pairing is fixed by stationarity. Precisely,
\[
                \mathcal A u=0,\quad \mathcal A^\dagger u=0,\qquad
                            D u=K u=0 .
\tag{4}
\]
These identities use the full generator, not detailed balance or individual termwise stationarity. Product similarity in (1) preserves the support of each local summand in operator space, so \(D,K\) are two-local Hermitian operators there.

For either \(T=D,K\), center its directions relative to \(u_i=\sqrt{\tau_i}\). Write \(T=\mu I+\sum_i T_i+T_2\), with centered local terms, and with \(T_2\) the product of centered directions on distinct sites. Acting on \(u\), these three pieces land respectively in the zero, one, and two-site excitation sectors of the operator tensor space (if some output is zero, it contributes nothing). Equation (4) implies \(\mu=0\), \(T_i u_i=0\) individually by the orthogonality of the one-site supports, and \(T_2u=0\). The Hermitian one-site terms therefore preserve the local reference projectors. The interaction part has zero variance in the reference vector. The centered dense sector bound with no one-body term and zero variance gives for the total generator
\[
       \|P_{j+r}\mathcal A P_j\|
             \le C(j+1)(\|J_D\|+\|J_K\|),\qquad 0<|r|\le2,
\tag{5}
\]
taking nonexistent sectors as zero. For lowering blocks use Hermitian adjoints in \(D,K\); the band bound is unaffected. No site-count charge for the potentially huge preserving blocks appears. No positivity of \(D_2\) or dissipativity of its individual terms is assumed.

## 2. Exponential support control for a contractive generator

Write \(\Lambda(t)=\|J_D(t)\|+\|J_K(t)\|\). Follow an exact represented operator vector \(X(t)\) backward through the physical segments in reversed order, with the local branch insertions of the companion theorem. For its current product frame let \(M\) be the count of nonreference sites. On open segment intervals set
\[
   Y(t)=e^{\theta(t)M/2}X(t),\qquad
   \theta'=-C\Lambda \theta,\quad \theta(0)=1 ,
\]
leaving \(\theta\) unchanged at discrete jumps. The differential operator for \(Y\) has the term \(\theta'M/2\), and a conjugated generator \(e^{\theta M/2}\mathcal A e^{-\theta M/2}\). Do not estimate the norm of this entire conjugated generator. Instead subtract the untwisted \(\mathcal A\), whose contribution to the squared norm derivative is nonpositive by \(D\preceq0\). For \(r\ne0\) the difference multiplies the size-\(j\)-to-\(j+r\) block by \(e^{r\theta/2}-1\), of magnitude \(O(\theta)\) since \(|r|\le2\). For \(r=0\) it vanishes, even if that block is large. Bound each term using (5) and \(2ab\le a^2+b^2\), comparing \(j+1\) and \(j+r+1\) when collecting the neighboring squared norms. The total contribution is at most
\[
                   C\theta\Lambda\langle Y,(M+1)Y\rangle.
\]
Choose the constant in \(\theta'\) to cancel its \(M\)-term. The remaining scalar growth factor is at most \(e\), since \(C\int\theta\Lambda\le1\). Thus (9) in the companion theorem applies verbatim:
\[
       \|Y(t)\|^2\le e^{1+s}\Gamma^2,\qquad
       \|(I-P_{\le m})X(t)\|\le
              \Gamma e^{(1+s)/2-e^{-CL}m/2}.
\tag{6}
\]
Here each prescribed local branch insertion is its weighted Heisenberg operator on its support, with conjugated norm at most \(e^{s_\ell/2}\gamma_\ell\) as before.

For the claimed free transport between different product references, in each site the forward channel \(\Phi_i\) sends \(\tau_i^{\mathrm b}\) to \(\tau_i^{\mathrm a}\). The reverse map takes \(O\sqrt{\tau_i^{\mathrm a}}\) to \(\Phi_i^*(O)\sqrt{\tau_i^{\mathrm b}}\); Schwarz proves contraction between these two Hilbert--Schmidt representations. It maps \(u_i^{\mathrm a}\) to \(u_i^{\mathrm b}\), and the reference pairing is preserved because \(\operatorname{Tr}(\tau_i^{\mathrm b}\Phi_i^*(O))=\operatorname{Tr}(\tau_i^{\mathrm a}O)\). Thus the orthogonal complement also maps into the corresponding orthogonal complement. A product of such channels is a contraction preserving excitation count between the two frames. These maps add no factor to (6) and have no truncation forcing.

## 3. Bit computation

Inside \(P_{\le m}\) the compressed generator \(P_{\le m}\mathcal A P_{\le m}\) is dissipative, hence generates contractions. The forcing from outside that subspace has norm at most \(C(m+3)\Lambda(t)\) times the tail in (6), by (5) and the band restriction. This is the exact nonunitary analogue of compressed Duhamel in the companion theorem. Local exceptional events have their previous \(\Gamma\)-weighted forcing and free product channels have none. The same calculation gives (3) after the final Hilbert--Schmidt pairing of norm \(\sqrt{P_\tau(\rho)}\). The bounded-resource estimate is for a supplied branch, not for normalized postselection or for exponentially many requested outcomes.

Each compressed matrix is built from the supplied one- and two-site terms and bounded-dimensional local basis changes. At fixed resources the dimension is polynomial in \(n\). The binary-duration-scaled generator may have exponentially large matrix norm but its exponential is still a contraction. Polynomial-bit rounded scaling and squaring applies, by using a rational certified error \(\delta\) on the matrix approximation and subtracting \(\delta I\) if necessary to make the rounded matrix dissipative. The two contracted exponentials differ by at most \(2\delta\) under unit-scaled duration, by Duhamel. Only logarithmically many squarings in the generator’s norm are needed. This is the same finite-precision bound as in the companion theorem. No decomposition of a nonnormal eigenbasis is required. Site-normalized Hermitian bases for the two-local superoperators have constant size; their coefficients and product reference square roots/inverses can be computed with polynomial bit arithmetic as there. A bound on (2) may be promised, or obtained from the represented finite coupling matrices up to slack with certified spectral-norm approximations. No decision procedure for the input stationarity promise is claimed.

## 4. A dense nonunital example with real support growth

Use \(n=2^\ell\) qubits and the same nontracial diagonal reference \(\tau_i=\operatorname{diag}(p,1-p)\) at all sites, with fixed \(0<p<1\), \(p\ne1/2\). Let \(c=(1-p)/p\), and \(l_i=|0\rangle\langle1|_i\). For each distinct pair use two Lindblad jumps \(l_i+\xi_{ij}l_j\) and its adjoint, with respective rates \(n^{-1/2}\) and \(c n^{-1/2}\), where \(\xi_{ij}\) is the corresponding symmetric Walsh--Hadamard sign. The full generator is purely dissipative.

For \(L_-=l_i+\xi_{ij}l_j\), with \(L_+=L_-^\dagger\), one has \(L_-\tau=c\tau L_-\), \(L_+\tau=c^{-1}\tau L_+\), and both \(L_+L_-,L_-L_+\) commute with the Gibbs product. It follows directly that \((\mathcal D[L_-]+c\mathcal D[L_+])(\tau)=0\) for the standard Lindblad dissipator \(\mathcal D[F](\rho)=F\rho F^\dagger-\tfrac12\{F^\dagger F,\rho\}\). The process is not unital: its action on the identity includes the nonzero local imbalance proportional to \(1-c\).

After expanding each jump, all single-site terms and normalizing constants are one-body and can grow like \(\sqrt n\). The cross term of the pair is \(n^{-1/2}\xi_{ij}\) times a fixed two-site superoperator independent of \(i,j\), with identical thermal similarity at each site. Its Hermitian and anti-Hermitian parts expanded in a common local basis have fixed coefficient blocks. Each resulting two-site coefficient array is, up to relabeling and removal of identity factors, a tensor product of the off-diagonal signed normalized Walsh--Hadamard matrix with a constant-size direction block. Therefore their operator norms are \(O_p(1)\); the nonzero cross interaction has Frobenius norm of order \(\sqrt n\). This is not a cancellation between negative Lindblad rates; all rates are positive.

The dissipative interaction does not simply preserve every supported observable. For \(O_i=Z_i\), the cross part of the adjoint for an adjacent pair is proportional to
\[
          (1-c)\xi_{ij}n^{-1/2}
                 (l_i^\dagger l_j+l_j^\dagger l_i).
\]
This follows by expanding the two cross dissipator terms using \([Z,l_i]=2l_i\) and the adjoint relation. Multiplying by \(\sqrt\tau\) gives a genuine two-site excitation from a one-site operator, since these local raising/lowering operators have zero thermal trace. Thus (5) handles actual dense operator-weight growth under dissipative couplings, not only independent one-site noise. The branch and nonstationary-local-perturbation conditions are as in the companion theorem.

Open-system operator size has established precedents, e.g. [Schuster–Yao, arXiv:2208.12272](https://arxiv.org/abs/2208.12272). [Wild–Alhambra, arXiv:2210.11490](https://arxiv.org/abs/2210.11490) give short-time cluster expansions for local Hamiltonian dynamics. The distinction here is a worst-case represented-coupling spectral-action criterion for two-site Markov evolution, including dense signed cross correlations and unbounded preserving rates. This is not a new principle of Heisenberg truncation or an algorithm for all open-system evolution.

The companion exact fixtures check pair stationarity, nonunitality and true support growth, and the weighted equalities for a boundary channel changing its reference. The analytic norm and bit proofs above are not replaced by finite fixtures.
