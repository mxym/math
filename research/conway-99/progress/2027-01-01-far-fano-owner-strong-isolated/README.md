# A Fano carrying a far ordinary ticket has no strong Fano neighbour

Zhang, Yongxian

**Theorem.** In a hypothetical rank-38 SRG(99,14,1,2), suppose that a Fano axis w is the Fano companion of an ordinary 016 far light pair. Then for every other Fano axis v, its absolute product with w is **not four**. No palette assumption and no far ticket at the other end are needed. This does not exclude isolated far tickets or exclude all strong contacts.

Consequently the whole strong-contact graph is supported on the F−Bn unmarked Fanos: the [one-ticket theorem](../2027-01-01-one-far-ticket-per-fano-667/) identifies the number of marked Fanos with Bn. If Δ is the maximum strong degree, then 2h ≤ Δ(F−Bn); more generally Bn is at most the number of isolated vertices, and a strong matching of size ν requires Bn ≤ F−2ν. These are not lower bounds on the total number of Fanos. The proof does not assume the prior two-ticket incompatibility or its price.

## Fixed ticket and twelve missing codegrees

Use the raw degree-14 Fano host on its 14 support sites and 70 bright sites. The other 15 sites are mutually independent, see no Fano support, and each bright site meets three of them. Each bright site occupies one of 49 slots indexed by its unique neighbour on each Fano shore. Read the source identities and replay of the 128 marked physical charts in the [one-ended signed input](../2027-01-01-strong-fano-far-single-signatures/); the present proof uses only that upstream **generator**, not the signed result. The program audits the raw 512 front against the published ticket enumerator and regenerates the exact 128 partial 84-by-84 matrices, each with two marked ordinary fields x,y. For each matrix it verifies a supplied concrete permutation preserving the slot coordinates up to an incidence automorphism, both signed fields up to exchange, and every mandatory or possible edge. This partitions the 128 into 16 actual classes of eight. The 17 member swaps used below are separately verified automorphisms of each partial chart preserving the fields. None is assumed to be an automorphism of an unknown completion: relabelling the whole completion suffices.

Let K consist of the Fano support and the union of the bright sites in the two ordinary supports. There are 14+20=34 sites, and every edge on K is decided (checked). For an outside site u enumerate its mask M of neighbours in K. There are 50 named bright ports: their mandatory and possible neighbours on K are read from the 84-site chart. The remaining 15 blind sites are, for now, one completely exchangeable port with no Fano neighbours. At any of these exterior sites the number of neighbours on the plus shore and on the minus shore of each ordinary agrees and is at most two; **all** those shores lie in K. For i in K the number of its K-neighbours in M is ≤2−[i in M]. A pair i,j in M cannot already have 2−Aij guaranteed common neighbours **other than u** in the 84-site chart. This last exclusion explicitly subtracts u itself when it is one of the named 50 bright sites. Recursively branching on inclusion/exclusion enumerates the entire necessary set of masks; nothing is inferred from their feasibility.

For each named pair i,j still owing one common neighbour outside K, look whether *any* port's legal mask contains both. If none does, the class is impossible. Twelve classes fail without a solver, an LP, a multiplicity estimate or any second Fano. The zero-based representative numbers surviving are 0,3,12,15. Examples of deficient pairs in the fixed 84-site names are (0,45) for classes 1,2,13,14 and (0,43) for classes 4 to 11. Every cited pair owes precisely one extra common neighbour, as independently checked against the literal matrix by the verifier. These are labels of real sites, not a statement that the other four hosts are feasible.

## Mark a second Fano and extend actual adjacency

Orient w,v to have product +4. By the [no-cheap-edge theorem](../2026-12-31-fano-four-no-cheap-edge/), this is one of the [34 heavy charts](../2026-12-31-fano-monochromatic-four-cap-six/) on the 24 sites U of their union. Try each chart with both root roles and each of the 168 coordinate identifications on w. Shared or private roots are mapped to their physically required w-root, bright slot or blind set. For each of the eight private v-bright roots, try both copies if its slot has two, subject to injectivity and **every** decided entry on U. The two private roots blind to w, one per sign, may be placed at 84,85. The five common blind sites of the pair (the [heavy-pair intersection count](../2026-12-31-fano-four-clique-cap-four/)) may independently be named 86,...,90; the remaining eight w-blind sites are v-bright. No ticket uses any of the w-blind sites. On each unused 84-site vertex check the possibility of seeing zero of both v-shores or one of each. Only literal identical signed placements within a fixed (ticket, chart, role), or copies equivalent by a verified identical-slot transposition, are merged. The front generates 21,302 distinct rows including all sixteen hosts; the four warranted hosts have respectively 1,256, 1,294, 1,294, 1,322 configurations.

