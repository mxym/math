# Trading the actual independent-13 bank against distinct clean square keys

Zhang, Yongxian

Let Y be any signed-unit positive-charge-one norm-25 field whose positive shore is independent and whose negative graph has three isolated edges and twelve isolated points (a=h=0). Denote by I(Y) the number of [actual independent 13-sets with an unmarked doubled root](https://github.com/mxym/math/commit/58b1b8a39cca4e90fee1c0d34a671b29f9e306c4) obtained from this field. Write B(Y) for the number of *different signed squares of this field* whose positive diagonal has an isolated negative common neighbor and a second negative common neighbor. A square with both negative gates isolated counts only once.

At every rank,
```
I(Y) + 2 B(Y) >= 7,
I(Y) + B(Y) >= 5 − [a common positive cap for all three negative edges].
```
In particular if just one independent 13-set is obtained, at least four different clean keys are obtained, unless all three negative edges have the same positive cap. If the unique covering positive itself caps zero, one, two or three negative edges, the respective lower bounds for B are 5,4,4,3. They are lower bounds from complete small templates, not assertions of existence at the bounds.

Sum the second inequality over all such Y. On the target no-018/no-026 fourth-branch faces the [triple-cap stock](https://github.com/mxym/math/commit/0c1e1d9b3e617df0d6089ca3913412fa1d491988) bounds the total correction by 13,860 *for the whole graph*, not per key or per field. The I receipts are disjoint actual unmarked 13-sets over all source fields. The B receipts are field/square incidences: the same physical square in two distinct fields is not declared two different physical squares. The trade is a population constraint, not a proof of nonexistence.

## Exact small board

A nonisolated negative sees exactly three of the seven positives. These six triples are different and each positive pair occurs at most twice by the SRG common-neighbor number two. The two triples on a physical negative edge meet in zero or one point: their intersection is precisely its positive cap if present. Think of each of the three negative edges as an unordered pair of triples on the seven labels. The positives which see at least one end of every negative edge are their threefold intersection of unions. All seven positives are isolated on the positive shore, so their number is exactly I by the 030 construction and its unmarked reconstruction theorem.

For each positive pair write d=0,1,2 for its multiplicity in the six triples, and O for the number of pairs with d=1. Since the six triples give 18 pair occurrences, O is even and the number of unused pairs is 12−O/2. The twelve clean negatives each choose a pair. On a pair with d=1 exactly one extra clean gate is possible, producing one square. On a pair with d=0, the first occurrence is free and a second occurrence produces one square. Therefore B>=O/2 (in fact B=O/2+number of wholly unused pairs). Always B>=2 in this matching-negative, independent-positive case: the old [bipyramid obstruction](../2026-12-27-true125-clean-negative-square/README.md) rules out O=0, and O=2 is impossible since the odd pairs form the symmetric difference of six triangle boundaries, with even degree at every positive site.

The attached checker does not classify any untested host graph as realizable. It canonicalizes the first unordered edge by the size (zero or one) of the intersection of its two triples; these are precisely the two possible S7 orbits since the triples have size three. The other two different unordered edges run over the full list. Reject repeated triples and any positive pair occurring over twice. For every retained board compute I, O and the largest number r of caps at one positive, and use max(2,O/2) as lower bound for B. Both inequalities hold. This covers all fields because the core restrictions used are necessary for every actual field.

There is also a separate transparent replay for I=1. The number of positive/edge misses is 3+j where j is the number of positive caps among the three edges: each zero-capped edge misses one positive and each positive-capped one misses two. A unique covering positive forces the six other positives each to miss one edge, so j=3 and the three missing pairs partition those six points. Fix the covering point 0 and the missing pairs (1,2),(3,4),(5,6). For each edge choose its cap among the other five positives, then split the other four in two unordered pairs: 15 possibilities. Of 15³ choices, 2,996 pass pair capacities; grouped by the number of edges capped *by the covering point*, the minima of O/2 are 5,4,4,3. Only 20 labeled cores attain three and all have the common cap 0.

Reproduce: `python -I verify.py` (standard library).