# Bounded-multiplicity multivariate zero modes: small-grid simulation and constant-size universal gadgets

This theorem concerns the constant Fourier coefficient after **independently averaging each parameter**, but the parameter may be reused a bounded number of times within the circuit. It distinguishes the number of occurrences from the cost of evaluating their resulting aggregate. The hard direction uses only a static circuit, one final output bit, and a fixed absolute additive gap; there is no postselection or run-time classical angle control. It does not separate P and BQP.

## Statement

Use a circuit of fixed Clifford gates and one-qubit diagonal gates
\[
                       T_{\theta_j}=\operatorname{diag}(1,e^{\mathrm i\theta_j})
\]
whose angle labels \(j\) can repeat. Inputs are computational-basis states and there is a single final computational output bit. Write \(p_{\mathbf0}\) for the constant Fourier coefficient of its acceptance probability, equivalently the mean over independent uniform \(\theta_j\).

1. If each parameter occurs at most **three** times, estimating \(p_{\mathbf0}\) to inverse-polynomial additive error is in BPP. If it occurs at most once, \(p_{\mathbf0}\) is exactly computable in deterministic polynomial time.
2. There is an absolute constant \(L\) such that, even when each independent parameter occurs **at most \(L\)** times, deciding \(p_{\mathbf0}\ge2/3\) versus \(p_{\mathbf0}\le1/3\) is PromiseBQP-complete under uniform polynomial-time reductions.

The proof does not identify the first hard multiplicity; the \(L\) constructed here is very large. In particular no hardness is asserted just from failing the four-point Clifford grid at multiplicity four.

## 1. Small occurrence limits

With \(G_j\) occurrences of parameter \(j\), each amplitude has degree at most \(G_j\) in \(z_j=e^{\mathrm i\theta_j}\), and the acceptance probability has \(j\)-frequency radius at most \(G_j\). The power-of-two product quadrature with grid size \(K>\max_j G_j\) is exact for the zero mode. At \(G_j\le3\) take \(K=4\): every parameter gate becomes a Clifford \(S^k\) at these grid points. Sampling the independent grid indices and using exact Clifford tableau simulation gives the additive BPP estimator. More generally for fixed \(L\), the same grid sampling with ordinary quantum gate synthesis gives the membership direction in PromiseBQP.

When \(G_j\le1\), averaging one \(T_{\theta_j}\) channel exactly dephases in the computational basis, \(\rho\mapsto(\rho+Z\rho Z)/2\). Propagate the final measured Pauli backwards: fixed Clifford gates preserve its being a Pauli, and each dephasing preserves or annihilates it according to whether it commutes or anticommutes with the relevant \(Z\). The resulting expectation on the computational-basis input is exact. This argument does not apply when a single parameter is reused nontrivially.

## 2. An independently averaged constant-size phase block

We show that, for any fixed accuracy \(\eta>0\), a fixed finite static block can simulate the \(T=T_{\pi/4}\) channel to diamond error at most \(\eta\) **after averaging only the block's own one uniform phase**. Its work wires are fresh and may remain untouched after the block. All constants below depend on \(\eta\), not on the source circuit.

For construction convenience start with
\[
                       D_\phi=\exp(\mathrm i\phi|111\rangle\langle111|).
\]
Pinning two of its inputs to one gives \(T_\phi\); pinning one gives a controlled \(T_\phi\). We will convert every use back to the one-qubit alphabet at the end.

### A calibration table prepared before the circuit runs

Let \(\zeta=e^{\mathrm i\pi/4}\). Fix small error bounds \(q_b,q_c,q\), with \(q\le1/16\), and a phase error \(\delta>0\). There are fixed integers \(Q_0,Q\), with \(Q\) much larger than \(Q_0\), such that for all but a measure-\(q_b\) subset of angles, some \(1\le m\le Q\) satisfies
\[
                         |e^{\mathrm i m\phi}-\zeta|\le\delta/2 .
\tag{1}
\]
Indeed Dirichlet approximation to \(\alpha=\phi/(2\pi)\bmod1\) gives reduced \(a/q'\) with \(1\le q'\le Q\) and distance at most \(1/(q'Q)\). Denominators \(q'<Q_0\) cover total normalized measure at most \(2Q_0/Q\). Otherwise the residue set of \(ma/q'\), \(0\le m<q'\), is the whole rational grid of spacing \(1/q'\). With \(Q_0\) large enough, a nonzero \(m\) lies within \(1/(2q')\) of \(1/8\). The resulting angle error is at most \(2\pi(1/(2Q_0)+1/Q)\). Choose \(Q_0\) and then \(Q\) to make this at most \(\delta/2\) and \(2Q_0/Q\le q_b\).

