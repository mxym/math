# Deterministic physical verification of low-degree quantum state histories

**Result.** Explicit low-degree decoded coordinate charts give a deterministic classical verifier for a sequence of candidate states along a local quantum circuit. The verifier checks the actual norm of each adjacent propagation error, up to irrelevant global phases, and returns a certified interval for the output bias. A pairwise overlap can always be computed from the smaller parameter domain, so different support scales do not incur an exponential factor. No construction of successful polynomial-size histories for arbitrary BQP circuits is proved.

## 1. Coordinate charts with an exact physical scale

Fix an \(n\)-qubit computational basis. A chart has a parameter \(\eta\in\mathbb F_2^q\), an encoder \(T(\eta)\in\mathbb F_2^n\), a decoder \(D(x)\in\mathbb F_2^q\), validation equations \(F(\eta)=0\), and a phase \(\zeta_8^{p(\eta)}\), \(\zeta_8=\exp(\pi i/4)\). The three bits of \(p\) are Boolean polynomials. The accepted set \(V\) also requires \(D(T(\eta))=\eta\). All coordinate, phase and equation maps are specified explicitly in Boolean degree at most a fixed constant. Define the chart state
\[
 |\phi\rangle=2^{-q/2}\sum_{\eta\in V}\zeta_8^{p(\eta)}|T(\eta)\rangle .
\]
On accepted words \(T\) is injective by the decoder equality. Therefore \(\|\phi\|^2=|V|/2^q\), which can be less than one. At any queried basis coordinate \(x\), compute \(D(x)\) and test \(T(D(x))=x\) and the validation equations. This gives the exact amplitude sign or phase and its known scale, or zero. No explicit listing of the (possibly exponentially many) supported coordinates is needed.

One may also use a written linear combination of charts with supplied algebraic coefficients, allowing coherent cancellation on overlapping supports. We take coefficients in the fixed field \(\mathbb Q(\sqrt2,i)\) for concreteness, and use a polynomial bound on their total absolute value at each cut for the polynomial-time result. A single chart is the unit-coefficient case. This bound is only on the *submitted short representation*, not the unsigned weight of all gate histories.

## 2. One local propagation overlap with no scale amplification

Let \(U\) be a known \(d\)-qubit unitary acting on a specified set of wires, and let \(A,B\) be charts with parameter sizes \(q_A,q_B\). Assume \(q_A\le q_B\); otherwise exchange them and use \(U^\dagger\) followed by complex conjugation. Sample in the mathematical sum over the \(A\) parameter \(\eta\), find its basis word \(x=T_A(\eta)\), and enumerate the possible \(2^d\) output neighbors \(y\) with the same bits outside the gate. Each neighbor is obtained by replacing the gate bits by an enumerated word; this is an affine operation on \(x\). Test the \(B\) decoder and read the phase at that \(y\). Then
\[
 \langle B|U|A\rangle
 =2^{(q_A-q_B)/2}\,
 \mathbb E_{\eta\in\mathbb F_2^{q_A}}
 \sum_y 1_{V_A(\eta)}\,1_{\mathrm{image}(B)(y)}
 \overline{\zeta_8^{p_B(D_B(y))}}\,
 U_{y,x}\,\zeta_8^{p_A(\eta)}.
\]
The prefactor is at most one, regardless of the scale difference. This is why the direction of the calculation matters. It is not needed that two valid histories have similar raw support sizes. A Pauli with efficiently described sparse action can be handled identically even on many wires: its single neighbor is an affine permutation and its eighth-root coefficient has low-degree phase bits.

The overlap and all norms can be estimated **deterministically** at the physical scale by a fixed-degree generator. The image tests and gate local input/output assignments are conjunctions of bounded-degree Boolean equations in the one parameter. For the latter one can simply enumerate the \(2^{2d}\) local matrix entries and include the appropriate coordinate equalities rather than multiply them into a high-degree Boolean monomial. A conjunction of \(r\) equations \(F=0\) is the uniform average of signs \((-1)^{\theta\cdot F}\); this incurs absolute character weight one, independent of \(r\). An eighth-root phase is a product of three terms, one for each bit \(b\), each of the form
\[
 \frac{1+\zeta_8^{2^j}}2+
 \frac{1-\zeta_8^{2^j}}2(-1)^b.
\]
Its absolute character weight is at most \(2^{3/2}\), so with the two phases the product weighs at most eight. Composition of the encoder, gate-neighbor map and decoder only crosses a constant number of maps; no polynomial degree grows with the length of the original quantum circuit. The resulting bounded-degree sign average, including its real and imaginary parts, has polynomial absolute character weight if \(d=O(\log B)\) for written input size \(B\). The matrix entries are at most one in magnitude; the local matrices can be read explicitly or supplied by a fixed gate set.

