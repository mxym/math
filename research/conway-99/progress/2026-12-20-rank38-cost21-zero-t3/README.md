# Zero-crossing double cost-21 edges: the complete t=3 layer

Research: Zhang, Yongxian.

Suppose two orthogonal centered cost-21 directions share a physical edge in a hypothetical strongly regular (99,14,1,2) graph of Seidel rank at most 38 modulo 7. Suppose their two disjoint six-cycles have no edge between them. Each exclusive endpoint wing has twelve vertices, labelled by the ordered pair of their contacts on the two six-cycles. The label sets of the two wings have at most **two** labels in common. The earlier t=4 layer established at most three; here we exclude t=3. No claim is made about t≤2, about other double edges, about the entire rank-38 case, or about the graph.

## Coverage and replay

Out of 9,931 starting geometries, exactly 1,695 have t=3. They have 864,658 legal labelled matching arrangements and **797,150** representatives under the actual geometry stabilizers. Their disjoint terminal counts are:

| Obstruction | Canonical diagrams |
|---|---:|
| Negative true projection quadratic (integer arithmetic) | 737,941 |
| No feasible exterior neighbourhood of the required kind | 41,146 |
| No mutually compatible exterior neighbourhoods | 15,714 |
| Exact modular rank on physical contact branches | 2,349 |

The last row consists of 1,204 first-pass modular certificates and 1,145 diagrams initially marked unresolved, all 1,145 later proved impossible. The original per-geometry / per-hard-diagram accounting is in `geometry-receipts.json.gz` and `1145-second-pass.json.gz`. The working searches overlapped on 313 geometry IDs; only one completed entry per geometry was used (601 from the first source, 1,094 from the second). Exact duplicate keys and the raw/canonical counts were checked; `missing` is empty. The primary computation closed all 797,150. Separately, at packaging time 1,125 of the 2,349 rank leaves had already been rederived directly from newly generated raw exterior words with the portable verifier; those distinct completed rows are in `raw-rank-independent.txt`, not extrapolated to other rows. Every rank terminal, including the initial 1,145 hard leaves, is rerunnable. None is accepted merely on the stored result or on a budget/timeout.

Unpack in a fresh writable directory; C++17, system LAPACK, Python 3.10+ and NumPy are required. The canonical manifest keys are compared for equality with the mathematically defined set of **all** t=3 geometries before any sub-shard is selected.

    sha256sum -c SHA256SUMS
    sh build.sh
    OPENBLAS_NUM_THREADS=1 python run3.py --only terminal
    OPENBLAS_NUM_THREADS=1 python run3.py --only ordinary

The two runs can be replaced by one full `python run3.py`, or distributed using every residue `--offset j --shards N` for j=0,...,N−1. Geometry and word order are regenerated, not read from asserted ranks. A failed assertion, nonzero process exit, or incomplete run is **not** a certificate. See previous-methods.md for the two true projections and the earlier t=4 branch; the special t=4 linear-budget leaf is not used here.

Archive `rank38-cost21-zero-t3-replay.tar.gz` has SHA-256 `b7f15980d7a2a1c9350ebe79c8047be80d6251137aee512c9e1f3972a35156c9`. Extract it with `tar -xzf rank38-cost21-zero-t3-replay.tar.gz`, then run the commands above inside `zero-t3`.
