# Dense two-body product-state energy laws via bosonic defects

**Theorem.** Consider bounded-dimensional quantum sites (not assumed fermionic), a pure or mixed product reference \(\rho=\bigotimes_i\rho_i\), and a two-body Hermitian observable. Use a fixed bounded number \(q\) of local Hermitian operator directions per site of norm at most one. After centering in the given product, suppose the observable is written
\[
 H-\mu I=\sum_i D_i+
      \frac12\sum_{i\ne j}\sum_{a,c} J_{ia,jc}A^0_{ia}A^0_{jc},\qquad
 A^0_{ia}=A_{ia}-\operatorname{Tr}(\rho_i A_{ia})I,\qquad
 \operatorname{Tr}(\rho_i D_i)=0.
\tag{1}
\]
Here \(\mu=\mathbb EH\), \(J\) is a real symmetric coupling array with zero onsite blocks, and
\(\Lambda=\|J\|_{\rm op}+\max_i\|D_i\|_{\rm op}\). In particular \(D_i\) includes the effective one-body field produced by centering interactions. The graph may be dense, and no geometric locality or commutation is assumed.

There are constants \(C,c>0\) depending only on the local dimension and \(q\) such that, with \(v=\operatorname{Var}_\rho(H)\) and \(\Lambda>0\),
\[
 \Pr_\rho(|H-\mu|\ge t)\le C
       \exp\!\left[-c\min\left\{\frac{t^2}{v+\Lambda^2},\frac{t}{\Lambda}\right\}\right]
       \quad(t\ge0),
\tag{2}
\]
and for \(v>0\) the Kolmogorov error in approximating \((H-\mu)/\sqrt v\) by a standard normal is at most
\[
                   C(\Lambda^2/v)^{1/8}.
\tag{3}
\]
All probabilities refer to the spectral measurement of \(H\) on the supplied reference, not its uniform eigenvalue distribution. No computable ground energy bound is claimed.

**Algorithmic consequence.** If the local dimensions, \(q\), an upper bound on \(\Lambda\), and the desired additive error are fixed, a near-threshold spectral probability has a deterministic polynomial-bit-time estimator whenever either the spectrum is on a known unit lattice or the specified threshold has a promised fixed positive spectral gap around it. For sufficiently large variance the normal approximation alone needs no spectral gap. The low-variance conclusion does **not** assert an algorithm for a discontinuous arbitrary energy cutoff with no gap promise, and none of these statements resolves P versus BQP.

This is a bosonic analogue of [the fermionic defect comparison](FactorQuadraticFermionThresholdCLT.md), not a fermionic Gaussian assumption. The unrestricted auxiliary vacuum now sees both a displacement and single-mode squeezing. Its explicit one-mode characteristic functions replace the fermionic independent signs.

## 1. Product excitations and a symmetric Fock comparison

First let each reference be pure \(u_i\) and \(u=\otimes_i u_i\). Let \(\mathcal O_i=u_i^\perp\); an excited site is in this orthogonal complement. Use the ordinary symmetric Fock space on \(\mathcal O=\bigoplus_i \mathcal O_i\). Its legal subspace consists of configurations with at most one boson at each site. There is an isometry \(\iota\) of the physical tensor product onto this subspace by identifying each occupied site with its local excitation vector and using bosonic creation in site order. Distinct sites are orthogonal single-particle spaces, so at most one per site gives the tensor product inner product. Write \(\Omega=\iota u\) for the vacuum, \(\Pi\) for the legal projector, and \(M\) for the original excitation count (which is exactly the boson count on the legal subspace).

Define \(e_i=D_i u_i\), \(e=\oplus_i e_i\), and let \(W_i\) have columns \(A^0_{ia}u_i\). These are vectors in \(\mathcal O_i\) by centering. We have \(\|e_i\|\le\Lambda\), \(\|W_i\|_{\rm op}\le2\sqrt q\). Put \(W=\oplus_i W_i\). The pair-creation coefficient is the complex symmetric array \(Q=WJW^T\) in orthonormal coordinates on \(\mathcal O\). It has zero onsite blocks and \(\|Q\|_{\rm op}\le4q\Lambda\). On the unrestricted symmetric Fock space consider the self-adjoint auxiliary operator
\[
        B=b^\dagger(e)+b(e)
         +\frac12\sum_{\alpha,\beta}
                 \bigl[Q_{\alpha\beta} b_\alpha^\dagger b_\beta^\dagger
                      +\overline{Q_{\alpha\beta}} b_\beta b_\alpha\bigr].
\tag{4}
\]
The explicit single-mode unitary construction in §3 below defines the self-adjoint realization; on finite-particle vectors it has exactly the displayed action.

