# Rank 42, selected M48/Y8, t=0: complete W=524, 526, and 528 exclusions

Zhang, Yongxian

These are three full layers of the specified no-Fano palette; no other M48 or rank-42 case is excluded by this note. Reuse the exact physical singleton angle chart, station energy constraints, 7,338 integer octagon histogram convex hull, and full integer E,T mother construction of the [W522 supplement](../2026-12-24-M48-Y8-full-W522/README.md). The three frozen additional rational prices are anchored at (W,E)=(524,280),(526,276),(528,290). They need no E284 price from W522. The proof driver checks the SHA-256 of the prior verifier, regenerates the historical price domaining, and for every remaining integer ticket verifies strict positive separation by at least one of the three exact prices. No numerical solution is trusted and no stored prefiltered list is substituted for the integer mother domain.

Run `python verify.py /path/to/2026-12-24-M48-Y8-full-W522/verify.py` with all three `W…prices` files next to this script and the complete source directory map described in the W522 README. Keep the original W522 octrows.b64 and E284.prices adjacent to that upstream verify.py (its hash is checked). This script reuses its original replay functions but does not use its E284 price in the new coverage.

Independent complete exact root replay, exit code 0:

| W | E groups | Individual integer E/T tickets | Remaining after old prices | Remaining after new prices |
|---:|---:|---:|---:|---:|
|524|46|1491|43|0|
|526|48|1650|65|0|
|528|50|1817|93|0|

Last line: `VERIFIED three complete adjacent layers`. Across the three layers, 4,958 tickets were checked and 201 previously unresolved tickets strictly excluded. W=530 and higher interior W values are not claimed here.
