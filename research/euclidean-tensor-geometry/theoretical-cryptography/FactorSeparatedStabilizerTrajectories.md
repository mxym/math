# Learning a low-width stabilizer frame during an approximate circuit trajectory

A deterministic restricted simulation theorem for explicitly given circuits, not an algorithm for arbitrary BQP. The low-dimensional stabilizer frames are not part of the input. Both the separation condition and the cumulative leakage bound below concern the **true intermediate states**. The result is not a bound on the number of non-Clifford operations; exact stabilizer nullity can be maximal.

## Model and theorem

A signed Pauli is a Hermitian qubit Pauli with either sign. A stabilizer \(S\) is an abelian group of them without \(-I\). Write
\[
 \Pi_S=|S|^{-1}\sum_{P\in S}P,\qquad w(S)=n-\log_2|S| .
\]
Its code has dimension \(2^{w(S)}\). For a normalized density matrix define the violation amplitude \(v_\rho(P)=\sqrt{\operatorname{Tr}[(I-P)\rho/2]}\).

Input to the algorithm is an initial stabilizer frame and its explicit encoded density matrix of width at most \(k\), and a list of \(T\) stages. Each stage is a supplied Clifford followed by a trace-preserving channel whose Kraus operators are given as explicit finite Pauli sums. This includes any fixed-size channel, any supported single-Pauli rotation, and Clifford-only stages. Entries are in \(\mathbb Q(i,\sqrt2)\) with binary rational coordinates; the same argument works in any fixed effectively ordered algebraic field closed under conjugation.

Let \(\rho_t\) be the exact physical state after stage \(t\), with no inserted projections. For a rational input \(0<a\le1/4\), assume there exist **unsupplied** stabilizers \(S_t\) of width \(\le k\), \(1\le t\le T\), with
\[
 d_t^2=\operatorname{Tr}[(I-\Pi_{S_t})\rho_t],\qquad
 D^2=\sum_{t=1}^T d_t^2\le a^2/4,\qquad
 v_{\rho_t}(P)\ge2a\quad(P\notin S_t). \tag{1}
\]
At stage \(t\) define \(s_t\) as the binary rank of the commutation map from the previous group, conjugated by the supplied Clifford, into the commutation signs of all the channel's Kraus-term labels. Use the supplied frame at \(t=1\) and \(S_{t-1}\) thereafter. A channel on \(\ell\) qubits gives \(s_t\le2\ell\); a single-Pauli rotation gives \(s_t\le1\), independent of weight. An input cap on \(s_t\) can enforce a uniform resource bound on off-promise circuits.

A deterministic algorithm with bit time polynomial in the explicit input size, \(T\), and \(2^{k+\max_t s_t}\) recovers every \(S_t\) and returns a succinct encoded density \(\widehat\rho_T\) with
\[
 \tfrac12\|\rho_T-\widehat\rho_T\|_1\le D . \tag{2}
\]
It computes any specified joint computational-basis marginal of \(\widehat\rho_T\) exactly, hence a deterministic additive estimate of the true marginal within \(D\). This gives deterministic polynomial-time bounded-error decision under the promised width \(k+\max_t s_t=O(\log(\text{input size}))\). Whole computational-basis readout can be sampled with classical randomness within \(D+\epsilon\) total variation, in time polynomial additionally in \(\log(1/\epsilon)\). No relative rare-event guarantee or general efficient test of (1) is asserted.

## Stage expansion and recovery

Conjugate the current tableau by the supplied Clifford. Let \(C\) be the kernel of its commutation map to all Kraus-term labels. Every Kraus operator preserves the \(C\)-code. If the previous frame width is \(d\le k\), the \(C\)-frame has width \(r=d+s_t\). Extend signed generators of \(C\) to generators of the previous group, placing the generators of \(C\) first. In the resulting common coordinates the old encoding has \(s_t\) additional zero qubits. Rebase the old logical density by the induced Clifford, append these zeros, and apply the Kraus sums as \(r\)-qubit matrices. Call the resulting **subnormalized** density \(\sigma_t\), in either physical or encoded form as apparent.

For these frame changes, signed binary symplectic elimination synthesizes a Clifford mapping the independent signed constraints to individual \(+Z\)'s: conjugate a row to \(Z\) on a pivot, eliminate that coordinate from the other commuting rows, and recurse on the other qubits. The change between two frames of the same code induces a logical Clifford, obtained by conjugating the logical Pauli generators and dropping their frozen \(Z\)-factors while retaining signs. Thus no large physical matrix is built.

