# Three physical 020 legs exclude the balanced width-21 t=4 middle layer

Zhang, Yongxian

Take the seven-family rank-38 face and three-signature midpoint notation from [the original three-pair table](https://github.com/mxym/math/commit/20c0b307a14f5d1b0bba084a0d6941f35a50c14f) and [the width-22 half-field proof](https://github.com/mxym/math/commit/1e2129e2099bbacbb4aa3a357d3d76c440acc454).

For (5,5,5,6,6,5,5,5), three opposite-bin blocks have five sites on either shore and the remaining one has six on either shore. If t=4, each of the three small blocks has 4×5−t=16 internal edges. For these blocks i,j,k the three real fields s_i−s_j, s_i−s_k, s_j−s_k are neutral genuine norm-20 legs. For instance the first two intersect in precisely block i and have scalar product ten. By the [final-seven product-ten common-ten-set theorem](../2026-12-23-last-seven-020-A2-no-density16.md), that very block has at most fifteen internal edges, contradiction. That prior result only needs this physical norm-20 triangle and the seven-family face; no restriction that the fourth block should have size ten occurs in it. Width-21 t=4 for the **different** population (4,6,6,5,6,5,5,5) is not being excluded.

Thus three sign pairs at this population now require t=5,6,7. These are necessary values, not actual completions. No new full rank or existence claim follows.

Run `python3 -I -B verify.py` for the four opposite-bin sizes, their densities, and the named real Gram calculation.
