# Fano contacts through a root: no K₂,₄, no K₃,₃, and at most 5F four-pairs globally

Zhang, Yongxian

At station 7-rank 38 select any F distinct genuine Fano axes. Join pairs of absolute product four. For any **one fixed station** p the induced graph on the selected axes containing p contains neither K₂,₄ nor K₃,₃, even as non-induced subgraphs. This is a rooted theorem: it does not exclude these subgraphs on arbitrary axes. As consequences:

* At most five axes contain any given physical graph edge. In case of five, their four-contact graph is a pentagon.
* On t axes through one station, t=0,…,7, the respective four-pair upper bounds are 0,0,1,2,4,6,8,10.
* For the entire selection, **m₄≤5F**. This is an average-degree restriction, not a maximum-degree bound. It applies on every palette.

## Two local colors

Use the [triangle-free theorem for four-contacts](../2026-12-31-fano-four-contact-triangle-free/) and the [triangle-free theorem for two-contacts on a common edge](../2026-12-24-fano-edge-triangle-excluded/). As in the [root representation](../2026-12-31-fano-station-seven-cap/), orient axes passing through p to be positive at p. Their mutual products are positive: at product one in absolute value there is a single common site, and at two or four the intersection is an aligned edge or square. For each such axis let its tips be the four negative neighbors of p in its support. Two tip sets intersect in zero, one or two stations according as the product is one, two or four. Indeed a common tip gives a common edge, and in the square case both negative vertices are tips.

On a common physical edge every pair has product two or four. Neither color has a triangle. Six vertices are impossible: at one vertex three edges would have the same color, forcing the other triangle. At five each color has degree exactly two everywhere by the same argument, proving the first assertion.

## Two forbidden rooted patterns

If a K₂,₄ occurred, write f,g for the first two vertices and h₁,…,h₄ for the others. Within each part there is no four-contact, by triangle-freeness. Each tip of f can belong to at most two of the h's: three would give three product-two pairs on the common physical edge from p to this tip. The four h's give eight tip incidences on f, so every one of its four tips belongs to two. These are four distinct pairs of h's: a pair cannot share two tips because it is not a four-contact. The same holds for g. Among the six pairs of h's the two lists overlap in at least two. Each overlap represents the **same physical tip**, since a pair shares at most one. This gives f,g two common tips, a contradiction.

For a K₃,₃ again neither part contains a four-contact. Take a vertex on the left. Its four tips have a total of six incidences with the three axes on the right, each tip contributing at most two. At least two tips must therefore be shared by pairs on the right. Across the three left vertices this counts at least six occurrences. Each of the three pairs on the right has at most one common tip and that tip can be used by at most two of the left vertices, by the common-edge triangle prohibition. Equality is forced, and each right pair has product two. Interchange the parts to obtain the same conclusion on the left.

The Gram on these six axes has diagonal 14, within-part products 2 and cross products 4. It has four eigenvalues 12 and the last two are 30 and 6 (the constant-on-parts block has diagonal 18 and off-diagonal 12). Its determinant is 3 modulo seven. This nonsquare nonzero determinant cannot occur in the [six-dimensional square-discriminant residue space](../2026-12-20-rank38-337-seven-common-pair.md): an invertible Gram would have to represent a basis.

## From one station to all pairs

The seven-per-station theorem bounds t by seven. Through five vertices the stated edge bounds are Mantel's. At six, nine edges would force the just excluded balanced K₃,₃ by equality in Mantel's theorem. At seven, a triangle-free graph with at least eleven edges would contain K₂,₄. Indeed if not bipartite, take a shortest odd cycle. A seven-cycle allows no chords and a five-cycle allows at most two neighbors on it from either of the two outside vertices, giving at most 5+4+1=10 edges. In the bipartite case the parts must be three and four, with at most one edge missing. Two vertices on the smaller side have all four common neighbors, also impossible.

Thus the number of four-pairs rooted at p is at most 10t/7. On summing over all stations each axis occurs fourteen times and each four-pair exactly four times. Therefore 4m₄≤20F as claimed. Combine with the unrooted Mantel bound when that is sharper.

**Replay:** `python3 -IB verify.py` checks the finite colorings and determinant and independently verifies the dense seven-vertex assertion by fixing a maximum-degree vertex, naming its neighbors first and trying every remaining allowed edge set. The incidence arguments do not presume graph automorphisms.
