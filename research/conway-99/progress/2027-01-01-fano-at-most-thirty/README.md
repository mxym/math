# Four red pairs at every fivefold vertex, and at most 30 Fano axes

Zhang, Yongxian

At station rank 38, write red, blue and strong for pairs of genuine unoriented Fano axes with absolute products one, two and four. We improve the [three-red bound](../2027-01-01-fano-at-most-thirtyone/): **among five distinct Fano axes through one vertex there are at least four red pairs**. Consequently there are **at most 30 axes in total**. In the notation of the [ordinary inventory](../2027-01-01-ordinary-exact37-price-579/), the genuine 018 and 026 counts N,T must satisfy

    N=0 implies T≥585,     and T+13N≥576 in all cases.

These conclusions hold without other palette exclusions. They are not a solution for a whole entrance or rank.

## The remaining local diagrams

The preceding result leaves the case of exactly three red pairs. If there are q strong pairs, the number of single tips is 2(3−q), at least four. Thus q=0 or 1. Orient the five axes positively at their common vertex x. Apply the [rooted rules](../2026-12-31-fano-station-seven-cap/). Each axis is incident with four negative tips S_i. Each red pair shares none, each blue pair shares one and each strong pair shares two. No tip is shared by three. In the strong case label the strong pair 0,1. Each of its ends must be incident to some red pair, otherwise the tip degree exceeds four. Conversely enumerate all choices of three red edges on the five labels subject to those restrictions, up to permutations preserving the strong pair if present. There are four diagrams for q=0 and six for q=1.

As in the preceding test, add single tips to degree four, and leave 1+q of the fourteen tips empty. Form all matchings into mates, requiring disjoint axis memberships at mates and a mate crossing the two exclusive triples for each blue pair. Quotient only by reordering or reversing mate pairs and by genuine permutations preserving the colored diagram. The 84 remote vertices are indexed by nonmate pairs. Each of the five sets P_i of remote positives consists of the six pairs from S_i, while each negative triple N_i matches the six tips in untouched mate pairs without using a mate edge. The negative triples are pairwise disjoint and avoid all remote positives. For q=1, the common square of labels 0 and 1 has a single remote vertex p, the label on their two common tips. Thus P_0 and P_1 share p, and there are no other overlaps among the remote supports.

The table gives the red edges (ij written as two digits), number of matched-tip keys, and number after adjoining all compatible negative triples without any further quotient.

    q   red           keys     signed
    0   01 02 03        61        681
    0   01 02 12        29        422
    0   01 02 13       243       5206
    0   01 02 34       265      11012
    1   02 03 12       392      16663
    1   02 03 14       431      23494
    1   02 12 23        66       1469
    1   02 12 34       107       6685
    1   02 13 24       103       3723
    1   02 13 34       402      22241

## Exact row test with a shared positive

Enumerate all twelve remote neighbors of each of the fifteen remote negatives, as in the [complete row test](../2027-01-01-fano-at-most-thirtyone/). For u in N_i, four neighbors in P_i use two slots on each of the four tips S_i (their complement is a matching). For j distinct from i, if u touches a tip of S_j then u must see one member of P_j but none of N_j. Otherwise the two counts are both one or both zero. A neighbor outside the home support cannot touch S_i: the tip there and u would give two neighbors on its negative shore.

When q=1 the blocks 0 and 1 must agree on whether u sees p. Join the two lists on that bit. Use the union, not the multiset sum, of their choices. Ignore the four home positives when charging additional tip demands, since the home tips are already saturated. In particular p is allowed as an opposite-block positive when it is one of the home positives. Reject any overdraft. The remaining exterior labels must supply the exact residual degree sequence on tips, whose original demands are two minus the indicators of the tip and its mate in u's label. Branch at the first positive demand, trying all allowed distinct partners of the required cardinality.

