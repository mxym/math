# Terminal six-family face: at most two additional true native 123 fields

Zhang, Yongxian

The full private-deck count now applies to **all** surviving cases with T≥1, not just T=E=0. The six suites give T≤2 throughout the terminal rank-38 six-family face; if E=2 then T=2. The count T is the number of additional genuine native 123, after the 99 station fields, and E counts their positive edges. This restricts the face; it is not nonexistence for that face or rank.

| Q | E | T (integer) | G337 |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 99,468–99,960 |
| 1 | 0 | 1 or 2 | 99,385–100,172 |
| 2 | 0 | 1 or 2 | 99,438–100,035 |
| 3 | 0 | 1 | 99,523–99,906 |
| 1 | 2 | 2 | 99,540–99,997 |
| 2 | 2 | 2 | 99,662–99,830 |

Q=4 has only T=E=0, and the preceding packages already rule out E≥4, Q≥5 and H≥1 on the face. T=E=0 is untouched.

## Why the same marked price is valid

Let Π be the full eleven-mask weighted sum `[12,8,4,4,6,0,2,0,0,0,0]` of companion-pair counts. The [already audited paired-edge proof](../2026-12-22-terminal-six-double-private-deck/crossed-private-proof.md) transports each ticket to an actual nonsaturated true236 with a marked isolated, negatively capped positive edge. Its isolation, cap, true-unit transport, and physical inverse do not require E=0 or T=0.

Write S for the number of genuine236, N for their total positive isolate count, Z for those with a whole positive P3, s for those saturated with three positive matching edges, and RG for the exact number of their isolated, negatively capped positive edges in the older full geometric ledger. A true236 has only isolated points, K2 or P3 in the positive shore, and a P3 leaves exactly four isolates and no other edged component. Specifying a positive triangle gives charge-1 cost below the floor, and a larger triangle-free component contains an induced P4/claw (or C4), which gives a short reflected shell incompatible with its visible leaves. With both a whole P3 and another positive K2, the five marked points reflect to charge3 norm39 with the path leaves and the K2 ends all positive, also impossible. Thus a P3 field pays no good-ticket edge. Each other nonsaturated field has k≤2 positive matching edges and can pay at most k marked flags out of its 2(3−k) excess isolate units. The saturated fields pay three distinct good flags apiece and are disjoint from the nonsaturated payment. On summing, N≥3S−2s+Z, and the two usable exact rows are
**N−S−3Z ≥ Π** and **2RG−9S+3N−3Z ≥ 2Π**.
These are separate observations of the same tickets, not additional tickets to be added. In the E=2 cases N,Z,RG use the already published all-E exact ledger, not the E=0 specialization.

## Reproduction

Standard-library Python: pass the [original SHA-pinned low-tail verifier](../2026-12-22-terminal-six-low-tail-envelope/verify.py), its same six original public source inputs, and the six gzip certificates (in table order), to the new verifier. It loads only the case-row construction prefix of the old verifier and inserts the two displayed inequalities. The eighteen records check the lower/upper B and upper T of each row in original 162 or 165 coordinates. No assumption on the global value of B or on integer microcategories is made.

* Q=0, E=0: 20525 gzip bytes, SHA-256 `b1f68c741938d1cf46ea219bac31631d2c2bf3d7dc7715c4115b40d002e7c5f8`.
* Q=1, E=0: 20765 gzip bytes, SHA-256 `e33fda9215db609d38308f98eb5bb8db77b21c69528dd01e8c3fd4566d929c07`.
* Q=2, E=0: 21041 gzip bytes, SHA-256 `a17aefdac21679d49b5943cbca59922f86c8be8e9fa9a3f1711261c9c77be822`.
* Q=3, E=0: 20579 gzip bytes, SHA-256 `ccd22be528eb9d552ceb6ea3fa28fdf91e2256e4525149c3b6cf5770cd6819a3`.
* Q=1, E=2: 21333 gzip bytes, SHA-256 `0a8499daca75d9b0f458f9b8949d908d1ca24b195e10d52e88e6b3d8ac10df0c`.
* Q=2, E=2: 20795 gzip bytes, SHA-256 `f902aaa4ec7b3b53e6881d130cba240d909b75580c8b61fd69b584502816586c`.
