# Binding the input in a classical consistency proof of a quantum gap

**Independent certificate test.** Work directly with arbitrary explicit circuits and their usual one-bit constant gap. One possible certificate is to verify a network of circuit-contraction identities, replacing hard words by executable easy terminal tests. This note isolates a necessary distinction: tests that all remain valid under changing the input density matrix do not themselves authenticate the input. After a standard random Clifford terminal frame, even all small reduced density matrices cannot do that authentication at polynomial accuracy. This is a failure of a specified certificate method, not a no-go theorem for classical verification or P versus BQP. A targeted nonlocal check does work against the same globally consistent substitution, and we state precisely which remaining binding property it needs.

See [Aharonov and Green](https://arxiv.org/abs/1710.09078) for a quantum-inspired sum-check-type protocol and its different per-round error-contraction issue. See [Mahadev](https://doi.org/10.1137/20M1371828) for classical verification under computational soundness. The theorem below is not an analysis of those protocols' soundness assumptions.

## 1. A cheating transcript with one fixed physical state

Let `C` be an arbitrary explicit n-qubit circuit with designated output bit, and `P` the corresponding accept projector. The intended source probability is
~~~text
p = tr(P C rho0 C^*),     rho0=|0^n><0^n|.
~~~
Suppose the classical proof mechanism checks the claimed p by chaining **input-agnostic consistency identities** on response functions of a boundary state: for every fixed density matrix `rho`, responses computed correctly with that same rho satisfy all these checks if the initial claim is `tr(P C rho C^*)`. It may adaptively construct circuit words from the whole input table and from earlier responses, and it may verify many entries or inequalities at each step. Our condition is the stated invariance of those checks; checking a gate-table equality alone often has this invariance, but it is not required of general protocols. It permits constraints of positivity, trace one, purity if desired, and agreement among different responses to the same physical experiment provided they hold for real responses from any pure state.

Assume the only checks in this mechanism that use the specifically intended input rho0 are terminal comparisons of small reduced states. Specifically, in each terminal experiment the entire input register has been mapped by a uniform random Clifford W, so the ideal terminal response is a specified marginal or observable on at most k qubits of `W rho0 W^*`. The verifier may choose the tested subset and its local effects after seeing W. For several occasions we require the marginal frame law for each occasion under the proposed substitution to be uniform, or each fresh frame can simply be sampled independently conditional on the previous transcript. If the transform is not such a frame, or the verifier has other input-specific checks, the theorem as stated does not apply.

On any NO source, set the purported common input to
~~~text
sigma = C^* |1_f 0_rest><1_f 0_rest| C .
~~~
It is a normalized pure state produced by the finite original table and its inverse, from a fixed basis preparation. Its actual source probability is one, irrespective of the true p. Return all response values exactly as computed with this *single* sigma, including the source claim. All input-agnostic tests then pass identically. There is no inconsistency between branches, no inter-round choice of a new boundary, and no arbitrary indefinite error matrix. The same construction with `C^*|0^n>` substitutes zero for a true YES if the verifier is testing that claim. The construction works for the original PromiseBQP gate-table problem and changes no gate or measurement of C. In particular it keeps arbitrary source width and feedback implementable as part of its explicit unitary circuit. It suffices to give the exact responses for soundness against an unbounded prover; a prover estimating bounded physical responses also has an explicit quantum preparation of sigma.

## 2. Quantitative failure of small terminal comparisons

Put `D=2^n` and let `Delta=sigma-rho0`. It is traceless Hermitian and `tr(Delta^2)<=2`. Use the Hermitian Pauli basis with squared Hilbert-Schmidt norm D for each element. For any fixed nonidentity Pauli S,
~~~text
E_W |tr(S W Delta W^*)|^2 = D tr(Delta^2)/(D^2-1).
~~~
Indeed a uniform Clifford conjugates S to a uniform nonidentity Pauli up to a sign, and the sum of squared Pauli coefficients is `D tr(Delta^2)`, with the identity coefficient zero. Efficient finite uniform Clifford sampling is available, e.g. [König and Smolin](https://arxiv.org/abs/1406.2170); the concentration calculation needs only this Pauli-image property. Classical computation of the true Clifford marginal is by the stabilizer representation (each requested Pauli expectation is 0 or a computable sign).

For a fixed subset A of k qubits the Pauli coefficients of the reduced difference are those of the globally supported Paulis `S_A tensor I`. Orthogonality and `||M||_1^2<=2^k||M||_2^2` give the sharper fixed-subset estimate
~~~text
E_W ||tr_{not A}(W Delta W^*)||_1^2
   <= (4^k-1) D tr(Delta^2)/(D^2-1).
~~~
One can allow **adaptive choice among all k-qubit subsets**. Partial trace contracts the trace norm of Hermitian differences, so a bad smaller subset would also occur inside some bad k-subset. Apply Markov's inequality to each exact-size subset and union bound:
~~~text
Pr_W(max_{|A|<=k} ||tr_{not A}(W Delta W^*)||_1 > tau)
 <= binom(n,k) * (4^k-1) * D tr(Delta^2) / ((D^2-1) tau^2).
~~~
This applies to the choice of any local measurement or arbitrary subset made after seeing both W and the transcript. Any effect supported on that subset has expectation discrepancy at most tau. With at most B terminal frames multiply the failure probability by B under the stated marginal-law condition. For instance k=O(log n), B polynomial in n and tau inverse polynomial in n yield exponentially small failure (indeed one can take `tau=2^(-n/4)` there). More generally the bound makes the actual dependence on source width, source bit length (via B and tau), and measured subset size explicit. It does not claim a barrier when the source itself has logarithmic width and is directly simulable.

Consequently a protocol in this model, whose input-specific comparisons tolerate additive error tau, can accept the false full-gap claim with probability close to one on NO instances even if its other identities are checked **exactly**. Demanding simultaneously correct-looking small marginals, or positivity of the available states, does not suffice. This is not merely error amplification in a local update: all inaccurate terminal answers come from one wrong, physically preparable source input. The terminal frame would of course preserve trace distance on the whole register; what fails is the allowed observation.

## 3. An aligned check and what it actually requires

If the responses could be bound to one physical boundary sigma throughout an otherwise general verification, there is a different terminal check that authenticates that boundary at polynomial precision. Suppose the discrepancy in the claimed source probability, from using sigma instead of rho0, is at least gamma. Then
~~~text
gamma <= (1/2)||sigma-rho0||_1 <= sqrt(1-<0|sigma|0>).
~~~
The first inequality uses the actual source effect. For the second, decompose sigma into pure states, use the two-dimensional pure-state trace-distance formula for each, then concavity of the square root.

Let `T_u=W Z^u W^*` for a uniform binary string u. The verifier knows this signed Pauli by Clifford conjugation; its correct expectation in the terminal state from rho0 is +1. The mean of its expectations from the *same* sigma is `<0|sigma|0>`, since the average of Z^u is exactly the zero-state projector. Thus the mean deficit is at least gamma squared, each deficit lies in [0,2], and at least a gamma-squared/4 fraction of choices have deficit at least gamma-squared/2. These are source-input-aligned probes, typically not small-support checks after scrambling. An efficiently preparing prover can estimate each by an ordinary Pauli measurement to additive accuracy below the test margin. This does not require estimating an exponentially small amplitude.

There is also a deterministic set of n probes under the same binding hypothesis. Use `W Z_i W^*` for each original generator. The commuting projectors `(I+Z_i)/2` obey the ordinary union bound for their joint computational-basis law, so
~~~text
1-<0|sigma|0> <= (1/2) sum_i [1-tr(Z_i sigma)] .
~~~
At least one generator has deficit at least `2 gamma^2/n`. Exact signed Pauli labels are polynomial-size strings, and one can set all comparison tolerances inverse-polynomial at constant gamma. This also explains why choosing a *generic* extensive Pauli is not a substitute: the detectable family is the transported input stabilizer family, not simply high weight.

These checks are sufficient against any **single common normalized physical state** behind the whole collection of responses, and the random-frame attack shows why replacing them by small-marginal comparisons is unsafe. They do **not** give a way to enforce that common-state condition for an untrusted prover. Merely adding independent questions for these Pauli expectations would let a cheating transcript answer with rho0 on those questions and with sigma on the claimed hard response. A substantive target for a new classical certificate is a polynomial-time, inverse-polynomial-precision consistency mechanism tying the original acceptance report and these unannounced aligned probes to one positive density matrix on the source input. Such a binding mechanism plus the aligned checks would preserve the original promise gap; finding or checking responses deterministically without a quantum prover is an additional requirement for P versus BQP. We prove neither of those remaining steps. The scope is information-theoretic and unrelativized on explicit source words, not a result about every interactive proof.

[Exact small checks](verify_boundary_binding_certificate.py) test the Pauli variance identity, wrong-pure-input substitution on real gate words, and aligned-generator deficit and support bounds. The arbitrary-size statement is analytic.
