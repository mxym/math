# Central-character interfaces and a one-Gauss sector for an actual quantum readout

**Scope.** Exact deterministic simulation of restricted Clifford/CCZ circuits, for the expectation of a specified final single-qubit \(Z\) (or a specified Pauli). Two sufficient conditions, one of which does not bound the number of active qubits. This is not a universal circuit compilation, not a claim of \(P=BQP\), and not an exact-count lower bound on bounded-error quantum decision. No sampling, postselection, unnormalized path bias, or numerical truncation is used in either exact algorithm.

## 1. Eliminate ordinary Cliffords, not the observable

Write \(U=C G_m\cdots G_1\) by moving every ordinary Clifford into the final \(C\). The remaining gates are exact signed commuting-Pauli reflections
\[
G_j=I-2\prod_{a=1}^{d_j}\frac{I-P_{ja}}2,\qquad d_j\le d=3.
\]
For a CCZ, the \(P_{ja}\) are the three original \(Z\)'s conjugated by the appropriate accumulated Clifford. Put \(O=C^\dagger Z_{\mathrm{out}}C\). For signed real or complex Pauli words we use \(i^hX^xZ^z\); multiplication adds phases by \(h+h'+2z\cdot x'\pmod4\). The actual bias and acceptance probability (accept on bit 1) are
\[
\beta=\langle\psi|G_1^\dagger\cdots G_m^\dagger O G_m\cdots G_1|\psi\rangle,\qquad
p_{\rm acc}=(1-\beta)/2,
\]
where the input \(|\psi\rangle\) is a polynomially specified stabilizer state, including the usual computational-basis input. Clifford and phase bookkeeping takes polynomial bit time. Arbitrary exact Pauli readouts are allowed; there is no approximation in changing representation.

Let \(V\subseteq\mathbb F_2^{2n}\) be the span of the unsigned labels of all \(P_{ja}\) and \(O\), with binary commutator form \(\omega\). Write \(R=\operatorname{rad}(\omega|_V)\), \(c=\dim R\), \(2k=\operatorname{rank}(\omega|_V)\). Symplectic elimination on \(V\) gives \(k\) standard pairs and \(c\) central generators. Take Hermitian lifts of the basis, multiply in fixed order, and compare with each input word. In this form each Pauli on \(V\) acts as an explicit \(k\)-qubit Pauli times a product of central \(Z\)'s. To see this on the original Hilbert space, extend the basis to the full Pauli space (extend \(R\) using conjugate partners outside \(V\)); basis change and signs are Clifford realizable. Equivalently, the ordered Pauli products have identical commutation and square relations, so the representation on \(V\) can be used without constructing the Clifford.

### Input weights and affine signs

Let \(S\) be the unsigned input stabilizer space with its signed generators. Center dephasing commutes with every \(G_j\) and \(O\). For any stabilizer Pauli \(v\in S\cap R\), its sign imposes an affine constraint on the joint central eigenvalue \(z\in\mathbb F_2^c\). These are all the constraints and \(z\) is uniform on their solution space: the Fourier expansion of a joint center projector has input expectation zero off \(S\cap R\) and its signed-character value on that intersection. Write the solution space as \(z=z_0+Ly\), with \(y\) uniform on \(\mathbb F_2^f\). All remaining central signs are affine linear in \(y\).

The conditioned active density also has an explicit signed stabilizer description. Project \(S\cap V\) onto the active labels and choose a basis \(v_1,\ldots,v_q\) of the image, with signed representatives of the corresponding original stabilizers. It is isotropic, so \(q\le k\). Let \(A_i\) be their Hermitian active lifts and let \(s_i(y)\) be the signed affine bits, incorporating their constant phases. Then
\[
\rho_y=2^{-k}\prod_{i=1}^{q}(I+(-1)^{s_i(y)}A_i).
\]
Indeed, before conditioning, only the terms in \(S\cap V\) can contribute to an active Pauli expectation times a central projector. After conditioning, all stabilizer lifts of the same active label give the same sign since their quotients are central stabilizers with eigenvalue \(+1\); the signed expectations are then exactly those of the displayed normalized density. In particular the trace against one active Pauli is zero unless its label lies in \(\operatorname{span}(v_i)\). If it does, the trace is an explicitly computable constant Pauli phase times an affine \((-1)\)-sign. This test uses only elimination, not a \(2^k\)-dimensional vector.

In the sector \(y\), write \(P_{ja}(y)=(-1)^{\ell_{ja}(y)}P'_{ja}\) and \(O(y)=(-1)^{\ell_O(y)}O'\). All active gates are unitary even after conditioning. Thus \(\beta\) is the *normalized uniform* average of the conditioned physical biases. This normalization will not acquire a factor exponential in the Hadamard count.

## 2. Small chronological center interfaces