The two parts that create from vacuum give one and two defects respectively, both legal because \(Q\) is offsite. Each equals the action of the corresponding part of (1) on \(u\), so
\[
       B\Omega=\iota(H-\mu)u,\qquad
       v=\|e\|^2+\tfrac12\|Q\|_F^2 .
\tag{5}
\]
For the pair norm, the offsite block \(Q_{ij}\) for \(i<j\) gives amplitude coordinates of two distinct-site bosons. Sum their squared norms to get half the full symmetric-array Frobenius norm. No individual interaction norm or row-absolute-sum bound is imposed on \(J\).

## 2. Sector norms and collision cost

Let \(E_{\le m}\) project onto at most \(m\) physical excited sites. We establish
\[
\begin{split}
 \|(H-\mu)E_{\le m}\|&\le C\bigl(\sqrt{(m+1)v}+(m+1)\Lambda\bigr),\\
 \|(B\iota-\iota(H-\mu))\xi\|&\le C\Lambda\|(M+1)\xi\|
                 \quad\text{for every physical }\xi .
\end{split}
\tag{6}
\]

First, in unrestricted \(m\)-boson space the norm of \(b^\dagger(e)\) is at most \(\sqrt{m+1}\|e\|\). For the pair-creator, take a complex symmetric unitary-congruence (Takagi) form for \(Q\). One finite-dimensional proof uses \(T_Q:x\mapsto Q\overline x\), with \(T_Q^2=QQ^\dagger\) because \(Q\) is symmetric. On a positive eigenvalue space of \(T_Q^2\), \(T_Q/\lambda\) for the positive square root \(\lambda\) is an antiunitary involution; its fixed real form has an orthonormal real basis giving the desired conjugate-diagonal action. The kernel has zero action. In the resulting one-particle basis the pair-creator is \(B_+=\sum_j g_j(b_j^\dagger)^2\) with \(\max |g_j|\le\|Q\|_{\rm op}/2\), \(\sum |g_j|^2=\|Q\|_F^2/4\). The commutator with its adjoint is
\[
       [B_+^\dagger,B_+]=\sum_j |g_j|^2(4n_j+2).
\]
On \(m\) particles this is bounded above by \(4m\max |g_j|^2+2\sum |g_j|^2\). If \(a_m\) is the square of the creation norm on \(m\) particles, then \(\|B_+^\dagger\|^2\le a_{m-2}\) on that space by adjunction; for \(m=0,1\) the annihilator is zero. Thus \(a_m\le a_{m-2}+4m\max |g_j|^2+2\sum |g_j|^2\). Iteration yields
\[
     \|B_+\text{ on }m\text{ particles}\|
        \le C\bigl((m+1)\|Q\|_{\rm op}
                     +\sqrt{m+1}\|Q\|_F\bigr).
\tag{7}
\]
These are sector bounds, not bounds on all bosonic Fock space.

The compression of the creation and annihilation pieces of (4) gives exactly the physical transfers that create/destroy two new sites, and the onsite transfers that create/destroy one site. To compare the remaining physical pieces, use excitation supports of a fixed size \(m\).
- If one old site remains excited and a new one is created, form on a fixed old support \(S\) the array of vectors \(E_S A^0_{ia} E_S\xi\) over old labels. Its squared norm is \(O(qm)\|\xi\|^2\). Multiplying by \(J\) has operator norm at most \(\Lambda\) on the Hilbert-space-valued vector array. The target site's reference-excitation map \(W_j\) has bounded norm, so the squared sum over destinations on previously untouched sites is \(O(q^2m\Lambda^2)\|\xi\|^2\). A destination support has at most \(m+1\) old-support predecessors, giving \(O((m+1)\Lambda)\) norm. Its adjoint handles the reverse transfer.
- If the support is unchanged, all centered terms outside it vanish. The onsite terms cost at most \(m\Lambda\). The two-body part on \(S\) has norm at most \(O(qm)\Lambda\): for a test vector \(v_S\) its quadratic expectation is the Hilbert-space array product \(\langle (A^0_{ia}v_S), J_{SS}(A^0_{jc}v_S)\rangle/2\), bounded by \(\Lambda \sum\|A^0_{ia}v_S\|^2/2\). Compression into the support does not increase the bound.
- If one old site goes to the reference and a new site is excited, this is a number-preserving bosonic transfer. The relevant reference columns and their adjoints give the compression to at most one per site of \(d\Gamma(WJW^\dagger)\), of norm \(O(qm)\Lambda\) on \(m\) particles. The offsite \(J\) and the hard-core domain exclude moves within the same site in this transfer.

