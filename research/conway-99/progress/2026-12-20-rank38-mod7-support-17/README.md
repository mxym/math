# Modulo-seven support 16 and 17, and the short two-projection principle

Zhang, Yongxian.

Let A be the adjacency matrix of any hypothetical SRG(99,14,1,2), J the all-ones matrix, Q=27I−9A+J. Consider a nonzero word f in the image of Q over F7. The weight is the number of nonzero residues, not an integral squared norm. The residue histogram lists the multiplicities of 1,2,…,6; histograms are identified only up to multiplying by a nonzero scalar.

## The finite certificates (no rank assumption)

| Weight | Histograms modulo scaling satisfying sum and sum of squares | Survive elementary local gates | Eliminated by exact integer moments | Not ruled out |
|---|---:|---:|---:|---|
| 16 | 70 | 43 | 41 | (0,6,2,2,6,0); (1,3,4,4,3,1) |
| 17 | 90 | 66 | 63 | (0,1,4,6,4,2); (1,1,5,7,1,2); (2,2,3,4,4,2) |

The elementary gates and the columns of the two-step colored neighbor equations are exactly [the support-through-15 packet](https://github.com/mxym/math/commit/d7450fe19233e54159c320d515c654b435a03fe5). Every discarded moment case has a separate integer vector w with w·column≥0 and w·target<0. Run `python3 replay.py` next to `certificates.json` (Python standard library only). The lists are necessary conditions, not witnesses.

## Short lifting at rank 38

Write L₊ and L₋ for the +3 and −4 eigenspaces intersected with Z_(7)^99, and use bars for reduction inside F7^99. Both rational projections on the sum-zero subspace have denominator 7: P₋=(3I−A+J/9)/7 and P₊=(A+4I−2J/11)/7. The constant projection J/99 is integral at seven, so 7P₊ and −7P₋ have identical reduction. As 7P₋=Q/9, their common image modulo seven is im Q. It is contained in both reduced eigenspaces. Conversely, if v₊∈L₊ and v₋∈L₋ have equal reductions, then z=(v₋−v₊)/7 is integral at seven, and 7P₋z=v₋. Thus im Q is exactly the intersection of the two reduced eigenspaces.

Suppose an ordinary integer lift u of f has exact sum zero. Its projections k=(A+4I)u/7 and h=u−k are ordinary integral, since Af=3f modulo seven. They are orthogonal, have sum zero and have eigenvalues +3 and −4 respectively. Each reduction is in im Q: h lies on the minus side but its reduction also equals f−k̄ on the plus side; the argument for k is symmetric. If 0<||u||²≤28, every nonzero part remains nonzero modulo seven (49>28), so has squared norm at least 14 by the previous Hamming bound. If both parts are nonzero, both then have norm 14, and h is a primitive neutral −4 field, forbidden by the existing rank-38 C014=0 theorem (linked in the preceding packet). Consequently in rank 38 any such lift of squared norm at most 28 is already a single rational eigenfield.

Multiply the first weight-16 histogram by 4 and take centered representatives. The resulting u has six +1, two +2, six −1, two −2, all other entries zero; sum zero and squared norm 28. If Au=3u, the two +2 sites when nonadjacent both require all six +1 neighbors, contrary to μ=2; when adjacent each requires at least four of the six +1 sites, so they share at least two, contrary to λ=1. If Au=−4u, each of the two +2 sites requires at least eight total units of negative neighbor weight. Their negative-neighbor sets, drawn from ten total negative units, therefore overlap in at least six units. A pair has at most two common neighbors, each of magnitude at most two. Both alternatives fail.

**Conclusion in rank 38:** a weight-16 word, if any, has the sole remaining residue histogram (1,3,4,4,3,1) up to scalar. This does not say that this histogram occurs, that weight 14 cannot occur, or that rank 38 is impossible.
