# Rank42 A2 e002 / delta=1: exact residual census (301 cores)

Zhang, Yongxian.

The rank42, no-Fano M51/Y24 native 123 A2 box with one active exceptional axis is not excluded as a whole. The following is a complete necessary-core census with independent integer replay.

- 6,486 normalized far graphs.
- 8,212 initial exceptional attachments, of which 141 violate the exact private matching ledger.
- 16,336 complete named cores from the remaining attachments. 11,198 violate the local physical row constraints, and 4,837 are excluded by strict integer Farkas certificates.
- The remaining 301 named cores lie on 284 far graphs, and **all have the opposite exceptions in the only active chamber matched**, q2=1.

The physical row construction and matching ledger are those of [the e222 census](../2026-12-22-rank42-A2-e222-delta1-176-cores.py), with this box's actual sign multiplicities. The six data files contain all 76 compressed shards of fixed certificates (SHA-256 verified) and the full generator/ledger and residual core list are embedded in verify.py. The optimizer is disabled, and every inequality price has nonnegative inequality multipliers and nonnegative column evaluations, with strictly negative required total. The checker also regenerates the full named-core coverage, and checks all remaining records and q2=1.

Run with Python 3, NumPy and SciPy:

```sh
OPENBLAS_NUM_THREADS=1 python3 verify.py
```

The independent full replay returned `VERIFIED 6486` and exactly the counts above. This is a necessary-condition theorem for one native A2 box at the specified rank and inventory, not a construction or a proof of nonexistence.
