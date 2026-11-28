# Addendum: four Hadamards versus eight for exact global gap certification

This strengthens the fixed-threshold [global gap classification](https://github.com/mxym/math/blob/4fae2b2d3fb13eabb087bb726ff642e09e93de34/research/euclidean-tensor-geometry/theoretical-cryptography/FactorGlobalAcceptanceGap.md). The task asks whether all states of the specified input register have acceptance probability outside (1/4,3/4), for an explicit reversible-classical-plus-H circuit. The endpoints are **included** in the valid set.

* With at most **four total H gates**, the all-quantum-state version is **coNP-complete**. Its robust promise version, in which violations must reach [3/8,5/8], is also coPromiseNP-complete (the same reductions give a coNP-hard subclass).
* With at most **eight total H gates**, the exact all-state version is already **PSPACE-complete**. The exact eigenstate-only version is also PSPACE-complete at eight H gates.
* This does not settle five, six, or seven H gates, and the four-H coNP argument is not an upper bound for the eigenstate-only version.

These are classifications of a global certification task, not a complexity-class separation or any resolution of P versus BQP.

## Four H: cyclotomic principal witnesses

Pad a circuit with fewer H gates to four using extra Hadamards on fresh ancillas which never interact and are not measured. This does not change its acceptance operator. Let the matrix of accepting amplitudes on input computational basis strings, with fixed zero ancillary input, be B/4. The entries of B are integers, obtained by following and adding the signs of the sixteen paths from any requested column. Rows that fail the output predicate can equivalently be kept as all zero. The acceptance operator is M=BᵀB/16. The extreme acceptance condition M≤I/4 is then equivalent to ||B||₂≤2, and equivalently to the integer symmetric dilation

    D_B = [[0, B], [Bᵀ, 0]]

being cyclotomic (all eigenvalues in [−2,2]). The upper extreme M≥3I/4 is the same test for the rejecting amplitude matrix, since its acceptance operator is I−M. Although these matrices are exponentially large, one entry of either dilation is polynomial-time computable from its two binary indices.

The [McKee–Smyth classification of minimal noncyclotomic integer symmetric matrices, Theorem 1, §§5.1–5.3](https://arxiv.org/pdf/0907.0371) gives a constant-size witness for failure. In fact a noncyclotomic integer symmetric matrix has a noncyclotomic principal submatrix of order at most 17. To see the bound directly from their proof, take an inclusion-minimal offending submatrix. The families with an entry of absolute value at least two have order at most three in §§5.1–5.2. Otherwise it is a charged signed graph. Either it has a one-vertex deletion contained in one of the finite maximal examples of order at most sixteen, or Proposition 8 bounds its order by ten. Switching, negation and permutation used in the classification preserve the absolute spectral radius. This application needs only the bound, not verification of any given list of exceptional graphs.

A certificate of failure of M≤I/4 is therefore at most seventeen basis coordinates of the dilation. Evaluate the indicated integer submatrix and test its spectral interval exactly, for example by the principal-minor criteria on 2I±D. Do the same for I−M≤I/4. Non-validity for all states is the conjunction of those two failures, and both witnesses together have polynomial encoding and verification cost. This proves membership of the exact all-state task in coNP. The robust version is its promise restriction and is in coPromiseNP. For hardness, turn a Boolean formula F(x) into the reversible deterministic acceptance bit F(x)∧z on the computational basis. If F is unsatisfiable then M=0. Otherwise there are orthogonal accepted and rejected basis states (use z=1 and z=0), whose equal superposition has acceptance 1/2. This is a witness for both the exact and robust violations, and uses no H gates. For coPromiseNP-hardness, apply ordinary Cook–Levin to the NP verifier for the complement of any coPromiseNP task; the reduction need only respect that task's original promise.

## Eight H: an endpoint attachment and two signed matchings

Use the same polynomially evaluable reversible computation of an exponential classical history as in the [main construction](https://github.com/mxym/math/blob/4fae2b2d3fb13eabb087bb726ff642e09e93de34/research/euclidean-tensor-geometry/theoretical-cryptography/FactorGlobalAcceptanceGap.md#pspace-hardness-of-both-exact-quantum-variants-with-at-most-11-h-gates): time T=2^a−1, forward permutation U_t on transition t−1 to t, and known initial work word u. All these local permutations, their inverse, and the input/output predicates have explicit polynomial-size reversible circuits; the compiled circuit does not compute the whole history. Quantum input coordinates in the main block are (t,z), a clock index and any work word.

Keep two disjoint edge matchings: even edges are (0,1),(2,3),…, and odd edges (1,2),(3,4),…. Their transitions pair basis states according to U_t. The odd matching leaves both endpoint times unpaired. On unpaired incorrect work words at time 0 and rejecting work words at time T, make its signed involution equal −1, instead of +1. Therefore the two negative-eigenspace projectors on the main block sum to

    E = (ordinary even propagation projector)
        + (ordinary odd propagation projector) + Q_in + Q_out.

In the accepting case E has a uniform accepting history vector in its kernel, with nonzero component at the one marked basis coordinate p=(0,u). In the rejecting case, the telescoping estimate of the main proof (now without the factor 1/4) gives E≥I/[2(T+1)²]. Explicitly, in the reverse-propagated basis write v_t=a_t u+b_t; the energy is at least half the sum of squared increments plus half of |a_T|²+||b_0||². Telescoping each coordinate sequence from its penalized end and Cauchy–Schwarz gives the stated bound.

Add a separate scalar path of r+1 auxiliary coordinates, r=2a. Attach its site 0 to p by one extra **odd** matching edge; p was a positively fixed coordinate of the odd involution. Color the auxiliary path edges alternately starting even at (0,1). This gives two global signed involutions P₀,P₁ on the full input basis: disjoint matched pairs are always swapped with positive entries, and only *fixed* coordinates have negative signs. Any unused binary labels are fixed by both, with one negative sign and one positive sign, to give energy one on that padding. Extend the marked-site and all-auxiliary-site diagonal projections Q_p and Q_aux by zero elsewhere, and put

    L = (I−P₀)/2 + (I−P₁)/2 + Q_aux/4 − Q_p/4.

A matching edge contributes diagonal +1/2 on both coordinates and off-diagonal −1/2. Thus the main diagonal block is E+Q_p/4. The auxiliary block K has diagonal 5/4 except the far endpoint 3/4, and neighbor entries −1/2; its first site has the normal 5/4 because it has both the attachment and its next neighbor. The only inter-block coupling is −(1/2)|p⟩⟨0_aux| and its transpose. Padding is positive and independent. K is strictly diagonally dominant and positive definite. As before its first inverse diagonal g comes from iterating x↦1/(5/4−x/4) r times starting at 4/3; hence 0<g−1≤(4/9)^r/3. The Schur complement is

    E − [(g−1)/4] Q_p.

In the rejecting case (g−1)/4<(1/2)2^(−2a), so this is positive semidefinite. In the accepting case the history vector gives a strictly negative expectation, since it has nonzero weight at p. This is the same ordinary min-max argument for the inclusive thresholds as before, now with only a one-coordinate attachment rather than a copy of the full history space.

Implement the acceptance operator M=I/4−L/16 by an exactly dyadic mixture of four projective tests. Use a probability of 1/16 to accept the complement of each of the two negative-eigenspace tests, 1/64 to accept the complement of Q_aux, 1/64 to accept Q_p, and 7/64 for unconditional acceptance. All other choices reject. The total acceptance operator is exactly as stated: the three complement tests add 9/64 to the constant 7/64. Six H gates make the fair branch bits, which are preserved thereafter.

The two matching tests share a **single pair** of H gates on one control qubit. First ignore the negative signs at fixed points and perform the H–controlled-permutation–H test for the underlying swap involution, selected classically by the branch bits. A fixed point would give control output zero, so flip that bit after the second H exactly on the marked negatively fixed points of the chosen matching. This produces the same negative-eigenspace projector as an actual signed involution: the swapped-pair subspaces and all fixed-point subspaces are orthogonal and invariant, and the conditional flip has the required effect only on the latter. All controls on data labels and coin bits are reversible classical. The other tests are diagonal. No signed phase gate or further H is needed. Exactly six branch H plus two shared probe H suffice.

Since ||L||≤5/2, every eigenvalue of M is below 3/4. The simulated decider rejects if and only if no eigenvalue of M lies above 1/4. Therefore exact global gap is PSPACE-hard for both all-state and eigenstate quantification, using only these eight H gates. The polynomial-space upper bounds in the main note apply unchanged.

Normal replay:

    python3 theoretical-cryptography/verify_factor_few_h_global_gap.py

This checks the amplitude-dilation relation and the signed-test, one-coordinate Schur and eight-H mixture identities on small exact circuits and clocks. The use of McKee–Smyth is a mathematical application of their classification, not a re-enumeration of their list.
