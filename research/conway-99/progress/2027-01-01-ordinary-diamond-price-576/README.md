# Diamond prices and a one-line obstruction at the empty vertex

Zhang, Yongxian

Let N and T count genuine unoriented 018 and 026 axes of a hypothetical Conway graph of station rank 38. Then

    N=0  ⇒  T≥576,        T+13N≥558  always.

When T=0 the [known bound](../2027-01-01-ordinary-full-edge-price-571/) N≥55 has a narrower equality case: **N=55 requires eight Fano axes**, and M₃+A₄≤23 in the notation below. Neither this nor the 026 inequality excludes an entire entrance.

## Price changes

Use the local notation and global proof of the linked full-edge price. At a site m counts through ordinary 016 axes, k active tips, j complete active mate pairs, s distinct full pairs. The sum P of binomial(load,2) over full pairs counts coincident pairs of lines by their common full label. Keep all the previous local bounds. In the (k,j,m)=(12,5,23) case [exclude s=35](../2027-01-01-ordinary-diamond-star-excludes-35/) in addition to the former exclusions. In the (12,5,22) case [exclude s=34](../2027-01-01-ordinary-diamond-22-and-eleven/). The latter proof also gives P≥96 at (11,4,19,32) and P≥85 at (11,5,18,32).

Let e be the number of empty sites (m=0). On every nonempty site let b be its number of empty neighbors and π its number of single half-squares with empty opposite vertex, counted at the middle. In particular b+π≤e. As before use g=3 when N=0, g=4 generally. A row of weights.txt contains g, the upper bound on e, γ, β, t, p, then 78 lower-triangular entries for W, in units of 1/10000. For the upper bound 99 the actual e ranges from 7 to 99 if g=3, or 5 to 99 if g=4. Every other row is used at its indicated e only.

In the notation of the [two-way recurrence](../2027-01-01-ordinary-two-way-price-546/) put

    C = 19012 k + 292 P − 13133 m,
    Q = 10000 C + Σ_y W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π).

The sum of Q over nonempty sites is 10000 Σ C. Minimize Q−t[m even]−p[b=1] on the relaxed local domain, obtaining q. The recurrence uses the same outgoing and incoming extrema, valid by the verified monotonicity. As before

    10000 Σ C ≥ (99−e)q + t max(0,9−e) + p max(0,17e−3e²).

This uses at least nine even m, including the empty sites. At e=1, precisely fourteen vertices have b=1. As before K is a lower bound on the integer 2354099 + ΣC/4. Here are the integer results, minimizing K over the range for each last row.

    g    e          q          K
    3    0   −207936922    1840787
    3    1   −213964330    1838529
    3    2   −226642074    1848923
    3    3   −221306670    1852934
    3    4   −219296084    1844959
    3    5   −212224549    1855395
    3    6   −212224549    1860695
    3   ≥7   −222832506    1841585
    4    0   −226763078    1795907
    4    1   −233144260    1805029
    4    2   −238620736    1799183
    4    3   −231837874    1800264
    4    4   −234623712    1800968
    4   ≥5   −235638300    1801363

## The last 24 units of slack

Let F count Fano axes, h their four-contact pairs, M₃ the Fano/ordinary absolute-three pairs and A₄ the Fano/018 absolute-four pairs. The prior inventory is

    2399 T + 30223 N ≥ K + 292 (binom(F,2) − h + M₃ + A₄) − 18600 F.

The correction is at least −454252 at F≤31 and at least −459128+292(30−h+M₃+A₄) at F=32, with h≤30. For N=0 this gives T≥575. If T=575 then e=1, F=32, h=30 and M₃=0. The slack in this integer inequality is only 24.

For the single-empty row the unrounded slack in the sum of the local charges is

    40000 (2399·575 + 459128 − 2354099)
      − (98·(−213964330) + 8·7180216 + 14·20589231) = 973378.

This is less than one extra even-site bonus 7180216. Hence exactly eight nonempty vertices have even m, and ninety have odd m. Every nonempty site must individually attain a relaxed charge within 973378 of q, after both bonuses are subtracted. Regenerating the local rows in this band gives ten possibilities before projecting to the following necessary facts:

* m lies in {1,18,19,22,23}.
* If m=1 then π=1.
* If b=1 then (k,j,m)=(12,5,23) and s≥36.

If no vertex has m=1, then Σm ≡ 8·2+90·3 ≡ 2 modulo 4. But Σm is a multiple of 16. So take a site x with m=1. Its half-square counted by π has endpoints y and y′ adjacent to the unique empty site. Both edges xy and xy′ are carried by the unique ordinary line through x.

At y we have b=1 and the stated 23-line star. The active tip x belongs to **exactly one** of its four-tip blocks. Consider the simple graph on the twelve active tips whose edges are all pairs used in some block. Its full pairs and private pairs are disjoint and the private pair of each block is unique, so it has s+m edges. Of the binomial(12,2)−5=61 available nonmate edges at least ten are incident to x, yet the single block at x uses just three. At least seven are missing, leaving at most 54. This contradicts s+m≥36+23=59. Thus T=575 cannot occur.

## Other endpoints

If N≥1 then 2399(T+13N)≥1795907−459128+964N>557·2399. At equality T+13N=558 we must have F=32 and N=1. The remaining slack is 899, so 30−h+M₃+A₄≤3. Finally T=0 forces F≤8 and h=0. For N=55 the general K implies F=8: all F≤7 give a strict contradiction. There remain only 6982 units, so M₃+A₄≤23.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. As before the hash-pinned tip.cpp from the sibling 2027-01-01-ordinary-two-way-price-546 is used; its directory can be supplied as an argument. All new table corrections are listed above and have separate linked proofs. The checker uses integer arithmetic only, and verifies the ten-row conditions before the last congruence and incidence argument. An independent reverse-order recurrence with a separately updated tip table reproduced every per-m minimum and the same ten local tuples in the slack band.

