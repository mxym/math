# A single low-Pauli-norm cut still permits ordinary BQP hardness

**Theorem.** Consider standard explicit Clifford+\(T\) circuits on the all-zero input with one final computational-basis output. Their ordinary \(2/3\)-versus-\(1/3\) acceptance promise remains PromiseBQP-complete if one adds
\[
                          \|D^\dagger Z_tD\|_{\mathcal P,1}\le7/5
\]
at the initial physical cut. This is the sum of the absolute coefficients of the actual normalized Pauli expansion on **all** physical qubits. In the reduction the operator is Pauli-\(\ell_1\)-close to one of two explicitly simple operators; choosing between them still encodes the source decision. Neither operator nor the correct choice is furnished as input to the target problem.

There is a corresponding PromiseBQP-complete problem for just the **weighted sum of columns** in [single-cut deterministic integration](FactorLowPauliColumnQuadrature.md): the cut state is \(|+\rangle\) on **every** wire, there are polynomially many fixed small-bias anchors, and the target receives only the explicit gate table, not any column entries. No estimate of an individual amplitude is requested. Section 4 gives the exact thresholds.

These are single-cut results, not a bound at all backwards prefixes, not a proof that P differs from BQP, and not a result involving any oracle or postselection.

## 1. Exponentially accurate clean answer with polynomial gates and fixed width

The source is a standard explicit circuit with a specified acceptance wire, let \(b\in\{0,1\}\) be its promised answer. First do a constant coherent majority of 145 independent copies (9/145 < 1/16 by the variance bound at the threshold), leaving a single flag. This step allocates a work register once. It is important **not** to run a fresh independent copy for each bit of exponentially small error; we need the exponent to exceed the total work width.

