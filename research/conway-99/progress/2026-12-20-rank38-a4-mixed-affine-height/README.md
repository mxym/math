# Three integer-height contradictions in the A4 mixed-loss atlas

Research: Zhang, Yongxian.

**Scope.** The rank-38, three-edge-connected, connected-component split 24+12 with d4+d1, big type A4 and one normalized mixed invisible-current line. These three exact obstructions remove small-B13/f146, B13/f570 and B27/f66, each with labelled atlas weight 16. No claim that all such triangular neighborhoods occur, or that the rest are possible, is made.

Write C for the 36 by 60 incidence matrix of the six near contacts of each far point (four in the 24-block and two in the 12-block). Every row of C sums to ten. Q=CCᵀ is **known before the 60 far vertices**: diagonal ten, off-diagonal 2−W_ij−(W²)_ij−[colour(i)=colour(j)], where W is the internal 36-point adjacency; subtracting the shared high colour represents known root common neighbors. The mixed-line condition says that the sum of its assigned old charges on every far word is zero mod 7.

Each witness is an integer vector z on the 36 stations, congruent mod 7 to a nonzero scalar multiple of the named mixed charge. Consequently h=Cᵀz/7 has 60 integer entries in every actual completion. **No zero-sum or signed-unit assumption is imposed on h.** In each of the three cases the supplied components and explicit z give

    sum(z)=21,    zᵀ Q z=1372,
    sum(h)=10·21/7=30,    sum(h²)=1372/49=28.

This is impossible: for every integer n (including negative integers) one has n(n−1)≥0, but summing here gives −2. These are exact impossibilities for the specified charts, not numerical infeasibility flags. The proof does not require a choice of signed shores, a large tree search, a far-neighbor graph, or even that |h|≤1. The full graph rank assumption is used to obtain this atlas/line, not in the final integer inequality.

**No double-counting.** prior.tsv lists all 143 previously eliminated normalized charts by exact (small type, direction) keys with weights and stages. It contains the 121 in the initial atlas certificates; the five shortfield, three weighted four-/five-site, one six-site, eight further weighted, two weighted-six, and two charts f1248/f612; then B27/f101. orbits.json is the established 612-key catalogue. The verifier checks for duplicate, missing or wrongly weighted keys and proves each of the three rows is outside their union. The net changes are 143→146 normalized directions and 1690→1738 of 7200 labelled; 466 normalized /5462 labelled still open at this checkpoint. These are neither graph counts nor asymmetry classes. If another new chart is later closed, numbers must be reconciled by exact keys, not by adding arbitrary search tallies.

**Replay.** Run python3 verify.py (Python standard library only). Optionally pass the original mixed121 certs.json.gz as the sole argument to check the 121-key subset directly against its archive. The weak4_B.in arrays are the same published 24/12 components and fixed bases as the parent atlas. In a direction f=(f0+7f1+49f2+343f3), the big charge is the corresponding linear combination of the four ordered basis rows; the small generator is the twelve entries immediately after this basis (the following thirteen zero control values are ignored). verify.py checks the actual congruence at all 36 sites.
