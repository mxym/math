# Three red pairs through any fivefold site; at most 31 Fano axes

Zhang, Yongxian

Work at station rank 38, without a restriction on the other families. Call a pair of genuine unoriented Fano axes red, blue or strong if its inner product has absolute value one, two or four, respectively.

* Among five Fano axes through one site there must be **at least three red pairs**.
* **There cannot be 32 genuine Fano axes.** At 31 there are at most 33 strong pairs, and at 30 at most 44.
* Writing N and T for the genuine unoriented 018 and 026 counts, **T≥582 when N=0, and T+13N≥571 in all cases**.

No full rank or marker entrance is excluded here.

## Why only two small diagrams have to be considered

Choose five axes through x. Use the [rooted Fano rules](../2026-12-31-fano-station-seven-cap/) and the [physical pair table](../2026-12-30-fano-anypair-native/). Orient them positively at x. Each uses four of the fourteen neighbors as negative tips. There are [at most two users per tip](../2027-01-01-fano-coedge-at-most-two/). Let r,q count red and strong pairs in this pencil. Each blue pair contributes one double tip, each strong pair two and each red pair none. Thus the single-tip count is 20−2(10−r+q)=2(r−q). This is [at least four](../2027-01-01-fano-four-single-tips-and-026-580/). To have fewer than three red pairs we must therefore have exactly two and **no** strong pair. The two red edges in the five-label graph are incident or disjoint.

## A test using only the fifteen complete remote negative rows

The neighborhood of x consists of seven mate edges. Each of the 84 remote vertices is labelled by its two adjacent tips, which are nonmates. Conversely each nonmate pair labels one such vertex by the common-neighbor rule. In each diagram use one tip for each blue pair, a single tip for each missing incidence and two empty tips. Try every mate matching with disjoint memberships at each mate edge. For each blue pair require a mate edge across the two exclusive triples, by the rooted rules above. Sorting mate pairs with their two membership sets under each permutation preserving the red edges gives 140 and 148 matching keys respectively. Equality of keys is witnessed by actual names of the five fields and a matching isomorphism.

Write S_i for the four tips of axis i. Its six remaining positive vertices P_i are exactly all pairs from S_i. Its three remote negatives N_i match the six tips from the three untouched mate edges, avoiding mates. Try all such matchings. As every pair is weak, there are no further shared support vertices: all 45 remote support labels must be distinct. This leaves respectively 4,823 and 7,569 records; **no further quotient** is needed in the supplied test.

For each u in N_i enumerate its complete set of twelve remote neighbors. A tip a must occur in exactly

    2 − [a in label(u)] − [mate(a) in label(u)]

of their labels: count common neighbors of u and a, including the possible common tip. These are exact degrees on the fourteen tips.

1. In its own axis u sees four members of P_i and no other support neighbors. No other remote neighbor may contain any tip of S_i: it would then see both that tip and u on one shore of i, impossible since an exterior vertex has at most one neighbor on each shore of a Fano axis. The four P_i labels therefore use every tip of S_i twice, and are precisely the complement of a perfect matching of S_i. Try all three choices.
2. On any other axis j, u is exterior. If its label contains one tip of S_j it must have one neighbor in P_j and none in N_j. Otherwise it sees either neither set, or one vertex in each. The sets P_j and N_j are disjoint across axes, so try these choices independently, rejecting tip overdrafts. A label meeting S_i remains forbidden in these other blocks.
3. Fill all remaining demands using the other remote vertices, still avoiding S_i. At the first tip of positive residual demand, choose every subset of available partners of the required size one or two, debit them, and continue. This lists all possible completions of that row, since each nonmate pair is a single vertex.
4. For each pair u,v of remote negatives require mutual adjacency decisions to agree. Their remote rows must have exactly 2−[u adjacent to v]−|label(u)∩label(v)| common entries. Branch on the shortest remaining list and filter every other row against the choice. An empty list rules out only the current branch. A simultaneous assignment makes the verifier fail, not report exclusion. There is no node limit.

All 12,392 labelled records fail, with 7,801,808 search nodes in total and at most 73,609 on one input. Another implementation quotiented the signed records by actual matched-tip automorphisms, used the earlier template deductions, and checked complete remote negative rows on 3,814 and 5,567 representatives. The two searches there took 1,713,619 and 594,250 nodes, counting individual empty-domain tests as zero. One preliminary limit return was separately resolved in 87,073 nodes and is included at its full size. Neither argument assumes that passing a row test would construct a graph.

## Why 32 is impossible

