# Excluding the rank-42 three-type face with exactly one Fano line

Zhang, Yongxian

Assume Seidel rank 42 over \(\mathbb F_7\), exactly one eligible Fano line, and selected unit families contained in \(\{026,125,230\}\). There is one maximal extension. The [two-endpoint census](../2026-12-22-rank42-one-fano-rich/README.md) restricted the number of eligible Hoffman 22-cocliques to \(M=50\) or \(51\). **Both cases are impossible.** The [same palette already rules out two eligible Fano lines](../2026-12-22-two-fano-hoffman-cap/README.md): its Hoffman population is at least 48 while two lines force at most 25. There are at most two eligible lines by their orthogonality and the known exclusion of three. Thus every surviving rank-42 graph on this palette would have **no eligible Fano line**. That case, other rank-42 supports, and Conway 99 itself remain open.

Use endpoints \(A=W\cup F_A\), \(B=W\cup F_B\) and the remaining 70 sites \(R\), with \(r=\mathbf1_A-\mathbf1_B\). An eligible nonendpoint coclique omits \(W\) and chooses exactly one vertex in each Fano shore. Such a chosen pair is a nonedge. A site of either Fano shore has four neighbors in the other shore, ten in \(R\), and none in \(W\). The root and overlap-one identities are in the [physical 339 inventory note](../2026-12-22-lone-fano-a1-339-inventory/README.md).

## Three disjoint actual contributions to one angular stock

Count the raw charge-three, squared-cost-39 fields of angle \((-2,5)\) against the negative indicators of \(A,B\), restricting to those zero on \(W\). Put \(m=M-2\), and let \(E_R\) be the number of overlap-one edges between nonendpoint cocliques whose unique intersection belongs to \(R\).

1. **\(E_R\) genuine unit fields with one positive site in \(R\).** For each edge \(C,D\) rooted in \(R\), form \(\mathbf1_C+\mathbf1_D+\mathbf1_A-\mathbf1\). Its three positives are the three pair intersections, exactly one in \(R\), and the earlier unmarked inverse is injective. Its two angles are \((-2,5)\); it vanishes on \(W\).
2. **\(m\) distinct fields with a positive double.** For every nonendpoint \(C\), let \(p\) be its chosen site in \(F_A\) and take \(D_p-\mathbf1_C\), where \(D_p=(3I-A_G)e_p\). The positive double identifies \(p\), then the field identifies \(C\). This literal family has the same angles and vanishes on \(W\).
3. **Another \(m\) genuine unit fields, with no positive site in \(R\).** Let \(q\) be the chosen site of \(C\) in \(F_B\). This time start with the opposite literal \(D_q-\mathbf1_C\), whose angles are \((5,-2)\), and add \(r\). The product of that literal field with \(r\) is \(-7\); since \(\|r\|^2=14\), translation preserves its squared cost of 39 and its charge three, and swaps the angles. It fixes all \(W\) coordinates. In the resulting field:
   - On \(F_B\), only \(q\) is positive: the old \(+2\) becomes \(+1\), and the other six sites become \(-1\).
   - On \(F_A\), the four neighbors of \(q\) and the chosen nonneighbor \(p\) turn from \(-1\) to \(0\); the other two sites become \(+1\).
   - In \(R\) the ten neighbors of \(q\) and the twenty sites of \(C\cap R\) are disjoint, since \(C\) contains \(q\). Those thirty entries are \(-1\), and all other entries in \(R\) are zero.

This last map is injective: undo the translation, then read the unique old positive double to recover \(q\) and \(C\). The three contributions are disjoint by their unit/nonunit profiles and their \(R\)-positives. In particular, **every** opposite literal produces a genuine unit field of the third type, without needing an overlap-one triangle through its chosen Fano site. We obtain
\[
K_{339}(-2,5;W=0)\ \ge\ 2m+E_R.
\]

## Exact counts and contradiction for both candidate values

Use the [sharpened Gram and rooted-triangle bounds](../2026-12-22-rank42-lone-fano-M51-exclusion/README.md). The total overlap-one edge count is at least 92 or 99 for \(m=48\) or \(49\). If \(t_A,t_B\) count the Fano-rooted triangles on each shore, we also have
\[
E_R\ge e-3(t_A+t_B),\qquad
4 E_R\ge m(t_A+t_B)-F_m(t_A)-F_m(t_B)
\]
with \(F_m(s)=36s\) for \(s\le4\), \(144+(m-24)(s-4)\) for \(4\le s\le8\), and \((m+12)s/2\) for \(s\ge8\). Checking all nonnegative integer pairs with \(3(t_A+t_B)\le2m\) gives \(E_R\ge53,60\), respectively.

The [two existing exact upper certificates](../2026-12-22-rank42-lone-fano-M51-exclusion/README.md) bound the total raw stock \(K_{339}(-2,5)\), without the \(W\) restriction. It contains the narrower inventory above. The comparison is:

| \(M\) | Actual \(R\)-edges lower bound | Raw 339 lower bound from three disjoint sources | Exact upper bound on total raw stock |
|---:|---:|---:|---:|
| 50 | 53 | 149 | \(2822133200/19387449<146\) |
| 51 | 60 | 158 | \(170126699/1554857<110\) |

Both are contradictions. The hypothesis of exactly one eligible line is essential; its removal would discard the endpoint coordinates and the counting argument.

## Reproduction

Run `python3 verify.py` in this directory. It executes the existing upper-stock verifier against its unchanged local source and reruns the complete integer demand scan with rational arithmetic. The [prior source adapter](../2026-12-22-rank42-lone-fano-M51-exclusion/regenerate.py) can independently rebuild that 180-orbit affine chart; no optimizer is used.