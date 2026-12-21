# Rank-38 terminal support: actual 337 lower endpoints by native Hoffman count

Zhang, Yongxian

Assume the rank-38 terminal support \(\{016,020,125,127,226,337\}\). Let \(G_{337}\) be the actual graph-wide count at positive charge; let \(H=C_{222}\) count actual native Hoffman cocliques and \(Q\) count actual native raw339 fields with one negative double and two positive singles. Both native counts are literal integers. No hypothesis on negative triangles of 337 is used.

| \(H\) | Charge-339 defect case | Exact lower bound on \(G_{337}\) | Integer floor |
|---:|:---|---:|---:|
| 0 | \(Q=0\) | \(172387768202081880/1738321712159\) | 99,170 |
| 0 | \(Q\ge1\) | \(1520459155593767602618398/15329177294505529451\) | 99,188 |
| 1 | \(Q=0\) | \(4113054050395221631636373269028/41601331694909355237974439\) | 98,869 |
| 1 | \(Q\ge1\) | \(192513537493788177003508499448050/1946776315691557775486933257\) | 98,889 |

In particular the H=0 branch starts at 99,170 and the H=1 branch at 98,869. Since [H≥2 was excluded](../2026-12-21-last-six-H-le1/README.md), the overall lower endpoint of the terminal face rises from 97,958 to **98,869**, without claiming either remaining branch is feasible.

Use the same 143-coordinate normalization, inherited true-123 rare stock and isolate-pool corrections as the [H=0 Q-split upper package](../2026-12-21-last-six-H0-101987/README.md). All physical rows used here hold for either H=0 or H=1. When \(Q=0\) no saturated native236 has an old shared zero, since any such exceptional source gives the actual one-negative-double native339 fold; use \(6S_g+4n-6Y+6V\) in the rare edge deficit (the old positive-double rebate remains \(792T-156E\) overall). When \(Q\ge1\), the certificates use only the inequality \(Q-1\ge0\) and general physical rows. A positive multiple of this inequality replaces the discovery problem's \(Q=1\) equality, with *no* switch-pair or fixed-Q row in either certificate. None of the four certificates uses the separate triangle cubic identity or any hypothetical source multiplicity.

## Exact replay

Use the six exact published source archives from the 102,483 package. Put H01-lower.json.gz beside the checker. The certificate archive is 23,207 bytes, SHA-256 7d74f6232d56286f4cef01231fbd8c0ccca63b5df7081620b74e0e53f6a34565.

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

The verifier uses only the standard library and checks the 143 rational coordinates and all signs, with exact upward rounding for the lower endpoints.
