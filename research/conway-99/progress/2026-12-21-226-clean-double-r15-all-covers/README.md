# Clean/double-hat exchange fifteen is impossible at Seidel rank at most 38

Zhang, Yongxian

In a putative SRG(99,14,1,2) of Seidel rank at most 38 modulo 7, genuine 226 fields \(C,T\) on the same nonadjacent positive diagonal, with the two common hats zero in \(C\) and negative in \(T\), cannot exchange fifteen negative sites. There is no absent-shell or negative-triangle hypothesis in this statement.

The [hand reduction](../2026-12-21-226-clean-double-r15-extreme-wing.md) excludes the \(0+3\) and \(3+0\) moving A-wing splits. The exhaustive argument for the remaining \(1+2\) split is exactly the published [exchange-fourteen general checker](../2026-12-21-226-clean-double-r14-all-covers/README.md) with \(t=3\) instead of \(t=2\): the J set has five sites, three matched to the three new X negatives and the remaining two matched to each other; its first three sites have the three old C-negative mates R. The four cap mates K and all other anchors and projection rows follow the same formulas. In particular, the no-026 type of assumption is not used to generate these cores.

| Cover | J cores | 36 anchors | A decks | 36-PSD | Projection cores searched | Residuals |
|---|---:|---:|---:|---:|---:|---:|
| \(1^4\) | 86 | 2,136 | 128 | 128 | 128 | 0 |
| \(2\,1^2\) | 382 | 11,496 | 976 | 970 | 970 | 0 |
| \(2^2\) | 288 | 11,408 | 1,440 | 1,440 | 1,440 | 0 |
| \(3\,1\) | 624 | 21,296 | 2,208 | 2,208 | 2,208 | 0 |
| \(4\) | 576 | 22,528 | 2,880 | 2,880 | 2,880 | 0 |

The five covers close **7,626** projection cores. The machine-readable interval ledger has exactly these five index sets, and its standard-library checker verifies disjointness and full coverage. This verification is only of the coverage accounting, not a substitute for the verifier's graph and rank tests.

## Replay and observed intervals

Use the [unchanged serial verifier](verify.py) (byte identical to the one in the exchange-fourteen proof), with Python and NumPy and no floating optimization:
```sh
OPENBLAS_NUM_THREADS=1 python3 verify.py 3 0 1 1 128 1
OPENBLAS_NUM_THREADS=1 python3 verify.py 3 1 1 1 970 1
OPENBLAS_NUM_THREADS=1 python3 verify.py 3 2 1 1 1440 1
OPENBLAS_NUM_THREADS=1 python3 verify.py 3 3 1 1 2208 1
OPENBLAS_NUM_THREADS=1 python3 verify.py 3 4 1 1 2880 1
```
The first argument is the number \(t\) of moved X sites; the selectors are zero-based, the mode is the smaller wing count, and the bounds are inclusive one-based projection indices. The last argument enables the search. Check the final five stage counts in the table and the requested search count; the verifier raises on a residual. The serial source used for much of the actual run has SHA-256 `f36754f6fd8e7e6dc6fff889ce1d2c752a3bea44832f8d484690061c3aad9807`; the published serial source has SHA-256 `e82f7a08e2f024ed05502e36bf2f36debba5ba62d72071504f5c76dbcfe2c861`. A direct source diff gives only the extra residual assertion and the previously published \(t=2\) terminal count assertions; generation and the search are identical.

The interval ledger partitions each row's indices. Some intervals were verified using a scheduling variant; any interval can be independently rerun with the serial command above. The initial process-pool wrapper runs the same integer tests on the same normalized labeled cores and lists exact individual indices. The fast Schur variant precomputes \(\operatorname{adj}(B)v\) by exact integer back-substitution for each coupling \(v\) to the nonsingular pivot submatrix \(B\). If its determinant is \(d\), the Bareiss pairing recurrence evaluates the integer
\[
 d\,s-\bigl(\operatorname{adj}(B)v\bigr)\mathbin{\cdot}w,
\]
where \(s\) is the unprojected product and \(w\) the second coupling. The variant replaces that recurrence by the same integer dot product. Each candidate diagonal is additionally asserted equal to the old recurrence. One early interval used the exact rank-line scheduler: if the rank slack gives at most one coupling dimension to the old kernel, a real completion has zero coupling or lies in one of the enumerated projective lines; an exactly saturated saddle leaves zero diagonal for any zero-coupling selected site. When that direction split does not apply its arithmetic is the same Schur dot product. No result uses a floating or unverified auxiliary W test.

