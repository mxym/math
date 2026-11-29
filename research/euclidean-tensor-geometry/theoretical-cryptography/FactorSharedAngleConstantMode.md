# Fixed absolute zero-mode hardness with one nonadaptive shared-angle output bit

The fixed zero Fourier coefficient of a single-bit acceptance probability is already PromiseBQP-hard at **constant absolute additive precision** in a strictly nonadaptive shared-angle circuit model. All angle-dependent gates use a single common angle, there is only one final measured bit, and there is no postselection, external angle estimate, or feed-forward. This strengthens the [inverse-polynomial nonadaptive bound](FactorSharedAngleZeroMode.md); its constant-precision result had previously used classical feed-forward. It does not separate P from BQP.

## Model and theorem

A circuit has fixed Clifford gates and any number of copies, at arbitrary specified triples, of
\[
     D_\phi=\exp(\mathrm i\phi|111\rangle\langle111|).
\]
All input wires are computational-basis states and one computational output bit determines acceptance. Let \(a_0=(2\pi)^{-1}\int_0^{2\pi} a(\phi)\,d\phi\) be the zero Fourier coefficient of its acceptance probability. There is a fixed positive rational \(A\), independent of the input circuit size, for which the promise problem \(a_0\ge3A/4\) vs. \(a_0\le A/4\) is PromiseBQP-complete under uniform polynomial-time reductions. The size and physical constants in the proof are not optimized.

The same conclusion can use only a common single-qubit \(Z\) rotation and fixed Cliffords: use the seven signed Pauli parity terms from the expansion of \(|111\rangle\langle111|\), with a rescaling of the common angle by eight. Reparameterization multiplies nonzero Fourier frequencies by the same constant and leaves the mean unchanged.

## 1. A single static computation works on a fixed angular arc

Let \(\phi_+=\pi/4\). A copy of \(D_\phi\) with two physical inputs pinned to one gives \(T_\phi=\operatorname{diag}(1,e^{\mathrm i\phi})\) on the remaining qubit, so at \(\phi_+\) it is the ordinary \(T\) gate. Its inverse up to global phase is \(X T_\phi X\); no extra independent angle is needed. At any fixed \(\phi\) within a small angular radius \(r\), replacing every \(T_{\phi_+}^{\pm1}\) in a Clifford+\(T\) circuit by \(T_\phi^{\pm1}\) gives a local unitary error at each such gate with operator difference at most \(|\phi-\phi_+|\). The channel error is at most twice this in trace norm even when tensored with an identity, by subtracting and adding one of the two unitary factors. This is a special case of general local noise (deterministically the same overrotation at each appropriate location, not a correlated random fault model).

Use the **Aharonov–Ben-Or constant-error threshold construction** for general local noise, with physical alphabet Clifford+\(T\) and fixed logical accuracy \(1/100\). We use §§7–9 of their primary paper, particularly Theorems 11–12 and their recursive-decoding construction: the quantum part has a fixed unitary schedule, blank ancillas and discards, with no reliance on measurements or classical control during the computation. The decoded output of their proof is a recursive majority of terminal computational bits. Fresh ancillas may be supplied at the beginning and discarded wires may be left unused to the end, both without changing final active-wire statistics. Gate changes from the code basis to Clifford+\(T\) use their constant precision physical synthesis and general-noise bound; in particular there is an absolute positive threshold independent of source size. The finite fixed alphabet, fixed concatenation rules and size-dependent concatenation depth give a uniform polynomial-size construction. We need no numerical noise threshold.

Given an arbitrary source PromiseBQP circuit, amplify its logical success to at least \(99/100\) before this transformation. For a sufficiently small fixed rational \(r>0\), the *same* static circuit, exposed to one shared angle as described, succeeds with probability at least \(98/100\) throughout \(I_+=\{\phi:\operatorname{dist}_{2\pi}(\phi,\phi_+)\le r\}\) if one applies the prescribed ideal final recursive majority. This is the threshold theorem at each fixed angle, not a statement averaged over noise, and no code parameters depend on that angle.

### Replacing terminal classical majority by a robust one-bit unitary readout

