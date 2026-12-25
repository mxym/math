# The first no-018 mixed-inventory layer is impossible

Zhang, Yongxian

Assume rank 38 and **no genuine neutral 018**. Write D and T for the numbers of genuine unoriented 016 and 026 lines, B for the actual 337 count, and M=B+T. This excludes the entire integer layer **M=59,553** in both no-018 entries, not the whole rank or either entry. A second consequence prices distinct unsigned radius-25 supports, not their possibly multiple signings.

## The missing physical square

Let b_j count the unordered pairs of different actual 016 lines at absolute inner product j. They partition all binom(D,2) pairs. The 221-coordinate cone uses a tangent row at 520,

    2 sum_j b_j − 1039D + 520² = (D−520)².

Its nonnegative dual multiplier in the original no-018 mass price is exactly 738/42139. Keeping rather than discarding it, and releasing the temporary mass cutoff in a second identity, gives the two jointly valid constraints

    42139 M ≥ 2509468874 + 738(D−520)²,     18D + M ≥ 69038.

If M≤59553 then the second inequality and integrality give D≥527. The right side of the first is at least 2509505036, **1169 more** than 42139·59553. Thus M≥59554. This uses only the exact enumerated physical pair inventory, not the possible existence of an LP minimizer.

More generally put Y=42139M−2509468874−738(D−520)². Besides Y≥0 the following are simultaneous necessary inequalities; **do not add their separate right sides**. Inventory notation G means the ordinary positive-charge sector, not the native-sector subcount. G014,G020 are oriented counts, so that the numbers of lines are half these values.

    Y ≥ 14544 G333 + (48439/2) G335,
    Y ≥ (37423/2) G444,      Y ≥ (21007/2) G228,      Y ≥ 74846 G226,
    Y ≥ 215719 G014,          Y ≥ (64891/2) G020,      Y ≥ 154283 G222,
    Y ≥ 90974(2772−G121).

The first is a *single* joint certificate; the 333 and 335 costs can legitimately be combined. The final comparison uses the established all-rank G121≤2772. See [earlier four-domain model](https://github.com/mxym/math/commit/2edefcb29d13d26e305beef5d75eb1c225eab7ec) for atom conventions, the 514-histogram no-018 domain, the eligible earlier physical inequalities and the proof that the entire ordinary 335 shell is signed-unit. Each displayed inequality is reconstructed directly on all 221 original coordinates. In particular the 520 square is retained in *each* indicated identity, not multiplied into an unverified derived LP.

At M=59554, the mass identity also retains 24192(D−b₈) after scaling. The [two-partner property](../2026-12-21-norm16-long-sum-and-unit028-marks.md) gives each physical 016 at most two projective partners of absolute dot eight. A single such partner forces the second: orient f·g=8 and f−g is another neutral square-16 vector, necessarily a genuine 016, making a triangle. Hence the entire angle-eight graph consists of disjoint triangles and isolates; D−b₈ is the number of isolated lines and is congruent to D modulo three. The two master prices force 527≤D≤530; integer substitution in 738(D−520)²+24192(D−b₈) leaves only **D=b₈=528**. Thus every actual line lies in one of **176 disjoint angle-eight triangles**, with no isolates.

This tightens Y≤40970 to Y≤29900. The only (G335,G333) possibilities are now (0,0),(0,1),(0,2),(1,0). There are no Fanos, 020s, 222s or 226s, at most one genuine 444 and at most two 228s. Moreover **G121=2772**, saturating the four actual charge-one fields per edge at every one of 693 edges. These conditions do not witness an actual graph. By the [true 335/333 outside-fiber inverse](https://github.com/mxym/math/commit/90d228888847877a0414df7c02c1cb524fbf49bc), the bad-bad short pairs Nbb must number at least the inside-part pair count of a balanced partition of H (all actual bad 337s) into 10494 parts: each of 8316 marked root hats has a base slot, and at most max(680G335+1089G333)=2178 qualify for an extra one. We do **not** supply an unconditional large H here. At M=59555,59556 the corresponding Y upper bounds are 83109 and 125248. The checker enumerates the actual allowed (335,333) integer pairs.

## All-rank actual unsigned support price (no palette assumption)

Let U be the unsigned 50-site support of an actual radius-25 difference of two co-positive 337 fields b,c, with positive pair P. Let m_U count its different physical positive pairs, regardless of how many signings on U occur. The [all-rank extreme transfer](https://github.com/mxym/math/commit/4b1f979ce36bea1038c8a752f8a3e2d20eead2fc) proves that P is nonadjacent, its two common neighbors are negative in both fields, and that Q=(3I−A)1_P−b−c is the indicator of an actual 44-set. It contains P but neither of those common neighbors, and (A+4I)Q=8·1. Modulo 2,

    Q = 1_U + (I+A)1_P.

Consequently (U,P) determines the *whole* Q (an indicator), and (Q,P) determines U. Even (Q,U) determines P: if P,P' were different with the same pair of indicators, the support K of their symmetric difference would have size 2 or 4 and sum of its closed-neighborhood indicators would vanish mod 2. Pick v in K. Every point in its 15-site closed neighborhood would have to be covered by the other at most three closed neighborhoods. Two distinct closed neighborhoods intersect in 3 or 2 points according as their centers are adjacent or nonadjacent. At most 9 such sites can be covered, a contradiction. Thus **m_U≤G444** globally. Distinct signings on the same U/P are not assigned distinct Q.

For each Q, its induced graph is 4-regular on 44 sites; its complement site set induces a 6-regular graph on 55. They have 88 and 165 internal edges and 440 cross edges. Every graph edge belongs to exactly one triangle. Writing t and t' for the internal triangle counts on the two parts, the 220 crossing triangles each use one internal and two crossing edges, whence t+t'=11. Eligible P's are nonedges inside Q with no common neighbor there. Of 858 nonedges, the total internal codegrees are 264−3t; no such pair has codegree >2. The number with codegree 2 is even, since their two common neighbors cannot be adjacent, and every induced square contributes exactly its two diagonals. Thus the number of eligible P is at most

    594 + 3t + 2 floor((264−3t)/4) ≤ 741   (0≤t≤11).

Summing over genuine Q gives **sum_U m_U ≤ 741 G444** at all ranks. On the M=59554 no-018 layer this bounds the entire positive-pair/support inventory by 741, and m_U≤1 for every actual U, even though genuine 026 is allowed. It is not an upper bound of 741 on signed radius-25 pairs, since several signings need not give different U/P. We do not posit a matching lower bound or assert that the next mass layer is feasible.

## Exact replay

Use Python with python-flint and the pinned base, atlas and scalar-fan archive from the [previous replay](https://github.com/mxym/math/commit/2edefcb29d13d26e305beef5d75eb1c225eab7ec). No solver or network is used.

    python -I verify.py ATLAS_DIRECTORY BASE_PY SCALAR_REPLAY_TAR_GZ PYTHON_FLINT_DIRECTORY

The original shell conventions and source hashes are checked. The archive is used only to regenerate the no-018 fan (514 complete physical histograms). For eleven exact 221-coordinate identities we verify every signed equality and positive inequality multiplier and expose the 520-square and removed mass-cutoff terms. The final integer calculations and the universal 444 support bound are separately checked.
