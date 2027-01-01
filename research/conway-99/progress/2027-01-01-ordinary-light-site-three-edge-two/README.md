# Through-site and through-edge ceilings for light ordinary partners

Zhang, Yongxian

Let f be an ordinary 016 on a putative rank-38 Conway graph and x a site on its support. At most **three** distinct ordinary partners g have absolute product two with f and share with it an alternating square through x. No missing-palette assumption is made. A light pair of ordinary axes shares just one such square. The theorem is about pairs sharing a square through this particular x, not every axis through x.

Let m_x count ordinary axes through x, P_x all unordered ordinary pairs sharing a square containing x, and b4(x) the heavy pairs among those. Double-count their light graph on the m_x axes:

    2 (P_x − b4(x)) ≤ 3 m_x.

In particular, P_x ≥ 7m_x − 84 yields b4(x) ≥ max(0, ceil(11m_x/2)−84). For a *physical edge* xy of f the stronger limit is **two** partners sharing with f a square containing that edge. Write a_i for the number of ordinary lines through xy, with i the tip y in the star of x. Each of these lines uses three other tips, none equal to i or its mate. Let l_it count lines using i,t. Two such lines have a common additional tip t precisely when they share a square on xy: the two agreements y,t in one signed shore force a two-by-two agreement square, and three agreements in one shore are impossible. Thus P(xy)=sum_t binom(l_it,2) exactly. Summing the at-most-two light neighbours over the a_i lines gives

    b4(xy) ≥ max(0, sum_t binom(l_it,2) − a_i)
           ≥ max(0, beta(3a_i,r_i) − a_i).

Here k is the number of active tips at x, r_i=k−1−[the mate of i is active], and beta(s,r) is the minimum of sum binom(n_t,2) over r nonnegative integers of total s. Only active i are counted. Every heavy square through x contributes its two incident edges, so twice b4(x) bounds below the sum of these lower bounds over i. In particular, using beta(s,r)≥s−r, without genuine 024 every a_i satisfies 2a_i≤r_i≤12. Thus a_i≤6; a_i=6 requires all twelve available nonmate tips to occur, and its light graph is two-regular on six ordinary axes. Summing on the k active tips gives 8m_x≤k(k−1)−2j, where j counts active matched pairs of tips. Independently the site estimate gives m_x≤15 on this face. We do not assert that any of these caps is attained or that a whole entrance is closed.

## Proof and independent replay

Regenerate the [fixed ordinary host, light signatures, and symmetric exterior](../2027-01-01-ordinary-light-reciprocal-seven/README.md) and all 1,820 labelled hosts, reduced by the sixteen physical symmetries to 163. Look for four light signatures with square containing the same site. For the site limit, try every one of the 16 sites, retaining each four-signature set once on its own host if any site works. For the edge limit, try three signatures on each of the 32 physical support edges in the same way. No host or target is chosen from saved candidates. Filter impossible singleton signatures, group by the full physical stabilizer preserving both opposition marks, and subject each four-tuple to the published signed-support, named-board and exterior cardinality tests. No Schur, finite-field or solver prefilter is required by this driver. It remains to discard the tuples admitted by these necessary tests.

For each trial set of signed supports write M[v] for the known neighbours and U[v] for the possible neighbours. All 16 rows on the anchor f are complete throughout. Every possible 10-by-10 adjacency table on the partner-only sites is regenerated from the full signed C8. Propagate its unanimous entries; put M and U on the *same* 99 vertices for every partner, not separate copies of its exterior.

**Permuting the reverse host.** For a candidate g and each still admissible internal 10-site table choose its canonical embedding in the standard labelled ordinary graph. All representatives of the same labelled internal table differ only by a physical C8 automorphism: the isomorphism from one embedding to the other is determined on all sixteen sites (the six inherited sites followed by the ten named exclusive sites). The 1,820 labelled reverse hosts are closed under those automorphisms. For each outside site y build intervals of masks [L_y,U_y] on these sixteen sites from the propagated adjacency decisions. For some reverse host, its 83 mask slots, with all multiplicities, must match bijectively to the 83 y with L_y contained in the assigned slot and the slot contained in U_y. Remove singleton-forced mask slots, then test bipartite matching by augmenting paths. The six inherited stations form a known mask for every y; hence the matching legitimately splits into disjoint classes on these masks. A mandatory slot deficit or a matching failure for every chart/host discards the assignment. No simultaneous choices of reverse hosts are assumed unless forced.

**One physical row.** Every exterior y admits a single binary neighbourhood row S with M[y] ⊆ S ⊆ U[y], |S|=14. All other vertices w obey

    |S ∩ (M[w] ∪ {w})| ≤ 2 ≤ |S ∩ (U[w] ∪ {w})|.

For a complete row of w the value is exactly two. This is lambda=1, mu=2 with the indicator of adjacency added. Also impose the fixed H/Y/B row degrees/offsets and equality of counts in the two shores of each chosen ordinary field (four opposite-sign, zero same-sign for a support site; equal counts at most two outside). Cardinality propagation may be insufficient, so the verifier explicitly branches on a single undecided bit of S (both values), checking all these conditions. The row node limit returns *possibly feasible*, never impossible.

**Common graph branches.** Repeat the full propagation, reverse matching and independent row tests with a specified exterior-exterior edge fixed present or absent. When some undecided edge touches the outside support of a selected line, try both values, preferring to split on an edge internal to one of the chosen lines. A real realization survives one child of every split. If no such edge remains or the node budget is hit, return possibly feasible. The root search must come back with **no** surviving signed-support assignment; thus a timeout cannot masquerade as a contradiction. The solver returns an error if the independent signed-support enumeration reaches its own memory ceiling.

Run `python3 -IBu verify.py` with Python's standard library and a C++17 compiler (g++ with libstdc++). The program rebuilds all inputs in a temporary directory. The two cases can instead be run separately with arguments site and edge. The exact full-front, single-signature and simultaneous terminal counts are in replay.txt and edge.txt, respectively.
