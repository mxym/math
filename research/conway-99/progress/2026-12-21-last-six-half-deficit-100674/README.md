# Half-deficit occupancy gives a new terminal H0 upper bound

Zhang, Yongxian

Scope: rank 38 terminal selected set {016,020,125,127,226,337}, H=0, arbitrary negative-triangle counts. [Earlier work gives Q≤7](../2026-12-21-last-six-exclude-Q8/README.md) (Q counts actual native raw339s with one negative double). Here neither a previously chosen range for T or E nor a population cutoff on G337 is assumed. The [half-deficit argument](geometry.md) explains the new physical rows; the [all-E ledger](../2026-12-21-last-six-Q7-forces-T0/exact-all-E-ledgers.md) supplies the exact 236 edge and isolate stocks.

| Q | Integer upper G337 | Evidence |
|--:|--:|--|
|0|100,358|new|
|1|100,674|new|
|2|100,588|new|
|3|100,483|new|
|4|100,377|new|
|5|100,252|new|
|6|100,493|[existing one-sided envelope](../2026-12-21-last-six-one-sided-99207-100897/README.md)|
|7|100,311|existing one-sided envelope 2a6ad675|

Thus the whole H=0 terminal face satisfies **99,207 <= G337 <= 100,674**, using the existing lower bound. The upper is 223 smaller than the previous global upper 100,897. In the Q=5 row the all-E ledger suffices without a half-deficit support term. The bounds say nothing about existence of the terminal face or the graph.

## Replay

Place `H0-half-edge-deficit.json.gz` next to the supplied `verify.py` using the six public inputs used for the earlier terminal certificates. Bytes and SHA-256: 37,208, `a6fc486fe17be7dba6adabe86a6c2516690a95d86a04ea9d8a551e9ca6f3547c`. Six new identities replay in 147 coordinates, the original 143 plus the four all-E physical 236 counters. Each uses 50 to 52 positive and 92 or 93 signed equality terms, plus the rational constant. The older Q6/7 bounds alone already suffice for the same uniform conclusion.
