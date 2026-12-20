# Every negative component meets both positives, and there are at most three

Zhang, Yongxian

Assume a hypothetical Conway graph has no signed-unit 026. Let b be any 337 with positives p,q and negative set N of size 35. Then the graph induced on N has **at most three components**. In every component one can choose two different sites, one adjacent to p and the other to q. Moreover a site meeting both positive roots can never be a component's unique contact with either one. These assertions include the case in which there are no triangles on N.

## Both contacts

Every negative site has negative degree 2+η, where η is the number of its positive neighbors. The [unit transfers](../2026-12-20-unit-26-37-transport.md) imply that p and q have two negative common neighbors, and the 17 negative sites missing both form a disjoint union of paths by the [two-deck theorem](../2026-12-20-337-short-paths.md).

Suppose an entire negative component S misses q. Each site of S has two common neighbors with q; neither can be negative (such a negative would be in the same component and would not miss q). The positives are nonadjacent, so both common neighbors belong to the set of four zeros neighboring q. Two distinct sites of S cannot choose the same pair, since those two zeros already have q as a common neighbor. Thus |S|≤6.

At sizes three, four and five the negative-edge bounds are respectively three, four and five: five edges on four sites would make two triangles on one edge; see [the five-site bound](DENSITY.md) for the last size. Components of fewer than three sites are impossible by minimum degree two. A component of any of these sizes must consequently be a cycle, and its negative degrees are all two, so all its sites miss **both** positives; there is no such cycle. This reasoning gives |S|≥6 in every component, regardless of which root it meets.

For |S|=6 the edge count is six or seven. Six again gives a forbidden cycle. Seven, in the absence of 026, gives the [two theta graphs](SIX.md), with two degree-three poles. Both poles must meet p. For path lengths 2,2,3, the two poles already have both short-path interior sites as common neighbors, with no room for p. For lengths 1,3,3, either pole has two distinct opposite sites across the two four-cycles. Each of the two corresponding pairs already has two internal common neighbors. The two opposite sites must therefore both choose, at the q-root, the unique two-subset disjoint from that pole's pair on four zeros. Pair repetition has just been excluded. Thus S cannot miss q, and by symmetry cannot miss p.

If the only site of S adjacent to p is x, suppose x also meets q. It then has four negative neighbors y in S, none adjacent to p. The common neighbor of x and p is a zero z₀, since by assumption no other negative in S sees p. Each y has x as one of its two common neighbors with p. The other, z_y, is a zero since any such negative would again lie in S. None of the z_y can be z₀, or xz₀ would have both p and y as common neighbors. The four z_y are distinct, or x and a repeated zero would have p and two distinct y as common neighbors. But there are only three choices among the four zero neighbors of p other than z₀. This proves the stronger unique-contact assertion and enables different contact sites in each component.

## Counting the components

There are 45 negative edges, by summing the negative degrees (twenty incidences to the positives). If there were k≥4 components, their sizes would all lie between 6 and 17. From the [integer contact moments](DENSITY.md) and the [seven-site theorem](README.md), upper bounds in this range are as follows.

|r|6|7|8|9|10|11|12|13|14|15|16|17|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|e(S) at most|7|8|10|11|13|14|16|17|18|20|21|22|

In particular 2e(S)≤3r−4. Summing over the k components gives 90≤105−4k≤89, a contradiction. Nothing here requires a negative triangle, a six-point tight set or a prescribed number of components to exist.
