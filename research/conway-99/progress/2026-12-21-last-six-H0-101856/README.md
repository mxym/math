# Terminal six-type rank38, H=0: at most 101,856 true 337

Zhang, Yongxian

Let H count native Hoffman 22-cocliques and Q count the native positive-charge raw339 fields with exactly one negative double (the positive pair may be adjacent or not). No assumption about the 337 negative triangles. The new disjoint double inventory and associated edge rebates are proved in `native137-complete-double-ledger.md`. All other ingredients are those of the [previous 101,987 package](../2026-12-21-last-six-H0-101987/README.md), including the fixed-small-Q paired `zeta` price.

| Q | Floor of exact upper bound |
|---|---:|
| 0 | 101,856 |
| 1 | 101,832 |
| 2 | 101,817 |
| 3 | 101,815 |
| 4 | 101,794 |
| 5 | 101,792 |
| 6 | 101,802 |
| at least 7 | 101,603 |

The maximum is 101,856, an improvement of 131. This is only a ceiling in the H=0 branch, not a feasibility statement, and it does not subsume the conditional H=1 fixed-block estimates. The Q≥7 certificate uses only general new rare-stock inequalities, not the finite-Q exception rebate.

## Replay

Place `verify.py` beside `H0-ledger-duals.json.gz`. Use the same six pinned public inputs as for 101,987: reduced 138-coordinate atlas, station archive, and unres/convex/stock/joint arrays (or their existing public archives). Invoke:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

Full exact 143-coordinate verification uses Python standard library, checking all positive weights, signed equalities, source hashes, and exact integer floors. There are 45–48 positive weights and 91–93 signed equalities for each branch. No new harmonic or general shell row was needed by the emitted proof. The 48,046-byte compressed stock certificate SHA-256 is `ecfd2397ea1f9a8993b97f5007e154883377bf1d0f00f4aae42abb7512700e1c`.