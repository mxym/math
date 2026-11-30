# Readout-compatible spectator projections: exact limits on two frozen cuts

We look for a state representation that would advance fewer rows through the last forward gates and the known [eleven-wire readout](FactorThreeBankReadoutCone.md). The two actual sources are still 15 wires / 16 banks and 18 wires / 10 banks. The deterministic absolute **bias** error target is \(0.05\). Rotating the spectator rows sounds more powerful than [discarding coordinates by mass](FactorSpectatorMassPruning.md), but the true readout constrains the allowed rotations. Even the optimal projection in the tested class removes only one additional row on 18 wires, and none on 15.

## 1. The finest exact spectator-only commutation classes

Write \(U\) for the eleven active wires, \(S\) for the others, and \(O_U\otimes I_S\) for the actual observation immediately after the fourth-to-last diagonal bank \(A\). At the cut immediately before \(D_A\) the readout has a block for each spectator tuple \(y\). Up to a common unitary on \(U\), its block is
\[
                             O_y=D_{c(y)} O_U D_{c(y)},
\]
where \(c_i(y)\) is the AND of the spectator bits in one crossing \(A\) triple, and \(D_c=(-1)^{\sum_i c_i b_i(x)}\) on active coordinate \(x\), with \(b_i\) the corresponding AND on the active side of that triple. Spectator-only phases disappear and the active-only phases have no effect on equality. Consequently a spectator projector \(P_S\otimes I_U\) commutes with the **actual** readout iff its entries only connect equal \(O_y\): the commutator's \((y,y')\)-block is the scalar \(P_{yy'}\) times \(O_y-O_{y'}\).

The required equality is tested against the readout, not merely against gate tables. For \(d=c(y)+c(y')\) over \(\mathbb F_2\), equality holds iff
\[
 d\cdot\bigl(b(x)+b(x')\bigr)=0
\]
for every nonzero exact matrix entry \(O_U(x',x)\). The checker obtains these entries by expanding only the sixteen flip rows of the earlier seven-wire operator, conjugating through the relevant signs and changing basis by an exact integer Walsh. It finds the full span of constraint vectors: ranks four and five, the total number of predicates, so the only allowed difference \(d\) is zero. Hence the *actual-observable* blocks have the same equality classes as the crossing predicates. At 15 wires these are sixteen singletons; at 18 they are eight singletons, sixteen triples, and eight nine-row classes. Matrix elements are exact integers up to the single omitted common dyadic factor.

## 2. How many whole row directions can be omitted?

A projector commuting with the readout permits deleting squared norm up to \(0.05\), without renormalization; this is a sufficient signed bias guarantee since the omitted component has absolute expectation at most its squared norm. Within an equality class the least omitted norm of \(k\) directions is the sum of the \(k\) smallest eigenvalues of its spectator Gram block. To optimize globally, sort those block eigenvalues together. The Gram is unchanged by applying the pending \(K_U\) on the active columns; it can be estimated from the earlier true trajectory. In this check the alternating-frame state at the pre-phase cut supplies the same Gram without running a full reference of the output.

The script computes outward enclosures, not just proposed numerical spectra. Before the last diagonal phase, each class has size at most nine. Rational signed \(LDL^\top\) elimination checks the inertia at both dyadic endpoints around each proposed Gram eigenvalue; componentwise dot rounding and the forward reflector norm error give a uniform spectral correction by Weyl's inequality. If the normalized approximate prefix vector has \(L^2\) error \(\delta\), the physical Gram error due to the vector is at most \(\delta(2+\delta)\). The matrix dot guard is at most \(\gamma_{2^{12}+2}(1+\delta)^2\): the elementwise absolute-product bound has operator norm at most the total approximately normalized squared mass. Rounding margins are applied before comparing squared losses with \(0.05\).

For contrast the check also allows arbitrary spectator projections **after** \(D_A\), where its mixing phase has already been computed and every spectator projector commutes with \(O_U\otimes I_S\). For that larger Gram, the proposed eigenvectors are rounded to a dyadic matrix \(Q\). Integer row sums of \(Q^\top Q-I\) give \(\eta=\|Q^\top Q-I\|_{\rm op}\) upper bounded well below one. Its polar orthogonal factor is at distance at most \(\eta\). A guarded matrix product checks the maximum row and column residuals of \(Q^\top\widehat G Q-\operatorname{diag}(\widehat\lambda)\). These residuals, plus \(\eta(2+\eta)\) and \((1+\eta)\) times the Gram error, bound eigenvalue errors. Floating eigenvectors are proposals only.

| Wires / banks | Before phase: max omit, accepted upper, next lower | After phase: max omit, accepted upper, next lower |
|---|---|---|
| 15 / 16 | **1/16**, .03845957, .08220958 | **1/16**, .03313649, .06795111 |
| 18 / 10 | **17/128**, .04877597, .05193508 | **23/128**, .04972418, .05116223 |

The next lower bound is minimized over all projectors of that discarded dimension in the stated class. These are limits of **mass-based certificates**, not lower bounds on the actual signed bias difference of every possible projection. A projector acting jointly on spectators and active variables may evade the equivalence condition.

The early proposal could save no additional row on 15 wires and one row on 18 relative to the existing coordinate method. Even doing the full phase and obtaining the unrestricted Gram afterwards falls short of cutting one fifth of the rows on either source. We stopped before implementing a projected suffix: the certified spectral feasibility check alone, excluding projected contractions, cost about 25.39 / 235.74 ms in five matched, interleaved one-thread rounds, versus 22.34 / 65.58 ms for the existing complete [alternating-frame readout](FactorAlternatingFourierFrame.md) in those same rounds. That is a reason to reject this concrete implementation path, not a timing lower bound for every possible spectral implementation. The entire dense prefix was still needed for the tested Gram construction.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_spectral_spectator_limits.py --benchmark**.
