# Sharp terminal Pauli mass under true sub-Shannon trajectory compressibility

For an observable \(O\), let \(\|O\|_{\mathcal P,p}\) be the \(\ell_p\) norm of its Pauli coefficients in normalized Hilbert--Schmidt coordinates. Set
\[
                          L_*=\frac{7-2\sqrt2}{3}.
\]
The [terminal-mass algorithm](FactorCriticalTerminalMass.md) gives deterministic P for a standard \(\pm1/3\) basis-input gap when the terminal mass is bounded by any fixed \(L<L_*\) and the true backwards operator Rényi trajectory has logarithmic entropy at a fixed order below one.

**Theorem.** For any fixed \(1<p<2\) and any prescribed inverse-polynomial \(\varepsilon>0\), there is a uniform polynomial-time PromiseBQP reduction to two-local nearest-neighbor gate lists with polynomial-bit entries in \(\mathbb Q(i,\sqrt2)\), all-zero input and one final \(Z_b\). At every listed primitive the true backward observable is within \(\varepsilon\), in Pauli coefficient \(\ell_p\), of a known one-site Pauli, with just one known \(Z_b\)-to-\(X_b\) switch. Its terminal Pauli coefficient \(\ell_1\) norm is **at most \(L_*\)**, and the terminal expectation has the standard promised sign gap \(\pm1/3\). In fact the construction gives a strict inequality below \(L_*\) with no fixed positive slack.

Since the \(\ell_p\) guarantee implies inverse-polynomially small true Rényi entropy at order \(\alpha=p/2\), this proves sharpness of the terminal bound on the class whose true trajectory entropy is logarithmic at any fixed \(1/2<\alpha<1\): every fixed bound below \(L_*\) gives P, while allowing \(L_*\) is PromiseBQP-complete. The terminal-only constraint does not control the entire \(\alpha=1/2\) trajectory, which remains open. This does not separate unrestricted P and BQP.

## 1. A scalar sign in a nearly invariant basis line

