# Localizing the exceptional opposite pairs: a joint bound across all palettes

Zhang, Yongxian

In a hypothetical Conway graph of station rank 38 let N and T be the numbers of genuine unoriented 018 and 026 axes. Then **T+13N ≥ 561**. At equality we need N between four and nine, exactly 32 genuine Fano axes and at least 24 Fano four-contact pairs. For very small N we get the following stronger bounds.

    N         0     1     2     3
    T+13N   576   571   566   562
    T       576   558   540   523

Entries are lower bounds, not assertions of existence. For zero the bound is the [previous diamond price](../2027-01-01-ordinary-diamond-price-576/). No entire entrance is excluded by this argument.

## Only charge a third source where it can occur

In the [ordinary opposite triple theorem](../2027-01-01-ordinary-opposite-triples-all-palettes/) let P₃ count physical nonedges whose endpoints are on opposite shores in three ordinary 016 axes. All other nonedges have at most two such axes. The global count is P₃≤9N. In the earlier local prices the allowance of a third axis was switched on at **every** nonedge once N could be positive. We instead charge for each possible exception.

Use the notation and domain from the diamond price, including all full-pair bounds. At a nonempty vertex x, d nonempty neighbors are unused tips, i.e. the edges from x to them belong to no ordinary line. Write w′ for their number of mate pairs and v′=binom(d,2)−w′. Let w be the upper bound on w′ used in the [two-way recurrence](../2027-01-01-ordinary-two-way-price-546/), and v=binom(d,2)−w. Of the v′ physical nonedges let Dₓ be the number counted by P₃. Set δₓ=min(v,Dₓ). The two bounds to change are exactly

    I ≤ z + 3v + 12w + δₓ,
    O + z ≤ m + R + 2v + 12w + δₓ.

Here O,I are the outgoing and incoming unused-edge loads, m and z the through and exterior height-two counts, and R=84−s−2m−B as in the previous price.

Indeed, follow the [half-square cancellation](../2027-01-01-ordinary-half-cancellation-446/) and [incoming height count](../2027-01-01-ordinary-height-flow/). For a height-two exterior line meeting l of these d tips, use l≤1+binom(l,2). Summing over z lines, the pairs on opposite shores at nonmates contribute at most 2v′+Dₓ. Same-shore pairs at nonmates contribute at most one apiece and in fact exactly R*, the number of single halves missing x with both ends on unused edges at x. Mate pairs cost at most 12w′. Hence

    I ≤ z + 2v′ + Dₓ + 12w′ + R*.

Use R*≤v′ for the first bound. For the second add O−I≤m−2z+R−R*, which is the cancellation bound before dropping R*. Replacing w′ by w and Dₓ by δₓ is valid in both: increasing the mate count by one adds at least nine to the base and decreases the nonmate count by one, so at most one unit of exceptional allowance per step can be lost. Each physical nonedge has just two common neighbors; it can be charged at most at these two sites. Thus

    Σ δₓ ≤ 2P₃ ≤ 18N.

This counts records on actual vertices, not independent copies of an 018.

## Small N

Use the eight g=3 tariffs in the diamond proof, **without assuming N=0**. All other bounds and the antisymmetric load recurrence are unchanged; g entered the domain only through the two displayed inequalities. For each row let q be its previous local minimum after the even and single-empty-neighbor bonuses are subtracted. On allowing any integer δ=0,…,v, let q(δ) be the minimum for that δ, ignoring empty domains. The program computes the maximum of zero and ceil((q−q(δ))/δ) over positive δ. The resulting local lower bound is q−μδ, in units of 1/10000:

    empty count e             q            μ
        0              −207936922     28394967
        1              −213964330     28371487
        2              −226642074     26293368
        3              −221306670     32729996
        4              −219296084     29199996
        5              −212224546     30288181
        6              −212224546     30288181
       ≥7              −222832506     33815973

With t,p the two nonnegative bonuses, the global lower bound on 10000 Σ C becomes

    (99−e)q + t max(0,9−e) + p max(0,17e−3e²) − 18Nμ.

As in the previous paper add 2354099 after dividing by 40000 and rounding up, to get a lower bound K on an integer inventory term. At **each e** take the maximum with the earlier all-palette g=4 bound, retaining the exact number of nonempty sites also in the last row. Only then minimize over e. For N=1,2,3 the respective values of K are 1825762, 1812638, 1802454. The inventory equation in the previous proof gives

    2399(T+13N) ≥ K + 964N + 292(binom(F,2)−h+M₃+A₄) − 18600F,

where F counts Fano axes, h their absolute-four pairs, and M₃ and A₄ the Fano/ordinary three-contacts and Fano/018 four-contacts. The last two terms together are at least −459128. This proves the small-N table.

## A price that pays for its own exceptions

Suppose now N≥4. With at least one empty site the older all-palette bound is already K≥1799183, giving K+964N≥1803039. With no empty site use the additional matrix at the end of charge.cpp and add **2140000 δ** to the local charge, in the same units. This tariff has γ=0, β=2094615 and even bonus t=11576667. The minimum after subtracting the bonus is −223690285. Summing gives

    10000 Σ C ≥ −99·223690285 + 9·11576667 − 18N·2140000.

The cost of exceptions after division by 40000 is exactly 963N, covered by the 964N already on the right. Thus K+964N≥1803071+N. Both bounds exceed 560·2399+459128. This proves the joint inequality.

For F≤31 the older correction is at least −454252, which would give T+13N≥563 here. For F=32 the correction is −459128+292(30−h+M₃+A₄). At T+13N=561 we therefore need 30−h+M₃+A₄≤6. The upper bound of nine on N follows from the unconditional earlier K≥1795907. These implications concern equality only.

## Replay

Run `python3 -IBu verify.py`. The two optional directory arguments, in order, are the sibling 2027-01-01-ordinary-two-way-price-546 and 2027-01-01-ordinary-diamond-price-576. Only their hash-pinned tip.cpp and weights.txt are needed. The final four columns printed by the C++ checker are the upper bound on e, the minimum at zero exceptions, the worst unit loss, and the minimum after pricing a unit at 2140000. The first eight rows use the small-N tariffs; only the last row is needed for the self-financing price. A separate implementation scanned incoming totals directly, assigning each one the smallest admissible δ and reversing the load recurrence. It gave the same extrema. All arithmetic used for exclusion is integer arithmetic.

