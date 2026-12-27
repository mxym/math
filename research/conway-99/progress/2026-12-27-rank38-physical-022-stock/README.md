# Two small N=2, E=2 layers have few neutral axes of norm 22
Zhang, Yongxian

On both rank-38 fourth/no-125 supports (no genuine 018, 026, 125), let N,E denote the count of native positive-charge-one 123 fields and their total positive edges. Write D=G016/2 and L=G014/2 for the real unoriented 016 and Fano lines. Let S count raw unoriented neutral norm-22 axes, irrespective of sign choices. For N=E=2:

| D | L | upper bound on S |
|---|---|---|
|366|7, 8|13, 18|
|367|4, 5, 6, 7, 8|8, 17, 26, 32, 36|

The bounds hold for **all** U, not just those surviving the earlier seven-layer sieve. If F and f are a physical Fano and 016 line with absolute dot product 4, align their signs. Their difference has norm 22. Reversing both signs negates it; two different line pairs cannot have the same axis by the [all-rank mixed uniqueness theorem](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). Thus the **entire graph's** number of angular-four pairs, summed over all Fano lines, is at most the table entry. This upper bound alone is not an exclusion of a layer.

**Universal affine form.** On these two supports the three independent prices bound S by the minimum of the following forms. For each row use
`B - a(N-2) - b(E-2) - c(D-d0) - t(L-l0)`.
| (d0,l0) | B | a | b | c | t |
|---|---:|---:|---:|---:|---:|
|366,7|3364/243|22045/108|−6713/972|−1694/81|−700/81|
|366,8|460993/24643|16440929/98572|445851/98572|−448910/24643|−106414/24643|
|367,8|261762/7243|3772521/28972|405083/28972|−113498/7243|−1708/7243|

Each omitted nonnegative term can be retained simultaneously **within its own price**. For instance subtract (82/81)(U−N), (23/9)(2772−G121), (637/5832)(w+112E) from the first bound. These do not require the branches N=E=2. Here w is the globally restored native triple slack from [the signed phase theorem](../2026-12-26-rank38-global-phase-four-layers/README.md).

**Proof.** The half neutral norm-22 identity from the [original 221-coordinate atlas](../2026-12-24-rank38-global-small-shelf-prices/verify.py) is
`S=8(G018/2)−28294−(7G014+7G020+G024)/4−G333−G335/2+D+G026/4+G337/2`.
In particular G026 is raw and is not discarded when genuine 026s are excluded. Rebuild the universal 79 ordinary and 56 native colored-triple identifications and the restored inequality w+112E≥0 on the pinned source, and remove all N=4-only, layer-specific, saturated, and positive-w constraints. For each of the three targets, prices.json lists positive weights of valid inequalities, signed weights of vanishing identities, and four signed **affine offsets**, not zero-valued unless specialized. Adding gives the displayed affine form minus S exactly in all 221 coordinates. There is no floating tolerance, solver dependency, U cap or residual angle row. Integer floors give the table.

Standalone reproduction from a full checkout: `python3 -IB verify.py ../` while in this directory, or give the absolute research/conway-99/progress directory as the argument. Only Python's standard library is required; source archives, dependencies and signed prices are hash-pinned or compared coefficient by coefficient.
