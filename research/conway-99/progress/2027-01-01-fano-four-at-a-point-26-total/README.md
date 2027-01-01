# No five Fano axes at a site; at most 26 in the graph

Zhang, Yongxian

Consider a putative SRG(99,14,1,2) of station rank 38, without any palette restriction. **Every vertex lies on at most four genuine Fano axes, and the full number F of such axes is at most 26.** At 26 the strong-pair graph is a matching, and at 25 it has maximum degree at most three. For genuine unoriented 018 and 026 populations N and T this gives

    N = 0  ⇒  T ≥ 606,         T + 13N ≥ 602.

These are necessary inequalities, not a complete exclusion of any remaining entrance.

## Completing the local cover

Take five axes through a common vertex p and orient them to be positive at p. Call a pair red, blue or strong as its absolute product is one, two or four. They meet respectively in just p, in an edge at p, or in a square containing p. By the [complete-tip argument](../2027-01-01-fano-at-most-twentyeight/), the numbers of red and strong pairs must now be (6,2) or (7,3). There is no assumption about axes away from p. We use the [triangle-free theorem](../2026-12-31-fano-four-contact-triangle-free/) to omit just one diagram, the strong triangle in (7,3).

A tip is one of the fourteen neighbours of p, partitioned into seven adjacent pairs (mates). Each axis uses four tips as negatives, no two mates, and each tip has at most two users by the [edge bound](../2027-01-01-fano-coedge-at-most-two/). Both remaining cases have six doubles and eight singles. Use one double tip per blue pair, two per strong pair, and add singles to degree four at every label. Compare all mate pairings modulo label permutations and permutations of indistinguishable tips, including the [required mate crossing](../2026-12-31-fano-station-seven-cap/) between each blue pair's exclusive triples. The remote vertices are indexed by the 84 unordered nonmate pairs of tips. On each axis its six remote positives are the six tip pairs of its four-set. Its three remote negatives must match the six tips on the three untouched mate edges into nonmate pairs. Try all these matchings without further quotient, avoiding any repeated remote negative and any coincidence of a negative and a positive.

    red strong    admitted diagrams   signed records
      6    2             12              10,420
      7    3              2               1,006

The checker is the [full negative-row test](../2027-01-01-fano-at-most-twentynine/) with up to four shared positives allowed in the mask. For clarity, at a remote negative u we place its twelve remote neighbours. At a tip a their total tip incidence must equal 2 minus the indicator that the label of u contains a or its mate, by the common-neighbour equation. The four home positives used by u are the complement of one perfect matching on the four home tips, and saturate the home tip demands. On each other axis u is external, and sees one vertex on each shore or none on either. Debit any positive common to two axes just once, checking both lists for agreement. Complete the remaining demands by all simple sets of unused nonmate labels. Require reciprocal adjacency, exactly 2 minus adjacency total common neighbours on every pair of rows (including common tips), and no shared blind flag on adjacent negatives.

In addition, for each ordered pair of axes the other axis has exactly one blind negative on the first in a blue or strong contact, and none for red, by the [pair table](../2026-12-30-fano-anypair-native/) and [heavy-square theorem](../2026-12-31-fano-four-no-cheap-edge/). Here a blind negative of i relative to j means a negative of i blind to the support of j. It is remote because every tip sees p. Accordingly the checker keeps a mask of outstanding flags per source. It rejects a duplicate, requires exact agreement on the last row of each source, and rejects a still required flag if it occurs on no remaining choice. There is no node budget and an assignment makes the test fail.

After assigning signs there are 9,358 distinct records up to relabelling. To check this, try all 120 permutations of the five axes. Write the two membership masks at each mate edge in increasing order, and sort the edges. Take the minimum resulting list, keeping all orderings inside identical edge classes and all axis permutations attaining that minimum. The two ends of a mate edge have disjoint nonempty memberships, so sorting its two ends is unambiguous. For every retained ordering, apply the same permutation of tips and axes to the remote negative matchings. Use their least resulting code as the second part of the key. Equality of keys exhibits actual relabellings, without requiring a graph automorphism.

