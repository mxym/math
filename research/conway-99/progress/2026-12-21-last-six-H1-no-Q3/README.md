# Final six-type rank38, H=1: Q=3 is excluded

Zhang, Yongxian

The [prior conditional Q3 split](../2026-12-21-last-six-H1-Q3/README.md) proved that if \(H=1,Q=3\), then \(T=1,E=0,G014=0\); its \(T=0\) branch was excluded. Apply the [original fully-private D0 nonsaturated-236 isolate inequality](../2026-12-21-last-six-H0-101692/full-private-D0.md), now independently checked,
\[
6W-6Q_0+13s_Q-5n-S-6J_0+6D+6F-6M+P\ge0
\]
with \(s_Q\le Q_0\) and the indicated two established lower estimates on \(n\). The fixed six-type face plus these rows has the exact strictly signed contradiction \(-1\) on the full 143-coordinate atlas. The replay uses 44 nonnegative rows and 95 signed equalities. It takes neither a bound on \(G337\) nor the conditional \(U_7\) 144-coordinate shelf nor any actual fixed-block angle as input. No 337 negative-triangle assumption. The newer usable-line or one-charge-per-g refinements of the D0 price are not used.

Combined with the preceding separate Q4 and Q≥5 exclusions, \(H=1\) now implies \(Q\le2\).

Place `H1-Q3-T1-D0-empty.json.gz` beside the checker. Run `python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source` using the [same six published inputs](../2026-12-21-last-six-H1-no-Q4/H1-integer-ledger.md). Both dual simplex and interior point discovery produced rational equalities independently; the accompanying standard-library checker uses only the fixed exact certificate. The compressed file is 6,325 bytes, SHA-256 563ede4564306b95f22243230935c60399753d0cc8244f1c321ec07c607f7d26.