Use [Viola's low-degree generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) at sign precision \(\delta\) divided by this polynomial weight. Enumerate its seeds and evaluate the formula itself, not the exponentially large conjunction-character expansion. For fixed degrees this takes polynomial bit time in \(B,1/\delta\). The one-chart norm is a simpler case of the same estimator. For linear combinations, expand the pair overlaps between their component charts, choose the smaller direction *separately* for each pair, and take account of their coefficient weights in the required precision. With a polynomial bound on the two submitted coefficient sums this is still polynomial. In particular the formula works near exact cancellation between overlapping charts; it does not treat them as an incoherent probability mixture. No assertion is made if the submitted coefficients have exponentially large total magnitude.

## 3. Turn local checks into one physical output interval

Let \(U_1,\ldots,U_m\) be the actual circuit and let \(\phi_0,\ldots,\phi_m\) be submitted chart states or combinations. Compute their squared norms, and their verified adjacent overlaps \(c_i=\langle\phi_i|U_i|\phi_{i-1}\rangle\), each to certified absolute precision \(\delta\). The true minimal local state error after allowing an irrelevant relative global phase is
\[
 d_i^2=\min_{|\omega|=1}\|U_i\phi_{i-1}-\omega\phi_i\|^2
      =\|\phi_{i-1}\|^2+\|\phi_i\|^2-2|c_i|.
\]
This identity is valid for subnormalized as well as normalized snapshots. From the approximations an upper bound on \(d_i^2\) is the approximate expression plus \(4\delta\), rounded outward and clipped at zero. The initial comparison to the known computational input (a one-element chart) is treated in the same way. In particular an incorrect phase pattern is not excused as a global phase, but multiplying an entire snapshot by a unit scalar leaves the check unchanged.

There is an accumulated global phase choice on the snapshots for which their final error from the actual state is at most \(E=\sum_i d_i\), including the initial error. Indeed choose the minimizing phase at each step and carry the product of phases forward. Unitarity preserves the previous error, and the triangle inequality adds the next one. For an actual readout \(O\) with \(\|O\|\le1\), its actual mean differs from \(\langle\phi_m|O|\phi_m\rangle\) by at most \((2+E)E\), since the true state has norm one and the final snapshot has norm at most \(1+E\). The final snapshot expectation is again given by §2, so add its numerical certificate error. If successful histories have zero true local errors, choosing a per-check precision of order \(\epsilon^2/(m+1)^2\) bounds the total effect of numerical uncertainty by order \(\epsilon\) in the physical readout. The same formula gives an exact a posteriori bound for nonzero local errors.

This verifier may reject a proposed history as too inaccurate to certify a sign. It does not assume it can find a different one. If all bounded-error computations admitted polynomial-size histories with bounded degrees and reliably separated output intervals, this would give polynomially verifiable certificates for both answers, hence a conditional \(\mathrm{BQP}\subseteq\mathrm{NP}\cap\mathrm{coNP}\). A deterministic polynomial-time construction of such histories would be needed for the \(P=BQP\) route. That distinction is essential.

## 4. Exact tests and a limitation of the single-chart hypothesis

The normal-mode checker \(\texttt{python3 verify_factor_decoded_quantum_history.py}\) compares 160 exact local overlaps of decoded charts, including complex phases, against independently propagated dense statevectors in \(\mathbb Q(\sqrt2,i)\). A 100-bit mismatch between a single output word and a full phase chart needs only one parameter value (the actual identity overlap is \(2^{-50}\)); no large amplified estimate appears.

A growing concrete history uses \(t_1,\ldots,t_m\) prepared by Hadamards and one work bit \(a\). Between logical updates its support is the graph \(a=f(t)\) with \(f\) a quadratic Boolean function, with a cubic phase on the data and optionally an independent \(T\) phase on one data bit. In an \(H_a\)--\(CCZ_{a,i,j}\)--\(H_a\) update the support first becomes full in \(a\), with phase factor \((-1)^{a f(t)}\), then picks up \((-1)^{a t_i t_j}\), and finally returns to the graph with value \(f(t)+t_i t_j\). Encoders and decoders of degree at most three suffice through arbitrarily many such real support-changing updates and independent complex phases on the data. Set the final \(f=t_1t_2\) by choosing the updates; the readout \(Z_a\) has actual bias \(1/2\). The checker builds a six-wire, 33-gate example with exact adjacent overlaps, then tests a false nonglobal phase and a harmless global phase. It also verifies a coherent chart sum for one nonflat state.

Single charts are not always reasonable descriptions even of states reached by elementary circuits. The three-wire state \(H^{\otimes3}CCZ|+\rangle^{\otimes3}\) has one amplitude of magnitude \(3/4\) and seven of magnitude \(1/4\). It is an exact sum of two simple chart states, but in \(s\) tensor copies the normalized magnitude vector has overlap \(O(s^{-1/4})\) with any normalized vector flat on a chosen support, independently of its phases or encoder degree. This is exactly the elementary anti-concentration estimate of [the nonflat Choi tensor argument](FactorRelativeCliffordBlock.md), applied here to ordinary squared amplitude probabilities \(9/16,1/16,\ldots,1/16\). A possibly subnormalized single chart cannot improve the overlap. Consequently there is no completeness theorem for single-chart norm-close histories, even on repeated small gates. This argument does not exclude polynomial-length coherent combinations, or input-specific computation of a one-bit expectation without describing a whole state.

[Van den Nest's computationally tractable state method](https://arxiv.org/abs/0911.1624) gives related randomized overlap/simulation tools using access to sampling and amplitudes. The additional hypothesis here is explicit low-degree coordinate encoding and decoding, giving deterministic overlap checks and an actual adjacent-state error certificate. It is not a general classical verification theorem for quantum computation, nor a proof of \(P=BQP\).