These exhaust the remaining physical terms: a centered single factor cannot leave a reference site in its own ray, so no extra transitions between two previously unexcited sites occur. With (7), \(\|e\|^2+\|Q\|_F^2/2=v\), and orthogonality for one fixed excitation-number shift, this gives the first estimate in (6). It also bounds the *legal* difference between \(B\) and the physical evolution by \(C(m+1)\Lambda\) at each size.

For the illegal leakage of \(B\) from a legal state, use orthogonal collision labels. Destruction cannot create an illegal configuration. An onsite linear creation at an already occupied site gives one collision, so sum its squared bound \(O(\Lambda^2)\) at each site against the occupied-site projections \(P_i^{\rm occ}\); on the size-\(m\) sector their sum is \(mI\). This gives \(O(\sqrt m\,\Lambda)\). For a single collision at \(i\) from pair creation, gather all pair terms incident at \(i\) and project away any second collision. Their operator is a sum of \(b^\dagger_{i,a}b^\dagger(w_{i,a})\) with rows \(w_{i,a}\) of the symmetric coefficient at \(i\), supported outside \(i\) because \(Q\) has zero onsite blocks. The first creation has norm at most \(\sqrt2\) on a legal old site unaffected by the other creation, and the second has norm at most \(\sqrt{m+1}\|w_{i,a}\|\). There are a fixed number of local rows of norm at most \(C\Lambda\), so the single-collision operator for \(i\) after \(P_i^{\rm occ}\) has norm \(O(\sqrt{m+1}\Lambda)\). Orthogonality over the identified collision site and \(\sum P_i^{\rm occ}=mI\) yield \(O((m+1)\Lambda)\). If a pair causes two collisions at \(i,j\), both sites were already occupied and only the one \(Q_{ij}\) term contributes. Two local creations on such legal sites have bounded norms; summing their fixed number of entries gives \(O(\|Q_{ij}\|_F)\). Paired collision labels are orthogonal and for each old support \(S\), \(\sum_{i<j\in S}\|Q_{ij}\|_F^2=O(m\Lambda^2)\) by the row norm bound. This yields \(O(\sqrt m\,\Lambda)\) for two collisions. There are no onsite terms capable of creating two bosons at the same empty site, since \(Q\) is offsite in the physical site basis (the later single-particle normal form is not used for the collision argument).

Thus for a physical state of size \(m\) the full mismatch has norm \(C(m+1)\Lambda\). For any fixed change in total excitation count (including illegal output counted by individual bosons), different input sizes give orthogonal output sizes. Summing this over the finite set of shifts from \(-2\) to \(2\) proves the second estimate in (6).

As in the variance-sensitive fermion theorem, iterating the first of (6) from \(u\) gives
\[
       \|(H-\mu)^s u\|\le[C(\sqrt{s v}+s\Lambda)]^s
       \quad(s\ge1).
\tag{8}
\]
A step increases count by at most two. Markov on the even spectral moment with \(s\) a small multiple of \(\min\{t^2/(v+\Lambda^2),t/\Lambda\}\) proves (2), adjusting the prefactor for small parameters.

## 3. The unrestricted bosonic characteristic function

Use the symmetric congruence form from §2 in the **full** auxiliary Fock space. Its vacuum is invariant under this one-particle unitary. The quadratic part is now single-mode pair squeezing on independent modes; the linear displacement vector changes by the same basis transformation but remains a sum of single-mode terms. After a phase rotation in each mode put each generator into the form
\[
       G=\tfrac{a}{2}(qp+pq)+u q+w p,\qquad
       q=x,\quad p=-i\partial_x .
\]
Here \(a,u,w\) are real, \(\max |a|\le C\Lambda\). In the usual normalization \(b=(q+ip)/\sqrt2\), each mode's vacuum variance is \(v_j=(a^2+u^2+w^2)/2\); their sum is \(v\) by (5). The displacement \(u,w\) need not be bounded mode by mode, since the unitary that diagonalized \(Q\) may have concentrated the linear vector.

