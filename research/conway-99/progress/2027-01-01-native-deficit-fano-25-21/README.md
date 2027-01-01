# One or two native Hoffman sets cut the Fano cap to 25 or 21

Zhang, Yongxian

In a putative Conway SRG(99,14,1,2) at station rank 38 let J count original-native Hoffman 22-cocliques, F the genuine unoriented Fano axes and N,T the genuine unoriented 018 and 026 lines. On any palette:

    J ≥ 1 ⇒ F ≤ 25,       J ≥ 2 ⇒ F ≤ 21.

With N=0 these give T≥1,320 and T≥3,479 respectively. Thus the low end T≤1,319 in the second entrance cannot have any original-native 22-set. The argument is a weighted common-neighbour bound, with no search on labelled graphs.

## Deficit and one 22-set

Select any f≥2 Fano axes. Write k for their support multiplicity and w for their blind multiplicity. By the [four-at-a-point theorem](../2027-01-01-fano-four-at-a-point-26-total/), the deficit δ=4−k is in {0,1,2,3,4}. Each support contains 14 vertices. A vertex on the support has four neighbours on it, a blind vertex none, and any other vertex two. Thus, with A the adjacency matrix,

    Σδ = 396−14f,         Aδ = 2(24−f + δ + w).

Use the [native intersection rules](../2026-12-31-rank38-native-fano-global-prices/). Each original-native C meets each selected support in one point on each shore and misses its blind set, so

    Σ_C δ = 88−2f,        w|_C = 0.

At f=26 nonnegativity of Aδ gives δ≥2 at every point of C, impossible since 88−52=36<44. This proves the first bound even if we started with a larger family.

## Two 22-sets

For distinct such C,D put X=C∩D and U=V outside their union. Write i=|X|, which is 1 or 8, and x=Σ_X δ. Since vertices of X have all neighbours in U, with a(y)=|N(y)∩X| one has

    Σ_U δ = 220−10f+x,
    Σ_{y∈U} a(y)δ(y) = 2x+2(24−f)i.                  (1)

Take f=22. For i=1 the right side of (1) is 2x+4, but the left side is at most x. For i=8, |U|=63 and 0≤a≤4 since any vertex off C has exactly four neighbours in C. All common neighbours of a pair in X are in U. Therefore

    Σ_U a = 112,      Σ_U binom(a,2) = 56,
    Σ_U (a−1)(a−2)/2 = 56−112+63 = 7.

For any nonnegative integer a and 0≤δ≤4 one has (a−2)δ ≤ 4(a−1)(a−2)/2. Consequently

    Σ_U aδ ≤ 2Σ_U δ + 28 = 2x+28,

whereas (1) requires 2x+32. This excludes even a selection of 22 axes. No assumption that the native sets form a particular Venn diagram besides their intersection size was needed.

## A necessary condition at 21

If f=21 and i=8, equation (1) requires exactly 2x+48=2Σ_U δ+28. Consequently each term in the scalar inequality is tight. There are no vertices in U with a=0 or 4. The seven with a=3 must have k=0, all 21 with a=1 must have k=4, and 35 have a=2. In particular x+10≥28, i.e. x≥18. This is conditional on an intersection of eight, not an assertion that 21 can occur.

## Inventory

The [published original-221 native tradeoff with the active-star correction](../2026-12-31-rank38-native-fano-global-prices/) gives, for the entire family,

    6508T+86754N ≥ 13929579J−6954955+748548+29806(54−F).

For J≥1 and J≥2 the respective lower bounds on the right are 8,587,546 and 22,636,349. These are necessary prices, not an exclusion of either native case.

Run `python3 -IB verify.py` for a separate integer check. It also enumerates every occupancy histogram on the 63 sites and maximizes the weighted sum at each possible deficit mass by filling the largest a first.

