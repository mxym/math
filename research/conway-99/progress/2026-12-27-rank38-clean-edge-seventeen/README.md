# A clean physical edge carries at most seventeen 016s in rank 38

Zhang, Yongxian

Assume rank 38 and no genuine 026 or 125. On any physical graph edge select true unoriented 016s that use this edge. Call the selection clean if no pair in the selection has absolute ordinary product two with a nonunit acute difference. Then every clean selection through a fixed edge has size **at most 17**, rather than the one-ended local matching bound 20. A 17-element system passes the actual finite geometry tests below, so this argument alone does not give 16. The witness is a local relaxation, not a realized graph.

Let D be the whole physical 016 count, O the total opposite sites of all nonunit acute angular-two pairs of true 016s, and E_ord the positive-edge total across all U genuine 123s. Then
```
32D <= 11781 + (5/2) O <= 11781 + (5/2)(U+E_ord).
```
This is a new lower demand on O for D above 368, not a global contradiction on its own.

## Incidences and clean inner products

Orient each field positive at the endpoint p and negative at the endpoint a. Two clean fields have ordinary product in {0,2,4}. The possible absolute products and the unique site under no125 at angle one are as in [the fivefold wedge proof](https://github.com/mxym/math/commit/93463875b79298d868129f617f7344b31e65771f). That unique site cannot contain the common edge; the same applies to opposite orientations. A negative product -2 or -4 would make the two shared stations disagreements in the acute orientation. The former would be an unclean pair and the latter contradicts unit cost 024. If the two fields also use a common third tip x in N(a), they agree on p+,x+,a-, so they have product four by the same wedge proof. And they cannot share two such extra tips, since three common positives are impossible.

The edge has 12 available tips at a besides p and its mate in the seven-edge matching N(a). Each field specifies three of these tips, with no matched pair. Two triples intersect in at most one label. A given label occurs at most five times, and then its five triples use up all ten other labels except its mate. For 18 fields the total number of incidences is 54>4*12, so some label occurs five times. Fix it as 0, its mate as 1. On the other ten labels the five source-pairs and the five physical matched pairs are two perfect matchings with no common edge. Their alternating union consists of one 10-cycle or of a 4-cycle and a 6-cycle. These are the two explicitly labeled shapes in the checker.

## All eighteen-source triple systems

Among the 12 labels there are C(12,2)-6=60 usable pairs. Eighteen triples exhaust 54 pairs; the six unused pairs form a simple even-degree graph, since each label originally has ten partners and each containing triple uses two of them. This unused graph must therefore be a 6-cycle or two edge-disjoint triangles (possibly meeting at a vertex). All six-pair leaves avoiding pairs already used by the anchored five triples are enumerated. The checker reduces by actual permutations preserving both the original and anchor matchings, and checks the sum of orbit sizes. It then exactly covers the remaining pairs with admissible triples. Larger selections would contain an 18-subset.

## Testing against the real six-dimensional residue space

Use the original (not branch-selected) [rank-38 six-dimensional square-determinant F7 residue model](../2026-12-21-rank38-ten-anchor-spectrum/README.md). Neutral 016s reduce to vectors of norm 2, with scalar products equal to the ordinary ones modulo seven. The five anchors share a third tip pairwise and their Gram matrix is G=-2I+4J of determinant 288=1 mod 7. Hence they span a nondegenerate five-space and the remaining line has square determinant. We may use a unit basis of this line. Another source is represented uniquely by (l,z) where l comprises its five products with the anchors and z is its orthogonal coordinate. All entries of l lie in {0,2,4}, and
```
G^-1=3I+4J,
3 sum l_i^2 + 4 (sum l_i)^2 + z^2 = 2 mod 7.
```
There are 189 such presentations before testing its triple. Whenever two triples meet, assign product 4; when they do not meet, allow all of 0,2,4, not just zero. **Identical residue vectors on disjoint triples are allowed.** Enumerate assignments to the other thirteen triples by exact 7-arithmetic, arc-consistency and exhaustive splitting of remaining domains. No non-combinatorial solver or coordinate relaxation is used in the rejection.

| frozen anchor | labeled six-pair leaves | leaf orbits | geometry boards in these orbits | residue assignments |
|---|---:|---:|---:|---:|
| 10-cycle |10560|1095|7378|0|
| 4+6 |10551|502|3636|0|

`node verify.js` also checks an explicit 17-system in the weaker one-ended model. Its 17 fields give 16 pairs of identical original residues; this witness does not prove that *every* 17-set pays that amount.

## Paying for unclean pairs

At each graph edge remove at most one endpoint of each offending pair until the remainder is clean. An offending pair with k disagreements after acute orientation has 2+k agreements; k=1 or 2 by the three-positive/three-negative cap. A shared physical edge is entirely between two agreements or between two disagreements: the fields have opposite signs across an internal edge, so agreement status is the same at its two endpoints. For k=1 the agreement part has at most two cross-shore edges and the disagreement part has none. For k=2 it has at most the four edges of K2,2, and the two disagreements add at most one edge. Therefore at most 2 or 5 graph-edge deletions are charged to each pair, respectively, both at most 5k/2. There are 693 physical edges; each 016 carries 32 of them. Summing the clean cap and the deleted incidences proves the first inequality; the [ordinary 123 payment](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80) proves the second.