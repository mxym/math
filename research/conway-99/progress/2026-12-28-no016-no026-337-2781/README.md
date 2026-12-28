# No ordinary 016 and no genuine 026: at least 2,781 positive 337s

Zhang, Yongxian

In rank 38, if there are no genuine 016 or genuine 026 axes, the number B of positive-charge 337 fields is at least **2781**. No assumption on the number of 020s, genuine 018s, 121s, or other colors is made. In particular, the B=0, D=0 face of the 018-present/no026 entry is excluded at *every* L, not merely a finite range of 020 populations. The qualitative B=0 exclusion on this face was already known: the [earlier absence-conditioned inventory](../2026-12-26-rank38-no016-smallT/README.md) gives B≥778 when T=0. Our strengthening is numerical. Raw neutral norm 26 need not vanish: its actual unoriented population remains T+4g with g the positive-charge 121 population.

This is a single original-coordinate dual over the [published three-stock ledger](../2026-12-26-rank38-three-stock-whole-rank/README.md), using precisely its DT domain. With D=0 there are no unordered ordinary-016 pairs b_j, no mixed 016/018 pairs x_j, and no literal 018 boxes with a 016 side. The cost-16 difference of a 018 pair at angle ten is absent too. The explicit row do18 restricts on this face simply to 18·19·(2772−g)≥0, because D and every b_j are zero. This is the rank-38 bound of two directions per physical edge, two actual fields per direction, 693 edges. Thus this certificate does not rely on a positive-D edge-intersection estimate.

The positive rational objective intercept is 3421932920944448273559089435193391189341181817540 / 1230770595682688580332043340037443860063503921, strictly between 2780 and 2781. Run `python3 -IB verify.py` in the repository, or pass the three original source files as arguments (2986 source.zip, small-shelf verify.py, three-stock check.py). The verifier only accepts the pinned original source, checks all 221 rational coordinates, and needs no floating-point solver.

Independent full cold replay returned exit 0: all 221 rational coefficients exact, 110 terms (77 positive), ceiling 2781; no restriction on 020.
