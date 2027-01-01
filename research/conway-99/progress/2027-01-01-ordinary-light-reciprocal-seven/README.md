# A fixed ordinary line has at most seven light partners

Zhang, Yongxian

In any rank-38 SRG(99,14,1,2), regardless of its palette, an ordinary 016 axis has at most **seven** other ordinary axes with which it shares a square and has absolute inner product two. Thus

    2(Be + Bn) ≤ 7D.

The other possibility for a pair on a square is an absolute product of four; this bound is not a bound on product-two pairs which have no common square. The already proved marked-site bound of four applies independently. We do not conclude that seven light partners occur or that this closes an entire entrance.

## Geometric input

Take the signed 16-site ordinary graph and its 83-site named exterior on a fixed line f. The [two-ended light-board construction](../2027-01-01-ordinary-light-reciprocal-eight/README.md) explains the 1,820 labelled hosts, 163 host orbits, 80 six-site signatures of another ordinary line, and the two reverse-host checks on its 26-site board. We use those same tests, now also inside the clique front. Both positive and negative signs and every internal 10-by-10 adjacency matrix are retained. The code reproduces the complete front from the original sixteen-site adjacency, not from a list of previous survivors.

For a fixed host let H be the eight exterior sites of height two, Y the 64 of height one, and B the eleven blind sites. The [ordinary exterior load theorem](../2026-12-31-ordinary-exterior-load-budget/README.md) gives H independent, each H-site has exactly six neighbors in Y and four in B, and

    deg_B(y) = 1 + deg_H(y),    deg_H(y) ≤ 3       (y in Y),
    deg_H(b) = 2 + deg_B(b),    deg_B(b) ≤ 3       (b in B).

Independence is a statement about the eight actual sites of this particular line, not eight independently chosen occurrences. At every row use the exact offset between the B- and H-counts: intersect the minimum/maximum possible H-count with the translated minimum/maximum B-count. Tight cardinalities force or forbid edges as in the two-ended proof. These tests are only necessary conditions.

## Exhausting eight partners

1. The proper-coloring clique front, with support and opposite-host checks at every prefix, produces 14,205 sets of eight distinct signatures. All 163 host orbits are visited, including orbits with no such sets. Every actual choice of eight partners would appear.
2. There are 3,353 distinct (host, single-signature) records occurring in this front. For each, check whether it admits ten signed exclusive sites with some genuine 26-site ordinary board and with the full two-ended adjacency propagation, including the exterior conditions above. In a singleton run the final cardinality propagation **is performed even though there is only one chosen support**. Freeze only those records that actually survive this necessary check. Discard an eight-tuple if it contains a failed singleton. Any eight-tuple realized in the full graph must pass every independent singleton test.
3. This leaves 399 complete labelled tuples. They have 68 orbits under *the stabilizer of their own host*, with 0 surviving simultaneous checks. Signs for each line are fixed consistently relative to f. The check considers all ten-site signed supports that pass the geometric front; previously established pair signs and actual edges and nonedges must agree on all 99 shared names. Only relabellings of the same f-mask class with identical previously chosen signs may be used inside this search. It never substitutes independently selected boards for a common graph.

For both singleton and joint orbit reduction, start from the sixteen actual automorphisms of the ordinary core. Keep only maps preserving the complete set of eight H-footprints of this host (all remaining f-masks and their multiplicities are then determined). Transport both the alternating square and its two opposed stations. If the map exchanges shores, exchange the order of the opposed stations as well, equivalently orient the root and partner together again. The verifier reconstructs each complete orbit and explicitly asserts that every image belongs to **that same input set** before using its least element as representative. Thus the singleton filters, including negative decisions, and the terminal orbits cover every front record without reliance on a symmetry of another host.

Run `python3 -IBu verify.py` with Python's standard library and a C++17 compiler. All host data, the front, and both strict checks are generated in a temporary directory. Any assignment ceiling raises an error rather than treating a timeout as a contradiction. The complete counts are in replay.txt.
