# Price the uncovered cut throughout the 026-only entrance

Zhang, Yongxian

In station rank 38 if no genuine 018 axis occurs, the number T of genuine unoriented 026 axes satisfies **T≥551**. At equality there must be 32 genuine Fano axes, at least 25 Fano four-contact pairs, and at most one vertex missed by all ordinary 016 axes. The full entrance remains open.

The [previous uncovered cut](../2027-01-01-ordinary-uncovered-cut-550/) analyzed the last possible records at a specific value of T. Here we insert the cut directly into the [joint edge price](../2027-01-01-ordinary-two-way-price-546/) for the entire domain and do not require its local patterns to be close to earlier optima.

## No empty vertex

Write m and s for ordinary multiplicity and number of distinct full labels at a vertex, and U=84−s−2m for its degree in the graph of physical nonedges not covered by an ordinary shore. Let X be the set with m=1, a=|X|. The cut inequality is

    Σ_X U − Σ_outside U ≤ a(a−1).

Indeed the two crossing counts cancel and the left side is twice the number of internal X edges minus twice the number of internal outside edges. In the integer range l≤a≤r, use a(a−1)≤(l+r−1)a−lr. Define the local value J by U+1−l−r on X and −U outside. Thus Σ J ≤ −lr.

Use Q for the local charge of the [empty-site paper](../2027-01-01-ordinary-empty-station-price-549/) with scale 10000, no empties and g=3. Its sum is 10000 Σ C. Use a different rate table in each interval. The following inequalities are pointwise:

    Q − t [m even] + p J − v [m=1] ≥ q.

Here t,p,v are nonnegative. There are at least nine even m, giving the lower bound 99q+9t+plr+vl on 10000 Σ C. Put K equal to a lower bound on 2354099 + ΣC/4, rounding up by integrality.

    l    r         t         p           v             q            K
    0    8  17503671    949435           0    −233837557      1779290
    9   18  35488593   8307574   800000000    −300390711      1832263
    19  48   2257600  12249802   800000000    −340520722      2171114
    49  99  58347353  14582647           0    −391635294      3166441

These are necessary inequalities, not assertions that all the intervals can occur.

## Empty vertices

Let e count empty vertices. Let b count the empty neighbors of a nonempty vertex and π its single half-squares with empty opposite corner. Reuse b+π≤e and the empty-site counts.

* With exactly one empty vertex, K≥1780900 by the empty-site paper.
* With exactly two, use scale 10000 and b+π≤2. There are at least seven nonempty even vertices and at least 22 with b=1. The last rate table in charge.cpp gives Q−13408850 [m even]−88771339 [b=1]≥−250162126. Summing over the 97 nonempty vertices gives K≥1798627.
* With three or more, use the old scale-10000 inequality Q≥−241777218+31259811 [m even]+6749416 [b=1]. With exactly three, of 42 incidences from the empty vertices at most six go to one another and at most twelve go to common neighbors: each vertex with b≥2 receives at most twice the number of empty pairs it sees, and each of the three pairs has at most two common neighbors. This leaves at least 24 with b=1, giving K≥1782573. With four or more we may omit the b bonus altogether, giving K≥1783786.

## Conclusion and reproduction

Let F,h,M₃ be the Fano count, their absolute-four pair count, and the Fano/ordinary absolute-three count. Then

    2399 T ≥ K + 292 (binom(F,2) − h + M₃) − 18600 F.

The correction is at least −454252 when F≤31 and at least −459128+292(30−h+M₃) when F=32, as in the empty-site paper. Even 1779290−459128 exceeds 550·2399. At T=551 only F=32 is possible, with at most 1687 left for 292(30−h+M₃). Thus 30−h+M₃≤5. The empty cases require e≤1, and if e=1 the slack is only 77, forcing h=30 and M₃=0.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler, passing the sibling 2027-01-01-ordinary-two-way-price-546 directory as an optional positional argument. The checker regenerates the 2523 tip bounds using the hash-pinned source. Each call to run supplies the interval (−1,−1 for two empty vertices), the 78 entries of the antisymmetric matrix in lower-triangle row order, γ, β, and the three bonus coefficients. In the last case the second bonus prices b=1 instead of the cut. The verifier checks monotonicity and all local charge minima with integers, using the reversed-load recurrence from the empty-site calculation. A separate run with the forward two-direction recurrence gave identical minima.

