# What the joint endpoint 661 costs in ordinary squares and genuine 024s

Zhang, Yongxian

In a hypothetical station-rank-38 SRG(99,14,1,2), let T,N denote the genuine unoriented 026 and 018 counts. Assume **T+13N=661**, the lower endpoint of the [joint count](../2027-01-01-ordinary-star-restrictions-661/). Then at most one vertex is on no ordinary 016. Moreover:

| vertices on no ordinary | ordinary 016 | pairs sharing a square | of which product four | genuine 024 |
|---:|---:|---:|---:|---:|
| 0 | ≥124 | ≥2,481 | ≥1,985 | ≥2,297 |
| 1 | ≥117 | ≥2,352 | ≥1,884 | ≥2,196 |

All products in the table are absolute. In particular **at least 2,196 different genuine 024s** are necessary. The two rows concern both the no-018 and the mixed entrance at this level. These are simultaneous lower bounds, not an assertion of attainability or a proof that either entrance is empty.

## A price independent of the distribution of empty vertices

Write e for the number of vertices on no ordinary axis (empty vertices), D for the number of ordinary axes, and F,h for the Fano and strong Fano-pair counts. At a nonempty vertex let m be the number of ordinary axes through it. Orient them positively there. Let k be the number of active tips, i.e. neighbours belonging to such an axis, and j the number of mate pairs among them. Let s be the number of distinct full pairs and let P be the sum of binomial(load,2) on these pairs. Use the [separated inventory](../2027-01-01-ordinary-full-edge-price-571/):

    C = 19012k + 292P − 13133m,
    K = 2354099 + Σ C / 4,
    2399T + 30223N ≥ K + 292 (binom(F,2)−h+M₃+A₄) − 18600F.

Here and below sums run over the nonempty vertices; the omitted C values are zero. The mixed counts M₃,A₄ are nonnegative. By the [661 result](../2027-01-01-ordinary-star-restrictions-661/), F=26, h≤13, N≤2 and

    K ≤ 1978235 − 964N,       Σ C ≤ −4(375864+964N).

The same result already excludes e=2,3,4 (respective lower bounds 1978432, 1982154, 1989412), and at e=0 excludes three or more vertices with m=1. For five or more empty vertices the earlier lower bound 1976894 was insufficient. We do not assume those cases impossible.

## Local domain

Use the [ordinary station rules](../2026-12-31-rank38-station-saturation-360/). Put

    u=14−k,    w₀=7−k+j,    B=binom(u,2)−w₀,
    U=84−2m−s,    G=binom(k,2)−j−m−s,
    cap=min(m,12,k−[w₀=0]).

We allow max(0,k−7)≤j≤floor(k/2), s≥5, s≤5m, U≥B and G≥0. The five full uses per through line give P≥5mi−binom(i+1,2)s for i=0,…,5. For k=4,…,14 the respective caps on m used are 1, none, 3, 6, 8, 11, 15, 18, 22, 23, 23. The early caps may be loose. Additional restrictions, with sources:

* At eleven tips use [18 for j=4](../2027-01-01-ordinary-eleven-four-cap-eighteen/) and [17 for j=5](../2027-01-01-ordinary-eleven-five-cap-seventeen/).
* At twelve use [m≤22](../2027-01-01-ordinary-twelve-tip-cap-twenty-two/); when j=6 use [s+4m≤108](../2027-01-01-ordinary-twelve-tips-inactive-mates/). For [m=21](../2027-01-01-ordinary-twelve-21-requires-34/) and [m=22](../2027-01-01-ordinary-twelve-22-requires-36/) use s≥34 and s≥36 respectively.
* At thirteen with 23 lines use [s=37 or 38](../2027-01-01-ordinary-thirteen-23-requires-37/), and respectively [P≥130](../2027-01-01-ordinary-thirteen-37-130/) or [P≥121](../2027-01-01-ordinary-saturated-thirteen-121/).

Let b be the number of empty neighbours. They are inactive. We have 0≤b≤min(e,u) and e−b≤U: no occupied remote label can be empty. Put d=u−b, w=min(w₀,floor(d/2)), v=binom(d,2)−w. Let z count exterior ordinary axes having two neighbours of each sign at the vertex. The following three inequalities suffice:

    2z ≤ 84−m−s−12b+binom(b,2),
    2z ≤ G+12d,
     z ≤ G+2v+12w.

