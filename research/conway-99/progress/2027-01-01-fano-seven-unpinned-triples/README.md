# Seven pairwise-two Fanos force three physically unpinned positive triples

Zhang, Yongxian

Select **any seven** distinct Fano axes in a station-rank-38 SRG(99,14,1,2) whose pairwise absolute signed products all equal two. At least three of the 35 triples have positive product of their three signed Gram entries but **no site common to their three supports**. In three of the four admissible seven-axis sign types there is a base pair shared by two such triples. In the fourth type, if no base pair repeats, there are only 48 possible signed records of sites of multiplicity three or four, forming eleven orbits. This is a necessary condition, neither an exclusion nor a construction of seven axes. It has no palette exclusions and does not require the seven axes to extend to eight. All mentions of triangle refer to a triple of axes, not a triangle of the SRG.

## Complete sign space

Use the six-dimensional mod-seven orthogonal space of square determinant from the [two-angle cap-eight proof](../2026-12-31-fano-two-clique-cap-eight/README.md). The Gram diagonal is zero modulo seven (real costs are 14) and the off-diagonal entries are ±2. Fix orientations to make the first row positive. The remaining 15 arbitrary signs give 32,768 labelled choices. Generate each permutation orbit by adjacent transpositions, renormalizing the first row after each transposition. This gives 54 disjoint orbits. Rank may not exceed six. At rank exactly six a nonsingular principal six-minor uses a basis of the whole space and must have square determinant. The relaxed rank test retains the following four orbits, each of rank six. Bits of the displayed mask are indexed by pairs of labels 1 through 6 in increasing lexicographic order starting at bit zero, with bit one denoting a negative entry.

|Mask|Labelled multiplicity|Positive triples|Does a base pair necessarily repeat?|
|---:|---:|---:|:---|
|1|21|30|Yes|
|659|1260|20|Yes|
|1781|1260|15|Not proved by this test|
|5871|21|5|Yes|

## Which triples could be pinned?

An absolute-two pair shares the two oppositely signed endpoints of a physical edge. At a site, a sign record of any subset of these axes must agree with every mutual product. Each site has at most four selected axes by the [five-at-one exclusion](../2027-01-01-fano-five-at-one-no-ten/README.md). Generate both coherent orientations of each triple or four-set. Chosen site records cannot share three labels: that would put three Fanos on one common edge, contrary to the [two-per-edge theorem](../2027-01-01-fano-coedge-at-most-two/README.md). Nor can two distinct records share the same oriented slot of a pair. A triple is physically pinned exactly if its labels belong to a selected record. These are only necessary constraints; enumeration need not establish a physical graph.

For each of the four sign orbits, exempt any two positive triples and require every other positive triple to occur in a selected record. Exhaustive finite branching returns no selection in all cases. Next, to require that no base pair repeats among unpinned triples, for every two positive triples sharing two labels require some selected record to contain at least one of them. In three sign orbits this is impossible. In the exceptional orbit 1781 exactly 48 record selections remain; each has one quadruple site. They have respectively 6, 7, or 8 triple sites, in 20, 20, and 8 selections, hence respectively 5, 4, or 3 unpinned triples. All signed permutations preserving the seven-axis Gram have ten orbits of size four and one orbit of size eight on these selections. The pair slots not yet used and the seven members of each signed shore then specify all remaining support rows up to relabelling sites.

The cover test branches on the first chosen record in the outstanding requirement with the fewest eligible records; preceding candidates are forbidden in that branch. In exhaustive mode it also enumerates compatible additions after every requirement is met. It therefore neither assumes that a compatible packing is maximal nor misses contained ones.

Run `python3 -IB verify.py` in this directory. No optimizer, external proof files or network are needed. For the stronger simultaneous conclusions limited to **eight** axes see [the octad pencil](../2027-01-01-fano-eight-unpinned-positive-pencil/README.md).
