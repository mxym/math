# Rank 38 terminal six: 333 caps and low-degree 22-cocliques

Zhang, Yongxian

On the terminal-six (H0,Q=1,T=E=0) branch, write B for the actual
337 population. With the certified upper B≤100248 and the certified
G014=0 on B≥100229, three exact dual combinations give:

| Lower threshold on B | Actual G333 cap | Unordered intersection-eleven pairs cap |
|---:|---:|---:|
| 100229 | 20 | 100 |
| 100240 | 16 | 64 |
| 100245 | 15 | 56 |

The right column uses the [rank-free Mantel bound](../2026-12-22-rank-free-333-intersection-eleven-mantel.md),
not an identification of all raw 022 fields with pairs of actual cocliques.
G333 measures actual positive-charge cost-33 unit negative fields, which
are exactly the carriers in the Mantel proof. The actual number of
22-cocliques is already at least 88 throughout the first band
([exact prior shell certificates](https://github.com/mxym/math/commit/8852e555217de91b10ceccdc531785a649094267)).
Hence at least 24 actual 22-cocliques have degree at most one in the
intersection-eleven graph at B≥100240; at least 32 do at B≥100245.
This does not exclude any of these bands by itself.

Replay with
`python verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT shells.json`,
using the same first seven inputs as the
[100248 exact upper package](../2026-12-22-terminal-six-exact-tree-100248/README.md).
The verifier uses the original low-tail source and the already published
full-deck row, adds the stated band ceiling, floor and actual G014 equality,
and checks each 49-term rational dual in the exact equality quotient.
Optional FLINT accelerates the exact RREF. No optimizer is used in replay.
