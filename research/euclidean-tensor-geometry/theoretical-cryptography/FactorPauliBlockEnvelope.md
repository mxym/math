# A sharp Pauli-algebra amplitude envelope and signed input-state residual certificates

**Scope.** We give an exact uniform envelope for a quantum block with known Pauli generator space, between two given stabilizer states. A single Clifford in the same algebra attains the envelope, even across many central sectors. We use it to certify unknown overlaps in an input-state approximation, and give an exact signed quadratic-error witness for the actual readout of the interleaved nine-qubit stress circuit. This does not assert that arbitrary BQP circuits have uniformly small stabilizer dictionaries or accessible correction terms.

## 1. The exact block envelope

For \(n\) qubits, write \(P_v\) for the Hermitian Pauli with binary label \(v\) and \(\omega\) for the ambient symplectic form. Let \(V\subseteq\mathbb F_2^{2n}\) span a block's Pauli labels and let \(\mathcal A(V)\) be the complex linear span of the \(P_v\) for \(v\in V\). This is a unital \(*\)-algebra. Clifford/CCZ circuits can be put into such blocks by absorbing ordinary Cliffords and writing each CCZ as a reflection in three commuting Pauli eigenprojectors. If a trailing ordinary Clifford is retained in a block, move its adjoint onto the final stabilizer state.

Let \(|s\rangle,|t\rangle\) be normalized stabilizer vectors, with unsigned stabilizer spaces \(S_s,S_t\) and their signed Pauli lifts. Put
\[
 A=S_s\cap V^\perp,\quad B=S_t\cap V^\perp,\quad J=A\cap B,
 \quad a=\dim A,\ b=\dim B,\ j=\dim J,\ 
 h=\operatorname{rank}\bigl(\omega|_{A\times B}\bigr).
\]
All these quantities and the two signs on a basis of \(J\) are found by exact binary elimination and signed Pauli multiplication. Then
\[
 \max_{\substack{U\ {\rm unitary}\\ U\in\mathcal A(V)}}|\langle t|U|s\rangle|
 =
 \begin{cases}
 0,&\text{the signed lifts disagree on }J,\\[2mm]
 2^{-(a+b-h-2j)/2},&\text{otherwise}.
 \end{cases}
\]
This is an upper bound for every specific block using labels in \(V\), and sharp among all unitary elements of the algebra. It does not promise that the particular allowed reflection sequence realizes the maximizing unitary. The computation is polynomial in \(n\) and the tableau sizes even when \(\dim V\) is large.

**Proof.** Average conjugation by \(P_v\) over \(v\in V\). Orthogonality of binary characters deletes exactly the Pauli coefficients off \(V^\perp\); the two twirled states are therefore normalized mixed stabilizer projectors, with signed subgroups \(A\) and \(B\). To identify the optimized overlap, use the symplectic normal form of \(V\): \(k\) active \(X,Z\) pairs, a center of \(c\) \(Z\)-labels, and inert qubits. A unitary in \(\mathcal A(V)\) is block diagonal in the center string \(z\), arbitrary on the active qubits within each sector, and the identity on the inert qubits. The twirl likewise dephases the center and completely depolarizes the active qubits. If the original state has sector weights \(p_s(z)\), conditional inert density \(\rho_z\), and the other has \(p_t(z)\), \(\sigma_z\), then in sector \(z\) the optimal overlap of the purifications is the root fidelity \(\operatorname{Tr}\sqrt{\sqrt{\rho_z}\sigma_z\sqrt{\rho_z}}\). This is the polar-decomposition variational rule for the trace of the active partial cross matrix. The sectors' phases can be aligned independently; summing the weighted root fidelities is exactly the root fidelity of the two twirled states. This handles zero-weight sectors without any postselection factor.

