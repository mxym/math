# Scalar chart 88: complete obstruction

Zhang, Yongxian.

For the H+B exceptional 18+18 wing in the rank-38 case, the chart `rep -1 57 11` is impossible. This does not eliminate the other charts, assume a Fano configuration, or put restrictions on the binary output rank.

There are 8,649 raw six-contact footprints. The previous package's 123 Boolean and 35 unit-cost observations keep 8,295; the additional required-neighbor-range test deletes zero here. The (46,7) Boolean pair has one point in cell 1, whose feasible footprints are the 36 rows in `anchor-088.txt`. For each possibility a compulsory old physical site has no possible ten-exterior-neighbor star. The per-root check returns zero on all 36 rows. The sum of the 36 complete search sizes is 20,374,342 nodes; the largest single proof has 907,600. There are no unfinished roots or node-limit rejections. Measured root counts refer to the specified order, not to inequivalent graphs.

In a writable copy of this scalar-extra directory, also place `pair-11.txt`, `pair-11h1.orbits`, `prepare_grams.py` and `anchor_verify.py` from [scalar-star](../scalar-star/). From that directory run `python3 replay.py 88`. The original proof was run with a four-million-node retry budget per root; every recorded pass in fact finished on the first root tried. The replay fixes the explicit physical root and requires the exact node counts, not just an exit code.

**Independent fixed-root replay.** All 36 roots reproduced the original witness and node count (20,374,342 total). The two 72-line transcripts compared byte-for-byte, with SHA-256 `cddcb0463aebbe590c1696b78f98eac75413887654d2e26edbf8ad4a331953b8`.
