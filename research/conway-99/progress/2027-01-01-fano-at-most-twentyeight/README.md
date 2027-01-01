# At most 28 Fano axes at rank 38

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) at station rank 38, take any palette. There are **at most 28 genuine unoriented Fano axes**. With 28 there are at most 39 unordered pairs of absolute product four. The genuine unoriented 018 and 026 populations N,T satisfy

    N=0 ⇒ T≥594,                 T+13N≥585.

These are necessary conditions, not a complete exclusion of any one of the three remaining entrances.

## The fivefold-site property actually needed

Choose five axes through one vertex. Orient positively there. Write r,h′ for the numbers of pairs of absolute products one and four respectively (red and strong). The others have absolute product two. Of the fourteen tips, 10−r+h′ are used twice, 2(r−h′) once and 4−r+h′ not at all. By the [five-red theorem](../2027-01-01-fano-at-most-twentynine/) we have r≥5, and by the [single-edge minimum](../2027-01-01-fano-four-single-tips-and-026-580/) we have r−h′≥2. The nonnegative tip counts and r+h′≤10 leave precisely the pairs

    (5,1), (5,2), (5,3), (6,2), (6,3), (6,4), (7,3).

We test only the first three and the two six-red cases with h′≥3. We do **not** need to eliminate (6,2) or (7,3). In both of those remaining cases every tip is used: there are exactly six double and eight single tips. In particular the vertex has at least six red pairs and at least two strong pairs, and every incident physical edge is used by a selected axis.

Here is the cover. Colour the ten pairs red, strong or neither. Use simultaneous permutations of the five indices to identify the coloured graphs, enforcing that each label is incident to at most four tips, counting strong pairs twice. In the (6,3) list omit the strong triangle, in the (6,4) list omit the triangle plus an edge and the four-cycle, using [triangle-freeness](../2026-12-31-fano-four-contact-triangle-free/) and [four-cycle-freeness](../2026-12-31-fano-no-four-cycle/). Generate all matched tip systems, including every required exclusive-triple mate crossing for a blue pair. Try all three-vertex remote negative matchings with disjoint labels avoiding every positive. No quotient is taken on these signed choices after the mate key is fixed.

     r    h′    diagrams admitted    signed records
     5     1           14                 15188
     5     2           16                 70072
     5     3            6                 77830
     6     3            4                 13476
     6     4            1                  5515

Apply exactly the complete negative row test in the five-red proof with the shared-positive mask enlarged to four bits. Each shared positive is the label of the two tips of its strong pair, and no label can be shared three ways by the [edge capacity](../2027-01-01-fano-coedge-at-most-two/). The incidence accounting, exact tip demands, blindness and reciprocal common-neighbour checks are unchanged. Any surviving simultaneous row assignment fails verification. The 163,090 and 18,991 records have no surviving row systems. An independent signed-orbit generation with preliminary template propagation checked 144,498 representatives across these five domains. The 15 initial search-limit returns in these domains were rechecked in full; the latter calculation used 7,685,506 nodes at final sizes, maximum 176,574. No record from either unneeded domain enters the conclusion.

## Global counts

Take any selected family of F=29 or F=28 axes; h counts strong pairs and K the number of vertices used five times. Follow the [simultaneous neighbour bound](../2027-01-01-five-fano-axes-force-a-square/), using exactly its δ=5−k_x, blind multiplicity w, populations a,b,c,d,z at deficits 1 through 5, D=Σδ², m=Σδ and v=w+3δ−6. In particular K=99−a−b−c−d−z. The constants for the two sizes are as follows (the count script derives every number):

    F     m     G      C     R₀    E₀
    29   89    106  −1828   445   445
    28  103    129  −2154   459   487

Here Σδw=D+G−4h, Σ v(v−1)=14(D−h)+C, Aδ=2(w+δ+30−F), Av=3v+99−3F. If R counts red pairs, counting support intersections gives 2R=R₀−D+4h, with R₀=4 binom(F,2)−2475+10m+14F. Each red pair occurs at exactly one vertex, each strong pair at four. Therefore

    12K ≤ R₀−D+4h,                  2K ≤ 4h.