For a self-contained phase expansion set \(\alpha_t=(e^{at}-1)/a\), \(\beta_t=w(\alpha_t-t)/a\) with their continuous limits at \(a=0\). The single-mode unitary on \(L^2(\mathbb R)\) is
\[
     (e^{itG}f)(x)=e^{at/2+i u(\alpha_t x+\beta_t)}
                        f(e^{at}x+w\alpha_t).
\tag{9}
\]
This is an isometric affine change of variable with a phase, forms a strongly continuous one-parameter group, and differentiation on Schwartz functions gives \(iG=a(x\partial_x+1/2)+w\partial_x+iux\). Thus it provides the required self-adjoint realization, also when combined over the finitely many modes. In particular the finite-particle domain used in the comparisons is in the generator's domain.

Integrating (9) against the vacuum wavefunction \(\pi^{-1/4}e^{-x^2/2}\) gives a nonzero characteristic function with the continuous logarithm
\[
   \log\langle 0|e^{itG}|0\rangle
      =-\tfrac12\log\cosh(at) -\tfrac12 w^2\alpha_t^2
        + i u\beta_t
        +\frac{\alpha_t^2(-e^{at} w+i u)^2}{2(1+e^{2at})}.
\tag{10}
\]
Indeed the two shifted real Gaussians contribute \(1+e^{2at}\) to the quadratic term and the displayed complex linear coefficient; completing the square gives (10). The coefficient of \(t^2\) is \(-(a^2+u^2+w^2)/4=-v_j/2\): the two imaginary terms \(\pm i u w t^2/2\) cancel. For \(|at|\le1/2\) the remainder is
\[
       O\bigl(|a|(a^2+u^2+w^2)|t|^3\bigr).
\tag{11}
\]
To verify the uniform dependence, write \(\alpha_t=t F(at)\), \(\beta_t=w t^2 G_0(at)\) for bounded analytic \(F,G_0\) on that fixed interval, and bound the differences from their zero-argument values by \(O(|at|)\). The same holds for the smooth denominators of the displacement terms. The pure squeezing term has error \(O(a^4 t^4)\), smaller than the indicated scale there. If \(a=0\) the remainder is exactly zero. This explicit bound is valid for arbitrarily large \(u,w\).

The product characteristic function of \(B\) on its vacuum thus has
\[
      \log\phi_B(t)=-v t^2/2+O(\Lambda v |t|^3)
      \quad\text{when }\max_j |a_j t|\le1/2.
\tag{12}
\]
The crucial factor is \(\max |a_j|\) times the sum of variances, not the Hilbert–Schmidt sum of cubic coefficient magnitudes involving the possibly concentrated linear displacement.

## 4. Compare the physical evolution and smooth the law

Scale to \(\Lambda=1\) and \(v\ge1\); for smaller positive \(v\) simply enlarge the constant in (3). Let \(u(t)=e^{it(H-\mu)/\sqrt v}u\). The estimates (6) have band width two in excitation counts. For \(F(t)=\langle u(t),(M+1)^2u(t)\rangle\), the commutator with the square weights gives
\[
       |F'(t)|\le C(F(t)^{3/4}+v^{-1/2}F(t)).
\]
Indeed neighboring permitted sizes differ by at most two, the weight differences are \(O(m+1)\), and the normalized transfer norm is \(O(\sqrt{m+1}+(m+1)/\sqrt v)\). Bounding products of neighboring sector vector norms by their square means gives the \(\langle(M+1)^{3/2}\rangle\) term and the \(v^{-1/2}\langle(M+1)^2\rangle\) term; use Hölder on the first. Since \(F(0)=1\), integrating the inequality for \(F^{1/4}\) gives \(\|(M+1)u(t)\|\le C(1+|t|)^2 e^{C|t|/\sqrt v}\). The same argument applies backward in time.

The finite physical evolution has its embedded image in the domain of \(B\), so Duhamel between unitary groups and the second bound in (6) yield
\[
   \|e^{itB/\sqrt v}\Omega-\iota u(t)\|
       \le C\frac{|t|+|t|^3}{\sqrt v}e^{C|t|/\sqrt v}.
\tag{13}
\]
For instance differentiate the product \(e^{i(t-s)B/\sqrt v}\iota e^{is(H-\mu)/\sqrt v}u\); its vectors before the left unitary are finite-particle for every \(s\). This gives an integrable source mismatch and the stated bound. Taking the vacuum matrix element bounds the normalized characteristic functions by the same difference.