For completeness compute that root fidelity directly. Let \(\Pi_A,\Pi_B\) be the signed stabilizer projectors. Conjugating through \(\Pi_A\) kills each \(P_v\), \(v\in B\), that anticommutes with some element of \(A\). Write \(B_0=B\cap A^\perp\); it has dimension \(b-h\), and \(A\cap B_0=J\). If the signs agree on \(J\),
\[
 \Pi_A\Pi_B\Pi_A=2^{-h}\Pi_{A+B_0}.
\]
Indeed the surviving Pauli sum from \(\Pi_B\) is \(2^{-h}\Pi_{B_0}\), and the compatible commuting projectors multiply as displayed. If the signs disagree, their product is zero. Since \(\rho_A=2^{a-n}\Pi_A\) and \(\rho_B=2^{b-n}\Pi_B\), the nonzero eigenvalue of \(\sqrt{\rho_A}\rho_B\sqrt{\rho_A}\) in the compatible case is \(2^{a+b-2n-h}\), with multiplicity \(2^{n-a-b+h+j}\). Taking the trace of the positive square root proves the formula. The mixed stabilizer fidelity itself is classical; see [Audenaert and Plenio](https://arxiv.org/abs/quant-ph/0505036). Here it supplies a sharp obstruction using just the block's Pauli algebra and its two boundary tableaux.

## 2. The optimum is attained by one Clifford in the algebra

The blockwise polar optimum above need not be synthesized by enumerating all center values. In fact a Clifford in \(\mathcal A(V)\) attaining the same value can be constructed in polynomial time. Work in the same active, center, inert normal coordinates. With component amplitudes denoted by \(s_{x,z,u},t_{y,z,u}\), form just conceptually the active cross matrices
\[
 (M_z)_{x,y}=\sum_u s_{x,z,u}\,\overline{t_{y,z,u}}.
\]
The overlap for an active block unitary \(U_z\) is \(\sum_z\operatorname{Tr}(U_z M_z)\). The joint vector \(\sum_z|z\rangle\operatorname{vec}(M_z)\) is, up to a common nonzero scalar, a pure stabilizer state if it is nonzero. Start with \(s\otimes\overline t\) (complex conjugation preserves stabilizer states), equate the center strings by CNOT and a fixed-zero stabilizer projection, and contract the two inert registers with Bell stabilizers. These are tableau operations, not a proposed physical postselection in the original computation. If the joint vector is zero, the identity is already optimal.

Fix one allowed center \(z_0\). For each nonzero sector, the affine-quadratic stabilizer amplitude form implies
\[
 M_z=i^{q(z)}\,P_L(z) M_{z_0} P_R(z)^{\mathsf T}
\]
where \(P_L,P_R\) are raw \(X^x Z^w\) words on the two active copies with affine labels in free coordinates of the allowed center, and \(q\) is a mod-four quadratic with even mixed coefficients. Here is the direct reason for this particular dependence. Parametrize the joint affine support by \(z=z_0+Lr\) and \((x,y)=u_0+D r+N s'\), with \(N\) injective. Its mod-four phase separates into a term in \(s'\), one in \(r\), and a term \(2{s'}^{\mathsf T}E r\). A conditional \(Z\) with label linear in \(r\) realizes the mixed term on the original support (extend a left inverse of \(N\)); a conditional \(X\) translates by \(Dr\). Fixed offsets go into the phase. These words factor across the two active copies. An affine left inverse to the allowed center parametrization extends the labels and the quadratic phase away from the allowed center. Affine binary substitution preserves the class of mod-four quadratics with even mixed terms.

At \(z_0\), the vectorization of \(M_{z_0}\) is a pure bipartite stabilizer. By the local Clifford Bell-pair normal form (see [Fattal et al.](https://arxiv.org/abs/quant-ph/0406168)), there are ordinary active Cliffords \(C_L,C_R\) for which \(M_{z_0}\) is a nonzero scalar times \(C_L\Pi C_R^{\mathsf T}\), with \(\Pi=I\otimes|0\cdots0\rangle\langle0\cdots0|\). Choose \(U_0=(C_R^{\mathsf T})^\dagger C_L^\dagger\), a polar-optimal unitary for \(M_{z_0}\). The choice
\[
 U_z=i^{-q(z)}(P_R(z)^{\mathsf T})^\dagger U_0P_L(z)^\dagger
\]
optimizes each nonzero sector with **the same** complex trace. It is the sector description of one Clifford: apply the fixed active Clifford, CNOTs and CZs from the central coordinates for the affine Pauli corrections, and the diagonal Clifford for the mod-four quadratic phase. This construction leaves the center and the inert system unchanged as required. In particular it lies in \(\mathcal A(V)\). Computationally one only needs tableau Bell contractions, affine-quadratic stabilizer form, linear elimination, and the local Clifford normal form, all of polynomial bit cost. It is not a method for converting a particular non-Clifford \(U\) to an input-independent Clifford: the optimizer differs with its pair of boundary states.

## 3. Certificates for a given input, not the full operator

Write the chronological state evolution as \(W_1,\ldots,W_m\). Let \(v_0\) be the known normalized input and let \(v_j\) be a chosen approximation using a short explicit stabilizer list. Before its replacement, \(u_j=W_j v_{j-1}\); put \(d_j=u_j-v_j\). When local updates can be computed as short stabilizer lists, all norms and overlaps of those lists are exactly accessible by stabilizer Gram matrices. A product of commuting Pauli projections sends each stabilizer term to one stabilizer times an exactly computable scalar, or to zero, so a CCZ reflection branches a stabilizer term into at most two. Orthogonal projection onto an explicit linearly independent stabilizer list is obtained by an exact Gram linear solve. The coefficient field can be \(\mathbb Q(\sqrt2,i)\); ordinary bit length is polynomial for polynomial-size lists and updates, using common denominators and the determinant bounds for each freshly chosen Gram system.

Two independent error certificates use this data.

* Let \(d_j\) be propagated to the final time by the true suffix. The vector error is the sum of these propagated vectors. Its squared norm is \(\sum_j\|d_j\|^2\) plus twice the real parts of the cross overlaps \(\langle d_j|W_j\cdots W_{i+1}|d_i\rangle\), \(i<j\). Compute any accessible entries exactly and bound each remaining absolute value by the minimum of the product of the vector norms and the sum of the absolute coefficient products times the sharp pair envelopes of §1. For a known commuting set of logarithmically many Pauli generators in the intervening algebra's commutant, one can also group and sum *signed* sector projections first: norms of each projected residual vector are exact Gram calculations, and the resulting sum of products of sector norms bounds its overlap. This sees within-sector cancellations missed by taking all atom magnitudes separately. The resulting squared norm bound is in physical units, with no amplification by a path-sum scale. It can be smaller than the square of the triangle bound, for example when distinct residuals have mutually inconsistent conserved Pauli signs.
* Let \(O=O^\dagger\), \(\|O\|\le1\), be the final observable and \(O_j\) its true backward image at step \(j\). Telescoping the expectations on the evolving approximate states gives the exact identity
\[
 \beta=\langle v_m|O|v_m\rangle+
 \sum_j\left(2\,\Re\langle d_j|O_j|v_j\rangle+\langle d_j|O_j|d_j\rangle\right).
\]
For specified centers \(c_j\) satisfying \(|c_j-\langle d_j|O_j|v_j\rangle|\le\eta_j\), the corrected estimate has absolute error at most \(\sum_j\|d_j\|^2+2\sum_j\eta_j\). The first sum is exactly \(1-\|v_m\|^2\) if the replacements are orthogonal projections. In an acceptance-probability calculation, the tail effects satisfy \(0\le O_j\le I\) after replacing \(O\) by the accepting projector; then each unknown quadratic term lies in \([0,\|d_j\|^2]\) rather than a signed two-sided interval. For each linear correction, one need only evolve the retained state forward, apply \(O\), and evolve backward to overlap with the explicit residual. No propagation of the residual itself is needed for this term. On a suffix of logarithmically many non-Clifford gates, the stabilizer expansion gives exact corrections in polynomial time. For other suffixes, the rank envelope or exact resolved blocks can certify parts of the cross computation; no general efficient bound on all remaining \(\eta_j\) is claimed.

These certificates leave the signed terms in the observable, instead of bounding all uncertainty by the sum of absolute masses of truncated paths. They do not assume that a pure state at every cut has a short representation.

## 4. Exact actual-circuit witness

Use the genuine alternating full-H regular circuit from [FactorRegularEchoStress.md](FactorRegularEchoStress.md), with \(9\) qubits, \(18\) CCZ gates, and original bias \(3309/8192\). As in [the relative Clifford test](FactorRelativeCliffordBlock.md), its final Heisenberg observable has operator-norm distance greater than \(0.65\) from every scalar Clifford. This does not stop a certificate from working on its prescribed input.

After the ninth CCZ, the exact normalized forward state has a dictionary of 99 distinct signed affine-support stabilizer vectors in the Pauli absorption frame. Choose 28 or 48 explicit linearly independent vectors from this list, project into their span by rational Gram solve, and use only this **one** projection. Evaluate the signed linear cross by propagating only the retained vector through the true suffix observable, and use the exact retained norm loss to bound the remaining quadratic term as above. The two exact enclosures are
\[
\begin{array}{c|c|c}
 \text{retained dimension at the cut}&\text{certified bias interval (rounded outward)}&\|d\|^2\text{ (approximately)}\\\hline
 28 &[0.06802,\ 0.63353]&0.282752\\
 48 &[0.34882,\ 0.46699]&0.059079
\end{array}
\]
Thus the 28-dimensional cut proves the bias sign. The 48-dimensional cut proves the usual promise side itself, \(p_1<1/3\) or \(p_0>2/3\), for this actual circuit, while the unknown residual-residual piece is not computed. The labels were selected experimentally once and are now fixed; every projection, overlap, and threshold inequality in the certificate is exact. The 48 refers to the chosen cut, **not** a hard cap during suffix processing or a claim of gate-uniform efficient compression. The finite checker uses exact dense integer vectors for this suffix already on 9 qubits. Its independent full-circuit evaluation is only a regression and is not needed for the certified interval.

Run \(\texttt{python3 verify_factor_pauli_block_envelope.py}\) normally, with the central-Pauli checker in the same directory. The algebraic envelope is compared on 144 cases with independently assembled exact active cross matrices in each sector, using exact ranks and integer checks of their singular-value identity. Eighteen small pairs also verify explicit global Clifford optimizers, including controls across center sectors and a quadratic center phase. The 28 and 48 cut certificates check the Gram orthogonality and norm losses directly. These structured positive cases, and the scale of their correction terms, do not settle the unrestricted deterministic \(P=BQP\) question.