The final majority in the threshold construction has fixed fan-in per concatenation level, and thus is a bounded-fan-in Boolean formula of depth \(O(\log(s+2))\) (indeed polylogarithmic output block size and \(O(\log\log(s+2))\) levels in the construction), for source size \(s\). Express each fixed fan-in majority by a fixed Boolean formula of fan-in at most three. We show directly that this binary/ternary formula can be evaluated to fixed error on the whole arc by a static unitary with a single output wire.

Each fixed Boolean truth table of fan-in at most three is computed on fresh wires, without changing the input bits, by a constant-size reversible truth-table circuit: for each satisfying basis pattern, negate its zero controls with \(X\) before and after a multi-controlled NOT into the output, and implement the multi-control using fresh ancillas and Toffoli gates. Any retained ancillas may be discarded after use. Replace a Toffoli by \(H_{\rm target} D_\phi^4 H_{\rm target}\); it is exactly Toffoli at \(\phi_+\) and remains block-diagonal in the unchanged input controls at every angle. It preserves them even when the new output is in superposition. By the norm hybrid bound over a fixed-size circuit, reducing the fixed radius \(r\) if necessary makes the gate output error at most \(e_*=1/1000\) on every computational input in the arc. Fixed constants and exact wires need no such gate.

Given a subformula, recursively generate **three separate copies** of the evaluator for each child subformula using fresh work wires. Combine each triple through the same approximate truth-table majority into a fresh child wire, then apply the approximate parent truth table. Conditional on a fixed assignment to the original input wires, copies of each child are independent: all are controlled by unchanged original bits and use disjoint work. Later controlled truth tables leave the child outputs unchanged, so orthogonal computational histories of their controls cannot interfere in an output probability. Perfect input leaves, the union bound, and the independent majority bound give a uniform error induction: if each recursive call errs with probability at most \(q=1/32\), the parent error is at most
\[
            3(3q^2+e_*)+e_* < q .
\]
This construction costs at most a fixed factor per formula level, hence polynomial size for the stated depth. Finally the whole readout unitary is block-diagonal in the original output bit string \(x\) of the fault-tolerant circuit. For an arbitrary state of those wires, tracing them at the end makes the final success probability the mixture of the conditional probabilities for the computational strings \(x\). Therefore replacing the ideal computational measurement and recursive-majority predicate loses at most \(1/32\) even on the actual coherent noisy state.

Let \(p(\phi)\) be the resulting one-bit acceptance probability. Uniformly on \(I_+\), it is at least \(9/10\) for a yes instance and at most \(1/10\) for a no instance. Off that arc we only use \(0\le p(\phi)\le1\). The entire circuit to this point is static; the classical description of the recursive formula is compiled before running it.

## 2. A fixed filter isolates the good arc without postselection

Reduce the chosen rational \(r\) further if needed so \(0<r\le1/16\). For a power of two \(M=2^m\), use two disjoint \(m\)-bit selector registers prepared by \(H^{\otimes m}\). On bit \(j\) of each, use \(2^{j+1}\) copies of \(T_\phi\). Apply fixed \(S^{-1}\) on its lowest bit and \(Z\) on its second bit when present, implementing the phase \((-{\rm i})^t\) for basis index \(t\); then apply \(H^{\otimes m}\) again. The probability of a given selector's all-zero string is
\[
 R_M(2\phi-\pi/2),\qquad R_M(x)=\frac1{M^2}\left|\sum_{j=0}^{M-1}e^{\mathrm i jx}\right|^2.
\]
There are two peaks, at \(\phi_+\) and \(\phi_-=\phi_++\pi\). To suppress the latter, add \(J=12\) independent single-bit filters. Each uses \(H,S^{-1},T_\phi,H\), with all-zero probability \(h(\phi)=(1+\sin\phi)/2\). These have higher success near \(\phi_+\) than near \(\phi_-\).