Two further filters use the [endpoint table](../2026-12-30-fano-anypair-native/). For a red pair meeting positively at x, all three support sites blind to the other axis lie on the positive shore. In fact the two shore counts on the blind set, after subtracting the blind intersection, are 0,3 and the latter belongs to the shore of the shared site. Thus a remote negative must see a positive of the other axis. For a blue or strong pair at most one negative on an axis can be blind to the other (counts 1,1 or 0,0). For each row record the other axes for which it sees no remote positive; precisely those are its blind memberships, since u is not adjacent to x. Two negatives from the same axis cannot have a common blind membership. Two adjacent vertices cannot either, by independence of each Fano blind set. These flags are never counted as physical neighbors.

Finally require mutual adjacency and exact codegrees: for u and v, the size of their remote row intersection plus the number of tips shared by their labels plus their adjacency indicator must equal two. Branch on the shortest current domain; any complete simultaneous assignment fails the claimed exclusion. There is no node or time cutoff. The 91,596 signed records give **21,948,413 search nodes, at most 226,746 on one input, and no simultaneous assignment**. An independent implementation took matched-tip automorphism orbits of the signed choices and ran a template-and-row test on 75,717 representatives. Nine preliminary limit stops were extended; the full counts were 7,510,788 nodes, maximum 123,088, no surviving record. The two counts are not expected to coincide because the quotient and search rules differ.

## Global contradiction at 31

Use the [preceding notation and inequalities](../2027-01-01-fano-at-most-thirtyone/). At 31 axes h≤33 counts all strong pairs, and the populations a,b,c,d,z at deficits 1 through 5 satisfy

    a+2b+3c+4d+5z=61,     D=61+2b+6c+12d+20z,
    B=28b+78c+138d+208z ≥ 442+14h.

Each red pair has just one physical site in common. Its total population is R=465−h−(501+D−6h)/2. Since the 99−a−b−c−d−z vertices of occupancy five each need four of them, the shortfall X must be nonpositive. But

    X=4(99−a−b−c−d−z)−R=5b+11c+18d+26z−32−2h,
    8X ≥ B−256−16h ≥ 186−2h > 0.

This eliminates the whole 31-axis layer.

## Thirty axes give at most 42 strong pairs

At F=30 the preceding bound is h≤44. Reuse its identities with a+2b+3c+4d+5z=75. For h=44 and h=43 enumerate these five populations using just

    D+2h ≤ 207+a+b+2z,    D+75−4h ≥ 0,
    L=14(D−h)−1542−6c−30d−72z ≥ 0,
    4(99−a−b−c−d−z) ≤ 435−h−(435+D−6h)/2.

They are the single-degree, blind, integral-field and red-pair counts respectively. We also have Aδ=2(w+δ) and v=w+3δ−6, with Av=3v+9. Deficits 3,4,5 have baseline v=3,6,9 respectively. At other sites use allowance 1. Each unit of v above these allowances costs at least two from L. At the largest deficit, with baseline H, the neighbor sum is at least 3H+9 and at most 14+2c+5d+8z−(H−1)+floor(L/2) since the vertex itself is missing. A deficit at least three is necessary already from L≥0. With this test nothing survives h=44; at h=43 just two tables survive:

    (a,b,c,d,z)        D     L
    (32,12,0,1,3)    171    4
    (46, 2,0,0,5)    179    2

Choose a deficit-five site. There v=9 and w=0 since a further unit of v would cost 18, more than L. Its neighbors have total deficit 10, so at most two have deficit at least four and there are none of deficit three. Hence their v sum is at most 14+2·8+floor(L/2)≤32, but Av requires 36. This also excludes h=43.

## Rounding

The correction 292(binom(F,2)−h)−18600F is at least −443244 for F=30 and at least −441872 for F≤29 by the preceding result. Using the ordinary inventory at N=0 and the [matching price](../2027-01-01-ordinary-pencil-matching-price-573/) in general gives 2399T≥1845815−443244=2399·585−844 at N=0, and 2399(T+13N)≥1824629−443244+482E₁₈=2399·576−439+482E₁₈. At equality in either rounded bound F=30 is necessary; then 42−h+M₃≤2 in the former case, and E₁₈=0 and 42−h+M₃+A₄≤1 in the latter. No assertion of attainability is made.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler. The script uses only the included sources and the standard library, with the linked mathematical facts as inputs.
