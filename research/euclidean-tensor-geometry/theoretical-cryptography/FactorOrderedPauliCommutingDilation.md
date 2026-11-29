# Ordered Pauli commuting dilations: a sharp normalization bound

**Scope.** An exact reduction of an ordered Pauli-rotation circuit to a commuting layer with a known input-independent postselection probability, and a sharp converse for *wordwise constant-amplitude* dilations. For the standard Clifford+T gate set the reduction gives a uniform, exact deterministic simulation in time exponential only in one explicit binary rank. The converse does not rule out output-specific compilers, cancellations between selector words, or other classical algorithms. It does not settle P versus BQP.

## Conventions and tradeoff

Write U = R_1 ... R_m, with R_j = exp(i theta_j P_j), where P_j are signed Hermitian Pauli operators. Indices are the written algebraic order (with the rightmost gate acting first). Set Gamma_ij = 1 if P_i and P_j anticommute, 0 otherwise. Let G be the strict *lower* triangle of Gamma and let r = rank_F2 G. Write D = 2^r.

1. In polynomial time one can construct Hermitian Pauli operators Q_j on r ancillary qubits so that all axes P_j tensor Q_j commute. With V their ordered product of rotations at the same angles, there is the exact operator identity
   \[
   (I\otimes\langle+^r|)\,V\,(I\otimes|0^r\rangle)
   = D^{-1/2}U.
   \]
   This preserves any conditional output decision gap exactly, but the postselection event has probability D^{-1} on *every* input.
2. More generally let Q_j be Hermitian involutions on any ancillary Hilbert space, with Q_i Q_j = (-1)^Gamma_ij Q_j Q_i, and let phi, psi be unit vectors. Write W(a) = Q_1^(a_1) ... Q_m^(a_m). If the amplitude <phi|W(a)|psi> is a common lambda for all a, then |lambda| <= D^{-1/2}. This is sharp. Even if the pointwise condition is weakened to
   \[
   \mathbb E_{a\in\mathbb F_2^m}
   \big|\langle\phi|W(a)|\psi\rangle-\lambda\big|
        \le \epsilon|\lambda|,\qquad 0\le\epsilon<1,
   \]
   the reference normalization satisfies |lambda| <= D^{-1/2}/(1-epsilon).
3. When every theta_j is a multiple of pi/8, a single Pauli expectation on a stabilizer input has an exact deterministic algorithm in 2^r poly(N) **bit time**, for circuit encoding length N. There are at most 2^r explicitly indexed Clifford overlaps to read; no nonuniform good-index advice or postselection oracle is required. In particular the promise r = O(log N) gives a polynomial-time deterministic simulation for this output task.

## Construction

Use binary elimination to factor G = Z^T X, where X, Z have r rows. Let x_j, z_j be their columns. Take Q_j = X^(x_j) Z^(z_j), where the X product is placed to the left of the Z product. The diagonal identity z_j dot x_j = G_jj = 0 makes Q_j Hermitian with square I. The commutator between Q_i and Q_j is G_ij + G_ji = Gamma_ij, so the extended axes commute.

For any selector a, multiplying the Q_j in written order produces no sign: the sign in normal ordering is the sum of a_i a_j z_i dot x_j over i < j, and those entries of G are zero. The result is X^(Xa) Z^(Za), whose matrix element from |0^r> to <+^r| is always D^(-1/2). Expanding each rotation as cos(theta_j) I + i sin(theta_j) times its axis proves the displayed operator identity coefficient by coefficient. Since U is unitary, the squared norm of the selected output is D^(-1), independent of input and angles.

## Optimality via a finite Walsh block

This argument uses only the pairwise prescribed signs and Q_j^2 = I, not that the Q_j are Paulis. Reordering gives
\[
 W(a)W(b)=(-1)^{a^TGb} W(a+b),\qquad
 W(a)^\dagger=(-1)^{a^TGa}W(a).
\]
Choose subspaces L,R complementary respectively to the left and right kernels of G. Each has dimension r and a^T G b restricted to L x R is a perfect pairing. For any translates A=u+L and B=v+R define the D by D matrix
\[
 M_{ab}=\langle W(a)\phi,W(b)\psi\rangle
       = (-1)^{a^TGa+a^TGb}\langle\phi|W(a+b)|\psi\rangle,
       \quad a\in A,\ b\in B .
\]
Since M is a product of two D-column matrices of unit vectors (with the first adjointed), its trace norm is at most the product of their Hilbert-Schmidt norms, hence <= D. This remains valid for infinite-dimensional ancillary Hilbert spaces by restriction to the span of the columns.