Every record is checked once up to that equivalence. One unusually slow class occurs four times in the generated domain. The verifier uses a specified ordering of this class for speed, checks that its key matches the generated records and then solves it from scratch by exactly the same unrestricted test. It is not an assumed exclusion. The other 9,357 representatives require 5,360,752 search nodes in total. The long representative requires 84,514,489 nodes. None admits a simultaneous assignment. A separate signed generation gave exactly the same set of 9,358 keys. The one still-unresolved search-limit return in that second calculation was in the same long class, which is why the unbounded replay is important.

## A deficit per axis, not just a bound from total incidences

Write k(x) for the support multiplicity at x and δ(x)=4−k(x)≥0. For an axis i write Sᵢ for its fourteen support vertices and Wᵢ for its fifteen blind vertices. By the same pair table, another axis contributes exactly four support points in Sᵢ∪Wᵢ for either weak type (1+3 or 2+2), and exactly six (4+2) for strong. With jᵢ the number of strong partners of i,

    Σ_{x∈Sᵢ∪Wᵢ} δ(x) = 4·29 − 14 − 4(F−1) − 2jᵢ = 106 − 4F − 2jᵢ.

Hence F≤26. For F=26 every axis has jᵢ≤1; for F=25 it has jᵢ≤3. This also rules out a vertex on exactly one axis at F=26: its deficit alone would be three. A vertex on no axis cannot be blind to any axis at F=26.

## A gap in the strong-pair count at F=26

For the remainder of this section fix F=26. Let w count blind multiplicities. Counting incidences with the supports and with the blind sets gives

    Σ δ = 32,      Σ δ(k+w) = 52−4h,      Aδ = 2(δ+w−2),

where h is the number of strong pairs and A is the graph adjacency matrix. The last identity follows since the number of neighbours in one support is four there, zero on its blind set and two otherwise.

Let X consist of the vertices of multiplicity three. As multiplicity one is impossible, X is exactly the odd part of k. Every vertex has an even number of neighbours in X. If X is nonempty, summing binomial neighbour counts gives 7|X| ≤ Σ_v binom(deg_X(v),2) ≤ 2 binom(|X|,2), so |X|≥8. A point of X has w≥1 by the adjacency identity. Thus X nonempty forces 52−4h≥32, i.e. h≤5.

Now suppose h≥6. Let B be the b points of multiplicity two and Z the z points of multiplicity zero. All other points have multiplicity four. Then b+2z=16, and w is zero on Z. At every point of Z the adjacency identity gives deg_B+2deg_Z=2, so Z induces a matching plus t isolated points. There are exactly 2t edges from Z to B. On B we have w=deg_B+2deg_Z. If e is the number of edges of B, summing the weighted deficit gives

    13−h = b + e + 2t,    t ≡ z (mod 2).

If b=0 then t=e=0 and h=13. If b=2 then z=7, so t≥1; otherwise b≥4. Therefore **either h≤9 or h=13**. At 13 the strong graph is a perfect matching and the eight uncovered vertices induce four disjoint edges, with all other 91 vertices covered exactly four times. In particular every axis has ten red partners and fourteen blue partners: the other 25 axes contribute 3·14 incidences to its support, with just one strong partner.

## Inventory consequences

Put h=Σjᵢ/2. Use the [exact-37 price](../2027-01-01-ordinary-exact37-price-579/) for N=0 and the [single-centre price](../2027-01-01-ordinary-single-centre-price-590/) in general. The common correction after dropping nonnegative extra terms is 292(binom(F,2)−h)−18600F. At F=26 use h≤13; at F=25 use h≤37; below that the [degree-five bound](../2027-01-01-fano-five-neighbours-independent/) suffices. The minimum is −392496 and for F≤25 it is at least −388204. Thus

    2399T ≥ 1845815 − 392496 = 606·2399 − 475   (N=0),
    2399(T+13N) ≥ 1834825 − 392496 = 602·2399 − 1869.

Both rounded equalities require F=26. The first would require h≥12, hence h=13 by the gap above. The second would require h≥7, hence h in {7,8,9,13}. No attainability is asserted.

Run `python3 -IBu verify.py` with Python 3.10+ and a GNU C++17 compiler to regenerate the full remaining local cover and verify the arithmetic. No solver, precomputed candidate list or floating point decision is used.

