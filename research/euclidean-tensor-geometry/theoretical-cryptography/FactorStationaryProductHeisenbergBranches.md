# Dense Heisenberg-branch simulation near a stationary product reference

Consider \(n\) bounded-dimensional quantum sites and a known full-rank product reference \(\tau=\bigotimes_i\tau_i\). This is an analytic reference, not necessarily the supplied input \(\rho\). Let the evolution consist of a binary-described sequence of piecewise constant two-body Hermitian Hamiltonians, with
\[
     H=\sum_i h_i+\tfrac12\sum_{i\ne j,a,c}J_{ia,jc}A_{ia}A_{jc}
\tag{1}
\]
in each segment. Each \(A_{ia}\) is a bounded-norm local Hermitian direction, with a bounded number per site, and \(J\) is real symmetric with zero onsite blocks. Assume \([H,\tau]=0\) in every Hamiltonian segment. For the maximally mixed product reference this assumption places no restriction on the Hamiltonians. They may be dense and need not commute between segments. A segment may also have simultaneous one-site forward Lindblad generators, each stationary on its own \(\tau_i\). Such local relaxation, and standalone product channels made of one-site \(\tau_i\)-preserving channels, incur no action or support charge below.

Between segments allow a prescribed branch of local quantum instruments. The target is its unnormalized probability with a final specified local effect \(0\preceq E\preceq I\). Write \(s\) for the sum of the sizes of the supports of the instrument maps and final effect, counting a site again if used again; \(k\) is the number of instrument maps. With \(S_\ell\) the support of map \(\ell\) and \(M_{\ell,\alpha}\) its Kraus operators for the prescribed event, define
\[
\begin{split}
 L&=\int \|J(t)\|_{\rm op}\,dt,\qquad
 P_\tau(\rho)=\operatorname{Tr}(\rho^2\tau^{-1}),\\
 \Gamma&=\prod_{\ell=1}^k
 \max\!\left(1,\sum_\alpha\|M_{\ell,\alpha}\|\,
             \|\tau_{S_\ell}^{-1/2}M_{\ell,\alpha}\tau_{S_\ell}^{1/2}\|\right).
\end{split}
\tag{2}
\]
The norms of physical matrices in (2) are operator norms. A promise upper bound on any displayed resource suffices.

**Theorem.** Suppose each local density and matrix entry is polynomial-bit specified (for instance fixed-dimensional rational or algebraic local data). Suppose \(\rho\) is a product input, or that its reduced density matrix entries on any requested support of the retained size are available in polynomial time in the output size and requested bit precision. For fixed upper bounds on \(L,P_\tau(\rho),\Gamma,s,k\), the branch probability can be estimated at any fixed additive error in deterministic polynomial bit time. There is no Frobenius, row smallness, or degree bound on \(J\), and no numerical norm bound on one-site fields, stationary relaxation rates, or durations beyond binary descriptions and the bound on \(L\). In particular logarithms rather than the magnitudes of arbitrarily fast one-body frequencies enter bit costs.

The operator-size cutoff for error \(\epsilon\) can be taken of order
\[
       \min\left\{n,\ \left\lceil C e^{CL}
          \left[1+s+\log\left(\frac{2(k+1)\Gamma\sqrt{P_\tau(\rho)}}{\epsilon}\right)\right]
                                         \right\rceil\right\}.
\tag{3}
\]
The resulting tensor basis has dimension at most \((2+n d^2)^{m+1}\), where \(d\) bounds local dimension and \(m\) is the chosen cutoff. The estimate concerns joint branch probabilities, not division by the probability of a possibly rare event. No conclusion for general BQP or the one-clean-qubit model follows.

## 1. A stationary vacuum in operator space

Use the ordinary Hilbert--Schmidt spaces of local matrices and left and right multiplication \(L_A(X)=AX,\ R_A(X)=XA\). Let \(u_i=\tau_i^{1/2}\) be a unit vector in this local space, \(u=\bigotimes_i u_i=\sqrt\tau\), and let \(M\) count local departures from the \(u_i\)'s. This is the ordinary site excitation count in the doubled operator tensor product. It is not physical spin number. The operator representative of a physical observable \(O\) is \(O\sqrt\tau\).

Propagate backward through the given forward segments. In a constant segment, the backward change \(O\mapsto e^{itH}Oe^{-itH}\) is represented by the unitary \(e^{it\mathcal L_H}\) on matrices, \(\mathcal L_H=L_H-R_H\), because \(H\) commutes with \(\sqrt\tau\). Both left and right multiplication by a Hermitian local operator are Hermitian in the Hilbert--Schmidt space. Segment order is reversed; no expression \(\dot O=i[H(t),O(t)]\) for the forward-defined evolving observable with arbitrary time order is assumed.

