# Three-site barrier to the bounded excitation-action algorithm

[The two-body excitation-action theorem](FactorIntegratedExcitationAction.md) gives deterministic polynomial simulation of a specified bit at fixed error when the initial product source \(S\) and the off-excitation slope action \(L\) are bounded. It is natural to ask if one can admit three-site terms by also bounding a spectral norm of their centered coupling tensor. The following gives a negative barrier, even if one uses the matrix **nuclear norm** of each tensor flattening instead of its operator or Frobenius norm.

## 1. The proposed extension and the counterexample

Fix the all-zero product reference and let \(M\) be the number of 1's. For a Hamiltonian with terms of size at most three, remove its number-preserving part \(\sum_j P_j H P_j\) as in the two-body theorem, so \(H_\perp=H-\sum_j P_j H P_j\). The preserving part is a four-point phase average because three-site terms change \(M\) by at most three; it stays at most three-local. Expand \(H_\perp\) in reference-centered, bounded-norm local Hermitian directions, with a bounded list per site. Write \(D_i\) for one-body terms, \(J_2\) for its two-body coupling array and \(J_3\) for its three-body coefficient tensor. Use fully symmetric coefficient conventions \(1/2\) and \(1/6\) in the sums over ordered distinct sites. A possible strengthened action is
\[
  L_3=\int\!\left[\max_i\|D_i\|+\|J_2\|_{\rm op}
       +\max_{\rm flat}\|\operatorname{flat}(J_3)\|_*\right]dt,\qquad
  S=\int\sqrt{\operatorname{Var}_{0^n} H}\,dt .
\tag{1}
\]
Here a flattening has one site-direction index as row and the other two together as column, and \(\|\cdot\|_*\) is the sum of singular values. The displayed expansion is part of the model and bounds, not a hardness claim about optimizing over representations. For our examples it is explicit and reference centered. Every number-preserving piece is uncharged in (1), just as in the original two-body theorem.

**Theorem.** There is a uniform at-most-three-site vacuum-to-bit family with \(L_3=O(1)\) and \(S=\pi/\sqrt2\), whose bounded-gap decision problem is BQP-complete. All preparation terms of size three have nonnegative rational coefficients, commute within their segment, and have zero variance on the *original* vacuum throughout. The total integrated three-site nuclear action in (1) converges geometrically as the register grows. Conversely, no sector bound of the form
\[
        \|P_{j+1}H_\perp P_j\|
        \le C(j+1)\left(\max_i\|D_i\|+\|J_2\|_{\rm op}
                              +\max_{\rm flat}\|\operatorname{flat}(J_3)\|_*\right)
\tag{2}
\]
can hold uniformly even in the zero-source portion of this family. This theorem does not prove that P differs from BQP. An extension of the earlier deterministic simulation to all instances satisfying (1), however, would imply equality.

For \(a\ge2\), take \(a\) control qubits and \(a\) fresh targets. With \(Q_i=|1\rangle\langle1|_i\) let
\[
         H_a=\frac{1}{\binom a2}
                   \left(\sum_{1\le i<j\le a}Q_iQ_j\right)
                   \left(\sum_{k=1}^a X_{a+k}\right).
\tag{3}
\]
Every term touches two distinct control sites and one target site. Both \(Q_i\) and the target \(X\) are centered in the all-zero reference. Each term strictly changes \(M\) by one on any nonzero matrix entry, so \(H_\perp=H_a\). There are no lower centered orders in this chosen expansion. Despite the possible one- and two-body terms in an uncentered Pauli rewrite of a projector product, their induced lower orders cancel when recentered about the vacuum. Since \(Q_iQ_j\) kills the control vacuum, the variance on the original vacuum is zero.

On the subspace where all controls are 1, \(H_a\) is exactly the sum of the target \(X\)'s. Evolving from these controls and all-zero targets for duration \(\pi/2\) fills all targets, up to an irrelevant scalar phase. For a populated target Dicke state, the same calculation gives
\[
   \| P_{a+k+1} H_a (|1^a\rangle\otimes |D_k^a\rangle) \|
                            =\sqrt{(k+1)(a-k)}.
\tag{4}
\]
There are \(k+1\) deletion predecessors for each weight-\(k+1\) target string, and binomial normalization gives the square root. For \(k=\lfloor a/2\rfloor\) this is at least \(a/2\).

## 2. Exact small nuclear flattenings

Under the symmetric coefficient convention each ordered placement of an unordered control pair and a target carries coefficient \(b_a=1/\binom a2\). Put \(U_a\) for the all-ones \(a\)-by-\(a\) matrix and \(I_a\) for the identity. Decompose a one-vs-two flattening by its row-role and ordered column-roles:
* If the row is a target, the column labels are ordered distinct controls. This block is an all-ones \(a\)-by-\(a(a-1)\) matrix times \(b_a\) (zero columns with repeated controls can be omitted), of nuclear norm \(b_a a\sqrt{a-1}\).
* If the row is a control, the column contains a second control and a target. In one fixed ordering the block is \(b_a(U_a-I_a)\otimes\mathbf 1_a^T\). There are two column orderings. The eigenvalues of \(U_a-I_a\) are \(a-1\) once and \(-1\) with multiplicity \(a-1\); thus the nuclear norm in each ordering is \(2b_a(a-1)\sqrt a\).