For each placement maintain symmetric mandatory and optional adjacency of **all 99 sites**. Enforce degree 14 and the exact pair codegree (one on an edge, two on a nonedge). On each of the two ordinary fields, support sites see four of the opposite shore and none of their own; exterior sites see equal numbers ≤2. On v use the same support conditions and height ≤1 outside. The fifteen v-blinds are independent, each v-bright sees exactly three actual v-blinds, and none of the v-blinds sees its support. The zero/bright colours are propagated jointly with actual edges; if Z is the current set of certified v-blinds and B that of certified v-brights, a v-bright sees between max(0,3−(15−|Z|)) and 3 vertices of Z. Among the sites outside the v-support and B it sees **at least 3 and at most 3+(70−|B|)**. The latter bound uses the number of still unrecognised *bright*, not blind, sites. Two distinct sites on either shore of v already have both common neighbours on its other shore, by the Fano incidence graph. No rank filter or guessed unlabelled edge is used in this extension.

All branch decisions are binary, either both adjacency values or both blind/bright statuses when not yet decided. A node/depth limit, or no chosen splitting variable, returns **unknown**, never an exclusion. A first pass of 120 nodes leaves 16+6+12+19=53 actual rows out of 5,166. For every remaining row regenerate all placements of the prescribed *induced* U chart compatible with the existing marks. Distinct placements giving the same set of induced edges on the same support U are the same physical condition, since U is the union of the two fixed signed supports. The final pass excludes every compatible placement, all 53 rows returning zero possibilities. Reversing the edge and colour branch order also closes all 53; if any unproved row remains, the verifier aborts. Previously discarded rows are not proved by a claim that one favourable chart embedding suffices.

## Replay

Use Python 3.10+ and a C++17 compiler with unsigned 128-bit integers. No Python packages or SAT/LP solver are needed. Run:

    sha256sum -c SEALED.sha256
    python3 -IBu verify.py --single ../2027-01-01-strong-fano-far-single-signatures

The upstream path need only contain its published front tables/generators; it is not a previous run directory. Use --ticket-only for the 12 missing common-neighbour witnesses, --reverse for opposite final branch order, and --workdir EMPTY to retain all intermediate raw rows and per-row ledgers. The verifier checks all 128 physical coordinate maps, all 34 chart matrices and all 168 coordinate maps before proceeding. The 12 missing-codegree observations alone do **not** require v. The clean structural conclusion for every strong contact uses the final four hosts.

## Joint lower bounds and their equality budgets

For the full rank-38 counts, write T,N for the numbers of unoriented genuine 026,018 lines. Let t=F−Bn. The [one-ticket inequality](../2027-01-01-one-far-ticket-per-fano-667/) gives
~~~
2399(T+13N) ≥ 1976524 + 292(C(F,2)+2F−h+t) − 18600F + 964N.
~~~
This uses the same far-pair term as the [two-ended consequence](../2027-01-01-strong-fano-far-pair/), not a second copy. The stronger physical result in this note yields:

| Range | Base before 964N | T+13N at least | Slack at threshold |
|---|---:|---:|---:|
| F≤26 | 1603884 | 669 | 1047 |
| F≤25 | 1611096 | 672 | 1032 |
| F≤24 | 1621228 | 676 | 496 |

At [F=26](../2027-01-01-fano-four-at-a-point-26-total/) the strong edges form a matching with [at least three edges](../2027-01-01-f26-deficit-matching-three/). Thus t≥2h and t−h≥3. In particular a value of 669 requires F=26 and h≤6, and if N=1 it requires h=3 and t=6. At [F=25](../2027-01-01-f25-strong-pairs-28/) we have h≤28, and [maximum degree three](../2027-01-01-fano-strong-degree-three/) gives t≥ceil(2h/3), so h−t≤9. If F≤25 and T+13N=672, then F=25 and h≥18; N=1 additionally requires h≥27. Below 25, use h≤floor(3F/2) to get h−t≤floor(F/2). The last row cannot attain 676 with N positive. These bounds do not exclude the 26-axis layer or the rank. Run `python3 -IB prices.py` to check the arithmetic.