Put \(a_{ia}=\operatorname{Tr}(\tau_i A_{ia})\) and
\[
               h_i^* = h_i+\sum_a(Ja)_{ia} A_{ia}.
\tag{4}
\]
Partial trace of \([H,\tau]=0\) over all but \(i\) gives \([h_i^*,\tau_i]=0\): terms not touching \(i\) have zero trace, and an interaction touching it contributes its other-site expectation times the local commutator. Expanding centered left and right directions now writes
\[
     \mathcal L_H
       =\sum_i (L_{h_i^*}-R_{h_i^*})+\mathcal K
\tag{5}
\]
where \(\mathcal K\) is just a centered two-body interaction with directions \(L_{A_{ia}}-a_{ia}I\) and \(R_{A_{ia}}-a_{ia}I\), and coupling array \(\operatorname{diag}(J,-J)\) after reordering labels. Indeed both directions have mean \(a_{ia}\) before centering, and their scalar terms cancel between the two signs.

The one-site terms in (5) annihilate their local \(u_i\) and are Hermitian, so they preserve both the reference line and its orthogonal complement. They therefore commute with \(M\), regardless of strength. Also \(\mathcal L_Hu=0\) by the stationarity assumption, and hence \(\mathcal Ku=0\). In the centered interaction the initial reference variance is **zero**, not merely bounded by the coupling Frobenius norm. Applying [the dense two-body sector bound](FactorBosonicDefectDenseCLT.md) on local Hilbert--Schmidt spaces therefore gives, for \(r=1,2\),
\[
          \|P_{j+r}\mathcal L_H P_j\|
              =\|P_{j+r}\mathcal K P_j\|
              \le C(j+1)\|J\|_{\rm op}.
\tag{6}
\]
Here \(P_j\) is the size-\(j\) projector. The direction norms and local dimensions only enter an absolute constant. There is no change larger than two. This argument permits cancellation between noncommuting terms in the vacuum source; it does not assume each two-site physical term preserves \(\tau\) separately.

**Stationary one-site dissipation.** Let \(\Phi\) be a one-site trace-preserving channel fixing \(\tau_i\). Its adjoint is unital and completely positive. By its Schwarz inequality,
\[
 \|\Phi^*(O)\sqrt{\tau_i}\|_F^2
      \le\operatorname{Tr}(\tau_i\Phi^*(O^\dagger O))
      =\|O\sqrt{\tau_i}\|_F^2 .
\]
The represented map fixes \(u_i\), and its pairing with \(u_i\) is invariant since \(\operatorname{Tr}(\tau_i\Phi^*(O))=\operatorname{Tr}(\tau_iO)\). Thus it is a contraction commuting with the local reference-line projector. A stationary Lindblad semigroup gives such maps at every nonnegative time, so its represented generator commutes with the local projector and is dissipative in the Hilbert--Schmidt inner product. The Hamiltonian and local dissipative generators can run simultaneously: the backward adjoint generator on the represented operator is \(i\mathcal L_H+\sum_i\widehat{\mathcal D}_i\), with the latter terms individually dissipative and commuting with all size projectors. No splitting or perturbative assumption on the rates is used.

## 2. Local branch insertions and the exponential support tail

For a branch instrument on sites \(S_\ell\), the backward map sends \(O\) to \(\sum_\alpha M_{\ell,\alpha}^\dagger O M_{\ell,\alpha}\). In the \(O\sqrt\tau\) representation this is
\[
      X\mapsto
        \sum_\alpha M_{\ell,\alpha}^\dagger X\,
           \tau_{S_\ell}^{-1/2}M_{\ell,\alpha}\tau_{S_\ell}^{1/2},
\tag{7}
\]
with outside identities understood. The full-rank hypothesis ensures this identity for arbitrary supported Kraus operators. Its Hilbert--Schmidt operator norm is at most the \(\ell\)-th local factor used in \(\Gamma\); denote the bound before taking its maximum with one by \(\gamma_\ell\). If \(s_\ell=|S_\ell|\), the map changes excitation number by at most \(s_\ell\), and
\[
   \|e^{\theta M/2}\mathcal C_\ell e^{-\theta M/2}\|
                         \le e^{\theta s_\ell/2}\gamma_\ell
                  \quad(0\le\theta\le1).
\tag{8}
\]
Indeed the number outside its support commutes exactly, and the two exponentials on its support have norms at most \(e^{\theta s_\ell/2}\) and one. The terminal vector \(X_0=E\sqrt\tau\) has Hilbert--Schmidt norm at most one and support size at most that of \(E\).

