# Code-sandwiched stabilizer maps and signed norm certificates for readout truncation

**Scope.** This is a deterministic physical-error certificate for a stabilizer-map approximation to the actual backward observable of a Clifford/CCZ circuit. It keeps signed stabilizer maps, not just individual Paulis or a single Clifford. It incorporates both exact restriction to the known forward code and two computable operator-norm bounds on the remaining discarded map. The method is not guaranteed to find a sufficiently small representation on arbitrary BQP circuits.

## 1. Stabilizer maps, including their absolute scale

Use the **unnormalized** vectorization \(\mathrm{vec}(A)=\sum_{u,v}A_{uv}|u\rangle|v\rangle\) on output and input copies. Call \(A\ne0\) a stabilizer map if \(\mathrm{vec}(A)\) is a scalar times a pure stabilizer vector. This includes Cliffords, stabilizer code projectors, and their products. Products of two such maps are zero or another scalar stabilizer map: contract the two identified registers with Bell stabilizers, incorporating the known normalization of the contraction. Such contractions, exact signs, and traces can be evaluated by Clifford/stabilizer projection arithmetic; a trace uses the same Bell contraction between the remaining input and output. The affine-quadratic stabilizer normal form also lets us merge proportional atoms with exact relative phase. Keeping a full signed phase convention, rather than just projective tableaus, is required.

If \(\mathrm{vec}(A)=c|\phi\rangle\) with \(\phi\) normalized, a reduced density of this stabilizer state is a uniform stabilizer code projector. Consequently there are computable stabilizer projectors \(P_A,Q_A\) onto the domain and range of \(A\), each of rank \(2^q\), and
\[
 A^\dagger A=|c|^2\,2^{-q}P_A,\qquad
 AA^\dagger=|c|^2\,2^{-q}Q_A.
\]
The domain projector is the conjugate of the right reduced Choi projector in the chosen basis. Thus each atom is a scaled partial isometry of exact operator norm \(|c|\,2^{-q/2}\). A normalized Choi norm alone does not give this physical scale without the code rank.

To conjugate one atom by a self-adjoint reflection \(G=I-2\Pi\) in a stabilizer projector, use
\[
 G^\dagger A G=A-2\Pi A-2 A\Pi+4\Pi A\Pi .
\]
Every term is zero or one stabilizer map. A Pauli-eigenspace projection on the input copy uses the transpose of its projector. For decomposition into dyadic reflection and ordinary Clifford gates the number-field operations, including phases, use \(\mathbb Q(\sqrt2,i)\) with polynomial bit length for polynomially many retained atoms and gates. At most four raw terms are added per atom at a reflection, and an ordinary Clifford conjugation changes one atom to one.

## 2. Restrict to the actual input code at every truncation

Let \(\rho_i\) denote the true state after chronological gate \(U_i\), and \(S_i\) a known stabilizer code projector satisfying \(\rho_i=S_i\rho_iS_i\). These can be the conservatively transported codes from [FactorPauliQuotientTransfer.md](FactorPauliQuotientTransfer.md), or any sharper codes accompanied by a valid proof of their support property. When the working backwards estimate at cut \(i\) is \(A_i\), first form
\[
 B_{i-1}=S_{i-1}U_i^\dagger A_i U_iS_{i-1}.
\]
Each known map atom can be sandwiched exactly, then merged or removed if zero. This is an exact equality for the expectation on the actual state, even when the operators outside its code change drastically. For example \(Z\) has full domain and range but its sandwich by the \(|+\rangle\) projector is exactly zero; separate domain/range intersection bounds would not see this sign cancellation.

If some remaining atoms \(D_{i-1}\) are dropped and \(A_{i-1}=B_{i-1}-D_{i-1}\), then starting from \(A_m=O\) gives the exact signed telescope
\[
 \operatorname{Tr}(\rho_m O)-\operatorname{Tr}(\rho_0 A_0)
 =\sum_{i=1}^m \operatorname{Tr}(\rho_{i-1}D_{i-1}).
\]
Thus any certified bounds \(\Delta_{i-1}\ge\|D_{i-1}\|_{\rm op}\) add directly in physical bias units. There is no exponential prefactor from an unnormalized amplitude sum. Corrections computed independently on a known prefix can be included as exact signed terms instead. The final expectation on the original stabilizer input is again a stabilizer contraction.

## 3. A weighted domain/range certificate

Write \(D=\sum_j A_j\) for a specific discarded list **after** exact code sandwich, phase merge, and deletion of zero atoms. Absorb a coefficient's complex sign into its partial isometry and let \(\nu_j=\|A_j\|_{\rm op}\). With domain \(P_j\), range \(Q_j\) and partial isometry \(V_j\), \(A_j=\nu_j Q_j V_jP_j\). Factor through the direct sum of the domains, apply each \(V_j\), and then sum from the ranges, putting a factor \(\sqrt{\nu_j}\) on each side. This gives
\[
 \|D\|_{\rm op}\le
 \sqrt{\left\|\sum_j\nu_jP_j\right\|_{\rm op}
             \left\|\sum_j\nu_jQ_j\right\|_{\rm op}}.
\]
Each of these positive frame operators has a sharper computable upper bound than the unweighted atom magnitude sum when its supports have small mutual angles. For example the first is bounded by the spectral radius of the symmetric nonnegative matrix
\[
 M_{ij}=\sqrt{\nu_i\nu_j}\,\|P_iP_j\|_{\rm op}.
\]
Indeed the nonzero spectrum of the frame operator is that of the block Gram operator on the direct sum of domains, and the norm of its \((i,j)\) block is the displayed scalar. Bounding norms of the block-vector components by this nonnegative scalar matrix proves the estimate. In particular the spectral radius is at most
\[
 \max_i\sum_j\nu_j\|P_iP_j\|_{\rm op},
\]
by diagonal similarity with the positive vector of \(\sqrt{\nu_i}\) (omit zero atoms). The same formula applies to the ranges.