For a signed Pauli apply the **unnormalized** test
\[
 \operatorname{Tr}([(I-P)/2]\sigma_t)<a^2 . \tag{3}
\]
A Pauli anticommuting with \(C\) has zero expectation on \(\sigma_t\), so its tested weight is half the trace. None pass on the promise, as proved below. Every commuting Pauli modulo \(C\) restricts to one of the \(2\cdot4^r\) signed logical Paulis. Their evaluations give all passing cosets. Lift a row basis of the passing cosets and join it to \(C\), then project the density on both sides to its new code. This is just retaining a principal frozen-zero block in the new basis. Call the result \(\omega_t\); **do not divide by its trace** during the evolution. One may stop with failure if the returned signs are inconsistent or noncommuting, its width exceeds the cap, or its trace is zero.

For induction, purify the input and use isometric Stinespring extensions of all the stages, keeping all the environment registers in this argument. Let \(u_{t-1}\) be the exact unit vector, \(z_{t-1}\) the unnormalized vector with simulator projectors inserted, and \(V_t\) the next isometry. Let \(u_t=V_t u_{t-1}\), \(q_t=V_t z_{t-1}\); their system marginals are \(\rho_t,\sigma_t\). Suppose \(e_{t-1}:=\|u_{t-1}-z_{t-1}\|\le(\sum_{j<t}d_j^2)^{1/2}\). For any projector \(R\) on the system, \(|\|Ru_t\|-\|Rq_t\||\le e_{t-1}\). For \(P\in S_t\), the violation projector is dominated by \(I-\Pi_{S_t}\), giving tested norm at most \(d_t+e_{t-1}\le\sqrt2 D<a\). For \(P\notin S_t\), (1) gives tested norm at least \(2a-e_{t-1}\ge3a/2>a\). Here and below the identity on all purifying registers is implicit. Also \(\|q_t\|\ge1-D\ge7/8\), so a Pauli anticommuting with \(C\) indeed cannot pass. The members of \(C\) pass with zero violation and thus are in \(S_t\). This proves that the limited enumeration recovers exactly the entire unknown \(S_t\), and that the promised witness is unique.

The squared error splits orthogonally when \(z_t=\Pi_{S_t}q_t\):
\[
 \|u_t-z_t\|^2
 =\|(I-\Pi_{S_t})u_t\|^2+\|\Pi_{S_t}(u_t-q_t)\|^2
 \le d_t^2+e_{t-1}^2.
\]
Initially \(z_0=u_0\). At the end normalize once. The pure-state trace distance to \(z_T/\|z_T\|\) is the Euclidean distance from \(u_T\) to the complex line through \(z_T\), no greater than \(\|u_T-z_T\|\). Partial trace is contractive, proving (2). This is a squared leakage bound even for mixed states and irreversible channels, not a sum of leakage amplitudes.

## Readout, bit complexity, and a posteriori certification

Conjugate the measured \(m\) computational \(Z\)'s by the final frame, absorbing the requested signs, to obtain commuting signed Paulis \(P_1,\ldots,P_m\). In the expansion of \(\prod_j (I+P_j)/2\), only products with no flip of a frozen zero contribute. Their exponents form the binary kernel \(L\) of the frozen-flip map. If \(u_1,\ldots,u_b\) is a basis, let \(Q_i\) be the signed logical restriction of \(\prod_j P_j^{(u_i)_j}\). Restriction on the frozen code is a homomorphism for these commuting products, so the encoded effect is
\[
 2^{b-m}\prod_{i=1}^b (I+Q_i)/2 .
\]
This permits negative identity and vanishing probabilities. Taking its expectation and dividing by \(\operatorname{Tr}\omega_T\) gives the exact encoded probability. A sampler uses conditional ratios of such prefix probabilities, rounded to error at most \(\epsilon/n\) per step. Coupling gives at most \(\epsilon\) additional variation; continuations from impossible encoded prefixes are immaterial.

Logical density updates are linear. Per stage clear the denominators of all Kraus coefficients once (then square for the channel); elementary Clifford, projector and readout operations use common power-of-two denominators. The rational coordinate bits grow by this coefficient budget and by at most logarithmic matrix-size growth per matrix sum or product with an update operator. The number of operations is polynomial in the stated parameters. Fixed-field arithmetic and exact sign comparisons in its real subfield have polynomial bit cost. Final normalization and conditional ratios have polynomial size; their numerical comparisons can be done to the stipulated precision with exact algebraic comparison to dyadic thresholds. The square roots in the proof need not be evaluated for (3).