Complement the \(2m+J\) selector bits and use sequential ANDs of them and the robust computation's output bit. Each AND is into a new zero target by \(H D_\phi^4 H\) on the target, leaving both controls unchanged, including away from the target angle. If any initial flag is false there is no path to final one. If all are true, success requires every intermediate fresh target to be one, which multiplies the probability by \(s(\phi)^\ell\), \(s(\phi)=\sin^2(2\phi)\), \(\ell=2m+J\). Distinct control histories remain orthogonal, and the selectors were independent of the computational bit. The resulting final probability is exactly
\[
 a(\phi)=p(\phi)W(\phi),\qquad
 W=R_M(2\phi-\pi/2)^2\,h(\phi)^J\,s(\phi)^\ell
\tag{1}
\]
for every angle. This is a single final bit, not a probability conditional on the filter succeeding.

All filter constants are independent of input size. To justify that one fixed \(M\) suffices, use normalized angular measure. On \(|\phi-\phi_+|\le1/(16M)\), the individual geometric phases in the selector have real part at least \(1/2\), so \(R_M^2\ge1/16\). There \(h\ge3/4\), and \(s^\ell\ge1/2\) for sufficiently large \(M\), since \(1-s\le 1/(64M^2)\) and \(\ell=2\log_2M+J\). This interval lies in \(I_+\) by increasing \(M\), and gives
\[
               A_+:=\int_{I_+} W
                     \ge (3/4)^J/(2048M).
\tag{2}
\]
In the radius-\(r\) arc \(I_-\) around \(\phi_-\), \(h\le1/4\); also the exact integral of \(R_M(2\phi-\pi/2)^2\) over the full circle is \((2M^2+1)/(3M^3)\le1/M\). Thus \(\int_{I_-} W/A_+\le2048\cdot3^{-J}<1/100\). Off \(I_+\cup I_-\), the angle \(2\phi-\pi/2\) has circle distance at least \(2r\) from zero, so the geometric sum bound gives \(R_M^2\le16/(M^4 r^4)\). Its contribution relative to \(A_+\) is at most \(32768(4/3)^J/(M^3r^4)\). Choose a fixed power of two \(M\) making this at most \(1/100\) and satisfying (2). Therefore
\[
             \int_{I_+^c} W\le A_+/50,\qquad
             A:=\int W>0.
\tag{3}
\]
The constant \(A\) is rational: all factors have Fourier coefficients in the Gaussian rationals, including the Clifford phase shift \((-{\rm i})^t\); extract the real zero coefficient of their fixed finite product.

On yes inputs (1)–(3) give \(a_0\ge (9/10)(49/50)A>3A/4\). On no inputs they give \(a_0\le(1/10+1/50)A<A/4\). The thresholds and even the absolute gap do not shrink with the computation size. No promise is made that this constant is large in practical units.

## 3. Membership and placement of the result

A circuit with \(G\) angle gates has acceptance Fourier radius at most \(G\), because amplitudes have polynomial degree at most \(G\) in \(e^{\mathrm i\phi}\). Averaging it on a power-of-two grid longer than \(G\) therefore yields exactly the zero mode. Sampling the index and then the resulting ordinary circuit output, with each local gate synthesized to sufficiently small inverse-polynomial error, estimates the mean to the fixed desired accuracy in BQP. The proof of hardness applies to PromiseBQP, hence also implies that a deterministic polynomial-time evaluator at a sufficiently small fixed **absolute** error would decide all ordinary BQP languages. It does not infer a promise-class equality from a language-class equality, or prove that a different compilation cannot have easy coefficients.

Primary threshold input: [Aharonov–Ben-Or, Fault-Tolerant Quantum Computation With Constant Error Rate](https://arxiv.org/abs/quant-ph/9906129), §§4.9, 7–9, in particular their decoding to repeated classical bits and general-noise/any-universal-alphabet threshold. Our use requires only product local coherent deviations, not their correlated-noise extension. The terminal coherent formula evaluator and the fixed asymmetric shared-angle filter are supplied above rather than assumed as consequences of threshold.

Run `python3 verify_factor_shared_angle_constant_mode.py` without `-O` for exact Fourier identities of the selector and bridge filters, exact Boolean truth-table/attenuation checks, and arithmetic checks of the constant error recursion and filter bounds. It does not independently re-prove the published threshold theorem.