The sign array H_ab = (-1)^(a^T G a + a^T G b) is a Walsh matrix up to row and column signs even on translates. Thus H / sqrt(D) has operator norm one. Trace-norm duality gives
\[
 \|M\|_*\ge \left|\frac1{\sqrt D}
    \sum_{a\in A,b\in B}\langle\phi|W(a+b)|\psi\rangle\right|.
\]
For constant amplitudes the right side is |lambda| D^(3/2), proving the sharp upper bound. For the relative-mean hypothesis, average over independent uniform translate offsets u,v. Each fixed selector pair sum becomes uniform in F2^m, so some translates have average absolute deviation at most epsilon |lambda|, counting pairs with multiplicity. For these translates the right side is at least (1-epsilon)|lambda| D^(3/2), proving the robust assertion. This does not equate a reference scale in the approximate case with actual postselection success: a uniform mean over selectors is not an operator norm guarantee.

## Output readout and bit cost

Let s be the stabilizer input, let O be the output Pauli, and write P' for the projector |+^r><+^r|. The constructive identity implies
\[
 \langle s|U^\dagger O U|s\rangle
 =D\,\langle s,0^r|V^\dagger (O\otimes P')V|s,0^r\rangle
 =\sum_{v\in\mathbb F_2^r}
   \langle s,0^r|V^\dagger (O\otimes X^v)V|s,0^r\rangle .
\]
Here P' = D^(-1) sum_v X^v, so the denominator cancels exactly, rather than being estimated to exponential relative precision from experiment.

For fixed B = O tensor X^v, let A_i = P_i tensor Q_i and determine the active set by the binary commutators of A_i with B. Because the A_i mutually commute, this is enough:
\[
 V^\dagger B V
   = \left(\prod_{i:[A_i,B]\ne0} e^{-2i\theta_i A_i}\right)B.
\]
Each doubled-angle factor is a Clifford for theta_i in (pi/8) Z. Its standard Clifford description, including phase, is constructible with polynomially many gates by bringing its Pauli axis to a single Z. Thus each summand is one phase-sensitive overlap of two stabilizer states. Stabilizer affine-quadratic normal forms compute such overlaps exact in polynomial bit time. They are either zero or eighth roots of unity times powers of 1/sqrt(2), with exponent bounded by the total qubit count. A common denominator of polynomial bit length suffices for the 2^r terms; the summation adds at most r bits to the numerator growth. The comparison with a rational output threshold is exact by signs and integer squaring in Q(sqrt(2)); a constant error decision gap would also suffice.

For a Clifford+T circuit, push the Clifford factors to the left, conjugate O by that Clifford, and absorb global T phases. This yields the stated Pauli-rotation model with theta_i = +/- pi/8, so no exponentially precise gate approximation is inserted. The decomposed form and G are both uniformly constructible from the supplied gate list. Computational-basis or other efficiently described stabilizer inputs are allowed; no general state preparation claim is made.

## What this does and does not resolve

This ranks the ordered-word compiler's gap, character count, and retrieval cost separately. The gap of the conditional decision is exactly preserved for any m, but the cost to recover it uniformly by this construction is 2^r, and the selected probability cannot be larger for a wordwise constant-amplitude dilation. No hypothesis on the physical pairing or output width appears in the lower bound. Conversely, r is a property of a supplied decomposition, not an invariant of the implemented circuit: alternating X and Z axes on a single qubit have r=m-1 (the strict lower triangle has every subdiagonal entry 1), while the full symmetric Gamma has rank only two. This example is trivially simulable without commuting dilation. A semantic compiler may rewrite the circuit, arrange cancellations, or retain only output-relevant words; none is treated by the converse. A general gap-preserving poly-size route for all BQP circuits is not obtained.

Commuting computation with terminal postselection is classical prior context, notably Bremner–Jozsa–Shepherd, [arXiv:1005.1407](https://arxiv.org/abs/1005.1407); the unrestricted postselection class does not supply an inverse-polynomial selection probability. Zhang–Zhang, [PRX Quantum 6, 010337](https://doi.org/10.1103/PRXQuantum.6.010337), give low-magic-depth simulation results and one-layer limitations. The exact readout above uses the special pi/8-multiple **Pauli-rotation** submodel, not arbitrary commuting or diagonal phases. For stabilizer quadratic forms, see Dehaene and De Moor, [Phys. Rev. A 68, 042318](https://doi.org/10.1103/PhysRevA.68.042318). The new scope claimed here is the strict-triangular rank and its normalization bound in the explicit wordwise model, together with its constructive readout, not the existence of postselected commuting universality or a general lower bound.

Finite replay: run python3 verify_factor_ordered_pauli_commuting_dilation.py (normal mode). It checks every ordered word and cocycle pair in fixed small instances, translated Walsh Gram matrices, and exact algebraic Heisenberg comparisons for original and projected circuits. The proof is not an inference from the replay.
