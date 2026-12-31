# Ordinary heights transported across unused edges

Zhang, Yongxian

Suppose a putative SRG(99,14,1,2) has station rank 38. At a vertex (i) let (m_i,k_i,s_i) count ordinary 016 lines through it, the union of their chosen tips, and their distinct full tip pairs, respectively. Call an edge unused if no ordinary line contains its two endpoints, and let (z_i) count ordinary lines **external** at (i) having two neighbors of each sign there. All line counts are unoriented. No family of short fields is assumed absent.

1. At every vertex, **(2z_i+s_i+m_i ≤ 84)**. Globally **(Σ_i z_i=8D)**, with (D) ordinary lines.
2. On an unused directed edge (x →  i), let (a_{xi}) count lines through (x) giving external height two at (i). It is exactly the number of occupied positive remote labels at (x) involving tip (i), after the lines through (x) are oriented positive there. Hence (a_{xi} ≤ 12), and the sum over unused edges out of (x) is at least

       max(0,s_x+2m_x-C(k_x,2)+j_x),

   where (j_x) counts mate pairs among the active tips.
3. For two nonmate unused tips (x,y) of (i), **(a_{xi}+a_{yi} ≤  z_i+4)**; with no genuine 018 the last four improves to three. In particular, at a station with (k=12,j=5), its incoming sum is at most (min(24,z_i+4)).
4. Call (x) saturated if (k_x=12,m_x ≥ 21,s_x+2m_x=83). It sends exactly eleven along each of its two unused edges, and has (z_x ≤ 12). At least one of its two unused neighbors is not saturated.

## Actual pair slots

Orient the ordinary lines through (i) positive there. Its neighborhood is a matching of seven mate pairs. Of the 84 nonmate pairs, each line chooses six amongst its four negative tips: five full and one non-full. The non-full pair is private, not full in any other line either, by the [same-shore rule](../2026-12-28-rank38-ordinary-016-cap142/README.md). Thus exactly (s_i+m_i) distinct pairs are used. For each external line counted by (z_i), the two positive and the two negative neighbors give two distinct nonmate pairs. Neither can occur on another such external line: orient the two sources compatibly on the pair, so the same-shore rule forces both to contain both common neighbors, including (i), contrary to being external. This also prevents collision with a pair used by a through line. This proves the first capacity.

For the sum identity, on each shore of the ordinary core the eight pairs having just one internal common neighbor form a cycle of length eight; the other twenty pairs have two internal common neighbors (the core is recalled in the cited same-shore proof). Each weak positive pair has a unique external common neighbor. No external site meets three positives, since three pairwise weak pairs would be a triangle in that cycle. At a zero site the sign sums over the neighbors cancel, since the ordinary field has eigenvalue −4. Thus the eight weak positive pairs yield exactly eight external sites with two positive and two negative neighbors. Every such site determines its weak pair, so each unoriented line contributes eight, not sixteen. In particular (Σ_i(2z_i-m_i)=0).

## Counting the directed transfers

At an unused edge (xi), any line through (x) is external at (i). At height two, the positive neighbors there are (x) and a second positive (v). These are nonadjacent, identified by two tips in the remote-label bijection at (x); one tip is (i), and the other is a negative neighbor in the source. Indeed, at least one common neighbor of same-shore vertices is internal, and here (i) is external. Thus (v) is one of the two private extra positives of the source. Conversely an occupied remote positive label involving (i) gives an external site seeing both (x,v), hence of height exactly two by the preceding argument. No other source through (x) can use that same (v), by the same-shore rule. There are just twelve labels involving any tip. Among the (s_x+2m_x) occupied labels, none uses two inactive tips; at most (C(k_x,2)-j_x) use two active tips. All others are counted on exactly one outgoing unused edge. This proves the stated lower bound.

The two incoming sets at (i) are subsets of the (z_i) actual external lines. If (x,y) are nonmates, they form a nonedge. At most one common line uses the same shore on (x,y), because a second would force (i) internal to both. At most three common lines can take opposite shores; at most two without a genuine 018, by the [ordinary opposite nonedge theorem](../2027-01-01-ordinary-opposite-triples-all-palettes/README.md). Inclusion-exclusion gives (3). We make no four-intersection claim for mate tips.

At a saturated station the two unused tips are nonmates by the [inactive-mate theorem](../2027-01-01-ordinary-twelve-tips-inactive-mates/README.md). Their label is the unique unoccupied one. Each unused tip forms eleven other labels, all occupied, so it sends eleven. Also (2z_x ≤ 1+m_x ≤ 24) by the same-shore paper's through-station limit 23. If both unused neighbors were saturated the incoming sum would be 22, whereas (3) bounds it by 16. This is solely a necessary local condition; the two unused neighbors of a general station need not be nonmates.

## More than two unused neighbors

Write (u=14-k_i), (b=7-k_i+j_i), and (B=C(u,2)-b), the number of nonmate unused pairs. Each of the (z_i) lines is hit by (d ≤ min(u,4)) incoming unused tips. The true incoming sum (A_i=Σ d) satisfies all of

     A_i ≤ min(12u, u z_i, 4z_i, z_i+4B+12b, 2z_i+B).

The fourth bound follows from (d ≤ 1+C(d,2)) and the shared-source bounds above, taking 12 on each mate pair. The fifth holds because the four tips of the line are two of either sign; if (d) are unused then at least (max(0,d-2)) same-sign pairs of unused tips occur. Such pairs are nonmates and cannot recur across external lines. Without 018 replace (4B) by (3B). These are bounds on actual oriented edge incidence, not counts of disjoint graph objects. In particular their sums may be compared only with the corresponding outgoing incidence counts.

Run `python3 -IB verify.py` with the Python standard library. The checker reconstructs all same-shore physical core pair types and checks the matching/height slot counts and the integer assertions.
