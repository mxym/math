# Row-small dense spin dynamics: a Gaussian wavefunction approximation

Consider the heterogeneous moving product frame and two-body evolution of [the Hartree simulation theorem](FactorHartreeMovingProductSimulation.md), with bounded-dimensional sites and initially a pure product. In its notation, let
\[
\begin{split}
 L&=\int\|J(t)\|_{\rm op}\,dt,\qquad
 S=\frac1{\sqrt2}\int\|W(t)J(t)W(t)^T\|_F\,dt,\\
 R_*&=\int r(t)\,dt,\qquad
   r(t)=\max_i\left(\sum_{a,j,c}|J_{ia,jc}(t)|^2\right)^{1/2}.
\end{split}
\tag{1}
\]
The last resource counts a whole local block row. In particular a small block row is not assumed to have small absolute sum. Time-dependent, dense, noncommuting terms and arbitrarily fast binary-described bare one-site fields are allowed as in that theorem.

**Theorem.** Under the sitewise hard-core embedding into symmetric Fock space, the entire exact moving-frame state is within vector norm
\[
                        C e^{C L}(S+S^3)R_*
\tag{2}
\]
of a zero-mean bosonic Gaussian state, up to a scalar phase, with \(C\) depending only on the local bounds. Its covariance is the solution of a real matrix ODE of size linear in the number of sites. No large-\(n\) symmetry is needed; in particular \(S\) need not be bounded.

There are deterministic classical estimates of each of the following probabilities with additive error at most twice (2) plus \(\epsilon\):
* any specified effect on a fixed number of arbitrary physical sites;
* any event of a fixed number of weighted integer excitation counts in the final product frame, with numerical weights bounded by a polynomial in the input size. This includes a moving threshold or a specified vacuum event on an arbitrary subset.

The estimation time is polynomial in the input size, \(e^{CL}\), and \(1/\epsilon\), for fixed local dimension and fixed number of effects/counts. In particular it is polynomial for logarithmic \(L\), provided the approximation promise in (2) is small enough for the desired error. This is not a polynomial algorithm for arbitrary individual Gaussian occupation patterns or for full number-resolved sampling, and not a statement that P equals BQP.

## 1. Legal embedding and leading fluctuation generator

Abbreviate
\[
 A^0_{ia}=U_i^\dagger A_{ia}U_i-m_{ia}I,\qquad
 w_{ia}=A^0_{ia}u_i,\qquad
 K=\tfrac12\sum_{i\ne j,a,c}J_{ia,jc} A^0_{ia} A^0_{jc}.
\]
The scalar in the rotating Hamiltonian of the companion theorem is omitted. Let \(b_\alpha,b_\alpha^\dagger\) be bosonic operators on the direct sum of the site spaces \(u_i^\perp\). Embed a tensor configuration by interpreting a nonreference state at \(i\) as exactly one boson in \(u_i^\perp\), and the reference state as its vacuum. This is an isometry \(\iota\) onto the legal subspace (at most one boson per site); write \(M\) for excitation count in the original product basis. Let
\[
    B=WJW^\dagger,\qquad Q=WJW^T,\qquad
    \mathcal G=d\Gamma(B)+\frac12\sum_{\alpha,\beta}
          (Q_{\alpha\beta}b_\alpha^\dagger b_\beta^\dagger
           +\overline{Q_{\alpha\beta}}b_\beta b_\alpha).
\tag{3}
\]
Here \(B\) is Hermitian and \(Q\) complex symmetric. Both have zero onsite blocks. The operator and block-row sizes satisfy
\[
  \|B\|+\|Q\|\le C\|J\|,\qquad
  \max_i\bigl(\|B_{i,*}\|_F+\|Q_{i,*}\|_F\bigr)\le C r(t)
\tag{4}
\]
because \(W\) is block diagonal and each local block has bounded norm.

In the physical factors separate reference to/from excited transitions and the excited-to-excited block. There is no reference-to-reference entry. From the first two transitions on both sites, the physical creation and destruction of two different excitations are exactly the legal compression of the pair terms in (3). One-old to one-new hopping is exactly the legal compression of \(d\Gamma(B)\); the two orientations in \(K\) cancel its \(1/2\). No other physical term is part of (3). For any physical size-\(m\) sector vector \(\xi\), we prove
\[
      \|\mathcal G\iota\xi-\iota K\xi\|
                     \le C r(t)(m+1)^{3/2}\|\xi\|.
\tag{5}
\]

