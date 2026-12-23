# Fifteen further physical K=12 boards fail their full 50-site wings

Zhang, Yongxian.

Scope and proof are exactly the literal 26/38/44/50-site extension of [the earlier 568/2 and 614/2 proof](https://github.com/mxym/math/blob/f3f38f2162ff6ec4f8389f25f59f7650a3c70990/research/conway-99/progress/2026-12-23-shared-edge-real-wings-f7.md). This is the last rank-38 palette, shared-primary-triangle centered-angle-two common-real-dark-edge configurations with two basic 236s of positive type 2K2. These fifteen **different input board labels** are all among the 338 exact “feas” passthroughs of 1df9e9eb6d1c75c0d16c91bfd790dc9a04ba3ef2. They are disjoint from the earlier two. Input board labels are counted with the original numbering, without pretending to identify 15 new isomorphism types. Two equal counts are not a duplicate input board.

Each row enumerates *all* individual positive and negative signed six-seat wing profiles, all legal matches/38-seeds for an opposite-sign B,C pair, and both remaining wings in a deterministic order. Every viable GF(7) 44-seed must extend to six last, mutually nonadjacent wing sites. None does. There is no floating or numerical optimizer in the replay. The rank≤38 assumption is essential to this replay, not a claim about rank40/42.

rep | board | 38-seeds | 44-candidates | 44-rank≤38; final always 0
---|---|---|---|---
69 | 5 | 72 | 29392 | 96
71 | 5 | 156 | 69984 | 208
72 | 5 | 132 | 31324 | 90
531 | 4 | 88 | 1016831 | 2974
546 | 2 | 204 | 62116 | 179
561 | 9 | 33 | 306591 | 932
565 | 7 | 192 | 67532 | 197
569 | 2 | 88 | 13344 | 32
573 | 2 | 44 | 339205 | 977
573 | 38 | 44 | 339205 | 977
613 | 2 | 212 | 139560 | 422
621 | 2 | 40 | 299451 | 920
648 | 7 | 204 | 62116 | 179
651 | 7 | 56 | 9580 | 37
663 | 1 | 129 | 67569 | 198

Totals: **1,694** 38-seeds → **2,853,800** 44-candidates → **8,418** rank≤38 candidates → **0** full 50-wing completions.

Scope bookkeeping: considering *just the published 3,292-board first pass and the 2+15 physical extensions*, the 338 original K=12 pass-through labels drop to 321. This is not a total surviving-case claim after other sometimes-overlapping cuts. NO entire original representative is closed by these K=12 board labels; some other K, or even other K=12 boards, may remain. Table below gives (2,2) board count *before* K/LP pruning and exact K=12 category remaining from the cited first pass after this packet, ignoring other independent overlapping cuts.

rep | all original (2,2) boards | 26-passthroughs at K=12 | those not closed by this packet
---|---|---|---
69 | 66 | 1 | 0
71 | 66 | 2 | 1
72 | 66 | 1 | 0
531 | 26 | 1 | 0
546 | 77 | 1 | 0
561 | 67 | 2 | 1
565 | 34 | 1 | 0
569 | 34 | 1 | 0
573 | 46 | 2 | 0
613 | 28 | 1 | 0
621 | 40 | 1 | 0
648 | 77 | 1 | 0
651 | 77 | 2 | 1
663 | 78 | 3 | 2

Run `OPENBLAS_NUM_THREADS=1 python verify.py`, or select representative/board tickets (e.g. `python verify.py 573/2 573/38`). The fixed list and exact three-stage counters, including zero 50-site survivors per board, are asserted. Independent shards partition the 15 tickets, not partial profile searches. NumPy only.

Independent cloud replay passed all three groups: 10 [1445,552517,1638], 1 [88,1016831,2974], 4 [161,1284452,3806], totaling 15 boards and the stated full counts. [Standalone verifier](2026-12-23-shared-edge-real-wings-f7-batch15.py).