The target-row and control-row groups have disjoint column roles. The control-row orderings are horizontal copies of the same block up to column permutation, so their row Gramian is twice that of one ordering. Thus the exact flattened nuclear norm is
\[
              b_a a\sqrt{a-1}+2\sqrt2\,b_a(a-1)\sqrt a
                             \le C/\sqrt a .
\tag{5}
\]
This bound allows all other site-direction rows and columns to be padded by zeros; by symmetry it holds for all three flattenings. Therefore the right side of (2) at \(j=a+\lfloor a/2\rfloor\) would be \(O(\sqrt a)\), contrary to (4). In particular a linear-in-size sector estimate cannot be recovered merely by using trace norms in place of spectral flattening norms.

## 3. Fixed-budget universal bit readout

Take \(b=2^h\ge2\) logical positions, each with two qubit rails, one intended initially occupied and one intended empty. First occupy two of the zero rails by concurrent one-site \(X\) terms for duration \(\pi/2\). This segment has slope action \(\pi/2\) and vacuum-variance source \((\pi/2)\sqrt 2=\pi/\sqrt2\). Repeatedly use all currently occupied zero rails as the controls of (3), with an equal number of previously unused zero rails as its targets. The occupied sizes double as \(2,4,\ldots,b\). In each segment the old controls are basis states and the targets are fresh. By (5) the total slope action in these three-body intervals is bounded by
\[
                         C(\pi/2)\sum_{\ell\ge1}2^{-\ell/2}<\infty .
\]
The initialized pairs are precisely \(|10\rangle\) on each rail pair. There are no further sources on the original vacuum, either during (3) or during the following preserving calculation.

Now use the occupation-preserving dual-rail operations described in [the logarithmic-action two-site boundary](FactorLogActionBQPBoundary.md). In the code \(|0_L\rangle=|10\rangle,\ |1_L\rangle=|01\rangle\), an exchange between the rails and a local phase give logical \(X_L,Z_L\) rotations, and a diagonal \(Q\otimes Q\) phase on the selected one rails is CZ. Thus a standard \(\{H,T,\mathrm{CZ}\}\) circuit is implemented with polynomially many physical one- and two-site pulses, all preserving the **total** \(M\) and hence costing zero in (1). The final readout of one logical bit is the ordinary computational measurement of its one rail. Choose \(b\) to be the next power of two at least the logical circuit width, leaving extra logical positions idle.

Preparation is uniform and uses at most a polynomial number of explicitly listed three-site terms. All such terms commute within their layer, so the unitary can also be compiled into the product of constant-site controlled \(X\) rotations with angles \(\pi/(2\binom a2)\), computable in polynomial time to inverse-polynomial local error. The preserving pulses use a fixed gate palette. This shows BQP membership for this explicit compiled family and gives a deterministic polynomial reduction of arbitrary bounded-gap BQP circuits to its bit task. The standard gap is unchanged in the exactly specified pulse model; if using rounded bit descriptions it remains bounded by choosing a slightly smaller gap after compilation or first amplifying. One may replace symbolic \(\pi/2\) durations by rationals to polynomial accuracy: \(\|H_a\|=a\), so the total duration-rounding error is bounded by the sum of \(a\) times its per-layer duration errors. The source and action bounds remain constant under these roundings (the displayed value of \(S\) refers to the exact durations). There is no BQP-membership claim here for an unrelated arbitrary binary Hamiltonian specified only by (1).

The construction charges number-preserving dynamics differently from measures that count the full interaction norm or entangling strength. It relies on the same free-preserving convention as the original two-body algorithm. It does not rule out other valid three-body simulations under additional hypotheses. In particular the two-body restriction of the earlier theorem is essential for this straightforward nuclear/spectral tensor replacement.

Prior work includes all-to-all fanout and fast computation for other normalizations, e.g. [Yin, arXiv:2509.25345](https://arxiv.org/abs/2509.25345), and collective three-body acceleration in state preparation, e.g. [arXiv:2512.06170](https://arxiv.org/abs/2512.06170). Neither accelerated fanout as a concept nor encoded number-conserving universality is claimed new. The point here is the simultaneous small centered nuclear flattenings, zero vacuum variance during spreading, and exact failure of the sector inequality for the same excitation-action resources.

The companion checker explicitly assembles small flattenings, verifies their row Gramians and block spectra, and checks the Dicke transition and all-one preparation algebra with exact arithmetic.
