# Marking both ends independently: a joint ordinary bound of 649

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) at station rank 38, let N,T be the numbers of genuine unoriented 018,026 lines. On every palette,

    2399 T + 30223 N ≥ 1947884 + 292 (binom(F,2)−h+M₃+A₄) − 18600 F.

In particular **T+13N≥649**. At 649 there must be exactly 26 Fano axes, N≤1, and every vertex lies on at least two ordinary lines. If instead T=0, the bound N≥60 remains, but **N=60 forces exactly eight Fanos**. These are necessary conditions, not assertions that any endpoint is attained.

Use the definitions, domain and proof of the [two triangle inequalities](../2027-01-01-ordinary-heavy-partners-60-641/), with the following additional restrictions. The gains come both from better local load bounds and from charging a station for its large **outgoing** transfers without first requiring a high return load. The latter charge uses the actual opposite endpoint or the physical third vertex of a triangle.

## Full labels and exterior heights

At each nonempty vertex m ordinary axes use k active tips, containing j complete mate pairs. Let s count different full pairs and P the sum of binomial(load,2) over them. The price uses all 31 [thirteen-tip load bounds](../2027-01-01-ordinary-thirteen-tip-load-deficit/), [P≥119 at (k,m,s)=(13,23,38)](../2027-01-01-ordinary-low-cliques-119/) and [P≥121 at (12,22,35) with j=5](../2027-01-01-ordinary-22-star-collision-121/). Each full edge can occur at most floor((k−2)/2) times by triple uniqueness; subtract the number of its two endpoints with active mates from k−2 before division for a sharper test. In particular for k<10 use, in descending capacity order, at most binom(k−2j,2) edges with no such endpoints, then at most 2j(k−2j) edges with one, and two such endpoints on any remaining edges. The capacity of s edges must reach 5m.

Let e count all empty vertices, b the empty neighbours, and d=14−k−b the nonempty unused tips. If k=12,m=23 and b<e, there is a remote empty vertex. By the [negative-label bound](../2027-01-01-ordinary-remote-negative-labels/) use P≥128, and no external high line can put the two unused tips on the same shore. Thus total incoming load I≤z+2, since at most two of the z external high lines can use both tips on opposite shores. This also holds if one tip is empty.

Write G=binom(k,2)−j−m−s. Use w=min(7−k+j,floor(d/2)) and v=binom(d,2)−w. A high exterior line uses i and j′ of the d tips on its two shores, with i,j′ between zero and two. Recall from the [matching theorem](../2027-01-01-ordinary-unused-tip-matching/):

* The total number of shores using no such tip is at most G. The sum of ij′ is at most 2v+12w, since this upper bound increases with the actual number of mate pairs.
* Each shore using just one such tip pairs it with an active tip. The partner cannot repeat at that unused tip and cannot be its mate. At least max(0,d−2(7−k+j)) of the d tips have active mates.

Every line contributes at least three to ij′ plus three times the number of its zero-tip shores plus the number of its one-tip shores. We therefore have

    3z ≤ 3G+2v+12w+kd−max(0,d−2(7−k+j)),       z≤G+6d.

The second bound is from the matching theorem. When d>0 each incoming load is at most

    L = min(12,z,G+2(d−1)+10[w>0]).

Indeed for each line at one fixed unused tip either the other shore spends an active gap, or it uses an opposite unused tip. Each of d−1 possible opposite tips has multiplicity at most two, except a possible mate of multiplicity at most twelve. Set L=0 if d=0 and include dL in the minimum defining I*. Use L also as the individual incoming cap in the edge-price recurrence. The old individual outgoing cap is unchanged.

## One-sided marks

Let O* be the usual lower bound on total outgoing load. Mark a station if

* k=13, m≥22 and m+O*≥34; or
* k=12 and m=23.

From a marked station put an arrow along **every** unused edge to a nonempty station. All these edges carry at least eleven outgoing transfers and the sum of that load with m is at least 34. For the first case there is just one unused edge, and in the second both unused edges carry eleven by the [exact-37 theorem](../2027-01-01-ordinary-23-star-exact-37/). An empty endpoint receives no arrow.