For an independent conservative certificate, let \(\lambda_t=\operatorname{Tr}(\sigma_t)-\operatorname{Tr}(\omega_t)\) be the actually discarded weight. Arbitrary legal chosen projectors give \(e_T\le\sum_t\sqrt{\lambda_t}\) by the triangle inequality applied between \(u_t,q_t,z_t\). A small computed bound therefore certifies the final output even without checking (1), provided the final trace is positive. This is a separate, generally weaker bound. The squared estimate (2) uses exact-state leakage, not observed losses.

## A family beyond exact low nullity and few non-Clifford gates

An exact code state with logical product \(((12|0\rangle+5|1\rangle)/13)^{\otimes k}\) has violation amplitude at least \(\sqrt{49/338}\) for each Pauli outside its signed code group. An anticommuting Pauli has expectation zero; a commuting Pauli outside the group either has the wrong frozen sign or a nonidentity logical restriction, whose absolute expectation is at most \(120/169\). Clifford transport preserves the gap.

Perturb each of the \(n-k\) frozen zeros once by the real rotation with entries \(c=(M^2-1)/(M^2+1)\), \(s=2M/(M^2+1)\), \(M>2\) integer, and insert arbitrarily many explicitly supplied Clifford stages after these rotations. The ideal trajectory omits the small rotations, then transports its witness. The true pure-state vector lies within \(4n/M\) of that ideal throughout, by telescoping operator-norm differences. Each leakage is bounded by the square of this distance; each outside violation amplitude is at least \(\sqrt{49/338}-4n/M\). Taking \(a=1/8\) and \(M\ge128 n(T+1)\) suffices for (1). The same construction allows Clifford transport between small pulses if their Pauli axes are conjugated correspondingly.

After the small rotations on all frozen qubits before further Clifford transport, each physical one-qubit factor is a non-Pauli eigenstate. Product Pauli expectations have modulus one only if each factor does, so the resulting exact stabilizer nullity is \(n\), unchanged by subsequent Clifford transport. This family can have \(k=O(\log n)\) and \(n-k\) non-Clifford operations while admitting the approximate encoding. An arbitrary polynomial number of sufficiently small, noncommuting Pauli pulses can also be included by choosing their summed operator perturbation small relative to the same leakage budget. These examples illustrate the parameter, not a hardness claim.

## Sharpness for this projection algorithm

The coefficient \(1\) in (2) is attained by this algorithm already with two qubits and two unitary stages. Use one frozen flag and one logical qubit \(\phi=(12|0\rangle+5|1\rangle)/13\), with a rational orthogonal unit vector \(\eta\). Keep the code with the flag zero at both stages. First rotate \(\phi|0\rangle\) toward \(\eta|1\rangle\), by rational sine \(0<s\le1/16\) and positive rational cosine \(c\), fixing the orthogonal complement of their span. Next swap \(\eta|1\rangle\) with \(\eta|0\rangle\), fixing the orthogonal complement. Both are rational two-qubit gates and hence have explicit fixed-size Pauli decompositions. Throughout, the true vector is within \(\sqrt2s\) of \(\phi|0\rangle\), so the Pauli separation in (1) holds with \(a=1/8\) by the preceding gap bound. The exact squared leakages are \(s^2,0\). The simulator produces normalized \(\phi|0\rangle\), while the true final vector is \((c\phi+s\eta)|0\rangle\), at trace distance exactly \(s=D\). This is tightness of the constructed error guarantee, not a lower bound for all algorithms.

## Related work and limits

- [Aaronson–Gottesman, *Improved Simulation of Stabilizer Circuits*](https://arxiv.org/abs/quant-ph/0406196): exact tableau algorithms and classical simulation with limited nonstabilizer operations.
- [Liu–Clark, *Classical simulability of Clifford+T circuits with Clifford-augmented matrix product states*](https://arxiv.org/abs/2412.17209): a related moving Clifford frame, exact stabilizer nullity, and Clifford disentangling for doped circuits.
- [Grewal, Iyer, Kretschmer, and Liang, *Efficient Learning of Quantum States Prepared With Few Non-Clifford Gates*](https://arxiv.org/abs/2305.13409): learning states of large stabilizer dimension from quantum copies; there are no quantum copies or queries in the algorithm here.
- [Gu, Oliviero, and Leone, *Magic-Induced Computational Separation in Entanglement Theory*](https://arxiv.org/abs/2403.19610): exact and approximate stabilizer nullity in a different computational setting.

The scope here is the approximate **unsupplied-frame trajectory** criterion (1), including channel noise, exact recovery of reduced frame data, and squared cumulative leakage. It does not show that small approximate nullity alone suffices without separation, or that general BQP circuits obey a low-width promise. In particular it neither separates nor identifies standard P and BQP.
