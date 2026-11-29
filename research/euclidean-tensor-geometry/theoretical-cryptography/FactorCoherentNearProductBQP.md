# Constant-gap single-shot computation along almost-product pure trajectories

A per-stage low-entanglement promise is weaker than a cumulative Schmidt-tail promise. We give a coherent compilation with a single final one-qubit constant-gap decision, even though **every primitive gate boundary** stays inverse-polynomially close to a fully product state. It does not use postselection or repeated preparations to measure a rare event.

The comparison to [Van den Nest's universal computation with little entanglement](https://arxiv.org/abs/1204.3107) is specific: that work's Observation 1 uses a weak branch with output probability \(\epsilon p\), then repeats the circuit to estimate this small probability. Here a coherent vacuum phase accumulates to a constant readout gap in one circuit. The standard commutator product formula itself is not new.

## Statement and input model

For any ordinary BQP computation \(U\) on \(|0^n\rangle\) with acceptance probability \(p\), and any positive rational \(\delta\) with polynomially bounded reciprocal, uniformly compile a polynomial-size circuit with the following properties:
- it starts with all qubits zero and uses a fixed finite gate set of arity at most three;
- it uses neither intermediate measurements nor postselection, and its single final computational-basis output bit has probability of one at least \(2/3\) if \(p\ge2/3\), and at most \(1/3\) if \(p\le1/3\);
- at every primitive gate boundary the true pure joint state is within trace distance \(\delta\) of some fully product state. Only the readout qubit and, during local compilation words, one flag qubit need noncomputational one-qubit factors in that product. The work register and scratch coordinates can be fixed to computational strings determined by the gate prefix on the ideal branch.

In particular constant-gap decision remains PromiseBQP-complete even with this pointwise promise, or with the weaker promise of inverse-polynomial proximity at all stages to a width-two stabilizer code. The witnesses need not be part of the input. Membership is ordinary quantum circuit execution. This is an unrelativized circuit reduction, not a statement about the general equality of P and BQP.

## 1. Two weak couplings with a shared vacuum

Let \(\Pi_{\rm acc}\) be the source's acceptance projector and write
\[
 W=iU^\dagger(2\Pi_{\rm acc}-I)U,\qquad
 z=\operatorname{Im}\langle0^n|W|0^n\rangle=2p-1 .
\]
Use a flag \(F\) and take \(|a\rangle=|0_F,0^n\rangle\), \(|b\rangle=|1_F,0^n\rangle\), \(|c\rangle=|1_F\rangle W|0^n\rangle\), omitting scratch for now. There are two Hermitian couplings
\[
 A=|a\rangle\!\langle b|+|b\rangle\!\langle a|,\qquad
 B=|a\rangle\!\langle c|+|c\rangle\!\langle a| .
\]
They each have norm one. The vacuum is an **exact** eigenvector of their commutator:
\[
 [A,B]|a\rangle=(\langle b|c\rangle-\langle c|b\rangle)|a\rangle
                =2iz\,|a\rangle.                             \tag{1}
\]
No assumption is made on the other components of \(W|0^n\rangle\). Both couplings are applied conditional on a separate readout qubit \(O=1\), initialized to \(|+\rangle\). The \(O=0\) arm is a coherent reference.

For \(0<\theta\le1/100\), define one cycle on the \(O=1\) arm by the group commutator
\[
 Q_\theta=e^{i\theta A}e^{i\theta B}e^{-i\theta A}e^{-i\theta B}.
\]
The chosen gate order is rightmost first. Expansion through degree two gives
\[
 \left\|Q_\theta-e^{-\theta^2[A,B]}\right\|\le32\theta^3.       \tag{2}
\]
Indeed the linear coefficients vanish and the quadratic coefficient is \(-[A,B]\). The product-series tail from degree three is bounded by \((4\theta)^3e^{4\theta}/6\); the exponential's tail after the \(\theta^2\) term is bounded by \(2\theta^4e^{2\theta^2}\). Both maps being unitary, \(j\) repetitions differ by at most \(32j\theta^3\).

Choose the integer \(M=\max(10^4,\lceil100/\delta\rceil)\), put \(t=1/M\) and \(\theta=2\arctan t\), and take
\[
 L=\lfloor 3M^2/16\rfloor .
\]
The elementary arctangent bounds \(t-t^3/3\le\arctan t\le t\) give
\(3/4-5t^2\le L\theta^2\le3/4\). For each \(j\le L\), (1)–(2) put the actual macro-boundary state within Euclidean distance \(48t\) of
\[
 2^{-1/2}\bigl(|0\rangle+e^{-2ij\theta^2z}|1\rangle\bigr)_O
          |0_F,0^n\rangle .
 \tag{3}
\]
Here \(32j\theta^3\le24\theta\le48t\). Scratch restored at boundaries is also zero. The phase in (3) is an analysis of the state, not an input to the compiler.

At the end the probability of the \(-1\) outcome of \(Y_O\) in the comparison state is
\((1+\sin(2L\theta^2 z))/2\). We have \(|2L\theta^2 z|\le1.5<\pi/2\), and on the source promise its magnitude is at least \((2/3)(3/4-5t^2)>0.49\). Monotonicity of sine on this interval and \(\sin 0.49\ge 0.49-0.49^3/6>0.47\) give ideal probabilities at least \(0.735\) and at most \(0.265\). The approximation and compilation errors below total less than \(0.006\), leaving the desired \(2/3\) versus \(1/3\). A final \(S^\dagger\) then \(H\) on \(O\) maps \(Y\) measurement to \(Z\) measurement; outcome one is the designated acceptance outcome.

## 2. Primitive near-product checkpoints and a fixed finite set

The rotation \(e^{\pm i\theta A}\), controlled by \(O\), flips \(F\) by a small \(X\)-rotation only if the work register is all zero. Reversibly compute the all-zero work predicate into a scratch bit \(J\) with \(X\) and Toffoli gates, apply a doubly controlled small rotation on \(F\) from \(O,J\), and uncompute. The predicate computation is **independent of the readout and flag**. It maps the ideal work vacuum to deterministic scratch bits, so all its prefixes preserve the product form of the reference state, even with a superposed \(O\).

Let \(V\) apply \(W\) controlled by \(F\). Then \(B=V A V^\dagger\), so the conditional small rotations for \(B\) are implemented by conjugating the corresponding controlled \(A\)-rotation with \(V\). These conjugations themselves do not require an extra outer control: on the \(O=0\) arm the central operation is identity and they cancel. The full \(V\) and its inverse are listed as gates, namely controlled source gates, a conditional \(i\) phase, and the controlled output reflection. For a source gate set \(H,T,\mathrm{CNOT}\), use controlled-\(H\), controlled-\(T\), Toffoli, controlled-\(Z\), and the necessary fixed one-qubit gates. Each has at most three incident qubits; each gated action on work is identity on the ideal \(F=0\) operand. There is no invocation of a large unlisted black-box unitary.

It remains to avoid using a different primitive for every value of \(\theta\). The doubly controlled \(X_F\)-rotation is
\[
 \exp(i\theta X_F |1\rangle\!\langle1|_O|1\rangle\!\langle1|_J)
 =
 \prod_{u,v=0}^1
 \exp\!\left(i\frac{\theta}{4}(-1)^{u+v}X_F Z_O^u Z_J^v\right),
 \tag{4}
\]
since the four generators commute. Each factor of (4) is a one-qubit \(X_F\)-rotation conjugated by fixed controlled-\(Z\)'s between \(F\) and the indicated controls. Those controlled-\(Z\)'s preserve the \(F=0\) product operand regardless of the readout phase. Approximate each small **unconditional one-qubit** rotation by an \(H,T\) word (including inverses) to operator error at most \(t/(16L)\), up to a harmless global phase, using the constructive [Solovay–Kitaev algorithm](https://arxiv.org/abs/quant-ph/0505030). The angle, or its sine and cosine, is computable to this accuracy in polynomial bit time from the integer \(M\). The number of word gates is polynomial in \(\log(1/t)\). There are at most \(16L\) such words, so their total error at completed-word boundaries is at most \(t\).

For a checkpoint within one weak cycle but **not inside** a single-qubit word, compare to the preceding ideal product (3), propagated with all small single-qubit rotations of that cycle replaced by identity. Every remaining primitive preserves productness of this comparison: scratch gates run on a basis string, and all controlled work actions and controlled-\(Z\)'s see \(F=0\). The completed small rotations differ from identity in total operator norm cost at most \(4\theta\le8t\) over a cycle. Thus the true state at any such boundary is within \(48t+8t+t=57t\) of a product reference. For a prefix **inside** an \(H,T\) word, propagate the previous product reference by that same prefix on \(F\). It remains product and unitary isometry preserves its distance to the true state. This last observation is necessary: the individual gates of a word implementing a small net rotation are not themselves assumed small.

At closed cycle boundaries the total error is at most \(49t\) against (3), after including completed compilation words. The final local readout rotation is itself product-preserving. The Euclidean bounds imply the asserted trace bounds, and \(57t<\delta\) by construction. The circuit has \(O(M^2)\) cycles, each of polynomial length in the source circuit, work size, and \(\log M\), and is produced uniformly. The required classical description uses a fixed gate alphabet, not \(\theta\)-dependent physical primitives.

## 3. Why the accumulated resource cannot be dropped

At every point a product test bounds every individual rank-one Schmidt tail by \(\delta\), but nothing here bounds the **sum of their squares over all gates and cuts**. The number of weak cycles itself grows quadratically in \(1/\delta\). The theorem does not contradict the [cumulative tree-cut simulation](FactorTreeSchmidtTailProjection.md) or the [cumulative stabilizer-code simulation](FactorConstantLeakageStabilizerTrajectories.md).

A precise separate exposure bound holds at the query level of any such protected-branch construction. Consider two circuits with the same starting state, differing only in query unitaries that agree outside projectors \(P_j\) and preserve each \(P_j\) and its complement. Let \(p_{\nu,j}\) be the norm squared on \(P_j\) just before query \(j\) on computation \(\nu\in\{0,1\}\). Their evolving inner product changes at that query by at most
\[
 2\sqrt{p_{0,j}p_{1,j}}\le p_{0,j}+p_{1,j},
\]
because \(U_{0,j}^\dagger U_{1,j}-I\) is supported on both sides by \(P_j\) and has norm at most two. If final event probabilities differ by \(g>0\), then the final pure overlap has modulus at most \(\sqrt{1-g^2}\). Thus the two tracks spend combined exposure at least \(1-\sqrt{1-g^2}\). In particular queries reached with rare-arm norm \(O(\delta)\) require \(\Omega(\delta^{-2})\) repetitions for constant separation in this common-support model. The implemented \(V,V^\dagger\) blocks have that rare-arm bound and occur \(O(\delta^{-2})\) times at fixed precision setting. This overlap inequality does not identify exposure with entanglement, or prove a lower bound for arbitrary classical or quantum algorithms.

[Childs–Wiebe](https://arxiv.org/abs/1211.4945) develop general commutator product formulas. The point here is the shared-vacuum commutator eigenline encoding the source acceptance, its **one-shot constant-gap** readout, and preservation of the near-product property at every compiled primitive. The claim is not the first weak-entanglement universality result and does not settle P versus BQP.