Use the phase-\(\pi/3\) trick of [Grover](https://doi.org/10.1103/PhysRevLett.95.150501) on this fixed work register. In algebraic operator order, let
\[
       V_P=V R_0 V^\dagger R_P V,\quad
       R_0=I+(z-1)|0\rangle\langle0|,\quad
       R_P=I+(z-1)P,\quad z=e^{i\pi/3}.
\]
For \(\psi=V|0\rangle\), \(p=\|P\psi\|^2\), the complement component of the new state is
\[
        (I-P)V_P|0\rangle
          =\bigl(z+(z-1)^2p\bigr)(I-P)\psi
          =z(1-p)(I-P)\psi.
\]
The complement probability is therefore cubed. Taking \(P\) to be the occupied flag projector or its complement implements, respectively, \(p\mapsto1-(1-p)^3\) and \(p\mapsto p^3\) for the occupied flag probability. Apply them in that order in each round. For either promised branch the error \(e_r\) then satisfies \(e_{r+1}\le27e_r^3\). For a NO instance use \(1-(1-e)^3\le3e\) and then cube; for a YES instance the error after first step is \(e^3\), after the second it is at most \(3e^3\). Since \(8e_0\le1/2\) and \(8e_{r+1}\le(8e_r)^3\), we get \(e_r\le2^{-3^r}/8\).

The all-zero test for \(R_0\) can use reusable, initially clean Toffoli AND workspace: compute the test, apply a phase on its last bit and uncompute. This workspace is included in the work register below. Each ideal operation preserves the sector of these scratch bits initialized to zero, and the amplifier calculation takes place there. Off that sector the explicitly compiled circuit is still a unitary; no claim about its action is needed. The two updates in a round make nine calls to the preceding word or its inverse plus polynomial work for the tests. Thus attaining \(e\le2^{-(M+40)}\) uses \(O(\log(M+40))\) rounds, a polynomial-size word, and the same work width. Here \(M\) is the number of nonborrowed physical qubits in the **entire** construction below; it is determined before choosing the number of rounds.

Write \(V\) for the resulting work circuit, \(\Pi_b\) for its flag projector, \(w\) for all its work wires including the amplifier's clean workspace, \(c\) for one fresh copy bit, and \(t\) for the final measured qubit. Define \(A=V^\dagger\,{\rm CNOT}_{{\rm flag},c}\,V\) on \(w,c\), acting trivially on \(t\). It is one fixed gate word independent of the answer. For **both** \(d=0,1\),
\[
      \big\|A|0_w,d\rangle-|0_w,d\oplus b\rangle\big\|
           \le\sqrt{2e}.
      \tag{1}
\]
Indeed the wrong flag component \(V^\dagger\Pi_{1-b}V|0_w\rangle\) has squared norm at most \(e\) and contributes the difference of two orthogonal copy labels. Applying \(A^\dagger\) to (1) gives the corresponding inverse bound. This controls two clean columns, not all the columns of \(A\).

## 2. A genuinely unitary width-independent-norm readout gadget

Let \(f(w)\) test whether every work bit is zero. Pick \(\theta\) by \(\tan(\theta/2)=7/40\), so
\[
     s=\sin\theta=560/1649,\quad
     a=1-\cos\theta=98/1649,\quad a+s=658/1649<2/5.
\]
Apply \(G\), which is the identity on \(t\) unless \(f(w)=1\); in that case apply \(R_y((-1)^c\theta)=e^{-i(-1)^c\theta Y_t/2}\) to \(t\). This is an actual polynomial-size bounded-local gate word on the whole Hilbert space, not just on initially clean ancillas. For the \(f\)-controlled \(R_y(\theta)\), use \(R_y(\theta/2) K R_y(-\theta/2)K\), where \(K\) flips \(t\) on \(f(w)=1\); this is the identity when \(K=I\) and the desired rotation when \(K=X_t\), since \(X R_y(u)X=R_y(-u)\). Conjugate this whole conditional rotation by \(X_t^c\) to make the sign depend on \(c\).

A polynomial gate list for \(K\) uses the [balanced borrowed-bit recursion](FactorCriticalPauliL1.md). For a conjunction split into \(f_1,f_2\), write in chronological order \(X_d^{f_1},X_t^{d f_2},X_d^{f_1},X_t^{d f_2}\) on an unused borrowed bit \(d\). This restores \(d\) and flips \(t\) by \(f_1f_2\), independently of the initial value of \(d\). Split recursively with the number of controls minus one halved up to rounding. The leaves are NOT, CNOT and Toffoli; there are polynomially many leaves and \(O(\log M)\) borrowed bits. Negate the controls before and after to test zeros. These borrowed bits are not used by \(A\). The ideal overall operator is exactly identity on them for every value of the nonborrowed register.

Use the circuit \(D=H_t G A\) and measure \(Z_t\) on all-zero input. Put \(Q_d=|0_w,d\rangle\langle0_w,d|\) on \(w,c\), \(Q=Q_0+Q_1\); omit tensor identities in formulas. Using \(R_y(u)^\dagger X R_y(u)=\cos u\,X+\sin u\,Z\), the actual ideal-gate observable and its two candidate approximations are
\[
\begin{split}
 O &= X_t-a X_t\,A^\dagger Q A+s Z_t\, A^\dagger(Q_0-Q_1) A,\\
 O_b &= X_t-a X_t Q+(-1)^b s Z_t(Q_0-Q_1).
\end{split}
\tag{2}
\]
\(Q=|0_w\rangle\langle0_w|\otimes I_c\) and \(Q_0-Q_1=|0_w\rangle\langle0_w|\otimes Z_c\). Both have Pauli norm one since the zero projector has the uniform positive diagonal-Pauli expansion. Consequently \(\|O_b\|_{\mathcal P,1}\le1+a+s\) and the physical bias on the all-zero input is precisely \((-1)^b s\). The bound is independent of the number of work qubits. No mixed-state input or conditioning of output statistics is present.

## 3. Bound the true coefficient error, including native synthesis

For unit vectors \(\xi,\xi'\), their rank-one projectors differ in unnormalized Frobenius norm by at most \(2\|\xi-\xi'\|\), by expanding the difference into two outer products. Thus (1) gives
\[
   \|A^\dagger Q_d A-Q_{d\oplus b}\|_{\rm F}\le2\sqrt{2e}.
\]
In (2) the sums and differences of the two errors cost at most \(4\sqrt{2e}\); tensoring a one-qubit Pauli contributes \(\sqrt2\). Therefore \(\|O-O_b\|_{\rm F}\le8(a+s)\sqrt e\) **on the \(M\) nonborrowed qubits**. On an \(M\)-qubit register, normalized Hilbert–Schmidt equals \(2^{-M/2}\|\cdot\|_{\rm F}\), and Cauchy–Schwarz over \(4^M\) coefficients gives
\[
              \|O-O_b\|_{\mathcal P,1}
                 \le 8(a+s)2^{M/2}\sqrt e .
     \tag{3}
\]
Tensoring identity on the borrowed bits does not change the Pauli norm. This is why accuracy exponentially small in the *physical width* is sufficient, and why fixed-width amplification is useful here.

For the standard finite native alphabet, exactly decompose the Toffolis by Clifford+\(T\). Approximate the other single-qubit rotations using [Dawson–Nielsen's constructive Solovay–Kitaev theorem](https://arxiv.org/abs/quant-ph/0505030), with no extra qubits; an irrelevant single-qubit global phase in an **uncontrolled** primitive can be ignored. Every controlled rotation in the construction was already decomposed into such primitives and exact controls. If \(G_{\rm count}\) is the ideal primitive count and \(N\) the total physical width now including the borrowed bits, use operator norm accuracy \(2^{-N-22}/\max(1,G_{\rm count})\) per approximate primitive. The actual native word \(\widetilde D\), up to a scalar, is within \(2^{-N-22}\) in operator norm of \(D\) by telescoping. Their unitary-conjugated \(Z\)'s are within twice that error in operator norm, hence within \(2^{-21}\) in Pauli norm (the generic bound is \(2^N\) times operator norm). The precision requirement has polynomial bit length, so the complete compiler takes deterministic polynomial time. A Clifford+T inverse can be written by reverse order and adjoints, with \(T^\dagger=T^7\) if needed. There is no reliance on treating an approximate gate identity as exact.

Combining (3), \(e\le2^{-(M+40)}\) and native synthesis, the true Pauli distance from \(O_b\) is below \(2^{-16}\). In particular
\[
       \|\widetilde D^\dagger Z_t\widetilde D\|_{\mathcal P,1}
            < 1+\frac{658}{1649}+2^{-16}<7/5 .
\]
The operator norm is no greater than the Pauli norm, so the true bias retains sign and absolute value greater than \(1/3\), since \(s-1/3=31/4947>2^{-16}\). Acceptance on bit one thus preserves the exact standard promise. The reduction is explicit and uniform from the input gate list and never uses \(b\); \(b\) only indexes the analysis. PromiseBQP membership simply runs the written gate list. This definition makes no test of whether the input meets the norm promise.

There is also a quantitative near-minimum version with a smaller gap. For a supplied rational \(0<\eta\le1\), set \(\tan(\theta/2)=\eta/16\), so \(a+s\le\eta/4\) and \(s\ge\eta/16\). By adding \(O(\log(1/\eta)+1)\) to the target precision exponent, make the total Pauli error at most \(\eta/64\). Then \(\|O\|_{\mathcal P,1}\le1+\eta\) and the promised bias has magnitude at least \(3\eta/64\) with the prescribed sign. The compiler cost is polynomial in input size and \(\log(1/\eta)\) and the bit length of the parameter. In particular any fixed \(L_*>1\) permits PromiseBQP hardness at a suitable fixed positive gap, and a supplied inverse-polynomial \(\eta\) permits the same hardness at the corresponding inverse-polynomial gap (quantum membership uses polynomially many independent repetitions). This does not assert the original \(2/3\)-versus-\(1/3\) thresholds for these smaller norms, or hardness at \(\eta=0\).

## 4. The full-support polynomial column average is PromiseBQP-complete

For every width \(N\), fix the deterministic binary trace-field \(\delta\)-biased multiset from the [integration lemma](FactorLowPauliColumnQuadrature.md), with \(\delta=1/100\). It has polynomial size and its seeds depend only on \(N\). From an explicit native suffix \(E\), let \(R=E^\dagger Z_tE\), and define
\[
      F_R(x)=\sum_{y\in\{0,1\}^N}\langle y|R|x\rangle,\quad
      m(E)=\operatorname{Re}\,\mathbb E_{x\in S_N}F_R(x).
\]
Only the polynomial **weighted average of entire column sums** is in the problem specification; there are no column data, extra quantum input states, or given amplitudes. Add the promise \(\|R\|_{\mathcal P,1}\le7/5\); decide \(m(E)\le-1/4\) versus \(m(E)\ge1/4\).

For each Pauli its column sum is a unit phase times a binary character of the column label (its unique row is unconstrained in this full affine support). Therefore
\[
            |m(E)-\langle+^N|R|+^N\rangle|\le7/500 .
\]
This gives PromiseBQP membership by preparing all plus from all zero, running \(E\), and estimating its ordinary occupation probability to constant accuracy. For hardness, from the preceding compiler set \(E=\widetilde D H^{\otimes N}\). Clifford conjugation preserves the true Pauli norm and the all-plus physical bias now equals the all-zero bias of \(\widetilde D\). Its value is at most \(-1/3\) or at least \(1/3\); since \(1/3-7/500>1/4\) the target promise follows. This works at a full-support cut, not by using the degenerate one-point integration formula. It does not claim that every **individual** anchored column sum can be obtained by a standard BQP expectation estimate; the normalization of an individual sum is different.

In particular a general polynomial algorithm for that selected column average using only the explicit suffix and a low norm at the integration cut would already imply ordinary \(BQP\subseteq P\). The preceding deterministic integration result remains useful when the columns are independently easy. The reduction here gives no bound on all intermediate observables, in particular during the repeated \(V\) and \(V^\dagger\) inside \(A\), so it does not settle the complete-trajectory polynomial-norm problem or conflict with the [near-minimum complete-trajectory algorithm](FactorCriticalPauliL1.md). The reduction is complementary to the [strict above-half result](FactorOperatorRenyiBoundary.md), which does control every true checkpoint but not coefficient \(\ell_1\).

The companion exact-arithmetic checker independently verifies the phase recursions, the actual localized readout matrix and its Pauli/threshold bounds on small nontrivial circuits, and the full-support column average. The analytic resource bounds are in the proof; no small matrix calculation is used as a complexity inference.
