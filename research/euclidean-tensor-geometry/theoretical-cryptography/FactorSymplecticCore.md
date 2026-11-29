# Symplectic rank separates the quantum core from commuting control

Write a circuit as an ordered word of Pauli rotations \(e^{i\theta_j P_j}\), followed by a Clifford that we absorb into the final Pauli observable. Interspersed listed Cliffords can be put in this form by propagating their conjugations to the Pauli labels. The input may be any specified stabilizer state, such as the standard basis state. We consider one Pauli expectation, and distinguish inverse-polynomial additive accuracy from exact or exponentially accurate simulation.

Let \(W\) be the binary linear span of the labels of the rotation axes. Let \(2r\) be the rank of the Pauli commutation form restricted to \(W\); equivalently it is the rank of the matrix of pairwise commutation bits of the listed axes. The radical is allowed to have arbitrary dimension.

* There is a **randomized** additive simulator taking \(2^{O(r)}\operatorname{poly}(n,T,1/\varepsilon)\) time, with polynomial dependence on the input gate bit lengths or the corresponding certified precision cost. In particular, \(r=O(\log(n+T))\) gives BPP for one constant-gap output. The number of genuinely interleaved noncommuting rotations may be arbitrary.
* For Clifford+\(T\) rotations, there is a deterministic **exact** algorithm with cost \(2^{O(r+q)}\operatorname{poly}(n,T)\), where \(q\) is the rank, on the affine support of the central sectors, of the central parity labels carried by the **noncentral** rotations in a computable symplectic frame. All central-only rotations are handled without charging their rank to \(q\). In particular \(r=0\) is exact P for this angle alphabet.
* Even a **single active qubit**, giving \(r\le1\), allows \(\#\mathrm P\)-hard output evaluation at a specified exponentially small additive tolerance, including with a fixed Clifford+\(T\) source alphabet. The inverse-polynomial simulation claim is not contradicted. These statements do not separate P, BPP or BQP.

## 1. A quantum core and affine stabilizer sectors

The binary Pauli form is alternating and nondegenerate on the ambient space. Symplectic Gaussian elimination produces \(r\) alternating pairs forming a nondegenerate complement in \(W\), and independent commuting radical generators. Extend the basis to a full symplectic basis and implement the coordinate change by a Clifford (ordinary tableau elimination over binary row operations). Thus, up to tracked signs, every rotation axis has the form
\[
                P_j=Q_j\otimes Z_C^{v_j}\otimes I_R .
\]
Here \(Q_j\) is a Pauli on \(r\) active qubits, \(C\) comprises the radical as separate central \(Z\) coordinates, and \(R\) is untouched. The coordinate change may make the input highly entangled; it is still a known stabilizer state \(|\psi\rangle\). The final Pauli is \(L_A\otimes L_C\otimes L_R\) up to a tracked sign. Its central \(X\)-bits form a fixed flip \(s\). Write \(\Pi_z=|z\rangle\langle z|_C\otimes I\) and \(p_z=\langle\psi|\Pi_z|\psi\rangle\). The block circuit on the active qubits in sector \(z\) is \(U_z\), obtained by multiplying the small gate matrices with signed angles controlled by \(v_j\cdot z\).

For any tested Pauli \(M\) (including complex phase), the relevant conditional overlap admits a simple stabilizer computation. Let \(K\) be the binary subspace of \(v\) for which the unsigned label of \(Z_C^v\) lies in the stabilizer group. On \(K\) write \(\langle\psi|Z_C^v|\psi\rangle=(-1)^{\chi(v)}\), a character found from the tableau. Sector probabilities are uniform on the affine space
\[
                    \mathcal S=\{z:v\cdot z=\chi(v)\text{ for all }v\in K\}
\]
and zero elsewhere, by the binary Fourier expansion of \(\Pi_z\). Solve the linear equations for all \(v\) such that the label of \(MZ_C^v\) is in the unsigned stabilizer. If there is no solution, the conditional overlap below is zero. Otherwise its solutions form \(v_0+K\), and for every \(z\in\mathcal S\),
\[
     \frac{\langle\psi|M\Pi_z|\psi\rangle}{p_z}
                =\omega_M(-1)^{v_0\cdot z},
         \qquad \omega_M=\langle\psi|M Z_C^{v_0}|\psi\rangle
                          \in\{1,-1,i,-i\}.                    \tag{1}
\]
Indeed multiply the particular solution's signed Pauli by each \(Z_C^v\) with \(v\in K\), and use the stabilizer character in the Fourier sum. This tracks relative phases of sector-to-sector amplitudes without an arbitrary phase convention for each normalized projected state.

Let \(D_z=U_{z\oplus s}^\dagger L_A U_z\), and decompose this \(r\)-qubit matrix as \(\sum_Q d_Q(z)Q\). The final expectation equals the uniform average over \(z\in\mathcal S\) of
\[
     f(z)=\sum_Q d_Q(z)
         \frac{\langle\psi|(Q\otimes L_C\otimes L_R)\Pi_z|\psi\rangle}{p_z}.
                                                                    \tag{2}
\]
The formula follows by taking the \(z\to z\oplus s\) block of the evolved Pauli. If \(z\oplus s\notin\mathcal S\) that block pairing contributes zero. Otherwise Cauchy–Schwarz on the two projected state vectors, which have equal squared norms \(p_z\), shows \(|f(z)|\le1\). The expectation is real and one can average real parts. Sample uniformly from the explicit affine space and evaluate (2) with \(4^r\) Pauli coefficients and polynomial-time binary arithmetic for each overlap. Gate rounding to adequate precision costs polynomially many bits when a polynomial-time precision procedure for each one of the rotations is given; the small sector products are unitary, and computing \(4^r\) coefficient sums with \(O(r+\log(T/\varepsilon))\) additional guard bits suffices. Concentration gives the randomized simulator.

## 2. At Clifford+\(T\) angles, don’t enumerate central-only parities

After extracting their global phases, the remaining non-Clifford rotations can be taken to have angles \(\pm\pi/8\), so all matrix calculations use the fixed field \(\mathbb Q(e^{i\pi/8})\). Partition the list according to \(Q_j=I\) or not. Central-only rotations act by scalar phases on \(U_z\). Their contribution to \(D_z\) cancels if \(v_j\cdot s=0\). Otherwise it is a signed factor
\[
                         e^{\pm i\pi(-1)^{v_j\cdot z}/4}.
\]
Up to a constant eighth root of unity this is \(i^{\mp(v_j\cdot z)}\). A binary parity, as a function valued in integers modulo 4, is its component sum minus twice its pairwise-component products. Thus the full scalar is an explicitly described diagonal Clifford phase, a quadratic mod 4 with even cross coefficients. On an affine subspace such a normalized phase sum is computable in polynomial time: substitute the affine binary coordinates, expand mod 4, and evaluate the overlap of the diagonal \(S,Z,CZ\) circuit between all-plus stabilizers (or eliminate its quadratic form directly).

Now restrict the linear parities carried by all \(Q_j\ne I\) to the translation space of \(\mathcal S\), and let their rank be \(q\). Enumerate \(2^q\) active parity assignments, each selecting a known affine fiber. Inside a fiber the two *active* sector matrices \(U_z,U_{z\oplus s}\), with central-only scalar phases stripped, are both constant: the extra differences of the parities under \(s\) are fixed and known, not new random bits. For each of their at most \(4^r\) Pauli terms in (2), (1) gives either zero or a known character times a constant phase. Average that character times the diagonal Clifford phase over the fiber by the stated exact phase sum. This proves the deterministic bound. All operations are in a fixed number field and the denominators and numerators stay polynomial in \(T+n+r+q\) per arithmetic operation by the fixed-field small-gate product and affine averages. The output precision distinction is real; no general deterministic derandomization follows from \(r=O(\log(n+T))\) when \(q\) is large.

## 3. Counting hardness with one active qubit

For completeness, an explicit one-qubit group program suffices for the lower bound. It is an instance of the [commutator construction for bounded-width branching programs](https://doi.org/10.1016/0022-0000(89)90037-8); [Ablayev, Moore and Pollett](https://arxiv.org/abs/quant-ph/0201139) already proved exact width-two quantum branching programs for \(\mathrm{NC}^1\). The added point here is the precision obstruction in the stated Pauli-rank parameter, including preservation under fixed-alphabet synthesis.

Let \(\theta=\pi/3\), \(g=e^{i\theta X}\), and \(h=e^{i\theta(uX+vZ)}\) for \(u=\sqrt5/3,\ v=2/3\). They are conjugate. The unit-quaternion product rule (or the Pauli multiplication rule) gives
\[
                       \tfrac12\operatorname{Tr}[g,h]
                           =1-2\sin^4(\theta)(1-u^2)=\tfrac12 ,
\]
where the group commutator is \(ghg^{-1}h^{-1}\). Hence it too is conjugate to \(g\) in \(SU(2)\). Fix both conjugation matrices once, with algebraic entries (normalize eigenvectors of the fixed algebraic matrices). A gate word can encode a Boolean value by \(I\) for false and \(g\) for true. A controlled literal uses \(g\) iff a central bit \(z_j=1\), obtainable from two commuting rotations,
\[
           e^{i(\theta/2)X}\ e^{-i(\theta/2)X Z_j}.
\]
For negation take \(g U^{-1}\) for the old word \(U\). For and, conjugate the second word so its true value is \(h\), take the commutator of the two words, and conjugate this commutator to the true value \(g\). It is identity when either operand is identity. These replacements expand length by at most a fixed factor at every formula depth. A balanced conjunction of three-literal clauses has logarithmic depth, so the resulting group word has polynomial length. Fixed one-qubit rotations and their inverses can be written as a constant number of \(X,Z\)-axis rotations with fixed algebraic sine and cosine values, by the \(SU(2)\) Euler decomposition. Only one active qubit and central \(Z\) identifiers occur, making the form's rank at most two.

Prepare \(|+\rangle^{\otimes c}\) on the \(c\) central bits and \(|0\rangle\) on the active qubit. Measure just the active qubit in the computational basis after the word. Sectors have equal weights and are mutually orthogonal in the unmeasured center. The one-probability is
\[
                              \frac34\cdot\frac{\#F}{2^c},
\]
since \(g\) maps the active zero to a one with probability \(3/4\). This establishes counting hardness for exact field inputs.

It also works with a fixed Clifford+\(T\) alphabet. Synthesize each of the fixed one-qubit rotations to error smaller than \(2^{-c-10}/(T+1)\) up to global phase, in polynomial size by standard uniform one-qubit synthesis. For a central-controlled axis \(X Z_j\), use an active \(H\) and a \(\mathrm{CNOT}_{j\to A}\) conjugation of an active \(Z\) rotation; the latter is synthesized only on the active qubit. These Cliffords, and all active-only Cliffords, preserve the Pauli subspace with arbitrary active Pauli and only \(Z\) on the center. Therefore after pushing their conjugations through the \(T\)'s the span still has rank at most two. The initial plus preparations are Clifford input data (or can be moved out with a fixed symplectic coordinate change). Rounding error in the probability is below \(2^{-c-6}\) by telescoping. An estimator at absolute tolerance \(2^{-c-6}\) or an exact evaluator would recover \(\#F\) by scaling by \(4\cdot 2^c/3\) and rounding. Such accuracy is exponentially finer than the BPP guarantee at polynomial tolerance.

## Comparison with prior work

[Van den Nest's commuting-Pauli simulation and logarithmically many interspersed gates](https://arxiv.org/html/1204.4570), Theorems 4–5, are prior. They use the number of exceptional rotations out of a commuting list. A bounded rank of the commutation form allows, for example, arbitrarily many all-interleaved \(X_A Z^v\) and \(Z_A Z^w\) rotations on the same active core with many different independent \(v,w\), not bounded exceptions. The argument here treats the two different central sectors of a coherent Pauli readout, and for Clifford+\(T\) separates active parity rank from the arbitrary rank of commuting scalar phases. The \(\#\mathrm P\) reduction is a precision obstruction, not bounded-error BQP hardness or a derandomization claim.

[Exact regressions](verify_factor_symplectic_core.py) test affine-stabilizer transition phases, the commutator and Boolean program identities, and the mod-four central phase law.