For a pair of stabilizer codes, \(\|P_iP_j\|_{\rm op}\) is zero if their shared unsigned subgroup has a sign conflict. Otherwise it is \(2^{-h/2}\), where \(h\) is the rank of the binary commutator pairing of their generator spaces. This follows from the exact compressed-projector identity in [FactorPauliBlockEnvelope.md](FactorPauliBlockEnvelope.md): \(P_iP_jP_i=2^{-h}\) times a nonzero stabilizer projector. For real dyadic atoms the row bounds use binary elimination and fixed-field arithmetic. In general, outward dyadic bounds on \(\nu_j\) can be obtained by square comparison before evaluating the monotone row formula, avoiding a joint field generated by many unrelated square roots. This costs polynomial time in the written sizes and required precision. Before outward rounding the row bound never exceeds the ordinary sum of magnitudes. If both families of supports are pairwise orthogonal, the exact answer is the maximum of the individual norms; the row formula attains it.

## 4. Signed spectral moments from common Choi stabilizers

The frame bound ignores signs between distinct atoms. A complementary bound uses signs through moments of \(H=D^\dagger D\). Let \(T\) be the common **signed** stabilizer subgroup of the Choi vectors of all nonzero atoms \(A_j\) in the list. Take the unsigned projection of this subgroup onto the input copy; denote its binary symplectic rank by \(2s\). The common signed subgroup is available by intersecting unsigned spaces and imposing agreement of the sign characters, not by enumerating group elements.

For each \(v\) in this projection there exist a Pauli \(P_w\) on the output copy and a single sign such that
\[
      P_w A_j P_v^\dagger=\pm A_j
\]
with the same sign for every \(j\). This is the vectorization relation for \(P_w\otimes\overline{P_v}\); the sign of the conjugate Pauli is included exactly. It follows that \(H\) commutes with every \(P_v\) in the projected space. The \(s\) symplectic pairs in it act as a full \(s\)-qubit Pauli algebra after a Clifford change of basis. Thus \(H\) is the identity on those \(s\) factors tensored with some positive matrix, even if that matrix is still large. In particular its largest eigenvalue has multiplicity at least \(2^s\). For every integer \(p\ge1\),
\[
    \|D\|_{\rm op}\le
    \left(2^{-s}\operatorname{Tr} H^p\right)^{1/(2p)} .
\]
This trace is **not** an average over all \(2^n\) dimensions. The multiplicity \(2^s\) is rigorously removed while all remaining trace terms keep their signs. Compute it by expanding the \(2p\) lists of stabilizer maps, composing each term as in §1, and taking its exact trace. For fixed \(p\) this is polynomial in the written list sizes. Its relative upper factor above the true norm is at most \((\operatorname{rank}(H)/2^s)^{1/(2p)}\) when \(D\ne0\); there is no claim that either that effective rank or a useful \(p\) is generically small. Exact upper rounding of the final root is by power comparison. Take the better of this bound and the frame bound.

For polynomially bounded atom lists and fixed moment order, one can therefore build and check such a backwards estimate deterministically. It is only a successful decision procedure on instances where the resulting sum of bounds is small enough; on usual \(p_{\rm acc}\le1/3\) versus \(p_{\rm acc}\ge2/3\) instances, a physical \(Z\)-bias error strictly less than \(1/3\) suffices. The argument does not imply short successful lists or a deterministic finder for them in general.

## 5. Verification and range

The supplied \(\texttt{verify_factor_code_sandwiched_maps.py}\) uses the real signed-affine (CSS Choi) subclass for exact finite examples; the proof above permits general stabilizer map atoms, including phases outside the real subclass. It compares 120 exact map products and traces to independently formed dense integer matrices, including 23 zero products, and checks the input sandwich that annihilates \(Z\) on \(|+\rangle\).

* With 64 orthogonal rank-one domains/ranges, the frame bound is \(1/8\) while the atom magnitude sum is \(8\). With 16 projections from each of two mutually unbiased 8-qubit bases, it certifies \(1/4\) instead of \(4\) by the nonzero angles, not by a claim that all supports are orthogonal.
* On 20 qubits, the sum of two Clifford atoms \((X+Z)/8\) on one qubit times a common cyclic Clifford permutation on the other nineteen has a common Choi input symplectic rank of 38. The exact fourth-moment expression after removing the multiplicity is \(1/512<(1/4)^4\); the uncorrected frame bound is \(1/4\). This uses signed mixed terms in the moment.
* For the genuine regular nine-qubit full-H stress circuit, exact affine-map propagation returns \(3309/8192\) and reaches 61,364 atoms. A simple norm-magnitude cap of 64 already fails the first frame error test. This is a limitation of that truncation rule, not proof that no small representation or useful other certificate exists.

Stabilizer Choi and projector representations themselves are standard (see [Seddon and Campbell on stabilizer-preserving operations](https://arxiv.org/abs/1901.03322), and [Aaronson and Gottesman](https://arxiv.org/abs/quant-ph/0406196)). [Wang and Li](https://arxiv.org/abs/2611.07545) connect Pauli truncation to operator stabilizer entropy and give propagation errors for Pauli truncation. The bounds here apply instead to signed lists of general stabilizer maps, after exact restriction to the actual input code, using their domain/range angles and common Choi symmetries. None of the finite fixtures proves \(P=BQP\).
