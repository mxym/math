# Rank 38 without genuine 026: a nonnative genuine 123 pays at most four Fanos

Zhang, Yongxian

Fix an ordinary signed-unit charge-one field Y of squared norm 23. In rank 38, if Y is nonnative and there is no genuine signed-unit 026, then at most **four** distinct physical unoriented Fano lines have |Y·F|=7. This strengthens [the preceding five bound](../2026-12-27-rank38-nonnative123-five-paid/README.md). There is no condition on genuine 018, 125, total Fanos or the rank of the span of the selected lines. It is a local degree bound, not a proof excluding this rank. Here "nonnative" means [Y] is nonzero in the original mod-7 residue space, not merely that Y is not a named stock.

Orient a payer to Y·F=7. Y−F is genuine, and all mutual half-products are 1 (light) or 2 (heavy), as proved in the linked work. The independent-positive case already has degree at most three. We treat the unique-positive-edge case.

### Exhaustiveness of the finite mother list

Any five payers map into the elliptic four-space [Y]⊥/〈[Y]〉 over F7. Relative to any three, their three mutual products a,b,c belong to {1,2} and give a nonsingular Gram C with determinant 2abc, a nonzero square. Up to permuting the anchor labels this is one of four cases. The complement has a nonsquare coefficient, represented by 3, so an extra root takes (v,t) with v in {1,2}³ and t in F7, and vᵀC⁻¹v+3t²=0. Enumerate unordered pairs of extras with mutual half-product 1 or 2. No two images coincide: their inner product would then be zero. Permuting the five labels gives just the following four canonical heavy graphs (a=light, c=heavy, lower triangle in row-major order): aaaaacacaa, aaaacccaca, aaccaacccc, aaccccccca. No heavy-edge numerical cap is used.

### Named charts and a reversed exact projection

Use exactly the [previous complete one-edge 123 charts, single-payer tests and pairwise intersection necessities](../2026-12-27-rank38-nonnative123-five-paid/README.md). The 137 unlabeled charts and all 180 allowed mate assignments are retained; there are 14,872 same-sign single-payer candidates. DFS assigns one candidate to each labeled mother vertex, imposing light or heavy as specified. Identical row reuse is not an extra assumption: assigning the same row would already share at least four named negatives against cap two. All 23 physically named points (6 positives, 17 negatives) and the actual parent and mate edges are used.

Let Π=(27I+J−9A)/63 be the orthogonal projector onto the ordinary −4 eigenspace. On those named points define K=(63Π)restricted. Its diagonal is 28, edge entries −8 and nonedge entries 1. Every one of the 180 K is positive definite, established by positive integer fraction-free pivots. For each selected Fano use its signed field F and T=9(S+2W)−4·1, both in the same eigenspace. On the named points f,t record their actual values. Signed/unsigned physical column inner products are:
- F_i·F_i=14, F_i·F_j=2h;
- T_i·T_i=126·35, T_i·T_j=126·(−1 if light, −10 if heavy);
- F_i·T_j=0 (also for i=j).

Project *the selected columns* off the span of the named Πe_x, instead of projecting the 23 sites off the Fanos. The necessary Gram matrix after multiplying by the positive d=det K has (field-column u,v) entry
```
d·〈u,v〉 − 63 u_namedᵀ adj(K) v_named.
```
It is unnecessary to append Y as an additional named vector: its centered projection is the signed sum of the 23 physical columns. The verifier implements integer fraction-free Gauss-Jordan on [K|I] to obtain [dI|adj(K)], then symmetric fraction-free tests on the residual matrix. A negative diagonal pivot excludes PSD; at a zero pivot PSD requires the entire rest of that row to vanish, otherwise the corresponding order-two minor is negative. A zero row/column can be discarded without changing the previous nonzero pivot. All divisions in residual PSD elimination are checked exact; no tolerance or heuristic rejection is used.

The one-Fano PSD test leaves 13,036 rows. For each of the four canonical mothers, the number of five-tuples getting through the graph, single, and proper-prefix tests (in the DFS order coded) is respectively 1,708, 1,364, 0 and 240. Their final exact tests leave **zero in all four cases**. Any actual assignment would have PSD at all prefixes and appear in its labeled DFS, so all five-payment tuples are excluded. This supplies a four-payment bound; it does not exclude four.

Reproduce with `python3 anchors.py` followed by `for i in 0 1 2 3; do node verify.js "$i"; done`. No third-party libraries are used.