If E counts physical edges used just once, each Fano uses 28 edges; a blue pair shares one and a strong pair shares four. Hence E=E₀−D−2h with E₀=28F−2 binom(F,2)+R₀. Sum half the single-edge degrees. At multiplicities 5,4,3,2,1 these halves are at least 4,1,1,2,2: use the fivefold property, the [four-axis bound](../2027-01-01-fano-four-single-edge-34/), no strong triangle, and the immediate two-axis and one-axis counts. Thus

    E₀−D−2h ≥ 4K+a+b+2c+2d.

Also use Σδw≥0 and 2h≤5F from the [strong degree bound](../2027-01-01-fano-five-neighbours-independent/).

## The cost of a site with low occupancy

A point of deficit i is adjacent to at most 4(5−i) fivefold sites: every edge at such a neighbour uses a label also present at this point. Thus the sum of the deficits on its neighbours is at least 14−4(5−i). For i=5 in particular w≥s=max(0,F−28).

At deficits 0 through 5 use baselines H=1,1,1,3,6,9+s for v. Let e_x=max(0,v_x−H_x). Then

    L = 14(D−h)+C−6c−30d−72z − zs(17+s) ≥ Σ e_x(e_x+1).

For i≥3 the exact site cost inside this L is w(w+2(3i−6)−1) minus s(17+s) if i=5. It is nonnegative. All the following tests are necessary even when the other entries of v are negative.

For each nonempty class i=3,4,5, try the numbers j₃,j₄,j₅ of neighbours in these three classes. Respect the class sizes, excluding the vertex itself, and total degree 14. With j their sum, Aδ bounds w from below by

    max(0, ceil((3j₃+4j₄+5j₅+max(0,14−j−4(5−i)))/2) − i − 30 + F).

Use this minimum w: increasing it can only increase both the site cost and the required neighbour excess. From Av the neighbours must supply a sum of e of at least

    g = 3(3i−6+w)+85−3F − 2j₃−5j₄−(8+s)j₅.

Reject the row if its site cost exceeds L, or g exceeds half the remaining budget (the site is not its own neighbour). Keep the minimum remaining g as a lower bound at each point of this class.

For any r distinct sites, the sum of their required neighbour excesses is at most L/2+r(r−1). Indeed, if y is used t times, then t e_y ≤ e_y(e_y+1)/2 + binom(t,2), and each pair of selected sites has at most two common neighbours. Check this inequality for each prefix of the largest required excesses.

Also check a stratum inside each class i≥3 in which the baseline for w is zero. At least its population minus floor(L/(2(3i−6))) sites have w=0, since any positive w costs at least 2(3i−6). For these sites minimize g subject to the same deficit constraint with w fixed to zero. Check the preceding simultaneous inequality for each possible selection up to that guaranteed size.

For F=29 there are 30,020 populations, 164 with a nonempty interval of h before these neighbourhood tests and 441 population/h combinations. None survives. Thus a larger family is also impossible by selecting 29. At F=28 test h≥40; the same counts are 51,642, 537 and 1,165, again with no survivors.

## Consequences

The correction 292(binom(F,2)−h)−18600F in the [ordinary price](../2027-01-01-ordinary-exact37-price-579/) is at least −421812 at F=28, and −419272 for smaller F. With the [matching price](../2027-01-01-ordinary-pencil-matching-price-573/) this gives

    2399T ≥ 1845815−421812 = 2399·594−1003   (N=0),
    2399(T+13N) ≥ 1824629−421812 = 2399·585−598.

Either rounded equality requires F=28. No attainability is asserted.

Run `python3 -IBu verify.py` (GNU C++17 and Python 3.10+). The local signed domains are regenerated without any solver, saved candidate list or budget cutoff. To check just the global integer argument conditional on the fivefold property, run `python3 -IB counts.py`.

