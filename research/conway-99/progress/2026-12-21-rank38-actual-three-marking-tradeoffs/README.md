# Rank 38: a graph-wide tradeoff between actual markings 018, 026 and 337

Zhang, Yongxian

Let Z denote the oriented signed-unit neutral 018 count, U the oriented **signed-unit** neutral 026 count, and B the true charge-three 337 count. Neither rank-38 graph existence nor a negative-triangle assumption is made. For every such graph:

    8 Z + U + B >= 43200
    12 Z + U + B >= 56440
    16 Z + U + B >= 291768/5
    27 Z + U + 3 B >= 5564520/43.

In particular Z+U+B >= 5400. The four rows have no shell absence hypothesis. If Z=0, an extra geometric cut becomes available, yielding U+B >= 1669640/27, thus U+B >= 61839, without constraining either U or B to vanish. These are necessary lower bounds on actual graph-wide populations, not a graph exclusion. Unlike a raw norm-26 theta coefficient, U contains no translated 121s. The orientation and normalization are Z=G018, U=344 times the native U026 chart row, B=G337. Equalities in the unweighted lower bound 5400 would force U=B=0 and N016=2300, N121=2772 by the positive cap weights in the first witness; these are necessary conditions, not an existence claim.

Run with Python 3:
```
python3 verify.py rank38-135040-transfer-reduced.json.gz public-unrestricted-colored-cover/replay.tar.gz
```
The second source can also be the certificates.json.gz from that public replay. Both canonical sources are hash-pinned and decompressed by the checker. Outside their nonnegative original rows, unrestricted colored equalities and nonnegative colored inequalities, the only required facts are the global rank-free N016 <= 2300 (fixed-root 280 good-triple slot bound) and N121 <= 2772 (physical two-direction cap per edge). For the single no018 corollary only, we use 52N016+84N014 <= 83160+9N020 from the published nine-collision bound, dropping the nonnegative 12H2. No conditional fan rows occur. The replay checks unrestricted tags and the positive sign of every stored inequality, verifies all five identities over the rationals, and checks that the sole conditional row/equality are used only when Z is absent. It does not execute a source verifier or depend on a numerical solver.
