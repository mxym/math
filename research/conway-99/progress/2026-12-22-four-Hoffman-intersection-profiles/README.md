# Four Hoffman cocliques: fifteen excluded intersection profiles

Zhang, Yongxian

In a hypothetical Conway SRG(99,14,1,2), take four independent sets of size 22 whose six pairwise intersections have size one or eight. The 77 candidate intersection profiles (up to relabeling) that have nonnegative cell populations and pass the known triple constraint narrow to at most 62. This holds for **actual** 22-cocliques regardless of native class, rank, marking palette, or negative triangles, but assumes every one of the six intersections is one or eight. No existence is asserted for the other profiles. In particular, if all six intersections are eight, there are four new exclusions:

| Sizes of the four triple intersections (sorted) | Impossible four-way intersection sizes |
| --- | --- |
| 3,3,3,4 | 0,2 |
| 3,3,4,4 | 0 |
| 4,4,4,4 | 0 |

The remaining eleven exclusions cover mixed one/eight patterns; the verifier prints all fifteen with pair/triple masks numerically ordered (bits 0 to 3 denote the four sets).

## The incidence identities

Each vertex outside a 22-coclique has exactly four neighbors in it by equality in the Hoffman bound. The possible triple intersections are therefore first filtered by [the three pairwise-eight theorem](../2026-12-21-three-Hoffman-triple-intersection/README.md) where applicable, and otherwise lie in {0,1} because one of their pairs meets in a singleton. Möbius inversion gives the populations \(n_b\) of the sixteen exact membership masks \(b\).

Let a vertex of mask \(a\) have \(d_b\) neighbors of mask \(b\). An allowed profile totals 14, has \(d_b=0\) when \(a\cap b\ne\varnothing\), stays within available vertex counts, and sums to four over the masks containing each set absent from \(a\). Also its 14 neighbors induce a matching: for every neighbor the edge to the root has exactly one triangle cap. Hence the multiset of their masks can be paired with disjoint masks in each pair. This final condition uses only the existence of an actual matching, not any assignment to particular vertices.

Introduce a nonnegative multiplicity for every such profile. Its rows count the vertices in each cell, and balance edge estimates from the two ends. For distinct masks \(b,c\), summing \(d_b d_c\) over all root vertices counts \(2n_bn_c-e_{bc}\) common neighbors, with \(e_{bc}\) the number of edges crossing the cells; an edge has one common neighbor rather than two. For one mask \(b\), summing \(\binom{d_b}{2}\) counts \(n_b(n_b-1)-e_{bb}\), where the within-cell edge count is half the directed incidence from the vertices of that cell. A nonzero mask has no internal edges. Substituting one directed estimate for each edge count leaves a finite system with just the nonnegative profile multiplicities.

## Exact replay

Run `python3 verify.py` with `farkas.json` adjacent. It independently generates the 77 profiles up to permutation, reconstructs each allowed neighbor column in the fifteen certificates, and checks the signed row multipliers give a nonnegative coefficient at every column but a strictly negative right-hand side. Everything is verified using integer arithmetic and the Python standard library. The runner does not decide feasibility of the uncertified profiles.
