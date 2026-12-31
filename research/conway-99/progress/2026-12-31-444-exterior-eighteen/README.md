# At most eighteen exterior 024 lines per true 444

Zhang, Yongxian

For **any** true 444 in an SRG(99,14,1,2), its 55-site complement supports at most **18** unoriented integral fields of norm squared 24. Equivalently the number of long co-positive 127 pairs attached to it is at most 18 by the [127 inverse](../2026-12-31-444-exterior-short-lattice/README.md). This is an upper bound with no rank or palette assumption, not a construction at 18 or an exclusion of the graph.

Suppose there are nineteen lines; the [eight-contact bound](../2026-12-31-444-exterior-eight-contacts/README.md) allows no larger number. Let t be the number of negative tetrahedra, and p the number of unordered pairs of intersecting tetrahedra. A negative triangle is counted precisely once as one of the four faces of a tetrahedron. The [nineteen-line theorem](../2026-12-31-444-exterior-nineteen-tetra/README.md) proves that no three tetrahedra are vertex-disjoint: three disjoint ones would allow at most 102 eight-contact edges, versus the required 104. The graph joining disjoint tetrahedra is therefore triangle-free; Mantel's bound gives
~~~
 p ≥ binom(t,2)−t²/4 = t(t−2)/4.
~~~

Use the same exact signed-triple price as in the nineteen-line theorem. Its real one- and two-degree projection operators, anchor accounting, and exact integer weights are unchanged; the verifier reproduces the proof from its integral weight file. Besides the prior lower bound L=17588334779169897419/1152000000000000000>15, that proof retains a nonnegative remainder r(s) at each unordered signed triple record s: subtract the least remaining triple coefficient from every triple coefficient. (The analogous nonnegative pair remainders may simply be discarded.) Thus
~~~
 4t ≥ L + Σ_{actual unordered triples} r(s) .
~~~
For every intersecting pair of tetrahedra, look at the triples on its seven vertices **not** contained in either tetrahedron. There are 35−4−4=27. Their signed records are determined by the four [cross-product arrays](../2026-12-31-444-exterior-double-tetra/README.md). The verifier sums the 27 rational remainders in each array. In array order the results are
~~~
 569669924801838781 / 324000000000000000,
 512626185389291143 / 108000000000000000,
 10032134353112880241 / 2592000000000000000,
 5931124869998551097 / 1728000000000000000.
~~~
Each is strictly greater than 7/4.

**These charges never reuse a triple.** If A,B are meeting tetrahedra and C is a third tetrahedron, C meets A∪B in at most one vertex: two distinct intersections would form the [forbidden three-distinct-intersection triangle](../2026-12-31-444-exterior-no-berge-triangle/README.md), since distinct tetrahedra already meet in at most a single vertex. If two charged pairs have no tetrahedron in common, their seven-vertex unions consequently meet in at most two vertices. If the pairs are A,B and A,C, the two unions can share only A: an additional point of B∩C outside A, together with C∩A, would give C two points of A∪B. Triples entirely in A were discarded. This works also when three tetrahedra meet at the same one vertex.

It follows that 4t>15+7p/4, hence 7t²−78t+240<0. This real quadratic is everywhere positive (discriminant −636). Nineteen is impossible. Run `python3 -IB verify.py`; all coefficients and all 4×27 remainder sums use exact fractions and Python's standard library.
