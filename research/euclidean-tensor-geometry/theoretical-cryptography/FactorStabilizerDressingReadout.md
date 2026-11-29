# Optimal stabilizer dressing and erasure for one Pauli readout

A polynomial-time, **fixed-input** recompilation of ordered Pauli rotations. It preserves the output expectation exactly for all rotation angles, not merely the decision threshold. The allowed move class has a unique maximal angle-erasure closure, followed by exact minimization of the strict chronological commutation rank. This can remove a linear number of obstructions left invariant by all full-unitary T-minimal rewrites. It does not optimize over arbitrary quantum rewrites.

## Input, moves, and theorem

Let \(U=R_1\cdots R_m\) be in **written algebraic order**, \(R_i=\exp(i\theta_i P_i)\), so \(R_m\) acts first. The input is a supplied stabilizer state \(s\), with binary stabilizer label space \(S\), and the readout is a single Pauli \(O\). An active list is any surviving subsequence, indexed by its inherited order. The following two moves are defined relative to its current axes.

1. **Safe dressing.** For slot \(j\), take \(c\in S\) that commutes with every current axis in a slot \(i\ge j\), including \(P_j\) itself. Replace \(P_j\) by \(P_j C\), where \(C\) is the signed stabilizer representative fixing \(s\) with eigenvalue \(+1\).
2. **Certified erasure.** If a safe dressing of \(P_j\) commutes with every current \(P_i,\ i<j\), and with \(O\), remove rotation \(j\). The dressing is only a certificate for this move.

Both are exact on the specified task for arbitrary independent angles. Compute the erasure fixed point by repeatedly solving the linear certificate conditions for each live slot, and call its final subset \(I_*\). This subset is unique and contained in the support of every circuit reachable by any allowed sequence of dressing and erasure. For a circuit on subset \(I\), form the strict lower-triangular matrix \(G_I\) of commutator bits in current written order, and the angle-flip space
\[
 T_I=\{([c,p_j]_{\mathrm{sp}})_{j\in I}:c\in S\},\qquad
 d_I=\dim\big((\operatorname{row}G_I+T_I)/T_I\big).
\]
There is a polynomial-time simultaneous dressing of \(I_*\) whose **strict rank** is \(d_{I_*}\). This rank is the smallest achievable among *all* circuits reachable by any interleaving of the two moves. In particular the [ordered commuting dilation](FactorOrderedPauliCommutingDilation.md) now needs only \(d_{I_*}\) auxiliary qubits and has true conditioning probability \(2^{-d_{I_*}}\), without needing a separate stabilizer-byproduct decoder. It preserves the conditional gap and for Clifford+T gives exactly computable readout in \(2^{d_{I_*}}\operatorname{poly}(N)\) deterministic bit time, including preprocessing, finding candidate characters, and evaluating them. In the promised range \(d_{I_*}=O(\log N)\), this is polynomial time.

## 1. Why the moves are exact

Just before \(P_j\) acts, a safe \(C\) still fixes the source state, since it commutes with every already applied (right-lying) rotation. Also \(P_j C\) is a Hermitian involution. Consequently both \(P_j\) and \(P_j C\) give the same vector when applied to that state, and the same is true after exponentiating each at angle \(\theta_j\). Safe dressing actually preserves the final **state** on the specified input, including its phase under the signed convention. The erased rotation, when dressed by its certificate, can be commuted past all factors left of it, and then has no effect on the \(O\) measurement. Erasure preserves the chosen readout, not necessarily the final state.

Every certificate is just one unknown \(c\in S\) with binary commutator equations:
\[
 \begin{array}{ll}
  [c,p_i]_{\mathrm{sp}}=0 & (i\ge j),\\
  [c,p_i]_{\mathrm{sp}}=[p_j,p_i]_{\mathrm{sp}} & (i<j),\\
  [c,o]_{\mathrm{sp}}=[p_j,o]_{\mathrm{sp}} .&
 \end{array}
\]
No state-vector simulation or measurement data is used. If a slot is eligible with one live set, it remains eligible whenever other slots are removed, since these moves only delete constraints.

Safe dressing also cannot change erase eligibility. In fact any simultaneous choice \(c_i\in S\) with \([c_i,p_k]_{\mathrm{sp}}=0\) for \(k\ge i\) is allowed independently: testing this condition after dressing other slots, or before, is identical because \(S\) is isotropic. Write the dressed axes as \(p_i+c_i\). A certificate \(e\in S\) for slot \(j\) after dressing is a certificate \(e+c_j\) before dressing, and conversely. The right-lying equations and the output equation follow directly; for \(i<j\) the only additional cross term vanishes because \(c_i\) commutes with \(p_j\) and every element of \(S\). The equivalence continues to hold on a surviving subsequence because all prior safe dressings are still safe under removing axes. Thus the projection of any successful move sequence onto its erasures alone is an allowed erasure sequence on the original labels.

