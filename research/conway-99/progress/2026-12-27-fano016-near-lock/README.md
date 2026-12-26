# A joint Fano/016 near-lock tariff for a physical edge

Zhang, Yongxian

Assume no genuine signed-unit 018 on the chart. Let D and L count genuine unoriented 016 lines and physical unoriented Fano lines, respectively. For **any** actual edge pq let e count all these lines that contain exactly one of the two endpoints. Then

    640D + 560L ≤ 241560 + 393e.

In particular at an actual 016 lock every exceptional line must be a Fano, so e≤L and

    640D + 167L ≤ 241560.

This is an affine inventory constraint, not global nonexistence. At D=376 it forces L≤5, at D=377 it forces L≤1, and D≥378 allows no such lock. By the [native reflection theorem](https://github.com/mxym/math/commit/090e8ed538d7d2331e0a574bddbf4c3cceb7f8ed), N=3,E>0 on the fourth no-125 supports has exactly D=376 or 377 and every positive native edge is an actual 016 lock. These Fano cutoffs therefore apply to that whole residual without any hypothesis about which Fanos the natives pay.

**Why the row is physical.** Use the seven groups of the [two-station method](https://github.com/mxym/math/commit/673fe8b3e5cd3146b9cda6aaf1a2296344c568ff): three triangle roots, three private wings of twelve, and the sixty far sites. Use all four-tip block types at the three roots, not just lock-compatible blocks. Under no true 018, no distinct 016/Fano pair can repeat three tips at a physical root, and no distinct Fano/Fano pair can repeat them by the [mixed-hole theorem](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba). The 016/016 case is [rank free](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca). Thus the same orbit multiplicities, triple capacities, ten-tip pair matchings, reciprocity and physical triangle counts all apply to the **union** of the two genuine source families. The site sum now gives 16D+14L, not 16(D+L). The two existing wing-square lower rows are also legitimate: each actual 016 edge lies on at least two induced core squares (canonical 32-edge deck), and each Fano edge lies on three (every pair of negative or positive sites has two common neighbors on the opposite shore). No endpoint locking is assumed in deriving that lower bound: a block at a marked wing site containing its root and a tip in the opposite wing is counted whenever there is a core square on the root edge; extra counted blocks from other situations are harmless. Write d_p,d_q,r for total joint site and edge incidences. Then e=d_p+d_q−2r exactly.

**Certificate.** `python -IB verify.py` (standard library) regenerates all twenty physical star types and 1,027 nonnegative joint columns. A combination of 430 positive inequalities and 41 signed equalities dominates column by column the objective D+7L/8−393e/640; exact right side 6039/16. Every rational operation, both Fano cutoffs, and the total mixed price are checked; there is neither an LP dependency nor tolerance.