Take \(T=v^{1/8}\). On \([-T,T]\) for large \(v\), (12) for \(t/\sqrt v\) gives
\[
       |\phi_B(t/\sqrt v)-e^{-t^2/2}|
                 \le C |t|^3 e^{-t^2/2}/\sqrt v ,
\]
because the logarithm error there is \(O(|t|^3/\sqrt v)=O(v^{-1/8})\). Apply [Esseen's smoothing inequality](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5654-11511_2006_Article_BF02392223.pdf) against the standard normal: its error is bounded by a constant times \(\int_{-T}^T|\phi(t)-e^{-t^2/2}|/|t|\,dt\) plus \(O(1/T)\). The Gaussian-like comparison part gives \(O(1/\sqrt v)\); (13) gives \(O((T+T^3)/\sqrt v)\). The chosen \(T\) yields \(O(v^{-1/8})\). Scaling back proves (3).

For mixed local states simply purify each into a bounded-dimensional site and tensor extend all original local operators by identity. The spectral law and expectations are unchanged, the operator norms and coefficient matrix in (1) stay the same, and the enlarged local dimension remains bounded. This is ordinary tensor-product purification, so no parity issues arise.

## 5. Computational scope and why the local field is needed

First and second moments of any two-body \(H\) on the specified product are polynomial-time exact rational local-trace calculations (or stable in polynomial precision for effectively approximable entries). If \(v\) is above a fixed cutoff at fixed \(\Lambda,\eta\), the normal CDF at the supplied standardized threshold is within the desired tolerance by (3), regardless of detailed spectral spacing. If \(v\) is bounded, a threshold far from \(\mu\) is handled by the variance bound. In the remaining case \(v=O(1)\), \(|\tau-\mu|=O(1)\), (2) gives a fixed exponential moment for \(H-\tau I\). With a fixed spectral gap around \(\tau\), a continuous function that equals the indicator away from that gap (and ramps inside it) is exactly the event on the spectrum. With a known unit lattice use the equivalent one-lattice-step ramp, including the endpoint convention. Exponential-weight polynomial approximation, as in [the fermionic threshold proof](FactorQuadraticFermionThresholdCLT.md), then gives a fixed-degree polynomial whose expectation approximates the probability. Each fixed-length ordered word of two-body terms has a product of bounded-size local traces, hence total time polynomial. This avoids diagonalizing \(H\). Without a gap or lattice premise this low-variance argument does not estimate a discontinuity.

A bound on the original offsite coefficient alone is insufficient if the induced single-site field is large. For example, on \(n\) qubits take
\[
    H=(n-1)^{-1/2} X_1\sum_{j=2}^n Z_j,\qquad |0\rangle^{\otimes n}.
\]
In the \(X_1,Z_j\) coordinate coupling its offsite matrix has bounded operator norm (a unit vector star). But the reference is supported on all \(Z_j=+1\) for \(j>1\), so the effective field is \(\sqrt{n-1}X_1\). The variance is \(n-1\), and the standardized energy remains a single fair sign, far from normal. This is excluded by the \(D_i\) portion of \(\Lambda\) in (1); one cannot drop it in the dense criterion.

## Context and reproducibility

[Cramer et al., arXiv:2605.03829](https://arxiv.org/abs/2605.03829) study Berry–Esseen approximation for local lattice Hamiltonians and finite-correlation states; [arXiv:2307.05200](https://arxiv.org/abs/2307.05200) uses product-state energy Berry–Esseen bounds in a local-setting MPS construction. Our assumptions instead are a product state and a spectral-norm condition on a potentially dense centered two-body array, plus the effective field bound. No faster rate in the lattice setting or literature-priority claim is made. The bosonic normal form and one-mode Gaussian integral are standard mechanisms; their role here is the low-excitation comparison of a dense spin/qudit Hamiltonian to the uncompressed vacuum.

Run `python3 verify_factor_bosonic_defect_clt.py` in normal Python (not under -O). Finite checks verify legality, vacuum variance, and exact low-order bosonic transfer identities and one-mode expansion terms. They do not replace the all-size smoothing proof.
