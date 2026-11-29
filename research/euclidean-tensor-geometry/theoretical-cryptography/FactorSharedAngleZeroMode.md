# A single shared rotation angle: known sparse spectrum, hard fixed zero mode

This note separates preserving a decision gap, locating a small Fourier support, and evaluating the coefficients in bit time. For a direct reduction of arbitrary bounded-error quantum decision to a single angle, the first two hold. The third contains general BQP even for the specified zero mode. This is not a separation of P and BQP.

## 1. Shared angle and known characters

Use the local gate \(D_\theta=\exp(\mathrm i\theta|111\rangle\langle111|)\), with any explicitly listed Clifford gates independent of the angle. Circuits start in computational basis states and accept on a single final computational bit. In §§1–3 they contain no adaptive control. If there are \(T\) angle gates, amplitudes are polynomials of degree at most \(T\) in \(z=e^{\mathrm i\theta}\), since \(D_\theta=I+(z-1)|111\rangle\langle111|\). Their acceptance probability \(p(\theta)\) has frequencies in the known list \([-T,T]\cap\mathbb Z\).

Uniform Hadamard/Toffoli circuits suffice for ordinary BQP, and for the promise version, with polynomial overhead and standard \(2/3,1/3\) thresholds. Replace each Toffoli by \(H\) on its target, \(D_\theta\), and \(H\) on its target. At \(\theta=\pi\) this is exactly the original gate. Thus this uniform compilation preserves the original gap, exposes every non-Clifford gate to one common angle, and identifies at most \(2T+1\) potential modes.

The physical alphabet can instead use only a common single-qubit rotation \(\exp(\mathrm i\phi Z)\) plus fixed Cliffords. Use the commuting expansion
\[
 |111\rangle\langle111|=\frac18\sum_{S\subseteq\{1,2,3\}}(-1)^{|S|}Z_S .
\]
Set \(\theta=8\phi\), discard the empty term (a global phase), and use the seven nonempty terms, each by Clifford parity conjugation of a signed single-site rotation. The negative sign can be implemented by \(X\)-conjugation. The new probability is \(p(8\phi)\), so all possible \(\phi\) frequencies are the multiples of eight in \([-8T,8T]\), with unchanged zero coefficient. The target is the fixed angle \(\phi=\pi/8\).

## 2. A unitary linear-overhead reduction to the specified zero mode

Let \(m=13+\lceil\log_2(T+2)\rceil\), \(M=2^m\). Prepare a selector by applying \(H^{\otimes m}\) to \(m\) zeros, then apply \(2^j\) copies of the angle gate to bit \(j\) with its other two inputs pinned to one, and apply a fixed \(Z\) on the lowest bit. Then apply \(H^{\otimes m}\) again. The lowest-bit phase is \((-1)^t\) at basis index \(t\). The all-zero probability is
\[
 R_M(\theta-\pi),\qquad
 R_M(t)=\frac1{M^2}\left|\sum_{j=0}^{M-1}e^{\mathrm i jt}\right|^2.
\]
One selector uses \(M-1\) angle gates. Prepare two independent selectors, each independent of the source circuit.

Complement all selector bits, and combine them with the source acceptance bit using sequential two-input ANDs into new zero targets, still using \(H D_\theta H\) on each fresh target. There are \(\ell=2m\) AND gates. Conditioned on a computational input flag string, if any of its \(2m+1\) bits is zero then the last target cannot become one, since a false control leaves each relevant target untouched. If all flags are one, the branch with last target one must have every preceding fresh target one, with transition amplitude \((1-e^{\mathrm i\theta})/2\) at every gate. The original flags and earlier targets are not overwritten; different flag strings remain orthogonal, and there is only one successful chain history per matching flag string. Thus the single final output probability is exactly
\[
 a(\theta)=p(\theta)\,\sin^{2\ell}(\theta/2)\,R_M(\theta-\pi)^2.
\tag{1}
\]
This is not a postselected probability. The total angle-gate count is \(G=T+2(M-1)+2m=O(T+1)\).