For the first, the s+m through pairs and 2z external same-shore pairs are all distinct in the [84-pair capacity](../2027-01-01-ordinary-height-flow/). None can involve an empty tip. Each such tip rules out twelve pairs, and the overlap discount is at most binom(b,2). For the other two use the [active-gap bound](../2027-01-01-ordinary-active-gaps-58-619/). Each external same-shore pair uses one of G gaps or an unused nonempty tip, with at most 12 incoming transfers per tip. A line spending no active gap must use opposite signs at two unused nonempty tips. Their multiplicity is at most two on a nonmate pair by the [unrestricted exclusion of an opposite triple](../2027-01-01-ordinary-no-opposite-triple/), at most twelve on a mate pair. Replacing the actual number of mate pairs by w only raises the combined allowance.

Let π count the half-filled squares with this middle vertex and an empty opposite vertex, as in the [empty-middle identity](../2027-01-01-ordinary-empty-middle-price-468/). We use

    π ≤ min(m,U−B,e−b),     Y=2z−m+π,      J=2π−b·cap,
    ΣY=0,                  ΣJ≤0.

Indeed every π uses a different empty remote label on two active tips, so the last cap on π follows as well. The total number of transfers to empty vertices is twice the sum of π. Each directed load to such a neighbour is at most cap by the [two-way load bound](../2027-01-01-ordinary-two-way-price-546/). Thus ΣJ is an inequality, not a second conservation identity.

## Excluding all e≥5 at this endpoint

For each row the indicated q is a pointwise lower bound on C−tY+rJ. Since r≥0, its sum is at most ΣC. In all rows t≥2r≥0, so the minimum for fixed k,j,m,s,b occurs using the smallest allowed P and the largest allowed z and π, even if those extrema could not coexist.

| e | t | r | q | K at least |
|---|---:|---:|---:|---:|
| 5 | 905 | 0 | −15745 | 1984092 |
| 6 | 900 | 100 | −15275 | 1998956 |
| ≥7 | 920 | 435 | −12405 | 2068784 |

For the last row require only U+b≥7, drop b≤e and π≤e−b, and use at most 92 nonempty vertices since q is negative. The last column is 2354099 plus the ceiling of (99−e)q/4 with e=7 for that row. K is integral since Σk counts used edges twice, Σm=16D, and 292 is divisible by four. Even the smallest bound exceeds 1978235.

## Two prices on the remaining cases

Set S=100000000. For V=m or V=P−m minimize

    S V + a C − tY + rJ + l[m=1].

The same endpoint substitutions apply. The checker uses integers throughout.

| V | e | a | t | r | l | minimum q |
|---|---:|---:|---:|---:|---:|---:|
| m | 0 | 82595 | 68581748 | 0 | 736455140 | 752114046 |
| m | 1 | 82550 | 60261803 | 23177616 | 0 | 639567848 |
| P−m | 0 | 489724 | 438083182 | 0 | 3675104898 | 653685344 |
| P−m | 1 | 1101623 | 1015439562 | 390553678 | 0 | −9214570684 |

Summing gives

    S ΣV ≥ (99−e)q + 4a(375864+964N) − 2l.

The term 2l is used only at e=0. Let X=Σ(P−m)/4. Each pair of lines sharing an alternating square contributes at all four of its corners and has just one such square by the [square classification](../2026-12-31-ordinary-square-palette/). Therefore X is integral and 4D+X is exactly the number of those pairs. Rounding for D and X separately gives the following minima, ordered by N=0,1,2:

    e=0:   D ≥ (124,124,124),    X ≥ (1985,1989,1994),
    e=1:   D ≥ (117,117,118),    X ≥ (1884,1894,1905).

By the [eight light partners theorem](../2027-01-01-ordinary-light-reciprocal-eight/), at most 4D of these pairs have absolute product two. Thus the number b₄ of product-four pairs is at least X. The [disjoint 024 inventory](../2027-01-01-double121-fano018-024-separation/) gives L₂₄≥b₄+binom(F,2)−h≥b₄+312. This proves the table. A smaller light degree bound u can be substituted by adding ceil((8−u)D/2) to the b₄ and L₂₄ entries. This last adjustment is for the same square pairs; it does not introduce a new family of targets.

Run `python3 -IB verify.py` with Python 3.10+ to check all seven local minima and the final rounding. The calculation uses only the stated inequalities, not precomputed lists or numerical optimizer results.
