# Seidel rank 38: proved reductions and remaining coverage

Zhang, Yongxian · 2026-12-20

**Seidel rank 38 for SRG(99,14,1,2) is not excluded.** This index groups exact local and support-family results by what they exclude. The branches are not disjoint, and counts of contact diagrams or labelled transfers are not counts of 99-graphs.

## Complete exclusions in their stated domains

| Input domain | Proved result |
|---|---|
| A 36-site triangle wing of type H ⊔ H, with H the special 18-site three-current component | [Entire wing type excluded](2026-12-20-rank38-double-h-two-mode/RESULT.md). Neither possible overlap dimension between the two boundary current spaces remains. |
| H plus a two-current 18-site partner | [All thirteen nonsquare old determinant types excluded](2026-12-20-rank38-H-mixed-two/README.md). The [fourteenth partner](2026-12-20-rank38-H-mixed-two/TABLE.md), (0,4,2,558), is not included in this theorem. [Ten scalar-chart exclusions](2026-12-20-rank38-H-mixed-two/scalar-extra16/RESULT.md) ([earlier batch](2026-12-20-rank38-H-mixed-two/scalar-extra/extra-charts.md), [#189 proof](2026-12-20-rank38-H-mixed-two/extra-signed189/METHOD.md)) and [a binary boundary-rank floor of six](2026-12-20-rank38-H-mixed-two/binary-two/METHOD.md) are known within that exceptional branch. |
| H plus a zero-current 18-site partner | [226 partner types excluded by determinant](2026-12-20-rank38-wing18/README.md); 159 are not excluded by this test. |
| A connected 24+12 wing with large component A6 and a three-edge-connected small component of harmonic nullity one | [All three relative color orientations excluded](2026-12-20-rank38-24-12-a6-d1/README.md); other large components remain. |
| Three 12-site wing components | [A+A+A and five A+A+U types excluded](2026-12-20-rank38-three-a/README.md). [A+A+B has 126 of its 300 current charts excluded](2026-12-20-rank38-aab/README.md), not the full wing type. |
| Selected native unit support contained in {018,024,127,226,228} | [Entire downward-closed support excluded](2026-12-20-rank38-five-shell-support-excluded/README.md). This concerns actual graph field counts and is not a statement about arbitrary support. |
| The specified BD pentagon prefix except for its full E₀–E₁ block | [All 337 eligible fillings excluded](2026-12-20-rank38-pentagon-entire-glue.md). The other edges of the 39-site prefix are fixed; not all BD cores are excluded. The [two fixed-prefix results](2026-12-20-rank38-two-full-pentagon-stars.md) include a separate BB prefix. |
| Specific connected triangle wings | [Ten of the 32 endpoint classes of #364](2026-12-20-rank38-m364/README.md), [three of the seven classes of #396](2026-12-20-rank38-396-endpoint0-and3.md) ([third class](2026-12-20-rank38-396-endpoint5.md)), and [thirteen saturated roots](2026-12-20-rank38-saturated-first-additional.md) are excluded. [One coherent-shadow odd-shift root](2026-12-20-rank38-odd-cyclic-translate.md) is also excluded; its old graph has no prisms. None asserts that such a root must occur in every graph. |

## Reusable constraints

- [The far-contact matrix of any connected 24-site wing component has rank at least 23 over F7](2026-12-20-rank38-all24-rank23/README.md). Its near-side kernel is either zero or a single centered harmonic line. This concerns a connected component, not two whole color wings. In a wing split as 24+12, [the 12 component has full contact rank and the joint cross-image has explicit restrictions](2026-12-20-rank38-24-12-joint.md).
- [The 24 full-graph columns on any two triangle wings are independent modulo seven](2026-12-20-rank38-two-wings-independent.md), with the last weight-20 case now exhausted. This does not assert that their principal block is nonsingular. A [separate three-square argument](2026-12-20-rank38-three-squares-shared-cell.md) guarantees at least 18 independent relations for an L in a complete grid, or at least 13 in a nonfull cell with two sides meeting at the middle square.

- Every putative graph has at least [1,164 induced four-cycles with at most one opposite-hat edge](2026-12-20-rank38-four-cycle-shared-ten.md); many occur in groups sharing ten known neighbours. They give a [guaranteed 48-site input and a rank-38 Schur test](2026-12-20-rank38-universal-four-cycle-shell.md). Neither of the two anchor types is exhausted by the test.

- A hypothetical six-prism root must contain one of [twelve marked edge types](2026-12-20-rank38-six-prism-necessary-edge-types.md). [Two particular four-word inputs](2026-12-20-rank38-six-prism-free-center-star.md) are impossible, but [Two of the twelve low-score alternatives have been excluded](2026-12-20-rank38-six-prism-low-star-two-classes.md); the twelve are not exhausted.
- In the exceptional H+B wing with seven independent binary modes, [at least 1,330 far four-subsets must have their binary column sums in the old span](2026-12-20-rank38-H-mixed-two/t7-character/LOW-EXCESS.md). This is a necessary count, not an exclusion. In the six-mode case, [all six pure-H binary annihilator directions are excluded](2026-12-20-rank38-H-mixed-two/pure-ten/RESULTS.md); the 31 mixed directions are not eliminated by this result.
- [Mod-49 and rational codimension tests](2026-12-20-rank38-secondary-gates.md) give concrete local rejections not caught by the first finite-rank and real-positivity tests. They do not provide a covering argument.

- A [rank-independent common-seed theorem](2026-12-20-near18-shared-seed-dot9-exclusion/README.md) forbids inner product nine for two near norm-18 fields sharing the positive root and its four negative neighbors. It does not forbid arbitrary norm-18 pairs with that inner product.
- On selected support {018,024,121}, at least 78 graph edges must carry two cost-21 reflection pairs. Those pairs are [orthogonal with disjoint far cycles](2026-12-20-rank38-cost21-edge-angles.md); [eight](2026-12-20-rank38-cost21-eight-crossings/README.md) and [four](2026-12-20-rank38-cost21-four-crossings/README.md) cross edges are excluded, so all such pairs must have no crossing edges. In that remaining case, [at most five far labels can repeat across the two wings](2026-12-20-rank38-cost21-zero-t-ge6/README.md); the finite replay covers all 192,169 high-overlap diagrams. The cases with at most five repeats and the selected support as a whole are still open.
- [Cross-edge angles on a triangle](2026-12-20-cost21-triangle-angle-at-most-five.md): two centered cost-21 directions on different edges of the same triangle have absolute inner product at most five, without a rank assumption.
- [Cross-root +3 Gram test](2026-12-20-rank38-cross-root-sixteen.md): rank at most 16, and square determinant at saturation. No universally forced violating configuration has been proved.
- [Four guaranteed clean-pentagon core types](2026-12-20-four-unconditional-clean-pentagon-cores.md) have [far-boundary rank and collision constraints](2026-12-20-rank38-far-boundary-trades.md). The finite extensions are not exhausted for any entire core type.
- [Saturated triangle catalogue](2026-12-20-rank38-saturated-triangle-reduction.md): 155 candidate shapes survive the necessary component cut test; a 12-dimensional Laplacian computation gives each near rank and determinant class. No hypothesis that every graph contains a saturated triangle is justified.
- [Two-dimensional collision constraints](2026-12-20-rank38-two-dimensional-collision.md) apply to a connected triangle wing with spanning-tree count prime to seven. Disconnected and seven-singular wings require different treatment.

A global exclusion will require either a covering reduction to verified impossible branches or a contradiction without selecting any special root. The local counts above alone do not provide that covering reduction.
