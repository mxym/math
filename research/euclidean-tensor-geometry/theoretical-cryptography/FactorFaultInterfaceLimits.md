# Fault support and fidelity limits for quantum-state interfaces

This tests two compiler ideas for the [cubic Hadamard fault-mask route](FactorCubicFaultMasks.md). The tests apply to a compiler that first prepares an intermediate state or composes independently protected modules. They do not impose a condition on an unrestricted compiler for one terminal scalar readout.

Use an explicit circuit over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), a fixed computational basis input, and a binary \(Z\) fault after each Hadamard. At any chosen cut, let \(\rho(w)\) be the density matrix on some retained wires for mask \(w\), tracing out the others. The prefix may contain arbitrary coherent gates from this alphabet and arbitrary ancillary wires. Write \(\widehat\rho(d)=\mathbb E_w(-1)^{d\cdot w}\rho(w)\) for its matrix-valued coefficients under the uniform mask law.

## 1. A common Fourier catalogue for a quantum-state interface

**Claim.** Let \(\psi\) be any unit vector on the retained wires and \(\beta=\max_x|\langle x|\psi\rangle|^2\). If \(\langle\psi|\rho(0)|\psi\rangle\ge f_*\), then any approximation of \(\rho(0)\) by \(K\) different mask coefficients with weights of magnitude at most one, which approximates its \(\psi\)-projector expectation to additive error \(\varepsilon<f_*\), needs
\[
                                    K\ge (f_*-\varepsilon)/\beta .
\]
The same bound holds for approximating an independently biased average of \(\rho(w)\) with projector expectation at least \(f_*\), for any biases of magnitude at most one.

Indeed, uniformly averaging the fault on one Hadamard exactly dephases its output on that wire. From a diagonal input, a Hadamard followed by that dephasing leaves a diagonal state, even correlated with all other coordinates. The other allowed gates preserve diagonality, as does tracing out wires. The full uniform average \(\widehat\rho(0)\) is therefore diagonal. Set \(f(w)=\langle\psi|\rho(w)|\psi\rangle\ge0\). Its mean is at most \(\beta\). Thus every scalar Fourier coefficient \(|\widehat f(d)|\le\mathbb E_w f(w)\le\beta\). Taking the projector expectation of the proposed weighted sum proves the claim. The same argument applies if one asks for trace-norm error at most \(\varepsilon\), which also controls the projector expectation by at most \(\varepsilon\).

In particular, a \(|+\rangle^{\otimes t}\) interface requires \(\Omega(2^t)\) such coefficients at fixed accuracy and fixed positive fidelity. In this case \(\widehat f(0)=2^{-t}\) exactly. The circuit \(H^{\otimes t}\) on zero attains the exact bound for ideal fidelity one: \(f(w)={\bf1}_{w=0}\). Applying an invertible linear relabeling to the physical fault bits does not help; it only permutes the Fourier characters. This is a lower bound on a common catalogue for a state interface, not one for each terminal measurement separately, not a lower bound on compressed arithmetic over exponentially many coefficients, and not a statement about masks of a different enlarged primitive alphabet.

## 2. A precise bias bound from a single affine path label

Fix a physical retained wire \(y\). In the computational path expansion of the whole prefix, let \(p\) list the new output bits chosen at its Hadamards. The final basis label on \(y\) is \(a\cdot p+b\) for a computable binary row \(a\) and bit \(b\): \(X\) and CNOT update basis labels affinely, diagonals do not change them, and each Hadamard resets its basis label to its new independent path bit.

Writing \(\rho(w)\) for the marginal on \(y\), set \(g(w)=\operatorname{Tr}(X\rho(w))\). Translating the mask by \(a\) multiplies each wavefunction path by \((-1)^{a\cdot p}\), hence applies the final \(Z_y\) up to one global sign \((-1)^b\). In particular
\[
                                   g(w+a)=-g(w).
\]
This remains true even when some of the other wires are retained or highly entangled; the global relation is before taking any partial trace. If \(a=0\), this just says \(g\equiv0\). It also applies to an earlier cut where the effective remaining observable is \(X_y\) times a product of \(Z\)'s on other wires.

Let the mask bits be independent, of real biases \(\eta_j=\mathbb E(-1)^{w_j}\). Compare their law \(P\) to \(P_a\), the law translated by \(a\). The sign relation and \(|g|\le1\) imply
\[
 \left|\mathbb E_P g\right|
 \le \operatorname{TV}(P,P_a)
 \le \sqrt{1-\prod_{j:a_j=1}(1-\eta_j^2)}.                 \tag{1}
\]
For the second inequality, the Hellinger affinity \(\sum_w\sqrt{P(w)P_a(w)}\) is \(\prod_{j:a_j=1}\sqrt{1-\eta_j^2}\); apply Cauchy–Schwarz to \(\sum_w|\sqrt P-\sqrt{P_a}|(\sqrt P+\sqrt{P_a})\). The zero-bias coordinates and any unchanged factors cause no difficulty. At uniform bias \(\eta\), \(m=|a|\), the exact first upper bound is the TV distance of \(\mathrm{Bin}(m,(1-\eta)/2)\) and \(\mathrm{Bin}(m,(1+\eta)/2)\), equivalently the majority-sign bias with tied words scored zero. The three-input purification in the [majority compiler](FactorCubicFaultMasks.md) attains the TV bound for \(m=3\): the measured sign is majority of the three raw signs, and the phase faults on the retired wires do not affect it.