At an unmarked station receiving arrows their number is at most Y₀=min(d,floor(I*/11)) if L≥11, and zero otherwise. An edge between two marked stations carries two arrows. The [third-vertex argument](../2027-01-01-ordinary-triangle-price-59-630/) puts a heavy mate pair in the star at their unique common neighbour: the two incident tip loads there are each at least 34−24=10. The number of such pairs at a vertex is at most H from the two triangle inequalities: H is zero unless 20≤m≤22 and s≥39+[k≥13], and then H=1 for k≤13 or H=4 for k=14. Distinct double-arrow edges give distinct physical mate pairs. Consequently

    Σ V₀ ≤ 0,      V₀ = (d if marked, −Y₀ otherwise) − 2H.

There is no assumption that an unmarked receiver sends anything back. Independently we can still use ΣV≤0 and ΣV′≤0 from the earlier result. As with those inequalities, marks use the local bounds and do not depend on subsequent monotone relaxation of the edge loads.

## Nine integral rates

Each weights.txt row starts with the case index and γ,β,t,p,θ,λ,χ,ν,η, followed by the 78 entries of W in the earlier convention. The basic charge at each nonempty vertex is

    10000 C + Σ W[a(x,y),a(y,x)] + γ(O₀−2π) + β(2z−m+π)
       − t[m even] − p[b=1] + θ V₀ + ν V + η V′.

Use the [same boundary and selected-single cuts](../2027-01-01-ordinary-heavy-partners-60-641/), writing B₀ for the nonsingle boundary indicator and U′=84−s−2m−e+b. A single vertex has m=1. The extra terms are:

    0   e=0, no singles                 none
    1   e=0, one or two singles         −λ B₀ + χ[m=1]
    2   e=0, at least three singles     −λ B₀ + χ max(0,3−U′)
    3   e=1, no singles                 none
    4   e=1, at least one single        −λ B₀ + χ max(0,1−U′)
    5–8 e=2,3,4,5 respectively          none

Cases 2 and 4 assume at most seven singles per line. The previous theorem already gives K≥1950761 and 1969355 respectively if that condition fails. When e≥6, use K≥1950063 for e=6,7 and K≥2047247 otherwise from the [empty ranges](../2027-01-01-ordinary-active-gaps-58-619/). The universal lower bound on nonempty sites with exactly one empty neighbour remains 17e−3e²: start with 14e incidences, losing at most e(e−1) to other empties and 4 binom(e,2) to sites reached at least twice.

The pointwise minima q yield

    K = 2354099 + ceil(((99−e)q+(9−e)t+(17e−3e²)p+Aλ−Bχ)/40000).

    case      q               A     B     K
      0     −165050000        0     0    1947884
      1     −165050014        4     1    1951289
      1     −165050014        6     2    1951148
      2     −144941670        7    66    1952298
      3     −176798898        0     0    1950623
      4     −170355004        4    22    1950600
      5     −166224609        0     0    1951005
      6     −170792520        0     0    1961180
      7     −162274636        0     0    1969274
      8     −160536576        0     0    1976894

## Endpoints

Here F counts Fano axes, h counts their strong pairs, and M₃ and A₄ count Fano/ordinary absolute-three and Fano/018 absolute-four pairs respectively. With K≥1947884 and the [Fano deficit bound](../2027-01-01-fano-four-at-a-point-26-total/) we obtain

    2399(T+13N) ≥ 1555388 + 964N + 292(M₃+A₄).

At 649 the slack is 1563. Every case but 0 costs too much, and F≤25 would raise the price by at least 4292. Thus e=0, no singles, F=26 and N≤1. At F=26 we can additionally charge 292(13−h). For N=0 this requires h≥8, hence h∈{8,9,13}. If both counts are positive then N=1, T=636 and h≥11, hence h=13 by the gap theorem.

When T=0 we have [F≤8 and h=0](../2026-12-31-fano-two-clique-cap-eight/). At N=60 even F=7 is too expensive. For F=8 the budget for M₃+A₄ is at most 20. No whole entrance has been excluded.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. The optional first argument is the path to the sibling 2027-01-01-ordinary-two-way-price-546 directory. The checker rebuilds the initial tip domain by hash-pinned source. All nine local minima also agree with a separate implementation iterating incoming totals in the opposite direction.