Use the [32-axis identities](../2027-01-01-fano-32-two-high-layers/) and [the previous upper bound of 32](../2027-01-01-fano-at-most-thirtytwo/). Let h count strong pairs. At a vertex let k count supporting axes, w blind axes, and δ=5−k≥0. Denote the counts at deficits 1 to 5 by a,b,c,d,z, respectively, and let D=Σδ². Then

    a+2b+3c+4d+5z=47,     D=47+2b+6c+12d+20z.
    Σδw=D−11−4h ≥ a,     14(D−h)−1090 ≥ 6c+30d+72z.

The first inequality uses w≥1 at deficit one. The second uses the integral field v=w+3δ−6 and the sum of v(v−1). In particular B=28b+78c+138d+208z≥432+14h.

Each red pair meets at just one site. The blue degree sum is 565+D−6h, so the entire supply of red pairs is R=496−h−(565+D−6h)/2. But each fivefold site needs three distinct red pairs. The shortfall is

    X = 3(99−a−b−c−d−z)−R = 4b+9c+15d+22z−34−2h.

It is strictly positive. Indeed comparing coefficients gives

    104X ≥ 11B−104(34+2h) ≥ 1216−54h.
    2X ≥ 4b+9c+14d+19z−57,     whence 22X ≥ B−627 ≥ 14h−195.

The second line uses 4h≤D−11−a. For h≤13 the first line suffices and for h≥14 the second suffices. This contradiction uses no upper or lower estimate on h.

## The two next layers

For F equal to 30 or 31 use the same variables and the [selected-family identities](../2027-01-01-fano-31-and-026-price-517/). Let m=495−14F=Σδ. Write A for adjacency. Each axis of strong degree j sees deficit 135−4F−2j on its support and blind set together, by the 29-site incidence count. Thus

    Σδw=F(135−4F)−4h−5m+D,       Aδ=2(w+δ+30−F).
    v=w+3δ−6=(A+4I)δ/2−(36−F)·1,   Av=3v+[m−11(36−F)]·1.

Using (A+4I)²=7(A+4I)+2J with J all ones gives Σv(v−1)=14(D−h)−C, where C=1542,1296 for F=30,31 respectively. This is again at least 6c+30d+72z, so B≥C−14m+14h.

The blue degree sum is 1980−9m+D−F(F−1)−6h by counting pairs at sites. Each blue pair shares one edge and each strong pair four, with no triple users. Hence the number E of edges used by exactly one axis is 405−D−2h or 367−D−2h respectively. The single degrees at k=0,…,5 are at least 0,4,4,2,2,4 by the [four-user bound](../2027-01-01-fano-four-single-edge-34/) and the five-user result above. Thus E≥198−a−b−2z, giving

    3b+9c+16d+23z ≤ 207−2h or 169−2h respectively.

Multiplying by 28 bounds 3B from above. Comparing with the lower bound on B yields 98h≤4320 or 3406, respectively. Thus h≤44 or 34.

To exclude h=34 at F=31 enumerate the nonnegative populations summing with weights 1,…,5 to 61 and satisfying just the two bounds on B and the single-degree sum. There are eight, all with d+z>0. Write L=14(D−34)−1296−6c−30d−72z. The sum of v over any fourteen vertices is bounded above by 14 plus 2,5,8 for each included vertex of deficit 3,4,5 and at most L/2 more: each positive unit above these pointwise allowances costs at least two in v(v−1) beyond the baseline. If z>0 choose a deficit-five vertex. Its neighbors must sum to at least 33 by Av=3v+6, yet the upper bound is 14+2c+5d+8(z−1)+L/2≤27. Otherwise choose a deficit-four vertex. The required sum is at least 24 and the upper bound 14+2c+5(d−1)+L/2≤20. Thus h≤33.

## Global consequence and replay

In the [exact-37 inventory](../2027-01-01-ordinary-exact37-price-579/) the correction 292(binom(F,2)−h)−18600F is now at least −450456 at F=31, −443828 at F=30 and −441872 at F≤29 (using h≤floor(5F/2) there). Consequently

    N=0:  2399T ≥ 1845815−450456 = 2399·582−859,
    N≥1:  2399(T+13N) ≥ 1817903−450456 = 2399·571−2382.

Equality in either rounded bound requires F=31. At N=0,T=582, one must have 33−h+M₃≤2. At T+13N=571, one must have 33−h+M₃+A₄≤8. These are necessary conditions, not examples. The T=0 bound N≥56 is unchanged.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. This rebuilds the two labelled domains and checks all negative-row systems, the population tests and the arithmetic. The cited mathematical lemmas are inputs. No third-party Python package, solver or saved search file is required.