The final 90 checks actually ran as
```sh
OPENBLAS_NUM_THREADS=1 python3 -u verify-fast-parallel.py 6 3 1679 1700 4 1720 1725 4 1739 1800
```
where the first parameter is worker count and each following triple is selector, first, last. The variant source SHA-256 is `da0d59f541e3a69cd0c3a0776c8c60285aaff4f7b25e93e6495af27865f18ec3`. The last four rows were indices 1797, 1798, 1799 and 1800 of selector 4, all false, followed by
```text
ALL CLOSED [(3, 1679, 1700), (4, 1720, 1725), (4, 1739, 1800)]
```
with exit zero. This final check was not a complete replay of the five types; its output supplies the last missing intervals in the ledger.

## Independent verification

A separate run with the identical serial algorithm verified cores 128, 970, 1,440, 1,700 and 1,800 in their respective cover types, each with no residual, and reproduced all five generation totals. The interval accounting was checked independently as well. In addition, all forty selector-four cores 1,561–1,600 initially assigned to the rank-line scheduler were separately replayed with the published ordinary serial source. The four inclusive ten-core processes each finished with zero residual, reproducing all five stage totals. Thus the coverage of this interval does not depend on the rank-line specialization. This is targeted replay, not a claim of a second full 7,626-core run. The proof uses the [coverage ledger](cover-ledger.json), its [checker](check-cover.py), and the [exact rank-line implementation](verify-rank-line.py) described above. The rank-line restriction considers all-zero couplings separately; in a nonzero projective line and with exactly two rank slots left, any zero-coupling candidate must have zero Schur diagonal, since a nonzero one would form a rank-three subblock with a nonzero-coupling candidate and its matching old-kernel row.

## Conditional graph-wide census consequence

Assume now that true 024 and 026 are both absent, in addition to rank at most 38. The [same-diagonal clean/double-hat comparison](../2026-12-21-226-clean-double-unmarked-injection.md) has \(12\le r\le16\); the first two values would directly give true neutral 024 or 026, and the three other values are excluded by the [14](../2026-12-21-226-clean-double-r14-all-covers/README.md), 15, and [16](../2026-12-21-226-clean-double-r16-all-covers/README.md) certificates. A square carrying a clean field has its clean reflection on the other diagonal. Thus a clean square cannot carry a double-hat field on **either** diagonal. Clean fields are unique per nonadjacent positive pair without 024, and double-hat fields are unique per such pair without 026.

There are \(99(98-14)/2=4158\) unordered nonadjacent pairs. Each is a diagonal of a unique square, and each square has two such diagonals, so there are 2,079 squares. Let \(Z_0,Z_1,Z_2\) count the genuine nonadjacent-positive-pair 226s with zero, one, and two negative hats. Each square supplies at most two fields from \(Z_0\cup Z_2\), and hence
\[
 Z_0+Z_2\le4158,\qquad Z_1\ge U_{226}-4158 .
\]
Here under absence of true 018 as on the final six-shell face all genuine 226 positive pairs are nonadjacent (an adjacent pair would give a true 018 by its two-station reflection). The [certified last-six stock](../2026-12-21-rank38-final-six-stock-bounds/README.md) \(U_{226}\ge4755\) therefore gives \(Z_1\ge597\). The [exact positive-path bijection](../2026-12-21-226-single-hat-127-paths.md) identifies these as at least **597 genuine 127s with an induced positive three-path**; it is not a count of raw nonunits. If \(D_{TT}\) is the number of squares with a double-hat field on each diagonal, then \(Z_2\le2079-Z_0/2+D_{TT}\). Using the [separate last-face clean cap](../2026-12-21-226-active-prism-2638/README.md) \(Z_0\le2638\) gives \(Z_1+D_{TT}\ge1357\). Neither conclusion excludes all 226s or the last six-shell face.