Let \(X(t)\) be the exact represented observable along this reversed process, including jumps. On each Hamiltonian interval let
\(\theta'=-C\|J\|_{\rm op}\theta\), starting with \(\theta=1\), taking it unchanged at the jumps. Its minimum is at least \(\theta_*=\exp[-C L]\). As in [the fixed-reference excitation estimate](FactorIntegratedExcitationAction.md), for each adjacent band the derivative of
\(F(t)=\|e^{\theta(t)M/2}X(t)\|^2\)
is bounded by pairing \(X_j,X_{j+r}\). By (6), \(e^{r\theta}-1\le C\theta\) and \(2ab\le a^2+b^2\), the commutator contribution is at most
\[
                 C\theta\|J\|_{\rm op}\,
                     \langle X,(M+1)e^{\theta M} X\rangle .
\]
The stationary local generators add a nonpositive derivative, since they commute with the weight and are dissipative. Standalone stationary local channels also can only lower that weighted norm and do not mix sizes. The term with \(M\) is canceled by \(\theta'\). The remaining growth factor integrates to at most \(e\) after choosing the constant in \(\theta'\) to match a bound for the commutator. The jumps contribute at most \(e^{s_\ell}\max(1,\gamma_\ell)^2\) by (8). Thus without dividing by an evolving norm and uniformly along this prescribed propagation,
\[
             F(t)\le e^{1+s}\Gamma^2,\qquad
             \|(I-P_{\le m})X(t)\|
                   \le \Gamma e^{(1+s)/2-\theta_*m/2}.
\tag{9}
\]
Only (6) controls propagation. In particular neither a per-site absolute interaction sum nor local geometric locality is needed.

## 3. Certified compression and input overlap

Compress each Hamiltonian to \(P_{\le m}\mathcal L_H P_{\le m}\), each simultaneous stationary generator by the same projections, and each jump to \(P_{\le m}\mathcal C_\ell P_{\le m}\), with \(m\) at least the initial terminal support unless the whole space is used. Within a Hamiltonian interval the compressed evolution is unitary or contractive and the forcing for the difference relative to the projection of \(X\) is \(P_{\le m}\mathcal L_H (I-P_{\le m})X\). It sees only sizes \(m+1,m+2\), costs at most \(C(m+3)\|J\|_{\rm op}\) times the tail in (9), and does not see the large preserving field or stationary local generators. At a jump the new force is \(P_{\le m}\mathcal C_\ell (I-P_{\le m})X\), of norm at most \(\gamma_\ell\) times the same tail. Propagating all such forces incurs at most the product of subsequent map norm bounds. Consequently the full final Hilbert--Schmidt error is bounded by
\[
       \left[1+\Gamma\bigl(C(m+3)L+k\bigr)\right]
             \Gamma e^{(1+s)/2-\theta_*m/2}.
\tag{10}
\]
This is not an error per Hamiltonian segment; their contribution is an integral of the actual interaction action.

The desired branch probability is the Hilbert--Schmidt pairing
\[
          \operatorname{Tr}(\rho O)
               =\langle \rho\tau^{-1/2},\, O\sqrt\tau\rangle_{\rm HS},
             \qquad
          \|\rho\tau^{-1/2}\|_F^2=P_\tau(\rho).
\tag{11}
\]
Cauchy--Schwarz now controls its truncation error by (10) times \(\sqrt{P_\tau(\rho)}\). One derives (3) by absorbing the factor \(m+3\) using
\((m+3)e^{-\theta_*m/4}\le C/\theta_*\). The factors \(1+L\) and \(\log(1/\theta_*)\) are absorbed by increasing the constants in \(Ce^{CL}\). The powers of \(\Gamma\) are harmless fixed logarithmic factors.

For the bit algorithm choose local Hilbert--Schmidt orthonormal bases starting with \(u_i\), using fixed-dimensional stable Gram--Schmidt and square roots. The projected matrix entries of each Hamiltonian or local instrument are products of the affected local matrix elements, with Kronecker matches on untouched sites. Segment exponentials use rounded scaling and squaring, as in the fixed-reference theorem, for the skew-Hermitian or dissipative duration-scaled generator. Its norm may be exponentially large in input bits due to broad time intervals, local fields or rates, but the number of squarings is logarithmic in that norm. The exact exponentials have norm at most one, giving the same rounding bound as for unitaries. If entrywise rounding gives a matrix within norm \(\delta\) of the exact dissipative generator, subtract \(\delta I\) with a certified rational error bound to make the rounded matrix dissipative too; Duhamel changes its exponential by at most \(2\delta\) for the unit scaled segment. This also covers dissipative generator approximation without a diagonalization condition. The instrument matrix counts and precision are also polynomial at fixed resources, with at most \(\Gamma\) aggregate norm amplification. Inverses of \(\tau_{S_\ell}^{1/2}\) exist by assumption; for fixed-dimensional rational or standard algebraic data, logarithms of inverse local eigenvalues are bounded polynomially by their input bit descriptions. Arithmetic can thus be performed with the necessary absolute precision. For input matrices supplied by other approximation oracles one can additionally supply a polynomial bit bound on nonzero inverse eigenvalues.

For each retained product matrix \(X=\otimes_i X_i\), the pairing in (11) is \(\operatorname{Tr}(\rho X\tau^{-1/2})\). The factors \(X_i\tau_i^{-1/2}\) equal the identity at all reference sites. Thus only the \(\rho\) marginal on the at most \(m\) occupied sites is needed, which is direct for a product and queried under the more general hypothesis. The coefficient sum therefore has the claimed polynomial bit runtime at fixed parameters. No global state \(\rho\) matrix is materialized. For a product \(\rho\), the resource has the useful expression
\[
        P_\tau(\rho)=\prod_i
       \left(1+\operatorname{Tr}\bigl[(\rho_i-\tau_i)^2\tau_i^{-1}\bigr]\right).
\tag{12}
\]
The two cross terms in its local expansion vanish by the trace-zero condition. Thus a bounded sum of local relative squared perturbations suffices. In the tracial reference, a fixed number of pure sites among otherwise maximally mixed sites is one example; no arbitrary unitary circuit is allowed by this particular action condition. With stationary input \(\rho=\tau\), a single terminal expectation without any interventions is of course trivial. The theorem also treats genuinely nonstationary perturbations and finite multi-time local branch probabilities.

There is a free extension for known stand-alone product unitaries that transport the reference between segments. If a product pulse \(V\) sends \(\tau_{\rm before}\) to \(\tau_{\rm after}=V\tau_{\rm before}V^\dagger\), reverse propagation sends \(O\sqrt{\tau_{\rm after}}\) to \(V^\dagger(O\sqrt{\tau_{\rm after}})V\). Each local factor maps the after-reference vector to the before-reference vector, so this is an isometry preserving the excitation count in the respective frames and adds no action. Each Hamiltonian must still commute with the current reference in its segment, and each (7) is measured in that segment's reference.

## 4. Dense nontracial example and scope

On \(n=2^\ell\) qubits let \(\tau_i=\operatorname{diag}(p,1-p)\) with fixed \(0<p<1\). Use excitation-conserving exchange terms \(X_i X_j+Y_iY_j\) with coefficients the off-diagonal entries of a symmetric normalized Walsh--Hadamard matrix. They commute with the product \(\tau\propto e^{-\beta\sum_i |1\rangle\langle1|}\), as do arbitrary simultaneous local \(Z_i\) fields. Removing the diagonal of that coefficient matrix changes its norm by at most \(1/\sqrt n\), while its Frobenius norm becomes \(\sqrt{n-1}\) and generic absolute row sums are of order \(\sqrt n\). Thus at fixed unit segment time the spectral action is bounded while these latter statistics diverge. The theorem allows finitely many local departures from \(\tau_i\) in the input and finitely many local instruments, including ones that do not conserve the thermal reference themselves. Stationary local excitation/relaxation rates may be arbitrarily fast simultaneously. It does not apply a small-row or weak-pair-creation assumption to simulate this example.

Operator support growth in Hilbert space and finite-density operator inner products have substantial precedents, for example [Chen–Gu–Lucas, arXiv:2007.10352](https://arxiv.org/abs/2007.10352). For a nearby algorithmic comparison, [Xu et al., arXiv:2601.15770v2](https://arxiv.org/abs/2601.15770v2) analyze low-weight Pauli dynamics for a local Hamiltonian with a bounded number of disjoint-support layers at sufficiently short times and an entanglement-based error condition. Neither backward Heisenberg propagation nor truncation by operator weight is claimed new. Here the claim is a dense coupling-operator-norm action condition in the weighted product-reference representation, together with explicit inside-space compression and finite local instrument bounds. It is not a theorem for unrestricted quantum circuits or maximally pure inputs in the tracial reference.

The companion exact checks compare the centered Liouville identity to explicit matrices, verify weighted local operation insertions, stationary dissipative jumps and relative purities in a nontracial reference, and check noncommuting reversed segment order against exact finite series. They are not a substitute for the dimensional norm bound.