**Legal residual.** On a fixed occupied support \(S_0\) of size \(m\), the column-restricted array \(J_{*,S_0}\) has norm at most \(\sqrt m\,r(t)\): its Frobenius norm is bounded by that quantity by symmetry, including all direction labels of the occupied sites. If both factors of a term remain within the excited-site spaces, the support stays fixed. For a normalized vector on \(S_0\), the quadratic form is bounded by \(\|J_{S_0,S_0}\|/2\) times the sum of the squared norms of all excited-to-excited local factors applied to that vector. The latter sum is \(O(m)\). This is an operator bound \(O(m^{3/2}r(t))\) because this restriction is Hermitian and lies on one fixed support.

If one old site stays excited and one new site is created, form the Hilbert-space-valued array of excited-to-excited local factors on \(S_0\) applied to \(\xi_{S_0}\); its norm is \(O(\sqrt m)\|\xi_{S_0}\|\). Apply \(J_{S_0^c,S_0}\) and then the bounded reference-to-excited column maps at the destination. For fixed \(S_0\), output norms on all distinct new-site supports have squared sum at most \(C m^2 r(t)^2\|\xi_{S_0}\|^2\). A final support has at most \(m+1\) predecessors. Cauchy--Schwarz over them gives the asserted \(O((m+1)^{3/2}r(t))\) bound. The adjoint argument handles destruction beside a site that stays excited. These are all legal residuals.

**Illegal residual.** Bosonic hopping can generate a double occupation at a target site \(i\) only if \(i\) was already occupied. The outputs of such terms for different \(i\)'s are orthogonal. For a fixed target \(i\) gather the rows of \(B\) at \(i\): a term is local creation at \(i\) following annihilation along a row supported outside \(i\), with input projected to \(i\) occupied. The former has bounded norm on this domain, the latter has norm at most \(\sqrt m\) times the row norm on \(m\) bosons. Sum over the bounded number of local modes and use \(\sum_i P_i^{\rm occ}=mI\) to get \(O(m r(t))\). A pair creating a single double occupancy has the same bound using row creation in place of annihilation, of norm at most \(\sqrt{m+1}\) times its row norm; the projection that removes second collisions is contractive. A pair creating two doubles at \(i,j\) can only come from its \(Q_{ij}\) term on input with both occupied. Squaring the norms, summing over orthogonal collision pairs and using the block-row bound in (4) on each original support gives \(O(m r(t)^2)\) for squared norm. Pair destruction cannot create a collision. No onsite term creates multiple bosons at an initially empty site. This proves (5).

Both generators agree exactly on the vacuum, since only pair creation can act there and there is no vacancy collision. For any legal input, there are only five excitation shifts. For each fixed shift the outputs from different total input sizes are orthogonal, so summing their norms then the five shifts proves
\[
        \|(\mathcal G\iota-\iota K)\xi\|
                   \le C r(t)\|(M+1)^{3/2}(I-P_0)\xi\|.
\tag{6}
\]

## 2. Integrate against the physical trajectory

Let \(\psi_K(t)\) denote the exact centered, moving-frame physical state. The exponential count estimate from [the integrated excitation theorem](FactorIntegratedExcitationAction.md), applied using (1) and the sector coefficients (6) of [the Hartree theorem](FactorHartreeMovingProductSimulation.md), gives uniformly in time
\[
 \Pr_{\psi_K(t)}(M\ge x)
   \le \min\{1,\exp(C_1(1+S^2)-\theta_*x)\},
 \qquad \theta_*=\exp[-C_2(L+1)] .
\tag{7}
\]
One need not pay an exponential of \(S^2\) in polynomial moments. Split at \(x_0=C_1(1+S^2)/\theta_*\), bound the tail beyond \(x_0\) by \(e^{-\theta_*(x-x_0)}\), and integrate \(3(x+1)^2\) against the tail. This gives
\[
   \|(M+1)^{3/2}\psi_K(t)\|
       \le C\theta_*^{-3/2}(1+S^2)^{3/2}
       \le C e^{CL}(1+S^3) .
\tag{8}
\]

