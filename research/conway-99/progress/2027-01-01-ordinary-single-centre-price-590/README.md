# A joint 018/026 lower bound of 590 by charging a single centre

Zhang, Yongxian

Work at station rank 38 in a putative SRG(99,14,1,2), on any palette. Write N and T for the genuine unoriented 018 and 026 counts. Let F be the Fano population, h the number of absolute-four Fano pairs, M₃ the number of Fano/ordinary absolute-three pairs and A₄ the number of Fano/018 absolute-four pairs. Let E₁₈ be the total number of edges on one shore per 018, and H₃ the number of 018 axes with independent shores and an exterior height-three site. Then

    2399(T+13N) ≥ 1834825 + 964 E₁₈ + 723 H₃
                 + 292(binom(F,2)−h+M₃+A₄) − 18600F.

If **any vertex is on no ordinary 016**, replace 1834825 by 1850328. Thus **T+13N ≥ 590**, or **at least 596** with such a vertex. These are necessary conditions, not a claim that either endpoint is realized. No whole rank-38 branch is excluded.

## Charge the effective centre

Use the [local exceptional-pair rule](../2027-01-01-ordinary-exceptional-pair-bill-561/) with the smaller allowance δ′ from the [single-centre theorem](../2027-01-01-ordinary-single-effective-toll/). Only a nonmate pair of unused tips with three opposite sources **all of exterior height two here** needs an extra unit at this centre. The two relaxed inequalities increase by δ′ each, but the price is paid just once. From that theorem and the [height-three owner bound](../2027-01-01-ordinary-height-three-single-pencil/),

    Σ δ′ ≤ P₃ ≤ 4N−4E₁₈−3H₃.

In mode 5 of the [exact-37 transfer](../2027-01-01-ordinary-exact37-price-579/), add 9640000 δ′ to the local scaled cost before minimizing. Relative to the [matching calculation](../2027-01-01-ordinary-pencil-matching-price-573/) this doubles the price per unit; all other local bounds are unchanged. The true sum added after scaling by 1/40000 is at most

    241(4N−4E₁₈−3H₃) = 964N−964E₁₈−723H₃.

Subtract this integer upper bound from the tolled minimum to obtain a lower bound on the untolled sum; moving it outside the ceiling is exact. The inventory has coefficient 30223 on N and 2399 on T; 13·2399−30223=964. This proves the claimed coefficients including both nonnegative shore terms.

## Integer replay

Let e be the number of vertices on no ordinary 016. Each line in weights.txt gives mode, the upper endpoint of the interval for e, γ, β, the two bonus values t and p, and the 78 lower-triangular entries of the antisymmetric transfer price. As in the matching calculation, a rate row uses the interval **upper** endpoint to bound b+π in the local minimization but the **actual** e for the global count and the minimum number of bonuses. For a minimum q after the bonuses, the constant is

    2354099 + ceil(((99−e)q+t max(9−e,0)+p max(17e−3e²,0))/40000).

    e          q         minimum constant
    0     −209807776       1834825
    1     −213578416       1851171
    2     −213570484       1857405
    3     −216214302       1854682
    4–5   −212098104       1850367
    6–7   −213127987       1858577
    8–99  −221438220       1850328

The [28-axis result](../2027-01-01-fano-at-most-twentyeight/) gives the Fano correction at least −421812 overall, at least −419272 if F≤27. In particular the first rounding has just **two units** to spare:

    1834825−421812 = 1413013 = 589·2399+2,
    1850328−421812 = 1428516 > 595·2399.

Equality at 590 would therefore require F=28 and e=0. Further restrictions on F may of course make the equality impossible.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. The sibling `2027-01-01-ordinary-two-way-price-546` supplies only the hash-checked tip.cpp; its path may be provided as the first argument. The verification uses integer arithmetic. An independent computation enumerating the incoming sum first, taking the least admissible exception count and pricing the unused edges backwards, reproduces all seven minima.