In particular, \(0<\eta\le1/2\) and a target \(X\)-bias of magnitude at least \(1-\delta\), \(0<\delta<1\), require
\[
              m\eta^2\ \ge\ \frac34\log\frac1{2\delta-\delta^2}.
                                                                  \tag{2}
\]
Indeed, \((1-\eta^2)^m\le 2\delta-\delta^2\) is necessary, and \(-\log(1-\eta^2)\le \eta^2/(1-\eta^2)\le (4/3)\eta^2\). For an actual \(|+\rangle\) fidelity \(1-\epsilon\), substitute \(\delta=2\epsilon\) when \(\epsilon<1/2\). If recovery is merely at a fixed decision margin such as \(1/3\), the same argument gives a fixed lower bound, not one diverging with circuit size.

## 3. Comparison with the deterministic rooted-support region

Test a physical preparation by appending just \(H_y\) and a \(Z_y\) readout. A fault on that last Hadamard is irrelevant to this diagonal measurement. In the expanded path polynomial its freshly introduced bit \(q\) occurs in the last Hadamard sign term \(q(a\cdot p+b)\), and nowhere else in the phase. Thus the path graph \(G\) of the [rooted-support bound](FactorCubicFaultMasks.md) has the edge \(q\)--\(p_j\) for every \(j\in\operatorname{supp}(a)\), without any cancellation in the polynomial. Its associated rooted graph \(J\) has maximum degree at least \(m\), in its root component as well. Consequently (2) holds with \(D\) in place of \(m\) for this displayed preparation-and-test circuit.

In the [square-root damping region](FactorCubicRootedSquareRoot.md) for \(D\ge3\), \(\eta^2\le \rho_D=(D-2)^{D-2}/(D-1)^{D-1}\). Here \(D\rho_D\le3/4\) and \(\rho_D\le1/4\): put \(s=D-1\ge2\), use \((1-1/s)^{s-1}\le1/2\) from Bernoulli applied to its reciprocal, and \(D/(D-1)\le3/2\). Therefore \((1-\eta^2)^m\ge e^{-1}\) by \(-m\log(1-\eta^2)\le D\eta^2/(1-\eta^2)\le1\). Inequality (1) then caps the preparation's \(X\)-bias by \(\sqrt{1-e^{-1}}<1\), uniformly in circuit size. For \(D<3\) at any fixed \(0<\eta<1\), (1) directly gives a uniform bound below one because \(m\le D\).

One does not have to assume a per-gadget error budget to see the issue with an independent channel-interface compiler. If \(n\) disjoint preparation modules, with independently distributed raw faults, are followed by an ideal parity test of their local \(X\)-observables, the expected parity is \(\prod_{j=1}^n\mu_j\), where \(\mu_j\) is module \(j\)'s \(X\)-bias. Keeping just a constant parity margin \(\gamma>0\) requires \(\sum_j(1-|\mu_j|)\le\log(1/\gamma)\), since \(1-x\le-\log x\) for \(0<x\le1\). At least half the modules must therefore have defect at most \(2\log(1/\gamma)/n\). They require growing \(D_j\eta^2\) in their preparation-and-test graphs by (2), and cannot all stay in the deterministic region above. This checks a **compositional** preparation architecture, not an optimal circuit for the parity decision. A global circuit rewrite could entirely avoid those state interfaces; arbitrary fixed-gap one-bit BQP compilation is not excluded or obtained.

## 4. One explicit sign symmetry in any terminal-diagonal circuit

The affine argument also gives one unconditional normalization step directly for a terminal \(Z\) decision, without a separate preparation gadget. Propagate the signed \(Z\)-parity backwards as long as no Hadamard hits a wire in its support. Affine gates update the parity and its sign; diagonal gates commute; any fault or Hadamard outside the current support is irrelevant. If this reaches the basis input, the entire readout is a known constant sign. Otherwise stop at the first Hadamard \(H_y\) on the support. Its own fault has no effect and just before it the observable is \(X_y\) times the other \(Z\)'s, up to an explicit sign. The preceding prefix's row \(a\) for wire \(y\), padded with zeros on later faults, is therefore a sign anti-period of the entire circuit. If \(a=0\) the readout is identically zero; otherwise this gives one always-computable affine restriction \(a\cdot d=1\) on its scalar support and the upper bound (1) on its biased expectation.

One can discard the irrelevant tail and test the remaining \(X_y Z^{z}\) by appending only \(H_y\) and a diagonal parity readout. The graph-degree statement then concerns this displayed prefix-and-test graph, not necessarily a different unpruned graph in which phase monomials might cancel. One forced halfspace in the character table is far from a polynomial-size support guarantee.

The classical likelihood-ratio comparison here is the standard optimal test of two independent biased products. Three-bit polarization compression is also established (e.g. [Kaye](https://arxiv.org/abs/quant-ph/0703194)); the assertion here concerns which specific affine row limits a physical masked circuit, and how that row interacts with the deterministic path-graph criterion.

Run `python3 verify_factor_fault_interface_limits.py` in ordinary mode in this directory to check exact prefix covariance, matrix Fourier coefficients and rational instances of (1), including sharp three-input purification.
