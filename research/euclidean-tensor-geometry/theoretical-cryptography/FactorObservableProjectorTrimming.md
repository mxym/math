# Exact observable projector trimming and the effective-axis cutoff
**Scope.** Before applying the [central frontier compiler](FactorCentralFrontierCompiler.md), do not count projector factors that can be proved irrelevant to the one true readout. This note gives two exact certificates, including a genuinely input-specific certificate on a small complete matching circuit, and a bounded gate-only screen on the frozen schedules. The result is not that no gates cancel in their actual all-plus scalar computation.

## Two exact removal tests
Write the real local gate as \(G=I-2P\) and denote by \(O\) the exact Heisenberg effect of the suffix at its output.

1. **Observable-side:** \(GOG=O\) iff \([P,O]=0\). Such a gate can be deleted for *every* state at its input, and the suffix effect stays identical. This uses the entire projector, not individual commutations with its three factors.
2. **Known-input side:** if \(O\) is supported on \(S\), only the input marginal on \(S\cup\operatorname{supp}(P)\) matters to the difference. If this real marginal commutes with \(P\) there, the exact measured scalar is unchanged when deleting \(G\); the full physical state need not be unchanged. In particular, a zero or full input occupation of \(P\) is a simple sufficient case but not a necessary one.

For the observable-side test, express the suffix in a chart where \(P\) selects a single computational label \(p\) on its triple \(g\). For reflected gates this is the uniform X chart; the exact Pauli labels interchange their X and Z parts (our real symmetric terms have even X–Z overlap). Write the exact expansion as \(O=\sum_{a,b}c_{a,b}X^aZ^b\). An entry between \(x\) and \(x+a\) can matter to the commutator only when \(a_g\ne0\), and exactly one of the local labels is \(p\). By Hermiticity it is enough to ask for all such entries with start label \(x_g=p\). They vanish iff
\[
       \sum_{b_g} c_{a,(b_g,b_{\bar g})}(-1)^{b_g\cdot p}=0
                    \quad\text{for every }(a,b_{\bar g})\text{ with }a_g\ne0 .
\]
This is the uniqueness of the Fourier expansion in the unconstrained spectator label \(x_{\bar g}\); it provides a short **signed** exact check, and can certify cancellations invisible to Pauli support alone.

For a small example, let \(O=X_t(I+X_u+Z_v-X_uZ_v)/2\), obtained from \(X_t CZ_{u,v}\) by conjugating with \(H_u\). A diagonal projector fixing \(u=w=1\), \(v=0\) commutes with \(O\) despite its \(Z_u\) factor failing to commute globally: the two coefficients of the \(X_u\) flip cancel on \(v=0\). The otherwise identical projector with \(v=1\) does not commute.

There is also a concrete known-input advantage on **two complete pair-linear banks**. From all-plus, after the first diagonal cubic bank each true triple is an independent three-wire cubic phase state. Its one-wire marginal is \((I+X/2)/2\). Thus the marginal on any target triple of the next reflected bank is the product of three such one-wire densities, since its wires come from three different first-bank triples. That marginal is diagonal in X and unchanged by its reflected gate. For any output observable supported on this triple, the gate is therefore exactly removable on the known input, even though it changes the full state and fails the observable-side commutator test for \(Z_t\). All other reflected gates on that bank are disjoint from the output and removable directly. The remaining diagonal factors have zero symplectic rank for this one-bit Z readout. Deleting that early reflected gate does **not** follow if more gates are appended and the true backward observable leaves this triple.

## Frozen screen: stop once both axes are already forced
For the original complete-bank circuits, start from the true final \(Z_t\) in the alternating frame and scan backward just until the factors of the uncertified-as-removable gates already cover all physical X and Z coordinates. Within a bank the projectors commute, so the commutator test can use the same effect at that bank's output for all its gates. A certified commuting projector is skipped; others are pulled back with exact signed Pauli coefficients unless the cutoff is already reached. This computes actual cancellations within the test, not a union of possible paths.

| Last-bank depth | Retained true projectors, 15/16 | Covered Z/X axes | Retained true projectors, 18/10 | Covered Z/X axes |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | \(0/3\) | 1 | \(0/3\) |
| 2 | 2 | \(6/3\) | 2 | \(6/3\) |
| 3 | 3 | \(6/11\) | 3 | \(6/11\) |
| 4 | 5 | \(15/11\) | 6 | \(18/11\) |
| 5 | 5 | \(15/15\) | 6 | \(18/18\) |

Although several true gates are provably unobservable at the rear, the retained factors already produce symplectic rank \(2n\) at depth five. No farther bank can improve this *fixed backward deletion* criterion, and the fifth bank does not even need to be expanded. Tested suffix effect counts before it are 159,137 and 210,985 signed nonzero Pauli coefficients. No physical prefix is simulated.

The direct known-input test "the gate acts only as a phase" does not rescue this screen on the *original* trajectories: from the all-plus start each actual complete prefix has [full support on its two uniform bases](FactorCompleteBankOddSupport.md); in the current gate basis partial application of disjoint same-bank gates only changes signs. Thus the negative and positive projector sectors of every actual gate have nonzero weight. This observation does not exclude the stronger output-local marginal test, which was demonstrated only on the positive two-bank case. We do not assert it fails on every specific late frozen state, or that simultaneous deletions that change the prefix cannot enable new exact cancellations. The bounded result is that exact state-independent single-gate backward trimming, even with whole projector rather than literal factor analysis, is insufficient to lower the global \(k\) on these two words.

## Checks
Twenty-four independent dense integer matrix checks compare the Fourier block test with exact commutation for physical Z- and X-basis projectors. The cancellation example and the exact two-bank reduced-density witness are separately verified, including nontrivial change of the two-bank full state. The two frozen scans depend only on the actual gate tables and signed suffix operators; no full prefix or known final bias is used. This is a model-specific applicability boundary, not a lower bound on true measured bias or a P versus BQP conclusion.