For \(S\le1\) there is also a small-source version. Repeat the proof of the exponential weight estimate with \(\theta(t)=\exp[-C\int_0^t(\|J\|+f)\,ds]\) and \(F(t)=\mathbb E e^{\theta(t)M}\), where \(f=\|Ku\|=\|Q\|_F/\sqrt2\). For neighboring nonvacuum sectors the coefficients \(j+1,\sqrt{j+1}\) in the sector bound are \(O(j)\). Thus their commutator contribution is canceled by \(\theta'\langle M e^{\theta M}\rangle\). The only remaining pairs involve the vacuum. Their transition norm is at most \(f\), so using \(e^{r\theta}-1\le C\theta\) for \(r=1,2\), their contribution is bounded by
\[
      C\theta f\,\sqrt{\Pr(M>0)}
                   \le C f\sqrt{F-1}.
\]
Here \(F-1\ge(e^\theta-1)\Pr(M>0)\), and \(\theta\le1\). Since \(F(0)=1\), integration (or first adding a positive regularizer under the square root) gives \(F-1\le C S^2\). The pointwise bound
\((j+1)^3\mathbf 1_{j\ge1}\le C\theta^{-3}(e^{\theta j}-1)\) now bounds \(\|(M+1)^{3/2}(I-P_0)\psi_K(t)\|\) by \(C e^{CL}S\), using \(S\le1\). For \(S\ge1\), (8) bounds it by \(C e^{CL}S^3\). In particular at zero source the two evolutions coincide on the vacuum.

For the finite number of bosonic modes, the time-dependent real quadratic in (3) has the Gaussian unitary propagator obtained by lifting the real symplectic flow, with the scalar phase chosen for (3). This is ordinary finite-mode quadratic propagation; compare [Combescure–Robert, arXiv:math-ph/0509027](https://arxiv.org/abs/math-ph/0509027) and [de Gosson, arXiv:1501.03137](https://arxiv.org/abs/1501.03137). It preserves the common Schwartz domain on each continuous segment. Every vector \(\iota\psi_K(t)\) is in a fixed finite-particle space and hence in that domain. Differentiating \(U_{\mathcal G}(T,t)\iota\psi_K(t)\) there and integrating, using unitarity, bounds the difference between its endpoint values by
\[
             \int_0^T \|(\mathcal G(t)\iota-\iota K(t))\psi_K(t)\|\,dt .
\]
Join at segment boundaries by continuity. At the initial endpoint the auxiliary input is vacuum. Equations (6) and (8) give (2). This argument does not assume the Gaussian state stays in the legal subspace or replace the trajectory in (8) by a Gaussian one.

## 3. Compute the covariance without a fast-frequency mesh

Write \(b=(q+ip)/\sqrt2\) in units for which vacuum covariance is \(I/2\). From \(i[\mathcal G,b]=-i(Bb+Qb^\dagger)\) the real Heisenberg generator is
\[
 D=\begin{pmatrix}
       \operatorname{Im}(B+Q)&\operatorname{Re}(B-Q)\\
      -\operatorname{Re}(B+Q)&\operatorname{Im}(B-Q)
    \end{pmatrix}.
\tag{9}
\]
The symplectic solution solves \(Y'=DY\), \(Y(0)=I\); the covariance is \(V=YY^T/2\). Both \(\|Y\|\) and \(\|Y^{-1}\|\) are at most \(e^{CL}\) by (4). In particular
\[
              \tfrac12 e^{-CL} I \ \preceq\ V\ \preceq\ \tfrac12 e^{CL}I
\tag{10}
\]
with an adjusted \(C\).

Use the local Hartree node tuples and rotating local Fourier directions of the companion theorem. At a fixed tuple, every entry of \(D\) is a sum of polynomially many constant-dimension Fourier products, so its definite integral on a mesh interval is computable by the same frequency-independent averaging (conjugation only reverses frequencies). On a scaled segment with \(G=\|J\|_{\rm op}\), \(\|D\|\le CG\) and its Lipschitz constant in the tuple is at most \(CG\): \(W\) has bounded block norm and its change is bounded by \(C\) times the tuple distance. On a step \(\delta\), the error of replacing the time-ordered frozen matrix by the exponential of its integral is \(O(e^{CG\delta}(G\delta)^2)\), by the same first integral-equation iterate and the bound \(e^{CG\delta}\) on nonunitary propagators. The local error from freezing the actual tuple is \(O(e^{CG\delta}\sqrt n\,G^2\delta^2)\), by the slow speed bound of the companion theorem; a node error \(e_0\) adds \(O(e^{CG\delta}G\delta e_0)\). Multiplying errors across intervals incurs at most \(e^{CL}\). Thus polynomially many steps in \(n,e^{CL},1/\eta\) and polynomial bit arithmetic suffice for a prescribed covariance error \(\eta\); there is no dependence on fast frequencies other than their input bit lengths. One may symmetrize its numerical approximation at the end, with error small relative to the lower bound in (10). The full Fock vector is not represented coefficient by coefficient.

## 4. Readout, including joint signed counts

For a fixed handful of physical sites, rotate a supplied local effect by the final local frame. In each of those sites extend the effect by zero outside its vacuum-plus-one-boson space, and use identity on other sites. The resulting operator is a norm-at-most-one effect and its expectation on the legal embedded state is exactly the physical one. The Gaussian reduction to the selected modes has covariance the corresponding principal submatrix. Its matrix elements in the fixed finite occupation sectors can be computed from the coherent-state diagonal: \(\langle z|\rho|z\rangle\) is a Gaussian function with covariance \(V_{\rm local}+I/2\); multiplying it by \(e^{\|z\|^2}\) gives the power-series coefficients \(\rho_{\alpha,\beta}/\sqrt{\alpha!\beta!}\) in independent \(\bar z,z\) variables, using the coherent-state expansion. Only a fixed number of derivatives on a fixed number of modes is needed. The physical-to-Gaussian norm error changes every such probability by at most twice (2).

For a count, a site measured in its rotating reference has outcome zero or one. On the legal subspace it is exactly the sum of the bosonic numbers in that site's local modes. Let \(N_\alpha\) denote each auxiliary mode number. The joint characteristic function for fixed linear forms in these counts reduces to
\[
          g(z)=\operatorname{Tr}\!\left(\rho_G\prod_\alpha z_\alpha^{N_\alpha}\right),
                    \qquad |z_\alpha|=1 .
\tag{11}
\]
There is a well-known Gaussian generating function (e.g. [Fitzke–Niederschuh–Walther, arXiv:2209.05330](https://arxiv.org/abs/2209.05330)); the needed stable branch and bit evaluation can be seen directly. Write \(A=V-I/2\) and let \(E(z)\) be diagonal on real quadratures with entries \(1-z_\alpha\), the same on both quadratures of a mode. When \(0< z_\alpha<1\), multiplying each \(z_\alpha^{N_\alpha}\) by \(1-z_\alpha\) gives a thermal state on that mode with covariance \((1+z_\alpha)/(2(1-z_\alpha))I_2\). The Gaussian Wigner overlap integral is the inverse square root of the determinant of the sum of the covariances. Cancel the product of thermal prefactors to get
\[
                          g(z)=\det(I+A E(z))^{-1/2}.
\tag{12}
\]
For complex \(|z_\alpha|\le1\), write \(c I\preceq V\) as in (10). Wherever \(E\) is invertible, \(\operatorname{Re}(1/(1-z_\alpha))\ge1/2\). Thus \(A+E^{-1}\) has Hermitian part at least \(cI\), and
\[
       (I+A E)^{-1}=I-A(A+E^{-1})^{-1},\qquad
                  \|(I+A E)^{-1}\|\le 1+\|A\|/c .
\tag{13}
\]
This extends by continuity to zero diagonal entries of \(E\); equivalently take uniform nonzero-entry approximations with \(|z_\alpha|\le1\), which cannot converge to a singular matrix given the bound. The same holds for \(tE\), \(0\le t\le1\). Consequently the normalized branch in (12) is
\[
   g(z)=\exp\!\left[-\tfrac12\int_0^1
                  \operatorname{Tr}\bigl((I+tAE)^{-1}AE\bigr)\,dt\right].
\tag{14}
\]
It is analytic in the open polydisk and continuous at the boundary. It agrees with (11) first on the real thermal cube, then on the open polydisk by analytic uniqueness in each variable, and then by continuity; continuity of (11) follows directly by dominated convergence of its probability series. Branch selection therefore does not depend on an arbitrary matrix determinant square root. The inverse bound (13) makes the integrand and its derivative in \(t\) polynomially bounded in the dimension and \(e^{CL}\), since the derivative of the inverse is \(-M^{-1}AE M^{-1}\). Perturbations in \(V\) or \(z\) of sufficiently small polynomial magnitude give polynomially small perturbations in this integral by the resolvent identity and (13). Riemann approximation and polynomial-bit matrix arithmetic suffice. Although the exponential involves a sum at most polynomial in these bounds, its absolute numerical conditioning at exact input is controlled by \(|g(z)|\le1\): an additive integral error \(O(\delta)\) gives an additive output error \(O(\delta)\). Real and imaginary parts, including phases, can be evaluated by standard argument reduction and series as in the companion theorem.

Now let \(k\) be the fixed number of integer forms, \(Y_\ell=\sum_\alpha w_{\ell,\alpha}N_\alpha\) with \(|w_{\ell,\alpha}|\le W_0\). Use (14) at products of \(K_0\)-th roots \(z_\alpha=e^{2\pi i\sum_\ell j_\ell w_{\ell,\alpha}/K_0}\). Discrete Fourier inversion gives the distribution on \((\mathbb Z/K_0\mathbb Z)^k\); each of its polynomially many coefficients uses only polynomial accuracy. The Gaussian mean total number is \(O(n e^{CL})\) by (10) and \(N_\alpha=(q_\alpha^2+p_\alpha^2-1)/2\). Markov bounds the probability that any \(|Y_\ell|\ge K_0/2\) by \(O(W_0 n e^{CL}/K_0)\). Choose \(K_0\) polynomial in \(W_0,n,e^{CL},1/\epsilon\) so that this aliasing error is at most a small fraction of \(\epsilon\), and \(K_0>2W_0 n\) so that all physical counts fit on the signed grid. Numerical Fourier errors sum to at most \(\epsilon\) by taking characteristic-function errors \(O(\epsilon/K_0^k)\). This estimates threshold probabilities or any efficiently specified predicate of these fixed many counts. It does not imply efficient evaluation of a predicate of \(n\) individual counts. The physical-to-Gaussian probability comparison again uses the bounded count event effect and (2).

## 5. Nontrivial growing-source regime

For example, split \(n\) qubits into \(p\) equal groups of size \(b=n/p\). Use \(X_iX_j\) terms of order \(1/b\) with a fixed nonzero coefficient inside each group, and arbitrary additional nonzero \(O(1/n)\) cross-group coefficients. Allow arbitrary binary-described local \(Z_i\) fields, not required to commute with the two-body terms. On the all-zero product the moving Hartree field from \(X_iX_j\) vanishes and the local frame is just the bare \(Z_i\) rotation. Thus \(\|WJW^T\|_F=\|J\|_F\) (unit-modulus row and column factors on the single \(X\) direction). On a unit interval \(\|J\|_{\rm op}=O(1)\), \(S=\Theta(\sqrt p)\), and \(R_*=O(\sqrt{p/n})\). The entire-state Gaussian error is \(O(p^2/\sqrt n)\), which tends to zero for \(p=n^\gamma\), \(0<\gamma<1/4\), along compatible integers. The groups may all be coupled, so this is not a reduction to a tensor product of independent instances. The moving full-state **finite basis** theorem's bounded \(S\) assurance does not apply to this diverging-\(S\) family.

Hartree fluctuation norm approximation by a quadratic evolution is classical for symmetric mean-field bosons, for instance [Lewin–Nam–Schlein, arXiv:1307.0665](https://arxiv.org/abs/1307.0665). The claim here concerns *distinguishable bounded sites* and a finite, quantitative block-row criterion for general coupling matrices, together with an end-to-end deterministic bit guarantee for the specified readout. Neither the Gaussian generating function nor encoded quadrature propagation is claimed as new. The row criterion is sufficient, not necessary; no generic tractability follows from Gaussian-like low-order moments alone.

The companion checker uses exact hard-core and bosonic coefficients, includes number hopping as well as pair collisions, and verifies the count determinant and Fourier identities on squeezed and thermal fixtures. These finite checks are not a substitute for the norm and uniformity estimates above.