Take a source unitary \(U\) for the standard BQP decision on zero work input, and \(A_0=U^\dagger Z_{\mathrm{old}}U\). It is a Hermitian involution with \(a_0=\langle0|A_0|0\rangle\) of magnitude at least \(1/3\). We use the known [recursive quintic sign transform of Mizuta and Fujii](https://doi.org/10.1103/PhysRevResearch.6.L012007), in its reflection form. The following direct two-dimensional computation records the implementation and bit requirements used here.

On the original source register write \(R=2|0\rangle\langle0|-I\), \(D_\phi=e^{i\phi R}\), and let
\[
    F(A)=A D_\phi A D_\psi A D_\psi^\dagger A D_\phi^\dagger A
                =(A D_\phi A D_\psi)\,A\,(A D_\phi A D_\psi)^\dagger .
\]
Choose \(2\phi,2\psi\) in the first quadrant with
\[
    (\cos2\phi,\sin2\phi)=(7/8,\sqrt{15}/8),\qquad
    (\cos2\psi,\sin2\psi)=(1/4,\sqrt{15}/4).
\]
These are the fixed phases of the earlier recursion up to scalar phases irrelevant to the product. For \(a=\langle0|A|0\rangle\), the span of \(|0\rangle,A|0\rangle\) is invariant under \(A,R\). In its canonical two-dimensional basis, \(R=\operatorname{diag}(1,-1)\) and \(A\) has diagonal \(a,-a\) and real off-diagonal \(\sqrt{1-a^2}\). The endpoints \(a=\pm1\) are immediate. In the five-factor product its \((0,0)\) entry is
\[
 a+\big(2(\cos(2\phi-2\psi)-\cos2\psi)-\beta\big)a(1-a^2)
                  +\beta a(1-a^2)^2,\qquad
        \beta=4(1-\cos2\phi)(1-\cos2\psi).
\]
Substitution gives \(f(a)=(15a-10a^3+3a^5)/8\). The word remains a Hermitian involution, so the same transformation can be iterated. Its sign is preserved. On \(1/3\le a\le3/4\), \(f(a)\ge(39/32)a\), and once \(e=1-a\le1/4\) the derivative \(f'(a)=15(1-a^2)^2/8\) gives \(1-f(a)\le(5/2)e^3\le e^2\). By oddness the same holds for negative values. Thus \(O(\log\log(1/\xi))\) iterations suffice for \(1-|a_j|\le\xi\); each iteration takes five copies of the preceding reflection. Even for \(\xi=2^{-\operatorname{poly}(n)}\) this is an explicitly writable polynomial-length word. No phase-fitting or measurement is used.

The phases about \(R\) act just on the marked basis state up to a scalar. They can be realized by ordinary reversible AND computation into clean temporary qubits, a one-site phase, and exact uncomputation. The same fixed \(O(n)\) temporary qubits are reused in every call. More precisely \(A_j=B_j^\dagger Z_{\mathrm{old}} B_j\): if \(A_{j+1}=W_j A_j W_j^\dagger\) then \(B_{j+1}=B_j W_j^\dagger\). We take this actual unitary expression on the enlarged workspace, so the involution holds on **every** state of the temporary lines; its restriction with every temporary line clean is the one just analyzed. No rank-one phase is asserted on all states of that enlarged workspace at this step. Let \(W_A\) be that predetermined workspace width. Relative to \(|0^{W_A}\rangle\), the final \(A\) has sign \(s=\operatorname{sgn}(a_0)\) and \(\|A|0\rangle-s|0\rangle\|_2\le\sqrt{2\xi}\).

There exists a Hermitian involution \(\widehat A\) at operator-norm distance \(O(\sqrt{\xi})\) from \(A\) which fixes the marked line with eigenvalue \(s\). Indeed the normalized \(s\)-eigenprojection of \(|0\rangle\) has positive overlap \(\sqrt{(1+s\langle0|A|0\rangle)/2}\) with it. A rotation in the plane of those two vectors carries one to the other with norm distance \(O(\sqrt{\xi})\) from identity; conjugate \(A\) by that rotation. We use \(\widehat A\) only to analyze the actual circuit, not as a gate that must be computed.

## 2. Write the sign only on the marked line, on the full Hilbert space

Let \(P=|0^{W_A}\rangle\langle0^{W_A}|\), and introduce a qubit \(a\) and the new readout \(b\). Write \(C_a(A)\) for the \(a\)-controlled involution, and \(T_a\) for \(X_a\) on the \(P\)-sector, identity elsewhere. The commutator word
\[
                     V=C_a(A)T_a C_a(A)T_a
\]
for \(A=\widehat A\) is \(I\) outside \(P\), and \(sI\) on \(P\), **regardless of the state of \(a\)**. Outside \(P\), \(T_a=I\) and the two involutions cancel; on \(P\) the two factors of \(\operatorname{diag}(1,s)\) separated by \(X\)'s give \(sI\). This is why ordinary clean-control computation with an uncontrolled bad block is not used.

Controlled on \(b\), each \(C_a(A)\) is implemented by \(B^\dagger\), a two-control \(Z_{\mathrm{old}}\), and \(B\) in matrix order, since \(A=B^\dagger Z_{\mathrm{old}}B\). There is no need to make a conditional call to all of \(B\). The extra controls on \(T_a\) are ordinary multi-controlled NOTs with an exact implementation on arbitrary guard states as in the next section. Conjugate \(C_b(V)\) by \(H_b\) to get \(K\), whose ideal action is \(X_b\) on \(P\) if \(s=-1\), and identity otherwise.

For a positive scalar \(c\) just above \(1/3\), choose \(0<\theta<\pi/4\) with \(\sin(2\theta)=c\) and put \(q=\cos(2\theta)=\sqrt{1-c^2}\). The work circuit \(K^\dagger D K\), where \(D=e^{i\theta P Y_b}\), in the ideal case becomes the marked rotation \(e^{i s\theta Y_b}\) on \(P\) and identity elsewhere. The corresponding Heisenberg readout is
\[
                       (I-P)\otimes Z_b+P\otimes(q Z_b+s c X_b).   \tag{1}
\]
This formula holds as an operator, tensor identity on all additional guards. The actual work circuit with \(A\) instead of \(\widehat A\) differs from it in operator norm by \(O(\sqrt{\xi})\) by telescoping a fixed number of controlled calls. The marked \(Y\) rotation itself can also be synthesized on arbitrary guard states by the exact controlled-angle identity below. This ensures no guarantee is based on clean scratch outside the appropriate marked subspace.

## 3. A primitive-accurate rare-sector lift

We give the native implementation because controlling whole work gates only at a macro checkpoint would not prove a small **true** trajectory. Put \(\Pi=|0^M\rangle\langle0^M|\) on \(M\) spectator bits. Any listed work word may be written, up to global phases, as bounded-angle rotations around \(P_{\mathrm{rot}}=X_t,Y_t,Z_cX_t\), or \(Z_cY_t\). Single-site axes use \(X,Y\) Euler rotations. A CNOT can be built from a controlled \(X\) rotation and a one-site phase correction, and its control projector decomposes into \((I-Z_c)/2\). The known source angles are computable at any polynomial number of bits. In the following construction \(t\) is a work target; it can be the readout.

**Read-only controls even with arbitrary dirty workspace.** A multi-controlled NOT on \(m\) possibly signed controls \(C\), with arbitrary contents in all scratch qubits, needs only \(O(\log(m+1))\) borrowed bits and polynomial gates, preserving every original control label at every primitive. For \(m\ge3\), split \(C=A\sqcup B\) with \(|A|=\lceil m/2\rceil\). Borrow \(h\) and use, in order,
\[
                  T_A(h),\quad T_{B\cup\{h\}}(t),\quad
                  T_A(h),\quad T_{B\cup\{h\}}(t).
\]
Here \(h\) is a positive added control in the second and fourth gates. If the conjunction values are \(a,b\), the total target flip is \(b(h\oplus a)\oplus bh=ab\) and \(h\) is restored. Recursion uses one fresh borrowed bit per level. Child control size is at most \(\lfloor m/2\rfloor+1\), so after subtracting two it shrinks by at least a factor of two; use \(O(\log(m+1))\) depth and \(O(m^2)\) constant-size leaves. The \(m\le2\) bases use
\(\exp(-i\pi\Pi_C(I-X_t)/2)\) and commuting Pauli expansion. Its one- and two-site diagonal factors are native. Factors \(Z_u Z_v X_t\) are single-site \(X_t\) rotations conjugated by one or two \(CZ\)'s. Signed controls are written as \((I\pm Z)/2\), so no original control is toggled by this synthesis, including at constituent primitives. All these fixed phases are exact in \(\mathbb Q(i,\sqrt2)\) modulo scalar phases, which can be ignored in conjugations.

A complete recursive multi-controlled NOT has Pauli coefficient \(\ell_1\) norm at most three: it is \(I-\Pi_C+\Pi_C X_t\), with \(\|\Pi_C\|_{\mathcal P,1}=1\). At any incomplete primitive prefix or suffix the recursive traversal gives at most three complete child subwords per level and a partial constant-size base word. Hence its conjugation has induced Pauli coefficient \(\ell_p\) norm at most a polynomial \(L(M)\), uniformly for \(1\le p\le2\): multiplication by a Pauli is a phased permutation, so \(\|\operatorname{Ad}_V\|_{p\to p}\le\|V\|_{\mathcal P,1}^2\), and the prefix product incurs at most \(9^{O(\log M)}\) times a constant. This bound is about the partial word, not just the finished reversible gate.

**One tiny controlled factor.** Use an added dirty bit \(f\) and let \(T_f\) toggle it iff \(\Pi\), with the above borrowed bits and read-only spectators. Let \(P_{\mathrm{rot}}\) be one of the work axes, \(K_t=Z_t\) and \(H=iK_tP_{\mathrm{rot}}\), so \(H\) is a signed Pauli on the same one or two sites. Put \(D=e^{-i\pi Z_f K_t/4}\) and \(R(\beta)=e^{-i\beta Z_f H}\). Then the exact elementary macro is
\[
 D R(\beta) T_f R(-\beta) T_f^\dagger D^\dagger
                               =e^{-2i\beta\Pi P_{\mathrm{rot}}}.      \tag{2}
\]
Indeed \(T_fZ_fT_f^\dagger=(I-2\Pi)Z_f\), and \(D(Z_fH)D^\dagger=P_{\mathrm{rot}}\). On the right no guard is touched on **any** input; outside \(\Pi\) it is identity. \(R(\beta)\) uses one tiny single-site rotation about \(X_t\) or \(Y_t\), with diagonal \(CZ\) conjugations for \(f\) and any work control. This identity likewise implements the marked work rotation \(e^{i\theta P Y_b}\) in §2, by using those work bits as the read-only control set. For that use only the completed gate need be considered.

For the rare-sector lift, split each intended work rotation into many identical macro factors with \(|\beta|\) inverse-polynomially tiny. Choose an exact rational unit-circle point for \(R(\beta)\), its exact inverse for the opposite angle, and repeat it enough times to obtain the effective desired angle to any \(2^{-\operatorname{poly}}\) precision. This uses polynomial bits and time, by rational half-angle parametrization. The same expanded syntax and bit calculation work for the already compiled source gates of §2. At macro boundaries all spectator registers remain exactly diagonal controls and all additional dirty guards are identities, irrespective of rounding. There is an exact small-angle effective work word \(\widetilde B\) on the rare sector; it differs from the intended work word by arbitrarily chosen exponentially small operator-norm error, modulo harmless global phase.

**All primitive checkpoints.** After any completed backward macro, the observable is \(Z_b+\Pi\otimes E\) with \(\|E\|_{\rm op}\le2\). A partial macro, with routing temporarily undone as discussed below, preserves every spectator label. Hence its conjugation of the rare term remains of that form with an operator of norm at most two on \(W'=W+O(\log M)\) qubits, where \(W\) is the logical work width of §2. Its coefficient \(\ell_p\) norm is at most
\[
                   2^{-M(1-1/p)}\,2\cdot 4^{W'(1/p-1/2)}.          \tag{3}
\]
Here the first factor is the exact \(\ell_p\) of the \(M\)-bit rank-one computational projector; the second follows from normalized Hilbert--Schmidt \(\le\) operator norm in the work space. Take \(M\) sufficiently large polynomial in \(W+\log(1/\varepsilon)\) at fixed \(p\) to make (3) at most \(\varepsilon/2\).

The same partial macro conjugating the baseline \(Z_b\) can move it only at its at most two tiny one-site rotations. \(D\), the \(CZ\)'s, and the entire recursive \(T_f\) word including primitives fix \(Z_b\). After one tiny pulse the coefficient error from \(Z_b\) is \(O(|\beta|)\) by its Pauli rotation formula, and all possible subsequent conjugations in this partial macro amplify it by at most a polynomial in \(M\), using the incomplete-word bound above. Triangle inequality and telescoping give an error at most a fixed constant times \(L(M)^2|\beta|\) for this baseline part (enlarge \(L\) to cover both directions and constant phases). Choose the repeat count polynomially large so this too is at most \(\varepsilon/2\).

Put \(b\) at one end of a line and route each needed interaction by a SWAP sandwich on non-output sites; no output move is needed. At any primitive checkpoint a changing permutation of non-output labels is a Clifford fixing \(Z_b\) and preserving the coefficient norms. Stripping these permutations gives precisely the logical calculation just made; all original spectator labels are read-only at the non-routing primitives. Thus the bound holds at the physical intermediates, not only at macro boundaries. All actual gates are one- or two-local, with ordinary exact algebraic matrices in the asserted fixed field.

## 4. Close the equality in the terminal bound

Work width \(W\) is chosen before the amplification precision, including the predetermined clean flags for the sign phases, the two designated work/readout qubits, and polynomially many available guard lines (only logarithmically many are needed for each dirty recursion). The reflection iteration changes word length but not this workspace. Choose \(M\) from (3), put \(h=2^{-(M+W_A)}\), and then choose
\[
                        c=1/3+h/100 .
\]
The ideal readout after the rare lift is
\[
                  (I-\Pi P)\otimes Z_b+\Pi P\otimes(q Z_b+s c X_b).
\]
Prepend a single unconditional \(H_b\) to the circuit. This is the one known reference switch in the backwards trajectory. It interchanges \(X_b,Z_b\) in this terminal observable, without changing its coefficient norms. The all-zero input now has ideal expectation \(s c\).

The amplification and angle precisions may be chosen so the terminal work observable error before embedding with \(\Pi\) is at most \(h\,2^{-W}/1000\) in operator norm. Use a sufficiently small polynomial-bit exponential target for \(\xi\) in §1 and in the rational angle choices. The work width is unchanged, and \(\|\Pi\|_{\mathcal P,1}=1\), so this costs at most \(h/1000\) in full terminal coefficient \(\ell_1\) norm and far less than the \(h/100\) expectation gap reserve. There is no extra dimension factor for the spectator or compiled dirty guards: the controlled macros are exact on them for the chosen effective angles.

The ideal terminal coefficient mass is exactly
\[
                        2+c-q-2(1-q)h .                             \tag{4}
\]
This follows by expanding \(\Pi P\) in the \(Z\)-Pauli basis, every term with coefficient \(h\), and separating its identity coefficient. For \(1/3\le c\le1/2\), the derivative of \(2+c-\sqrt{1-c^2}\) is less than two, and \(1-q\ge1-2\sqrt2/3>1/20\). Thus (4) plus the \(h/1000\) error is strictly below \(L_*\). The, possibly exponentially small, reserve is enough for the **standard exact gap thresholds**, not merely asymptotically approaching them. Containment in PromiseBQP is ordinary synthesis of the explicit matrices to bounded-error precision.

## Scope and attribution

The recursive quintic and its phases are due to [Mizuta and Fujii, Phys. Rev. Research 6, L012007 (2024)](https://doi.org/10.1103/PhysRevResearch.6.L012007). The additions here are the full-space marked commutator use, the dirty read-only rare-sector lift with a bound at each true primitive, and the equality comparison to the terminal mass threshold. The [mean-scaled dynamic lower bound](FactorOperatorRenyiBoundary.md) used a different lift: it does not in general preserve a small terminal \(\ell_1\) norm across all spectator sectors. The simple ideal static pair was already given in the terminal-mass upper note; the new point is obtaining it uniformly from arbitrary decision circuits, with sufficiently fine precision and a native small-entropy trajectory.

[Exact regressions](verify_factor_sharp_terminal_bqp.py) check the reflection polynomial, the dirty recursion and controlled-angle identities, and the finite-size slack needed at equality.