Make one event for input preparation, one per gate, and one for the final trace. Let \(L_j\) be the span of homogeneous coefficient rows of all forms used in event \(j\); include the \(s_i\) at the input and \(\ell_O\) at the readout. The center interface after event \(j\) is
\[
W_j=\left(\sum_{i\le j}L_i\right)\cap\left(\sum_{i>j}L_i\right),\qquad w=\max_j\dim W_j.
\]
For a *uniform* \(y\), a vector of evaluations in the past row span and one in the future row span are conditionally independent given their common evaluations on \(W_j\). To prove this, complete a basis of \(W_j\) separately to bases of both spans; the combined nonrepeated rows are independent. Their evaluation bits are independent uniform bits, and affine constants do not affect this argument.

Maintain the mean active density conditioned on its \(W_j\)-address. Given the previous interface and the next event rows, enumerate the \(2^{\dim(W_{j-1}+L_j)}\) joint addresses. Use the old conditional mean for that address and apply the event's active conjugation (or take the final trace). The new interface is contained in \(W_{j-1}+L_j\): a row shared after the event is \(a+\ell\), with \(a\) in the old past and \(\ell\in L_j\); since \(a+\ell\) is in the new future, \(a\) is in the old future and hence in \(W_{j-1}\). Each new address has the same number of refinements, and conditional independence of the earlier density from those additional rows justifies the update by averaging. The cost of this exact algorithm in written bit size \(B\) is
\[
2^{w+O(k+d)}\operatorname{poly}(B).
\]
The input step uses at most \(q\le k\) forms, and the readout uses one. The rank tests and transitions are found by binary elimination, not by searching for a good basis of the random coordinates. The maximum interface width is invariant under a change of coordinates on the allowed affine center. Exact arithmetic can use dyadic Gaussian rationals, with denominator exponent at most polynomial in the circuit and row dimensions. As a separate distinction, \(k=O(\log B)\) alone always yields a randomized polynomial-time additive estimator by drawing uniform \(y\)'s and evaluating the bounded conditioned biases; this is not asserted to be deterministic in general.

## 3. A signed one-Gauss regime without small \(k\) or small \(w\)

The following rule tests local gates after the input's affine center constraints have been substituted. Let \(r_j\) be the rank of the active projections of the \(d_j\) labels at gate \(j\). Choose independent Hermitian active Pauli generators \(D_1,\ldots,D_{r_j}\) from their span. Every other active label is a product of these, with a fixed sign obtained by Pauli multiplication. If eigenvalue bit \(u_i\) denotes eigenvalue \((-1)^{u_i}\) of \(D_i\), the \(d_j\) required signed eigenvalues \(-1\) first fix the \(r_j\) independent bits
\[
u_i=1+e_i(y)
\]
with affine \(e_i\). The other conditions, after substitution, are at most \(d_j-r_j\) affine equalities in \(y\). When they are false the projector is zero. When they are true the projector selects the indicated joint eigenspace. This implements the tests directly by field elimination, including repeated labels and \(-I\) signs.

* **Rank zero:** \(G_j(y)=\pm I\), so its action by conjugation is always the identity.
* **Rank one:** Let \(\eta_j(y)\) be the product of the indicators of all remaining affine equalities. Its degree is at most \(d_j-1\le2\). If enabled, \(G_j(y)=(-1)^{e_1(y)}D_1\); if disabled, it is \(I\). For any tracked Pauli \(Q\), conjugation therefore preserves its label and multiplies it by the sign \((-1)^{\eta_j(y)\omega(D_1,Q)}\).
* **Always-enabled rank two:** Suppose all remaining equalities are identities on the allowed center. Write \(D_1,D_2\) for its independent commuting Paulis and \(a=\omega(D_1,Q)\), \(b=\omega(D_2,Q)\). On a joint eigenstate the two factors of the conjugation give the phase \((-1)^{(u_1+e_1)(u_2+e_2)+(u_1+a+e_1)(u_2+b+e_2)}\). Thus
\[
G_j(y)^\dagger QG_j(y)=
 (-1)^{ab+b e_1(y)+a e_2(y)}\,Q D_1^{b}D_2^{a}.
\]
The Pauli label update is independent of \(y\); signs remain affine, up to a constant Pauli phase.
* An identically disabled gate can also be discarded. For any rank, a branch whose current \(Q\) commutes with all active labels at the gate passes unchanged.

After backward conjugation through only these cases, one Pauli label remains along with a quadratic sign polynomial. Evaluate its input trace by the polynomial stabilizer row test in §1, including the additional affine signs from that trace and the final readout. The only expectation left is a uniform binary quadratic Gauss sum, computed exactly by pairing the polar form and testing the residual radical. There is no enumeration of center assignments or active basis states. This is an exact polynomial-time subclass, even if both \(k\) and \(w\) are unbounded.

