# W requires 18,828 doubly seven-marked physical boxes

> **Dependency status (2026-12-29): provisional global consequence.** The nonunit-028 exception inventory used upstream assumes absence of genuine 123, not one of the twelve tracked markers. The local finite calculations remain available, but this W-global numerical conclusion requires either a proof of that condition or a replacement inventory covering the missing cases. See [the five-marker closure dependency notice](../2026-12-29-first-main-W-excluded/README.md).

Zhang, Yongxian

On rank-38 support W (018,125,127,230,337), at least **18,828 distinct** (022,022,028) boxes are marked at **both** 022 ends by seven mutually compatible 018 decompositions. Their long axes are unit and nonnative. The claim holds for **every** choice of one pure seven-set at each root admitting such a set; there is no multiplication by the number of choices. W is not thereby excluded.

Let a7 count unordered acute-angle-7 pairs of genuine 018 axes, L22 count genuine unoriented 022 axes and U0,U1 count actual boxes with native and nonnative long 028, respectively. At each 022 root Q, write m for its number of actual 018 splittings, b for the number of pairs giving a nonunit long 028 and d for those with native long axis. Every pair gives a box with exactly two different 022 ends. Thus sum m=a7, sum binom(m,2)=2(U0+U1), sum d=2U0, sum b≤126F. The last inequality uses physical nonunit directions and decompositions, not a count of formal residues; see the [seven-root accounting](https://github.com/mxym/math/commit/4e8c25a3689391bae941e7523e061a6fdc12339a).

Delete at most b vertices, one per still-present nonunit pair, obtaining h≤10 by the [physical private-support bound](https://github.com/mxym/math/commit/131107e230febb23f67393d2e69ac6d15f33bcd2). Deleting at most d more leaves a family of size at most seven. Thus h≤7+d and m−h≤b, with m≤16 by the [full finite ledger](https://github.com/mxym/math/commit/3a758da8eb553bb0eb66fd1f015acc54df10ee36). For h≤10, binom(h,2)−3h=h(h−7)/2≤5d. Increasing h by one, up to 16, increases this expression by at most 12. Summation yields the new second-order row
```
2(U0+U1) ≤ 3 a7 + 10 U0 + 1512 F .
```
No bound on E230 or assumption on the shores of these 022 axes is made.

Take a pure seven-set at every 022 root admitting one, and otherwise take a largest pure subset. Here pure means that **all pairs** have a unit nonnative long axis. If c is the selected size, then c≤7 and c≥m−b−d, hence sum c≥S:=a7−2U0−126F. Let J count distinct roots with c=7 and Z count those with c≥6. We have J≥S−6L22 and Z≥S−5L22−J. A seven-set marks its 21 pairs at its end. Each nonnative box has two ends and can be marked at most twice, so the number marked twice by seven-sets is at least 21J−U1. The first certificate gives 21(S−6L22)−U1>18827.

For the second count, regard the 2U1 physical ends as flags interchanged by the fixed-point-free exchange of ends of the same box. On one side the selected seven-sets mark 21J flags. On the other side all selected families of size six or seven mark 15Z+6J flags. The intersection after exchange has size ≥27J+15Z−2U1≥27S−147L22−2U1. The second certificate gives **at least 94,741 ordered flags** marked at the source by a seven-set and at the other end by a family of size at least six. A twice-seven box can supply two ordered flags; this second number is not a count of distinct boxes.

**Replay.** `python3 -IB verify.py` in the repository, or pass the five exact data files as in the [earlier certificate](https://github.com/mxym/math/commit/4e8c25a3689391bae941e7523e061a6fdc12339a). The runner rechecks the complete integral local population row and sums two rational certificates as exact identities in the original 221 coordinates. Both certificates actually use the new second-order row. A bound on 21J−U1 from the older relaxation alone was not positive; testing selected old optima is not a substitute for this row.
