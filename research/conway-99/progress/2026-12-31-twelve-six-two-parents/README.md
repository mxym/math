# Rooted twelve-odd six-positive squares: full internal-edge counts at two indexed populations

Zhang, Yongxian

**Upstream convention.** Use the [Hoffman-safe verification](../2026-12-31-twelve-six-seven-222-safe/) for the twelve-odd six-positive source domain. It admits all charge-two norm-22 fields and gives the same 80 retained populations and pair masks.

Scope: a rank-38 graph in L+226, an actual square with a genuine one-negative-cap 226 field on each of its four directions, and the integral field W obtained by adding the four fields and subtracting the four corner columns. Suppose W has exactly twelve odd and six positive coordinates. The pole/marked-root reductions (0b7b973f3e619e04b6147bdca18a2e169a461025, 911704fb1d31cab788a790e38bb531693f6d9ba1) leave eleven necessary population indices. Here we test two of those indices in the **original**, zero-based numbering, 2675 and 2693. The other nine indices are not excluded here. The optional rotation checker shows they constitute eight distinct populations under square symmetry; this is an equivalence, not an additional exclusion. The certificates refer to actual fields in the simultaneous four-corner/leaf coordinate chart.

Let I be its 22 double-negative sites, O the union of the six positive and six negative unit sites, σ the corresponding sign vector on O, and k the number of edges induced by I. At the eleven remaining parents the contact-spectrum proof gives 3≤k≤6. The separate twelve-six-I-three proof excludes k=3. The present verifier checks k=4,5,6 *separately*: in particular it uses the exact identity U²=130−14k with U=(W−d_σ)/2, not a relaxation obtained by combining different internal-edge counts.

As in twelve-six-I-three, the fourteen named sites K are the two real five-site opposite-center groups and the four leaves; both charge-five receipts are allowed their original real five- or six-positive forms. The source enumerates those forms before possible equality of marks is used. A repeated odd role may be interchanged only while preserving its complete K-mask and signed T requirement. Rebuilding these source marks gives 108 and 111 marked K cases, respectively.

Unlike the k=3 case the signed shores in O need not be independent. At each O root the row constructor tries **every** 12-bit subset other than self with even size at most six. It checks the original class permissions, corner/leaf codegrees and whether the remaining corner-wing, negative-mother and I-neighbor demands admit a nonnegative integral class assignment in that single neighborhood. The local deck routine uses a relaxation; a passing row is not a construction. Enumerate all symmetric simultaneous choices. The total number of O edges is 0,4,8,12 or 16 by the twelve-word atlas and even moment. At fixed total e, exactly 2k−12+e/2 of the edges join equal signs. The signed edge identity follows equivalently from σᵀAσ=8k−48. The recursion accounts for two oriented ends per edge, for each site's fixed T sum and immutable K common neighbors. For any O site i, writing τ=|N(i)∩O|/2, the required sum of (τ_j−1) over its O neighbours plus its positive contributions in K cannot exceed 4−τ_i; omitted neighbours with τ≥1 have nonnegative contribution. The global number of four-hits plus three times the number of six-hits is 12−e/4; the published bound on six-hits and the conditional bound when an O site is one of them also apply. The node budget is checked for **every** input K; there is no output limit.

Next apply the exact rooted spectral, named-transfer and 4096-sign tests from twelve-six-I-three, then replay the 73-station extension tests. They apply at each of these k because the initial U and neutral d₀+d₁−U costs are computed from the current k, the signed shifts from the actual induced O graph, and the original charges from the actual population. All row and neighborhood arithmetic is integral (fraction-free exact PSD). The final components not rejected by direct integer interval bounds each carry a signed integer vector y; they must satisfy y·b−Σ_j h_j max(0,(yᵀA)_j)>0 on *all* regenerated columns. Numerical optimization plays no part in the checker. No argument interprets unmarked cases as separate graphs or prices the same receipt twice.

The initial geometric and signed census is as follows:

| original population | marked K | k | after rooted geometry | after all signs |
|---|---:|---:|---:|---:|
| 2675 | 108 | 4 | 236 | 52 |
| 2675 | 108 | 5 | 3240 | 952 |
| 2675 | 108 | 6 | 871 | 280 |
| 2693 | 111 | 4 | 963 | 217 |
| 2693 | 111 | 5 | 4821 | 975 |
| 2693 | 111 | 6 | 1818 | 475 |

Reproduction requires Python 3, NumPy, SciPy, GNU C++17/GMP, and the six upstream proof directories. From this directory:
```sh
OPENBLAS_NUM_THREADS=1 python3 -IB verify.py ../2026-12-31-twelve-six-I-three ../2026-12-31-twelve-six-poles ../2026-12-31-ten-four-rootcharts-v1 ../2026-12-31-twelve-six-opposite-frozen ../2026-12-31-twelve-six-marked-core ../2026-12-31-twelve-six-seven-full
```
The default regenerates the zero-pole spectrum from its source. To reuse its independently checked output, optionally append its SHA-checked row file. Compressed tariff parts are ordinary ASCII; raw gzip bytes are authenticated before use. Each archived array is indexed by the completed and signed 26-site geometry at the stated fixed k.


### Exact exterior totals and the remaining scope

| Index | Signed boards | Direct contradictions | Integer tariffs | Nonzero weights | Regenerated tariff columns | Minimum gap |
|---|---:|---:|---:|---:|---:|---:|
|2675|1,284|584|700|323,271|1,751,299|1|
|2693|1,667|721|946|384,316|2,606,656|1|

A signed board may be a necessary local relaxation rather than an actual graph. Both types of contradiction are one-sided tests; no existence claim is made. Together the 2,951 signed boards have no surviving extension. Because the three-edge case was excluded separately for all eleven indices, both original population indices are now excluded for all permissible internal edge counts.

For the optional cross-check of unmarked populations run `python3 -IB rotation.py ../2026-12-31-twelve-six-poles`. It enumerates the complete 5,648 original population rows, then compares the sorted joint eight-coordinate multisets (all 99 entries with multiplicities) of the eleven specified rows under the eight symmetries of the square. Exactly 2953 and 2957 are interchanged by reversing labels (1,0,3,2); their corner triangle leaves are the unique neighbors of the corresponding edges, so relabel with them. The remaining nine original indices after this theorem are 2555, 2677, 2687, 2938, 2951, 2953, 2957, 2959 and 2978 (eight symmetry classes). In particular the full six-positive twelve-odd layer is **not** excluded.
