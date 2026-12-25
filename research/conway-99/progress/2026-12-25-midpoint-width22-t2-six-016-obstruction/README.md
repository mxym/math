# Six physical half-fields exclude the entire width-22, t=2 three-signature layer

Zhang, Yongxian

On the rank-38 face with exactly the seven genuine families 016,020,121,125,127,226,337, a fixed positive pair and an exact midpoint of width 22 cannot have three antipodal 337 pairs with t=2. This removes the **whole** t=2 layer of the [published three-signature table](https://github.com/mxym/math/commit/20c0b307a14f5d1b0bba084a0d6941f35a50c14f). Width 22 with three signings still has t=3,4,5 as necessary parameter possibilities, not constructions. The other widths are unchanged.

### A rank-free four-point obstruction

There cannot be four real potentials T_i such that each difference F_ij=T_i−T_j is an integral neutral −4 field of squared norm 16. Indeed all norm-16 fields are genuine: at a coordinate of absolute value at least two the signed station shift would create a charge-one field of cost at most 16+23−28=11, below its known minimum 21. A genuine 016 has the unique surviving C8 shore matrix: see the [C8 matrix and citations for exclusion of the other four decks](../2026-12-23-four-color-one-mistake-016-337.md), all rank-free. This matrix has exactly **one** unordered partition into two matched cubes. The [matrix classification and matched-partitions proof](../../unpublished-neighbor-sieve/shared-norm-18/n16-matched-partitions.md) is also checked directly here for C8.

For a given **oriented** norm-16 f, a second one of inner product +8 must use one of the two cubes of that partition as the common signed half, by the [unconditional dot-eight theorem](../2026-12-20-dot-eight-cube/README.md). After choosing the common half, the common shadow and the original two cubes have fixed orientations; there is at most one choice of the third cube, by [no four mutually matched cubes](../2026-12-20-no-four-matched-cubes/README.md). The new field is uniquely the signed common half minus the third oriented cube. Thus f has at most **two** actual oriented partners of inner product +8. This is not a direction-specific assumption, a restriction to raw nonunit fields or an inventory per vertex.

On the other hand, the three differences from T_0 have Gram matrix 8(I+J), by polarization, and hence are independent. For f=F_01 the four different fields F_02,F_03,F_21,F_31 have inner product +8. Contradiction. This also shows that among unoriented physical 016 lines, the absolute-product-eight edges decompose into isolated triangles: an edge f,g (orient to +8) completes with f−g; no line on that triangle can have another neighbor.

### Constructing all six fields from the actual three signings

Write A for the adjacency matrix and D=3I−A, so D²=7D+2J. Use the eight disjoint **actual** sign classes of the preceding table. At width 22 their sizes are (5,6,6,5,6,5,5,6) in lexicographic sign order. Pair each five-element class with its bitwise opposite six-element class: X_i denotes the resulting 11 sites, x_i its indicator, and s_i is +1 on its five-site side, −1 on the other, zero elsewhere. These four s_i have equal mass −1. Every s_i−s_j is, up to sign, a genuine −4 eigenfield: the original three signing fields are three independent rows of the normalized four-block Hadamard sign table; their half sums/differences give exactly the six s_i−s_j. Within each block the number of edges is e=20−t. The sum of the local same-parity degrees r in each five-site class is t and in each six-site class t+4, by balance. Between any distinct blocks the total number of edges is c=t+(t+4)=2t+4: there are no cross-parity edges except within the paired block.

Set T_i=(Dx_i+s_i)/2; individual potentials need not be integral. Each F_ij is integral because x_i−x_j equals s_i−s_j modulo two and D(s_i−s_j)=7(s_i−s_j). It has mass zero and lies in the −4 eigenspace: x_i−x_j has zero sum and D²(x_i−x_j)=7D(x_i−x_j). Write x=x_i−x_j and s=s_i−s_j. By disjoint support, x²=s²=22 and x·s=−2. The actual edge counts give
~~~
x^T D x = 66−4e+2c = 8t−6,
||Dx+s||² = 7(8t−6) + 14(−2) + 22 = 56t−48.
~~~
Thus **all six** differences simultaneously have squared norm 14t−12. At t=2 this is 16, a contradiction to the rank-free four-point obstruction. At t=3,4,5 the squared norms are 30,44,58, not 16: this proof does not eliminate these layers. The opposite half-fields (Dx−s)/2 have norms larger by 14. No 22-histogram SAT test, numerical relaxation, or assumption about a surviving 32-site arrangement is used.

Run `python3 -I -B verify.py`. The standard-library checker verifies every integer norm and charge in the prior table, the signed Gram obstruction, and the unique matched partition on the canonical 016 support. It imports the cited earlier geometric theorems rather than rerunning their prior large exhaustive proofs.