Prepare \(R\) copies each of the fixed \(X\)- and \(Y\)-basis observations of \((|0\rangle+e^{\mathrm i\phi}|1\rangle)/\sqrt2\), by rotating the measurement bases to computational basis, **without measuring**. Their raw bit string \(x\) will be used as unchanged controls. Its computational-basis distribution is a product of those observations. Given any possible \(x\), let \(v(x)\) be the complex estimate from the two signed averages and choose \(m(x)\in[1,Q]\) minimizing \(|v(x)^m-\zeta|^2\), breaking ties deterministically. This finite table is computed *offline*, with rational arithmetic and \(\sqrt2\) in comparisons; no means are calculated or branches selected by outside control during a run. The table size is a constant for fixed \(\eta\).

For actual input angle \(\phi\), setting \(h=\delta/(16Q)\) and taking \(R\ge 2/(q_c h^2)\), Chebyshev and a union bound give both average errors at most \(h\) with probability at least \(1-q_c\). Then \(|v-e^{\mathrm i\phi}|\le2h\), and for \(1\le m\le Q\) telescoping the powers bounds
\[
                |v^m-e^{\mathrm i m\phi}|\le
                     2hm(1+2h)^{m-1}\le\delta/4
\]
for small \(\delta\). Thus wherever (1) holds, the table's selected \(m(x)\) gives distance at most \(\delta\) to \(\zeta\) except with probability \(q_c\).

### An exact no-false-positive detector, with robust acceptance of the matching pattern

For each possible raw string \(x\), build a separate predicate on all raw calibration bits that should be one only when they equal \(x\). The count of predicates is finite and fixed. Build this predicate as a Boolean conjunction of literals. In **this branch**, use approximate Toffoli gates
\[
                  H_{\rm target}D_\phi^{\,4m(x)}H_{\rm target}
\]
into fresh outputs, with all controls unchanged. For any angle an AND into a zero output gives exactly zero whenever either computational control is zero. If \(|e^{\mathrm i m(x)\phi}-\zeta|\le\delta\), these gates are within \(4\delta\) in operator norm of Toffoli, since \(\zeta^4=-1\). An OR of at most three children can be implemented by a fixed truth-table circuit, applying controlled NOTs for those satisfying raw patterns, negating and restoring zero literals as needed, and using a fresh short AND ladder for an extra control. If all its inputs are zero then every satisfying pattern has a false positive literal, and the OR output is **exactly zero at every angle**. When the multiplied angle is within the stated tolerance it has at most \(e_*\) error on any computational input, for any fixed \(e_*>0\) by choosing \(\delta\) sufficiently small. Use the same bound for a single AND gate.

For a long conjunction, use the following one-sided recursive evaluator rather than a single fragile AND ladder. For a binary conjunction node, build three independent copies of the attempt that evaluates both children recursively and ANDs their two resulting outputs. OR the three attempts into a fresh flag. Copies share only the immutable original bit string, so their conditional distributions factor, and all child controls are retained when applying later truth-table gates. A false child is **exactly** zero in every attempt by induction, so a false conjunction never produces a flag at any angle. When the conjunction is true and the multiplied angle is good, if the child error is at most \(q\), all three attempts fail with probability at most \((2q+e_*)^3\). The final OR adds at most \(e_*\). Choose \(e_*\le q/4\), so
\[
                          (2q+e_*)^3+e_*\le q \qquad (q\le1/16).
\tag{2}
\]
Leaves are exact (a copied literal on a new wire by Clifford gates). All of this is static; there is no probabilistic retry or measurement. In particular the required accuracy of the multiplied angle does not decrease with the number of calibration bits.

Given any actual raw string, the flags of all mismatching predicates are exactly zero for **every** angle. On the matching predicate's flag, apply \(T_{m(x)\phi}\) to the data conditioned on that flag, by \(m(x)\) controlled \(T_\phi\)'s. Do this for every possible pattern in the predetermined circuit. The original raw string and terminal flags are never erased or changed by these controlled phase gates. After ignoring all work outputs the data channel is a convex mixture of the diagonal target phases \(T_{m(x)\phi}\) and identity, with weights independent of the input data. To see this, condition on the original computational raw string and then on the unchanged terminal flags; the corresponding work branches are orthogonal. If the angle and calibration are good, the matching flag applies an operator within \(\delta\) of \(T\) with probability at least \(1-q\) by (2). Bad events off the exceptional angles and on them have total probability at most \(q_b+q_c+q\) in the uniform average. The average channel is therefore at diamond distance at most \(2\delta+2(q_b+q_c+q)\) from \(T\), using the unitary operator-norm difference and the trivial channel bound two on arbitrary failures. Choose all the fixed tolerances small enough to make this at most \(\eta\). An \(X\)-conjugated version approximates \(T^\dagger\) as a channel.

