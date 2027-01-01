# Any 77 ordinary axes force at least 79 square-sharing pairs

Zhang, Yongxian

Work in a putative SRG(99,14,1,2) of station rank 38. Fix **any** 77 ordinary 016 axes. With K the number of unordered pairs in this selection sharing an actual alternating square, we have

    K ≥ 79.

If each vertex is used by an even number of the 77 axes, then **K ≥ 81**. Neither assertion needs a palette restriction or a bound on the degree of a light axis. We count pairs, not different squares.

There is an immediate consequence of the [light-degree theorem](../2027-01-02-ordinary-light-degree-two/README.md): **there are at most 76 ordinary axes if genuine 024 is absent**. In fact every 77-subset contains at least two pairs of absolute product four. The light graph contributes at most 77 pairs, and every remaining pair on a square has absolute product four and gives a genuine 024 difference up to orientation. Thus a family of size D ≥ 77 contains at least 2 binom(D,2)/binom(77,2) heavy pairs by averaging. There are also at least D−75 heavy pairs: keep any 77 axes by successively removing an endpoint of a remaining heavy edge, losing at least one edge on each removal. This does not give an absolute bound of 76 when heavy pairs are allowed.

## A parity defect supported on physical squares

Use the [two error graphs and pointwise parity](../2027-01-02-ordinary-74-eight-repeats/README.md) for this selection. Those identities hold for any number of axes: the 74-specific reduction in that proof is not used here. Write m_x for the number of selected supports at x. Each axis has two independent shores of size eight. U consists of the nonedges in no common shore, u_x is its degree, and w is its number of edges. A shared diagonal forces both shores of the alternating square, with equal multiplicity q on its two diagonals. For each square with q ≥ 2 take q−1 copies; let r_x count incident copies. The [square classification](../2026-12-31-ordinary-square-palette/README.md) gives K = Σ binom(q,2); write e = Σ binom(q−1,2) for the excess over the number of copies. All sums over squares here are over those with q ≥ 2. Counting the 84 nonneighbors of each vertex and the 4,158 nonedges globally gives

    r_x = 7(m_x−12) + u_x,         Σ m_x = 1,232,
    56·77 = 4,158 − w + 2(K−e),   K = 77 + w/2 + e.

In particular w is even. The earlier parity identity is U[N(x)] ≡ r_x modulo two, where U[N(x)] counts the edges of U induced by the neighbors of x. Consequently

    m_x ≡ u_x + U[N(x)]  (mod 2).

For every edge of U take its two ends and their two common neighbors. They are a physical square: the common neighbors cannot be adjacent, as that would give an adjacent pair with two common neighbors. The set O of odd m_x is exactly the binary sum of the w four-sets. It has size at most 4w. Its indicator is in the binary kernel of the adjacency matrix A, since the two shore counts at each vertex of an ordinary axis differ by zero or four. A nonempty kernel word has weight at least eight, with equality only on an independent set: all its neighbor counts d are even, and Σ binom(d,2) ≥ Σ d/2 = 7|O|, while the left side is 2 binom(|O|,2) minus the internal edge count. Thus **w ≤ 2 forces O empty**: attaining eight would require two disjoint squares, not an independent set.

## A spectral obstruction for even loads

Suppose O is empty and K ≤ 80, so w+2e ≤ 6. As u_x ≤ 6, the row formula forces m_x ≥ 12. Let H be the vertices with m_x ≥ 14 and h its size. Their total excess over 12 is 44, so 1 ≤ h ≤ 22. For x in H denote its number of neighbors in H by a_x. The nonprincipal eigenvalues of A are 3 and −4 by A²+A = 12I+2J. Removing the constant part of the indicator of H gives

    Σ_{x in H} a_x ≤ 3h + h²/9.

There are at least 7·44 = 308 square-copy incidences at H. Each outside vertex has r_x = u_x, so there are at most 2w outside incidences. Passing from copies to distinct squares loses at most 4e incidences, since q−2 ≤ binom(q−1,2). We use the fact that **a pair of neighbors of x determines at most one square through x**: the other point is their only possible common neighbor besides x.

* If h ≤ 21, discard every square meeting the outside. Each outside incidence loses at most three high incidences. At a high vertex at most min{binom(a_x,2), h−1−a_x} distinct squares remain, since their opposite vertices are distinct nonneighbors in H. This minimum is at most 7a_x/3: use the first term for a_x ≤ 5 and the second for a_x ≥ 6. Hence

      308 ≤ (7/3)(3h+h²/9) + 6w + 4e ≤ 892/3 < 308,

  a contradiction.

* If h = 22, every high vertex has m_x = 14, so retain any 14 incident copies at each high vertex independently, giving 308 incidences. Discard duplicates there, losing at most 4e overall. Now discard only incidences where a **side neighbor** in the square is outside H. Each outside incidence costs at most two high incidences, so this loses at most 4w. The opposite point can be anywhere. At x the remaining count is at most min{14, binom(a_x,2)} ≤ 7a_x/3. This gives

      308 ≤ (7/3)(3·22+22²/9) + 4w + 4e ≤ 8194/27 < 308,

  again impossible.

This proves the even-load assertion. If K ≤ 78, the count forces w ≤ 2, hence even loads, contradicting that assertion. This proves the unconditional bound. The accompanying standard-library check verifies the small integer inequalities and independently optimizes the incidence bounds over actual integer neighbor counts.