For uniqueness, take any erasure sequence ending at a fixed point \(I_*\). If another sequence ever deletes a slot of \(I_*\), consider its first such deletion. Its then-live support still contains \(I_*\). Monotonicity gives eligibility at \(I_*\), a contradiction. So every reachable support contains \(I_*\), and any two closed supports must be equal. At most \(m\) passes with a deletion are necessary, each using a polynomial number of linear solves.

## 2. Exact minimum strict rank

Work on a live subsequence of length \(q\), relabeled in inherited order, and let \(F_k\le\mathbb F_2^q\) be the vectors supported on positions at most \(k\). Drop the subscript \(I\) for clarity. The \(j\)-th row \(g_j\) of \(G\) lies in \(F_{j-1}\). Under safe dressing the entire possible change in that row is
\[
 g_j\longmapsto g_j+\tau_j,\qquad \tau_j\in T\cap F_{j-1},
\]
independently per row. Indeed for \(i<j\) the term \([p_j,c_i]\) vanishes by safe dressing of slot \(i\), leaving precisely \([c_j,p_i]\); for slots \(i\ge j\) the profile of \(c_j\) is zero. Conversely any \(\tau_j\) in the stated intersection has a lift \(c_j\in S\) satisfying these safe constraints. The profile space \(T\) itself is unchanged by dressing.

Thus rank can never be less than the rank of the rows modulo \(T\), namely \(d\). To attain it, compute an echelon basis for \(T\) with **highest-index** pivots, and let \(L\) be the span of the standard coordinate vectors at its nonpivot slots. Then \(F_k=(F_k\cap T)\oplus(F_k\cap L)\) for every \(k\). Reduce each \(g_j\) at these pivots to its representative in \(F_{j-1}\cap L\), and lift its row change to \(S\) by linear elimination. The reduced rows lie in a complement of \(T\), so their actual (not just quotient) rank equals \(d\).

Finally \(d_J\le d_I\) for \(J\subseteq I\), even without a valid erasure. Coordinate projection sends \(T_I\) onto \(T_J\), hence descends to a quotient map. The rows of \(G_J\) are the coordinate projections of the corresponding rows of \(G_I\), with omitted rows then discarded. This cannot increase their quotient span dimension. Since \(I_*\) is a subset of every reachable support, the obtained rank is minimal over the entire move class, including arbitrary choices of dressing signs and erasure order. The optimization criterion is **strict rank**; it need not minimize more elaborate boundary-correction parameters over every intermediate circuit.

## 3. Quantitative gap-preserving family and scope

Take a distinguished readout qubit \(0\), a scratch qubit \(1\), and one spectator tag \(j+1\) for each of an even number \(m\) of marked rotations (use distinct indices after the scratch). Use written order \(Y_0\) followed by the \(m\) marked axes
\[
  Z_0 Q_j Z_{j+1},\qquad
  Q_j=X_1\ {\rm for\ odd}\ j,\quad Q_j=Z_1\ {\rm for\ even}\ j,
\]
with all angles \(\pi/8\), input all zero, and \(O=X_0\). All \(m+1\) axes are independent because of the distinct tags; in particular the [full-unitary T-minimal invariance](FactorIndependentPauliCosets.md) applies. Every source rotation directly anticommutes with \(O\), so there is no nontrivial removal by a readout light cone that uses only those original commutator bits. The strict rank is \(m\), as each subdiagonal entry is one. The input profile space is spanned by the \(Y_0\)-slot and the odd marked slots, and lies in the strict row space since the last marked slot is even. Thus the original \(d=m-2\).

On the specified input, however, when considering the first remaining marked slot each time, take \(C=Z_0\). It commutes with all marked past axes and cancels their \(Z_0\) component in the erased axis, leaving a certificate commuting with the only retained left rotation \(Y_0\) and with \(X_0\). The closure keeps exactly \(Y_0\), so the final strict rank is zero. The readout magnitude is \(1/\sqrt2\). This is an exact gap-preserving state-dependent reduction, not an example where the uncompiled circuit is intrinsically hard.

Known prior context includes the stabilizer-equivalent-axis rule and measurement-invisible elimination of Jung et al., [MASQ, arXiv:2611.22232v2](https://arxiv.org/abs/2611.22232v2), and Pauli-based circuit optimization in [PCOAST, arXiv:2305.10966](https://arxiv.org/abs/2305.10966). The elementary substitution and measurement-specific erasure are not claimed as new. The additional results here are simultaneous row control, the exact filtered quotient minimum, and the order-independent optimality over arbitrary interleaving in this stated single-terminal-readout move class. This is not an optimality claim for general MASQ schedules, extra discovered eigenstate relations at special angles, non-Pauli rewrites, or all BQP circuits. Low \(d_{I_*}\) is not guaranteed.

Finite replay: run python3 verify_factor_stabilizer_dressing_readout.py (normal mode, with the original dilation checker). It compares exact readouts, enumerates all erasure orders by support and, on small instances, all safe simultaneous dressings, and checks the tagged family.
