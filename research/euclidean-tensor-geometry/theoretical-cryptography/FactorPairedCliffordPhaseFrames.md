# Stable phase frames with logarithmically many incompatible Clifford directions per transition

**Theorem.** The stable [framed block simulator](FactorCubicFrameRounding.md) need not use a common computational basis. Add a different arbitrary global Clifford \(C_j\) at every supplied phase frame. At any one physical gate, its before/after Cliffords may change the diagonal computational Pauli subspace in \(h=O(\log N)\) directions; there is no bound on their cumulative change or the number of Hadamard gates across the trajectory. Using an exact normalized two-path sum supported on \(2^h\) shifts, each marginal still reduces to physically scaled phase averages of the same degree as before. This extends the dense cubic-frame/floored-weight simulator, or the bounded-interaction/no-weight-floor simulator for fixed-degree phase frames. It does not construct the supplied frames or guarantee the required near-block states.

We use the [Dehaene–De Moor affine-support and quadratic-phase normal form](https://arxiv.org/abs/quant-ph/0304125) for stabilizer states and Cliffords. The point here is that *only adjacent computational basis incompatibility* enters a paired physical moment, and the relative Clifford's scalar phase cancels completely. This is not an efficient enumeration of a long raw Hadamard history.

## 1. A relative Clifford and one sandwiched diagonal phase

Write \(Z\) for the \(N\)-dimensional subspace of \(2N\)-bit Pauli labels consisting of the diagonal \(Z\)-type labels. Given a Clifford \(V\), define
\[
 h=N-\dim(Z\cap V^\dagger Z V).
\]
The definition uses labels only, so it is unaffected by Pauli signs or the Clifford's global scalar.

For each computational input \(x\), the column \(V|x\rangle\) is a stabilizer state whose diagonal stabilizer-label rank is \(N-h\). Thus it has support of size \(2^h\), with equal-magnitude entries. The normalized Choi state of \(V\) is a stabilizer state. Its full support in \((x,y)\) is one affine space, projecting onto every \(x\), whose resulting fiber directions in \(y\) are the same \(h\)-dimensional space. Hence binary elimination on the Choi support gives
\[
 \langle y|V|x\rangle=
 \begin{cases}
 \omega\,2^{-h/2}\,i^{P(x,s)},&y=B x+d+T s,\ s\in\mathbb F_2^h;\\
 0,&\text{otherwise}.
 \end{cases}
\]
Here \(T\) is injective, \(B,d,T\) are binary affine-coordinate data, \(|\omega|=1\) is an irrelevant scalar, and \(P\) is a mod-four quadratic, with **even** coefficients on each cross monomial. For polynomial construction, generate the signed Choi stabilizers by conjugating \(N\) Bell pairs with \(V\); find the affine support from its diagonal stabilizers and choose the affine section with respect to \(x\) by Gaussian elimination. The signed translation generators give the ratios of basis phases as \(i^a(-1)^{\ell(x,y)}\). Multiplying independent generators in fixed order yields a quadratic phase table in their binary coordinates, whose cross coefficients are even. These relations recover \(P\) up to an additive constant. The required change to coordinates \(x,s\) is affine; replacing a bit by an affine parity over the integers modulo four only introduces linear and even quadratic terms. No determination of \(\omega\) is needed.

Let \(\overline B\) be the map \(x\mapsto Bx\bmod \operatorname{im}T\). Every output basis word has a nonzero matrix element in some column because \(V\) is unitary. Therefore \(\overline B\) is surjective, so its kernel has dimension \(h\). For \(u\in\ker\overline B\) define the unique \(\eta(u)\) with \(Bu=T\eta(u)\). Let \(D_q|y\rangle=(-1)^{q(y)}|y\rangle\) for any Boolean polynomial \(q\). The exact paired formula is
\[
 V^\dagger D_q V |x\rangle =
   2^{-h}\sum_{u\in\ker\overline B}\ \sum_{s\in\mathbb F_2^h}
    i^{P(x,s)-P(x+u,s+\eta(u))}
    (-1)^{q(Bx+d+Ts)}\, |x+u\rangle .
\]
Two Choi entries contribute only when their output words agree; the relation is \(B u=T(s+s')\), independent of \(x\). Thus there are **no** variable-dependent affine support guards to enumerate. The two factors \(2^{-h/2}\) multiply to \(2^{-h}\), and \(\omega\) cancels exactly. Because the compared phase polynomials differ by a *fixed translation*, their mod-four difference is a constant plus an **even linear** polynomial in the combined input coordinates: for a linear monomial the change is a constant plus \(2x_i\), and for an even cross term the quadratic part cancels. In particular at every fixed pair \((u,s)\) the amplitude is a scalar \(i^c\) times the sign of a Boolean polynomial in \(x\) of degree at most \(\max(1,\deg q)\), without extra phase degree or a hidden variable constraint.

## 2. True adjacent physical moments with hybrid frames

Use frames
\[
 F_j=C_j D_{f_j} A_j
\]
where \(C_j\) is Clifford, \(A_j\) is an affine computational permutation, and \(f_j\) is a written Boolean polynomial of fixed degree \(d\), with \(d\geq2\). Assume the reference state at cut \(j\) in these coordinates is close to a pure product on a supplied partition. For a marginal Pauli \(Q\) of a candidate block at the new cut, \(F_j Q F_j^\dagger\) has the form
\[
 C_j\,P\,D_q\,C_j^\dagger ,
\]
for a Pauli \(P\) and a Boolean polynomial \(q\) of degree at most \(d-1\). This is the derivative of \(f_j\) along a Pauli shift, after affine substitution; the Pauli's own linear sign may be kept in \(P\).

Let \(U_j\) be the true physical constant-arity gate. Expand \(U_j\) and \(U_j^\dagger\) as finite local Pauli sums. Put \(V=C_j^\dagger C_{j-1}\). For any pair of expansion terms, conjugate their Paulis by \(C_{j-1}\), and pull out \(V^\dagger P V\), also a Pauli, before applying the formula from Section 1 to \(V^\dagger D_q V\). The outcome is a sum of:
- fixed shift maps \(x\mapsto x+a\) with degree-\((d-1)\) signs,
- with scalars from the local Pauli coefficients, \(2^{-h}\), and fourth roots of unity.

Multiplying a term on either side by the extracted Pauli shifts only translates its sign variables, adds a linear sign, and changes the displacement by a constant. Conjugating by the old \(D_{f_{j-1}}\) adds exactly \(f_{j-1}(x)+f_{j-1}(x+a)\), still of degree at most \(d-1\); conjugating by the old affine permutation preserves this degree and keeps a fixed displacement. Thus no term has to correlate old block amplitudes at an arbitrary *linear deformation* of their input coordinates. It always correlates pairs at one **fixed translation**.

For the product state \(w\) in the old coordinates, evaluate each term against
\[
 \prod_i \nu_i(x_i),\qquad \nu_i(x_i)=\overline{w_i(x_i+a_i)}\,w_i(x_i),\qquad
 \sum_{x_i}|\nu_i(x_i)|\leq1 .
\]
If the local gate acts on \(g\) qubits, the total absolute coefficient weight of all paired terms is at most \(4^g 2^h\): the local Pauli coefficient sums cost at most \(4^g\) together, and the \(2^{2h}\) terms of the paired formula each cost \(2^{-h}\). One can therefore pass per-term precision smaller than the desired *physical* additive error by just this polynomial factor when \(h=O(\log N)\). Rounding the local gate entries or local marginal eigenvectors fits the same inverse-polynomial budget as in the stable-rounding analysis. There is no factor depending exponentially on the total width or circuit Hadamard count.

For \(d=3\) use the [weighted quadratic rank dichotomy](FactorCubicFrameRounding.md). With a fixed positive floor on the nonzero coordinates of the pure block witnesses, one can recover their block supports and preserve the floor when rounding, so even arbitrary dense quadratic term interactions are allowed. For arbitrary fixed \(d\), the [bounded-interaction signed phase estimator](FactorRareWeightedPhaseContraction.md) instead handles arbitrary block coordinates if the block size and induced interaction-graph degree of every term are fixed. (Affine substitutions can make an interaction dense; this alternative checks the induced terms, not just the untransformed written phases.) In both cases compute the exact-conceptual pure vector's local marginals, apply stable principal-vector rounding, and charge the same inverse-polynomial global physical error under the respective promises. The final designated Pauli also reduces to a single monomial phase moment, since no relative Clifford is needed at readout.

The parameter \(h\) controls a difference of successive frames, not their absolute basis diversity. For example \(C_j=C_{j-1}\) followed on the right by \(g\)-local Clifford gates has \(h\leq g\). If \(C_j=U_{\rm loc}C_{j-1}\) for a physical \(g\)-local Clifford, conjugating that local symplectic update by an arbitrary previous frame retains \(\operatorname{rank}(S-I)\leq2g\), hence changes the \(Z\) subspace in at most \(2g\) directions. Many successive small steps can therefore change the computational basis extensively. This does not say that an arbitrary alternating circuit admits a history of close small products in such frames, or that these frames can be found with no information. It proves the transition subroutine and the resulting promise simulator, not \(P=BQP\).

**Checks.** Run `python3 verify_factor_paired_clifford_frames.py` normally alongside the central-Pauli and cubic-frame checkers. It extracts the affine block and mod-four phase independently from dense column amplitudes to test the paired formula on 7,584 allowed matrix elements with \(h=0,1,2,3,4,5\), and also checks every tested disallowed shift vanishes. It then compares 24 complete physical H-gate transitions with changing Clifford/cubic/affine frames to dense complex states (6,756 shift-phase path terms), checking that each composed phase sign is genuinely quadratic. There are also 40 signed-tableau tests of conjugated local basis updates on 20 wires. Dense extraction in the checker is for independent verification, not the implementation of the polynomial given-frame algorithm.