For \(b_*\) other gates, expand only those gates as Pauli sums. For a term indexed by a subset of the \(d_j\) projectors, its active Pauli is their product, its central sign exponent is affine, and its constant coefficient is dyadic; use both the left and right sums when conjugating. A branch multiplies at most \(2^{2d_j}\) before any equal-label combination or commutation pruning. Each remaining terminal branch still uses a quadratic Gauss sum and exact dyadic weight (allowing an intermediate fourth-root phase). This is a directly observable-specific exact algorithm in bit time
\[
2^{2d b_*}\operatorname{poly}(B).
\]
Its cost falls to a polynomial when \(b_*=O(\log B)\), independent of \(k+w\); the actual number of branch nodes can be smaller. The error in physical \(\beta\) and in \(p_{\rm acc}\) is zero. In particular this states a positive compiler target without requiring that residual sign masses be small in an unsigned norm.

## 4. Stress and a limitation of the interface hypothesis

For \(m^2\) active qubits \(j=(i,l)\) and \(2m\) independent center bits \(z_i,w_l\), start active qubits in \(|0\rangle\) and center qubits in \(|+\rangle\). On each active \(j\) first apply an \(X_j\) reflection controlled by \(z_i=w_l=1\); after all such gates apply the analogous \(Z_j\) reflection, also on each \(j\). Read the product of active \(Z\)'s (a single \(Z\) after a CNOT parity computation). These are ordinary Toffoli and CCZ gates respectively; the center is never modified. The joint active span has \(k=m^2\), while the interface between layers has dimension \(w=2m\). All non-Clifford reflections have active rank one. Heisenberg conjugation for the product readout gives
\[
\beta=\mathbb E_{z,w}(-1)^{(\sum_i z_i)(\sum_l w_l)}=1/2
\]
by a single rank-two Gauss sum. This example separates the two sufficient criteria in this note; it does not assert that others fail.

As a separate limitation, small \(k\) alone does not make *exact* simulation easy. Take a width-five permutation branching program for a 3-CNF via Barrington's theorem (a balanced AND of clauses has bounded fan-in, logarithmic depth). The polynomial program can have one start state and fixed, distinct outputs for true and false. Use three active bits to encode its five states so the two output states differ on a distinguished bit. Keep input-assignment qubits uniform controls in \(|+\rangle\). Each instruction applies one fixed permutation to the active states and then a second permutation controlled by one input bit. A three-bit permutation can be compiled into a constant sequence of adjacent Boolean cube transpositions; each such transposition uses a Toffoli on three active bits with suitable complemented controls. When the instruction adds a control, a controlled Toffoli can be decomposed using one clean active helper \(e\) by computing \(e=b x_1\), applying the Toffoli controlled by \(e,x_2\), then uncomputing \(e\). Convert each Toffoli to H–CCZ–H on its target. No operation after preparing the assignment qubits changes them or applies a non-diagonal gate there. After absorbing the Cliffords, every noncentral Pauli is then on at most four active qubits; the assignment labels are still isotropic. Thus \(k\le4\). The acceptance probability is exactly \(\#\mathrm{SAT}/2^f\), where \(f\) is the assignment size. This is a polynomial reduction for exact evaluation. In particular it says nothing against a deterministic constant-additive estimator or the bounded-error decision problem; the normalized gap between adjacent counts is exponentially small.

The genuine nine-qubit full-H, repeated 3-regular stress from [FactorRegularEchoStress.md](FactorRegularEchoStress.md) has \(k=9\), \(c=f=w=0\), and every one of its 18 CCZ gates has active rank three. Its exact physical \(\beta=3309/8192\) is independently checked in the Pauli form, but neither sufficient criterion gives a polynomial bound for a growing family of such circuits. There is no arbitrary-circuit compilation bound on \(k+w\) or \(b_*\) here. That is a missing step, not an asymptotic inference from this one circuit.

## 5. Verification and context

Run \(\texttt{python3 verify_factor_central_pauli_readout.py}\) in ordinary mode (not \(\texttt{-O}\)). The self-contained checker uses exact dyadics and independently contracts 80 conjugated stabilizer-input circuits on dense Gaussian integer vectors against the center-interface and Gauss algorithms. It also checks 48 mixed rank-one, always-enabled rank-two, variable rank-two and rank-three examples against dense contraction, with up to 4,096 retained branch histories. The long interface fixture has 80 free center bits, \(k=w=1\) and exact bias \(1/67108864\); the large Gauss fixture has \((k,w)=(64,16)\), rank-one gates and exact bias \(1/2\). In the genuine regular stress case the independent dense observable is used to check the physical value, not to assert an efficient reduction from unbounded \(k\).

The symplectic sector reduction itself is standard. A closely related primary source is Gunderman, Jena and Dellantonio, [*Minimal qubit representations of Hamiltonians via conserved charges*](https://arxiv.org/abs/2308.01986), which reduces Pauli Hamiltonians to conserved-charge sectors. This note uses that algebra for an ordered gate stream, accounts for the weights and chronological interfaces of its signed affine central characters, and gives the local low-active-rank conjugation/Gauss criterion. It does not claim a new symplectic normal form or universal classical stabilizer simulation. The width-five reduction uses [Barrington's theorem](https://people.cs.umass.edu/~barring/publications/bwbp.pdf); for the standard counting-complexity comparison see [Valiant](https://doi.org/10.1137/0208032).