Although large, every table, formula and gate repetition for this block has a size bounded by one constant: \(Q_0,Q,R,\delta\) have been chosen only for the fixed channel tolerance. There is no dependence on the surrounding computation or its number of \(T\)'s.

## 3. From the averaged block to a static BQP reduction

Use the general-noise Aharonov–Ben-Or threshold construction as in the [shared-angle constant-mode result](FactorSharedAngleConstantMode.md), with fixed Clifford+\(T\) physical alphabet, no intermediate measurements, and a recursive majority of terminal basis bits. The source BQP success is first amplified to \(99/100\). Replace **each** physical \(T\) or \(T^\dagger\) by a fresh copy of the corresponding finite block from §2, and give that copy its own independent parameter. All its work wires can be initialized from the start and left unused afterward. Averages over these parameters are independent and commute with composition by linearity of channels. After averaging, each replacement is a local channel within the prescribed fixed \(\eta\) of the ideal gate. Choose \(\eta\) below the general-noise threshold. Exactly the local-product model of the threshold theorem applies; no adaptive calibration across gates is used. With the specified terminal classical decoding the averaged computation thus has error at most \(2/100\).

To remain in the one-bit, entirely unitary model, append the robust coherent Boolean-formula decoder of the linked result using fixed Clifford gates and further fresh phase blocks for physical \(T\) gates. The decoder's fixed fan-in truth tables can use Clifford+\(T\) Toffoli decompositions which preserve the computational controls **even with the averaged phase channels**. For example build CCZ by diagonal signed parity phases using
\[
        4xyz=x+y+z-(x\oplus y)-(x\oplus z)-(y\oplus z)+(x\oplus y\oplus z)
\]
for bits \(x,y,z\), and surround its target by Hadamards for Toffoli. Each parity is computed and uncomputed using exact CNOT, and each phase gadget is a mixture only of diagonal unitaries on its target bit, so the control bits are unchanged. A fixed-size truth table is consequently within \(O(\eta)\) of its correct operation and block-diagonal in those controls. The decoder constructs three independent copies of each child formula, uses an approximate majority, and then the parent gate into a new target. As shown in the linked proof, choosing \(\eta\) small enough gives uniform error at most \(1/32\) for this procedure on every terminal computational assignment, including when applied coherently before tracing the unchanged inputs. Its overhead is polynomial because the recursive-majority formula has logarithmic depth. In the averaged computation the final bit is now correct with probability greater than \(9/10\).

All angle primitives used so far were \(D_\phi\). Convert to the specified single-qubit \(T_\theta\) alphabet: the projector is the signed sum of eight Pauli parities divided by eight; set \(\phi=4\theta\) and use the seven nonconstant terms as signed \(Z\) rotations of angle \(\theta/2\), equal to \(T_\theta^{\pm1}\) up to global phase and Clifford parity conjugation. A negative sign can be implemented by \(X\)-conjugating \(T_\theta\). This rescaling of each parameter independently preserves the zero Fourier coefficient. Each block was finite and fixed, so after conversion the occurrences of each parameter are still bounded by one absolute integer \(L\). This yields the claimed fixed gap and polynomial-size reduction to multivariate \(p_{\mathbf0}\); the actual circuit has no mid-circuit measurement or classical feed-forward.

## References and replay

* [Aharonov and Ben-Or](https://arxiv.org/abs/quant-ph/9906129), §§4.9 and 7–9, supply the fixed-schedule general local noise threshold with recursive output decoding; the independent averaging here only needs local product channels. The immutable-control decoder and one-sided angle-table gadget are proved above.
* [Aaronson and Gottesman](https://arxiv.org/abs/quant-ph/0406196) underlie the small-grid Clifford simulation. The membership argument is product Fourier quadrature, not a classical simulation of the large-\(L\) gadgets.

Run `python3 verify_factor_bounded_angle_zero_modes.py` in ordinary mode for exact matrix/parity, one-sided-detector gate, calibration arithmetic, and root-of-unity test identities. No finite tests purport to re-prove the published threshold theorem.
