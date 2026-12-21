# A parity law for native 236 and 339 on the rank-38 six-type face

Zhang, Yongxian

Assume the graph-wide six-type face {016,020,125,127,226,337} at rank 38. Write (S_g) for the genuine native unit-236 population and (Q) for native 339 fields of positive charge with one negative double. Then **(S_g\equiv Q\pmod 2)**, for any (H) and without a negative-triangle assumption.

The [native ledger](../2026-12-21-last-six-H1-no-Q4/H1-integer-ledger.md) gives (S_g=C_{236}-693-17T-3J_0-J_1-2Q_0), (C_{123}=99+T), and (C_{339}=231+22H+J_0+J_1+Q). Therefore (S_g-Q\equiv C_{236}-C_{123}-C_{339}-1\pmod 2). Here the native neutral norm-14 coordinate (C_{014}) vanishes at rank 38; this is not a claim that the whole-graph Fano count vanishes.

The checker derives an exact identity on the free coordinates of the published station atlas: 495537 times (C_{236}-C_{123}-C_{339}+98+22H) equals twice the displayed integer combination. Neutral shell counts in that combination are divided by two, legitimately pairing nonzero opposite fields. Positive-charge shell counts already count only one orientation. The odd coefficient 495537 gives the claim. Run `python3 verify.py station-atlas.tar.gz`; the checker pins the public atlas by hash. This is a necessary congruence, not exclusion of the six-type face.
