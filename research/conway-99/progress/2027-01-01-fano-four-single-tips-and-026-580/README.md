# At least four single edges in every five-axis Fano pencil

Zhang, Yongxian

In a hypothetical station-rank-38 Conway graph, choose five genuine Fano axes through a vertex x. **At least four edges incident to x occur in just one of their supports.** Consequently if there are 32 genuine Fano axes in the graph, at most **19** unordered pairs have absolute inner product four. For the true unoriented 018 and 026 counts N and T this forces

    T ≥ 580 when N=0,      T+13N ≥ 568 always.

No entire entrance is excluded. The selected five-axis obstruction does not require 32 axes or any restriction on the marker palette.

## The last two-single shape

The number of single edges is even: each of the five axes uses four edges at x and [at most two axes use each edge](../2027-01-01-fano-coedge-at-most-two/). [Zero singles](../2027-01-01-fano-five-single-edge-35/) is impossible. With two singles, [all pairs are weak](../2027-01-01-fano-two-tips-all-weak/). The nine double edges thus represent nine distinct pairs with product of absolute value two, and the remaining pair has absolute product one. Up to permutation, there is one diagram: the simple graph on five labels missing just one edge; the two singleton tips carry its two deficient labels.

Use precisely the signed generation and local row test of the cited all-weak reduction, now with this diagram. Rebuild all mate matchings, quotient by the stabilizer of the missing edge, and try every compatible remote negative matching for every label, quotienting by actual matched-tip automorphisms. There are 1,668 legal mate matchings, 37 keys, 1,725 signed choices on the keys, and 961 signed orbits. The template check retains all 961, including undecided records. Blind-set tests retain 852, again retaining all budget stops. The row test on these 852 inputs visits **12735** nodes and rejects all inputs without an undecided record. A separate bit-mask implementation retained 85 records at a preliminary limit of forty search nodes. They were rechecked with a larger limit; the maximum final count was 313 nodes and the sum of final counts agreed. The test checks residual tip degrees as well as simultaneous core rows. In particular neither an incomplete initial list nor a limit exit is an exclusion.

## Counting strong pairs at low-occupancy sites

Now take F=32 axes. Write h for their number of strong pairs (absolute product four), k for the occupancy at a site, δ=5−k, w for blind occupancy and D=Σδ². Let a,b,c,d,z be the numbers of sites at deficits 1,2,3,4,5 respectively. With [the previous single-edge identities](../2027-01-01-fano-two-tips-all-weak/), the number E of physical edges carried by a single axis is 331−D−2h. If u is the number of those edges at a site, the lower bounds on u/2 at k=0,…,5 are now 0,2,2,1,1,2. Thus the total excess above these minima is

    L = E−198+a+b+2z ≥ 0.

We claim the additional inequality **4b+c−3L ≤ 2h**.

Give a strong pair capacity two. At a site with k=3 and u=2 there are five double edges. Since each of the three label pairs accounts for at most two and strong triangles are impossible, exactly two are strong. Charge both of them their entire capacities. Indeed the middle axis f has strong degree at least two, so its total deficit on its support and blind set is 7−2 deg(f)≤3. The site already uses two. Neither strong pair through the middle can be charged at any other site of deficit at least two.

At k=3 and u=4 there are four double edges, requiring at least one strong pair. Charge just one unit to such a pair. At k=2 and u=4 the pair is strong; charge one unit. No other charges are made. Each endpoint of a charged pair has total deficit at most five on its support and blind set, so it can occur at at most two of the charged sites, each of deficit at least two. Together with the middle-axis observation this respects every capacity. At k=3 the charge is 4,1,0 according as the local excess is 0,1,≥2, and at k=2 it is 1 or 0 according as that excess vanishes or not. Summing proves the claim.

## Deficit calculation

Use the [five-class table test](../2027-01-01-fano-two-single-tips-34-table/), including the bounds

    Σδ=47,    Σδw=D−11−4h,    2(Σδw−a)≥5z,
    14(D−h)−1090 ≥ 6c+30d+72z,    Aδ=2(w+δ−2).

The odd-deficit set O has size at least nine, |O|(|O|−8)−e(O) is a nonnegative multiple of four, and Σ_O(k+w)≥32. Enumerate the five population sizes, the five blind totals with w≥1 on deficit one, then the symmetric directed edge table H on the positive classes, with even diagonal, simple graph caps and class sums of the displayed adjacency equation. As before, apply the convex common-neighbor bound separately to each class and the odd-set tests.

In addition apply the common-neighbor bound to **all positive-deficit sites together**. Let their union R have size r, e internal edges and let t_i be the row sums of H. Let n_i be the class sizes and β(n,t) the sum of binomial pairs for t objects split as evenly as possible among n positions. Then

    Σ_i β(n_i,t_i) + β(99−r,14r−2e) ≤ 2 binom(r,2)−e.

This counts common neighbors of pairs in R, distributing the degrees into R among each of the five classes and the zero class. Finally split each class row i into n_i individual neighbor counts, with degree at most 14, no loops, simple capacities, and even weighted degree at least 2(i−2).

The earlier result h≤30 suffices to start. At h=23,…,30 no population passes. At h=22,21,20 the counts are

    h    populations  blind lists   tables   union test   individual rows
    22         1            1          1          0                0
    21        47          215         22          0                0
    20       137         1489        262         35                0

## Consequences

In the [ordinary exact-37 price](../2027-01-01-ordinary-exact37-price-579/), the term 292(binom(F,2)−h)−18600F is now at least −455916 for F=32, and at least −454252 for [F≤31](../2027-01-01-fano-31-and-026-price-517/). Thus

    N=0:  2399T ≥ 1845815−455916 = 2399·579+878,
    N≥1:  2399(T+13N) ≥ 1817903−455916 = 2399·567+1754.

Equality T+13N=568 would require F=32. The remaining slack is only 645, so 19−h+M₃+A₄≤2 in the notation of the exact-37 price. In particular h≥17. Its unconditional K≥1812323 also implies N≤6. There can be no empty site then, since with one or more the all-palette K is at least 1818276 and 1818276+964−455916 exceeds 568·2399.

**Reproduction.** Run `python3 -IBu verify.py` followed by `python3 -IBu deficits.py`. The first uses GNU C++17 and the sibling directories `2026-12-31-fano-seven-light-sixteen` and `2027-01-01-fano-two-tips-all-weak` in that order, or their paths as positional arguments, checking source hashes. The second needs only Python 3.10+ and checks the calculation conditional on the local results. No solver or cached counts are needed.

