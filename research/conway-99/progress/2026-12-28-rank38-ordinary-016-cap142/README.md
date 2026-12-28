# At rank 38 a site belongs to at most 23 ordinary 016 lines

Zhang, Yongxian

**Theorem.** Take a putative SRG(99,14,1,2) of rank 38. Write D for its number of unoriented ordinary 016 lines. Then every vertex is in at most 23 such lines and **D ≤ 142**. In particular this applies with genuine 026 present, regardless of 018. The proof uses no absence of 125, 228, 230, 335 or 337.

## The same-shore rule, including the 026-present cases

For two distinct ordinary lines sharing two sites of one shore, orient them so both sites are positive. Then **both lines contain both actual common neighbors of the sites**, with negative signs.

Here are the inputs for this rule. For signed product j≤2 use the first two paragraphs of [Physical same-shore slots](../2026-12-28-no026-ordinary-star-148/README.md#physical-same-shore-slots). In particular the nonpositive cases fail, the auxiliary charge-two translate for j=1,2 is signed-unit, and the actual one- and two-opposition tests and the zero-opposition 028 exclusions there apply without a 026-absence assumption. At j=2 the surviving two-opposition case requires a whole square of agreements. The same statement for j≤2 is used in [Counting slots](../2026-12-28-angle4-true026-rectangle/README.md). Distinct lines have absolute product at most four. The [product-three exclusion](../2026-12-28-all-rank-016-product-three-excluded/) and [four-site square theorem](../2026-12-28-all-rank-016-four-contacts-must-be-a-square/) now handle the two remaining products with genuine 026 allowed. These are the two places where the earlier 026-absence hypothesis can be removed. We make no transfer of the no-026 price on 121.

A pair with just one of its common neighbors in a source is therefore private to that source. Also, three equal signs on three common sites are forbidden by the [three-site formula](https://github.com/mxym/math/commit/3dad48e52bb529b00a8dea38cf780d18592a1de2).

## Count 24 arbitrary lines at a vertex

If the bound fails, keep any m=24 lines through x, orienting each positive there. The 14 neighbors of x are paired into seven edges. Call their endpoints tips, and partners mates. The 84 pairs of nonmate tips label the 84 nonneighbors of x bijectively, by taking the second common neighbor.

A line chooses a block of four mutually nonadjacent negative tips. For five of the six pairs its label is a positive site of that line. Call these full pairs. The remaining pair is private by the same-shore rule applied to the two negative tips. The two tips on this private pair will be called peripheral, the other two central. Each central tip sees three other positives of the line besides x at its full labels. Each peripheral tip sees two at full labels and one at a label whose second tip is outside the block. These last two positive sites have only one internal common neighbor with x. They are distinct, and private across all lines by the same-shore rule. These incidence counts follow on either shore of the C8 graph with rows (53,77,83,106,154,166,169,212), also checked by the supplied program.

Write k for the number of active tips, used by any of the m blocks. At an active tip i let r_i count uses, u_i peripheral uses and d_i distinct full partners. There are u_i distinct private partners, none full. At most 18 lines use xi, since each has four more negative sites nonadjacent both to i and x. Sharing one would force the pair of negative sites to have both its common neighbors in both lines, hence two more common positives. Together with x, which is not adjacent to that site, these are three common positives. Only 72 sites are nonadjacent to both x and i. We have

    Σ r_i = 4m,     Σ u_i = 2m,     2 ≤ d_i,     d_i+u_i ≤ min(12,k−1).

At most 14−k tips have d_i+u_i=k−1, because each then has an inactive mate. With h=14−k there are at least binom(h,2)−floor(h/2) labels with both tips inactive. Count the distinct full labels and the two private positive sites per line to obtain

    Σ d_i ≤ 168−4m−2[binom(h,2)−floor(h/2)].

No triple of tips can repeat. Among j active tips at most binom(j,3)−max(0,j−7)max(0,j−2) triples avoid mates. A block with l tips among these contributes at most 2+binom(l,3) to their total uses. This gives the prefix test in the enumeration.

## Three further necessary tests

**Pairs of partners.** A full pair ij occurs at most five times. Its two tips and their mates leave ten tips, and each occurrence uses two fresh ones by triple uniqueness. At i each central occurrence uses three pairs among its full partners, a peripheral occurrence one. The d_i full partners lie in six mate groups. Dropping subscripts,

    d ≤ 3r−u ≤ 5d,     3r−2u ≤ binom(d,2)−max(0,d−6).

For k=12 and Σd_i=72 all 84 labels are occupied, so the two inactive tips must be mates. Then the full partners of an active tip lie in just five mate groups. Replace the 6 by 5 in the last bound.

**Shared labels.** Among the twelve labels involving i, there are u_i private pairs of tips and u_i labels for private positive sites supported via i. Neither set meets the d_i full labels. Their intersection thus has size at least max(0,2u_i+d_i−12). An intersecting pair can contribute at just one endpoint. Its private positive site has only one source and one internal common neighbor with x. There are m private tip pairs in all. This gives

    Σ max(0,2u_i+d_i−12) ≤ m.

This is the local [private-arrow count](../2026-12-28-rank38-private-arrow-wing/) with only the same-shore rule required.

**Joint capacities at both ends.** For a full pair ij let s count its occurrences. In each occurrence at least one endpoint is central. The other two tips provide at least one additional full partner of each endpoint and two at a central endpoint. None of the other tips can recur for ij. Consequently, writing c_i=r_i−u_i,

    s ≤ min(5, r_i, r_j, c_i+c_j, d_i−1, d_j−1, floor((d_i+d_j−2)/3)).

For fixed i the sum of the largest d_i such bounds over other j must reach 3r_i−u_i. This test uses the actual degrees of the other tips in the same star.

## Exact enumeration

[stars.cpp](stars.cpp) enumerates multisets of k pairs (r,u) with the two required sums. Its memoized minimum is the least possible sum of remaining degrees, ignoring joint restrictions. For a retained multiset it restores every possible degree in the available budget, sorting only within identical (r,u) types. A prefix restriction is valid for every subset and hence for the sorted prefixes. The even degree sum, inactive mates and five-group refinement, shared labels and joint capacities are all integer tests.

| Active tips | Use profiles | Degree assignments | After shared labels | After joint capacities |
|---:|---:|---:|---:|---:|
| 4…11 | 0 | 0 | 0 | 0 |
| 12 | 129,768 | 7,058 | 8 | 0 |
| 13 | 946,041 | 81,423 | 11,584 | 0 |
| 14 | 1,114 | 1,114 | 63 | 0 |

Thus m=24 is impossible even as a subset. Summing the 23 bound gives 16D≤99·23=2277 and D≤142.

Run `python3 -IB verify.py` with Python 3.10+ and a C++17 compiler. The [replay](replay.txt) is the complete integer output. The local verification needs no solver.
