# The joint 650 endpoint is empty

Zhang, Yongxian

At station rank 38 in a putative SRG(99,14,1,2), let N,T be the numbers of actual unoriented genuine 018 and 026 lines. Without any palette restrictions,

    T + 13N ≥ 651.

In particular if there are no genuine 018 lines there must be at least 651 genuine 026 lines. This excludes the last endpoint at 650; it does not close a whole entrance or prove nonexistence of the graph.

The key is to retain the **two actual loads on each unused edge**, with reversed order at the other end. In the two-exception case, the same pair of low-load neighbors cannot be used twice. A mate pair in a physical link would then have two common neighbors, which the graph parameters forbid.

## The three lists and their exact remaining allowance

Suppose there is equality at 650 in the [joint lower bound](../2027-01-01-ordinary-mixed-651/). By the [occupation theorem](../2027-01-01-ordinary-650-forces-141/), N=0 and each vertex is on at least two ordinary 016 lines. Let m be its ordinary multiplicity. Call m=22,23 regular, and the other entries exceptional. The three lists are

| list | exceptional m | regular 22 | regular 23 | even m count E |
|---|---|---:|---:|---:|
| I | 11 | 9 | 89 | 9 |
| II | 17,17 | 9 | 88 | 9 |
| III | 17,19 | 11 | 86 | 11 |

Use the exact rate-zero domain of the mixed proof with the [two improved twelve-tip costs](../2027-01-01-ordinary-hot-twelve-plus-one/). Write k,j,s,P,z for active tips, active mate pairs, distinct full pairs, full-pair collisions and exterior lines of height two. For the current lower bound P₀ on P set

    D = 2z−m,    C₀ = 19012k+292P₀−13133m,
    B = C₀ −730D −1599[m even] + 16505.

Here ΣD=0. As K_raw≤1951846, we must have

    ΣB + 1599(E−9) ≤ 4(1951846−1949198) = 10592.                    (1)

An unused edge has outgoing and incoming loads o,i, in the sense of [height flow](../2027-01-01-ordinary-height-flow/). An edge at the other end has loads i,o. Write W for the first antisymmetric price of the mixed proof and w for its local minimum. With the two earlier arrow charges V₀,V, which have nonpositive sums, put

    c = B + w + 876V₀ + 1460V,        c′ = B + Σ_incident W(o,i) + 876V₀ + 1460V.

Then c′≥c≥0 and Σc′≤ΣB. The local minima M(m) of c are unchanged by the new collision costs. In order m=11,17,19,22,23 they are 5986,2588,3672,0,0. Consequently for any one vertex

    c′ ≤ M(m) + L,    L = 10595−1599(E−9)−Σ_exceptional M(m).

We have deliberately relaxed 10592 to 10595 in this local screen only. The allowances L are 4606, 5416, 1134 respectively. This leaves 57, 60, 16 local profiles.

## Allocating actual incident loads

There are d=14−k unused edges. Let u=7−k+j count the mate pairs among their tips, v=binom(d,2)−u, G=binom(k,2)−j−m−s and R=84−2m−s−v. The earlier [two-way bounds](../2027-01-01-ordinary-two-way-price-546/) and [one-sided bounds](../2027-01-01-ordinary-one-sided-arrows-649/) imply, for X=Σo and Y=Σi,

    O ≤ X ≤ min(2m, m+R, Y+m−2z+R, m+R−z+2v+12u),
    max(0,2z−G) ≤ Y ≤ I.

O,I are the same profile bounds as in the first price. We use the all-palette opposite-pair cap two from [the triple exclusion](../2027-01-01-ordinary-opposite-triples-all-palettes/). The lower bound for Y follows because each of the 2z exterior shores either spends a different active gap or uses an unused tip. Each incoming entry uses the single-edge cap of the one-sided proof. An outgoing entry is at most min(m,k−1,12) on the d−2u tips whose mate is active and min(m,24−m,k,12) on the other 2u. Hence at most 2u entries can exceed the first cap, and at most d−2u can exceed the second.

List all permitted multisets of d load pairs with repetition. Ordering by (W(o,i),o,i) removes only names of edges. The recursion prunes by residual sum bounds, the two counts of cap exceptions, and the lower bound obtained by pricing all remaining slots as cheaply as the current one. Test c′≤M(m)+L. No claim is made that every surviving multiset is realizable.

## A double receipt costs two actual neighbors

All retained regular profiles have k≥12, and when d>0 each outgoing load is at least four: O−(d−1)·cap≥4 using the uniform outgoing cap. Let J be the indicator of a regular vertex with two unused edges, both of whose incoming loads are at most three. Each of the two opposite ends must be exceptional. They are distinct, so J vanishes on list I.

On lists II and III, **ΣJ≤1**. Suppose two such vertices x,y occur. Both are adjacent along unused edges to both exceptional sites a,b. Choose a of multiplicity 17. Every retained m=17 profile has k=11, j=5 and O≥14. Thus there are three unused tips at a, with exactly one mate pair. The outgoing transfers from a to x,y are at most three each. The third outgoing load is therefore at least eight. Neither member of the mate pair can carry eight since its cap is 24−17=7. So x,y themselves are the mate pair and are adjacent. They have two distinct common neighbors a,b, contradicting λ=1.

For one additional charge put H equal to the [heavy-mate capacity](../2027-01-01-ordinary-heavy-partners-60-641/): zero unless 20≤m≤22 and s≥39+[k≥13], and then one if k≤13 or four otherwise. Put

    Q = −2H + Σ_incident (1 if m+o≥34, otherwise −[i≥11]).

Every plus term sends at least eleven. If the other end does not give a plus, its minus pays it. If both ends give a plus, the third vertex of the edge's triangle pays for the two terms: the two tips there each have load at least 34−24=10 by the [triangle transfer inequality](../2027-01-01-ordinary-triangle-price-59-630/). Distinct double-plus edges give distinct heavy mate pairs. Thus ΣQ≤0.

## Three integral certificates

There is one row of `prices.txt` for each list. Its first five entries are coefficients for D,V₀,V,Q,J. The next five give a fee f(m) in the order 11,17,19,22,23. The final 78 give a new antisymmetric price Z(o,i), in increasing o=1,...,12 then i=0,...,o−1. The verifier checks on every decorated profile that

    4B ≥ f(m) + αD + βV₀ + γV + δQ + εJ + Σ_incident Z(o,i).

All four coefficients after α are nonpositive. The Z prices and D cancel on summing. For J, use zero on list I and an upper bound of one otherwise. The resulting lower bounds include the 1599(E−9) term of (1):

| list | incident multisets, summed over profiles | exact lower bound |
|---|---:|---:|
| I | 184,722 | 14,746 |
| II | 7,946 | 24,471/2 |
| III | 126 | 11,198 |

All three exceed 10,592. This proves the assertion.

Run `python3 -IBu verify.py` with Python 3.10+ and GNU C++17. Keep the [mixed checker](../2027-01-01-ordinary-mixed-651/) and [tip enumerator](../2027-01-01-ordinary-two-way-price-546/) as siblings or pass `--mixed PATH --tips PATH`. The proof checker imports only hash-pinned upstream sources. Prices are checked with integers and rational arithmetic; no numerical optimization or search budget is used. A separate implementation scanning load pairs in descending lexicographic order reproduced all three decoration counts and checked the inequalities, including their minimum local slacks (zero in each case).