The squared selector is a Jackson-type approximate identity. Its exact mean is
\[
 A_M=\frac1{2\pi}\int_{-\pi}^{\pi} R_M(t)^2\,dt
     =\frac{M^2+2\sum_{j=1}^{M-1}j^2}{M^4}
     =\frac{2M^2+1}{3M^3}\ge\frac{2}{3M}.
\tag{2}
\]
Indeed the coefficients of \(R_M\) are \((M-|j|)/M^2\) for \(|j|<M\). The geometric sum bound gives \(R_M(t)\le\min\{1,\pi^2/(M^2t^2)\}\) for \(0<|t|\le\pi\), using \(\sin(|t|/2)\ge |t|/\pi\). Bound the unnormalized first absolute moment of \(R_M^2\) by \(\pi/M^2\): split the even integral at \(\pi/M\), integrating upper bounds \(t\) and \(\pi^4/(M^4t^3)\) and dividing by \(\pi\). Thus its moment after normalization by \(A_M\) is less than \(5/M\).

The derivative of the source unitary has norm at most \(T\) by the product rule; the acceptance probability is therefore \(2T\)-Lipschitz. The factor \(s(\theta)=\sin^2(\theta/2)\) lies in \([0,1]\) and has \(|s'|\le1/2\). Hence \(p s^\ell\) is \((2T+\ell)\)-Lipschitz and equals \(p(\pi)\) at the center. With \(a_0\) the fixed zero Fourier coefficient of (1),
\[
 \left|\frac{a_0}{A_M}-p(\pi)\right|
    \le \frac{5(2T+2m)}{M}<1/64 ,
\tag{3}
\]
since \(m\le T+14\), \(2T+2m\le14(T+2)\), and \(M\ge8192(T+2)\). The known rational \(A_M\) has polynomial bit length.

## 3. Coefficient-access consequence and quantum membership

For the nonadaptive model, distinguish a mean above vs. below given rational thresholds separated by a promised inverse-polynomial gap (equivalently supply an inverse lower bound on the gap in unary). This is PromiseBQP-complete under uniform polynomial-time reductions. Hardness already holds at gap \(\Omega(1/(G+1))\): use thresholds \((2/3-1/64)A_M\), \((1/3+1/64)A_M\) in (3), with \(G=\Theta(M)\). In particular a deterministic polynomial bit-time estimator to a sufficiently small constant times \(1/(G+1)\) on the produced instances would decide all ordinary BQP languages and imply \(\mathsf P=\mathsf{BQP}\). This direction does not identify standard language and promise class equalities. It uses no exponential-precision counting.

For membership, choose a power of two \(K>G\) and average the original circuit on the grid \(2\pi j/K\). Discrete character orthogonality gives its exact mean. A quantum algorithm samples a uniform grid index, approximates the resulting fixed-dimensional gates to sufficiently small error in a standard universal basis, and estimates the resulting Bernoulli probability to a fixed fraction of the gap. This costs polynomial time: the specified angle is uniformly computable, each gate needs operator error only inverse polynomial in circuit size and the inverse gap, and polynomially many repetitions suffice. In the single-site \(\phi\) representation choose the grid longer than its stated frequency radius instead. This is a quantum estimator, not a deterministic classical evaluation algorithm.

The hardness does not exclude a different compiler with classically cheap coefficients. It shows that a polynomial-size known spectrum and a preserved gap at the target, even with a single specified mode and known normalization, do not by themselves supply that final evaluation.

## 4. Constant absolute gap with classical feed-forward

Only in this section, permit intermediate measurements and deterministic polynomial-time classical control of the same shared-angle gates, with a supplied unary polynomial bound \(G\) on angle uses per run. Along each transcript the unnormalized state is a polynomial in \(e^{\mathrm i\theta}\) of degree at most \(G\); all gates and measurement operators on the chosen branch are fixed apart from their polynomial dependence on \(\theta\). The final probability is the sum of squared norms of accepted transcripts, without intermediate conditional normalization, so its frequency radius is still at most \(G\). Membership by discrete grids applies as above. In this model there is a reduction with **constant absolute** gap in the zero coefficient.

Let \(Q_0=2048(T+1)\), \(Q=1024Q_0\), and \(\alpha=\theta/(2\pi)\bmod 1\). Dirichlet's pigeonhole argument gives a reduced fraction \(a/q\), \(1\le q\le Q\), at circle distance at most \(1/(qQ)\). The union of intervals for \(q<Q_0\) has normalized length at most \(2Q_0/Q\), since at each such denominator there are at most \(q\) residues on the circle. Outside this union \(q\ge Q_0\). Some \(1\le j<q\) has \(ja/q\) within circle distance \(1/(2q)\) of \(1/2\), since the residues are permuted by \(a\). Then \(|e^{\mathrm i j\theta}+1|\le 2\pi(1/(2Q_0)+1/Q)<4/Q_0\).

To choose \(j\) without knowing \(\theta\), use repeated preparations of \((|0\rangle+e^{\mathrm i\theta}|1\rangle)/\sqrt2\) by one angle gate with two inputs pinned to one. Measure \(R=256(64QQ_0)^2\) such copies in each of the fixed \(X,Y\) bases. Their means estimate cosine and sine. Set \(h=1/(64QQ_0)\); each sample mean has variance at most \(1/R\), so both estimates have error at most \(h\) with probability at least \(127/128\) by Chebyshev and a union bound. The complex estimate \(v\) differs from \(e^{\mathrm i\theta}\) by at most \(2h\), and for \(1\le j\le Q\),
\[
 |v^j-e^{\mathrm i j\theta}|\le 2hj(1+2h)^{j-1}\le 1/(16Q_0).
\]
Choose the \(j\) minimizing \(|v^j+1|^2\) by exact rational comparisons, using \(O(Q\log R)\)-bit numbers. On good angles and calibration transcripts, the true selected distance to \(-1\) is then less than \(5/Q_0\).

Finally run the original source circuit, implementing each \(D_\pi\) by \(j\) copies of \(D_\theta\). On the good event the operator-norm difference is at most \(5T/Q_0\); the acceptance error is at most \(10T/Q_0\). Averaging, the new zero coefficient differs from \(p(\pi)\) by at most
\[
 2Q_0/Q+1/128+10T/Q_0<1/32 .
\tag{4}
\]
The worst-case angle count \(2R+TQ\), classical controller, and all gate descriptions are polynomial-size; no angle oracle is supplied. Thus even constant additive estimation of the mean suffices in this explicitly adaptive variant. This does not strengthen the nonadaptive constant-precision claim.

## Sources and exact replay

* [Aharonov](https://arxiv.org/abs/quant-ph/0301040) and [Shi](https://arxiv.org/abs/quant-ph/0205115) give Hadamard/Toffoli decision universality.
* [Schuld, Sweke and Meyer](https://arxiv.org/abs/2008.08605) develop the Fourier representation of parameterized gate models. [Quantum Advantage in Learning Quantum Dynamics via Fourier coefficient extraction](https://arxiv.org/html/2506.17089v1), §III, gives quantum coefficient-extraction methods. Its §IV.3 PAC-learning hardness uses a fixed universal core and the setting \(\alpha=0\); here the reduction has every non-Clifford operation exposed to one shared angle and hardness at a specified Fourier mode of the entire angle dependence. This is a different task, not a priority claim about gate spectra.

Run `python3 verify_factor_shared_angle_zero_mode.py` in ordinary mode for exact selector and AND-chain identities, small full symbolic circuits/averages, and arithmetic bounds for both reductions. The universal inequalities follow from the proof, not the finite replay.
