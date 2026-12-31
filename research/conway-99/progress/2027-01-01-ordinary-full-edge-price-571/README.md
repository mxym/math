# Ordinary endpoint prices force 55, 571 and the joint bound 554

Zhang, Yongxian

Let N and T count genuine unoriented 018 and 026 axes in a putative Conway graph at station rank 38. We obtain

    T=0  ⇒  N≥55,          N=0  ⇒  T≥571,          T+13N≥554.

No entire entrance is excluded. The improvement comes from changing the domain of possible stars, not from assuming a statistical distribution of their types. The proof requires neither a Fano axis to exist nor a 121 or 337 marker to be absent.

## Inventory and local corrections

Let F count genuine Fano axes, h their number of unordered absolute-four pairs, M₃ the Fano/ordinary absolute-three pair count and A₄ the Fano/018 absolute-four pair count. Use the [two-way inventory](../2027-01-01-ordinary-two-way-price-546/) with the [separation of the 024 sources](../2027-01-01-double121-fano018-024-separation/). In particular the double-121 companions already absorbed in the local price do not conflict with the A₄ payments. The bound is

    2399 T + 30223 N ≥ K + 292 (binom(F,2) − h + M₃ + A₄) − 18600 F,

where K is any lower bound on 2354099 + Σ C / 4 with local cost C = 19012 k + 292 P − 13133 m. Here m is the number of ordinary 016 lines through a vertex, k its number of active tips, j the number of active mate pairs, s the number of distinct full pairs, and P the sum of binomial(load,2) over full pairs.

Regenerate the 2,523 one-tip rows and retain all original local constraints. Then apply the [two-ended full-pair test](../2027-01-01-ordinary-star-full-edge-23/) and its [integer degree split](../2027-01-01-ordinary-star-full-degree-split/):

    k   j   m       removed s     additional bounds
    12  5   23          34         P≥139 at s=35
    12  5   22          33         P≥132 at s=34
    11  4   19          31
    11  5   18          31
    11  4   18                     P≥95  at s=30

The removals are of specific quadruples only. The two ends of a full edge have to account for the same list of blocks, with their two private roles and their opposite private pairs counted simultaneously. This is why the stronger local inputs are needed.

## Twelve integer prices

Use the [empty-vertex calculation](../2027-01-01-ordinary-empty-station-price-549/), notation and proof unaltered except for the new local rows and coefficients. Take g=4 for the unrestricted palette and g=3 if N=0. Write e for the total number of empty vertices. At a nonempty site b denotes the number of empty neighbors, and π counts single half-squares on which the site is the middle and its opposite vertex is empty. For e=0,1,2,3,4 require b+π≤e, and at e=0 allow neither. For e≥5 drop this extra restriction, using 99 as a universal upper bound. Empty sites cost zero.

Each line of weights.txt has g, the upper bound on e, γ, β, t, p and the 78 entries of the antisymmetric W below the diagonal in row order. Units are 1/10000. Put Q equal to

    10000 C + Σ_y W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π),

where y ranges over the nonempty neighbors on unused edges, a is the directed transfer, O₀ is the amount sent to empty neighbors, and z counts height-two exterior lines. Thus ΣQ=10000 ΣC. The checker reuses the lower bound on total outgoing and the upper bound on total incoming transfers of the two-way price. W is nondecreasing in its first argument, nonincreasing in its second, and γ≥0, so relaxing to these extrema is valid. At the extrema it minimizes over integer assignments on the same physical unused edges by the two-way recurrence. The minimum q of

    Q − t [m even] − p [b=1]

on this relaxed domain is recorded for each case. Both t and p are nonnegative. There are at least max(0,9−e) nonempty vertices with even m. Of the 14e incident ends starting at empty vertices, at most e(e−1) lead to empty vertices and at most 4 binom(e,2) lead to nonempty vertices with b≥2: these receive b≤2 binom(b,2) each and each empty pair has at most two common neighbors. Thus at least max(0,17e−3e²) sites have b=1. Hence a lower bound on 10000 ΣC is

    (99−e) q + max(0,9−e) t + max(0,17e−3e²) p.

The resulting K rounds up after division by 40000 since ΣC/4 is integral. For the last column minimize over all e from 5 through 99.

    e                0           1           2           3           4          ≥5
    g=3 q   −212829725  −223293335  −228417815  −223648750  −219296084  −222924100
        K      1828169     1833823     1832895     1837206     1844959     1830228
    g=4 q   −230688904  −236919432  −240852452  −239939454  −234623712  −235638300
        K      1786206     1796523     1793522     1794125     1800968     1801363

## Endpoints

If T=0 then [F≤8 and h=0](../2026-12-31-fano-two-clique-cap-eight/). Thus 30223N≥1786206−140624>54·30223. At N=55 we need F=7 or 8. Respectively only 127 or 16683 is left to pay for 292(M₃+A₄): this forces **M₃+A₄=0 or M₃+A₄≤57**, respectively.

In general, as in the [previous inventory](../2027-01-01-ordinary-price-cut-551/), the Fano correction 292(binom(F,2)−h)−18600F is at least −454252 for F≤31, and for F=32 it equals −459128+292(30−h), with h≤30. No larger F is possible. At N=0,

    2399T ≥ 1828169−459128 > 570·2399.

Equality T=571 would require F=32, no empty vertices, and 30−h+M₃≤2. When N≥1,

    2399(T+13N) ≥ 1786206−459128+964N > 553·2399.

At T+13N=554 we need F=32 and N=1 or 2. At N=2 the slack is only 40, so h=30 and M₃=A₄=0.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. The sole code dependency is tip.cpp from the sibling directory 2027-01-01-ordinary-two-way-price-546; its hash is checked and the directory may be supplied as a positional argument. The local lemmas used as mathematical inputs have their own linked replays. No numerical solver runs. A second implementation using a separately updated input table and the reverse load recurrence matched all twelve vectors of minima by through count.

