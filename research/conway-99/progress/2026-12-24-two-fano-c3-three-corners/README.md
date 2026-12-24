# No three occupied corners on three cubic components

Zhang, Yongxian

In a hypothetical Conway graph with two eligible Fanos and three cubic components on the blank sites, the number $j$ of occupied corners is at most two. Therefore $M\le8+j\le10$ for the total number of eligible Hoffman cocliques, including the four endpoints. This strengthens the [four-occupied-corner exclusion](https://github.com/mxym/math/commit/dc97ca12fbab916e9ce6fbae1d0970ec454bc03a) and again needs no rank or marker restriction.

Suppose three chosen corners are occupied, irrespective of the status of the fourth. Independently choose the positive sign of each Fano to make the remaining corner $++$. The two ordered points and two ordered lines in each sign diagram can then be put in the normal form of the [unique 24-site signed core](https://github.com/mxym/math/commit/647f6b20f2fc31ff2b67733dde8717c26a86f7f2): the two compatible ordered point/line pairs form the prescribed off-diagonal matching and the dot-product model has an adapted basis. The 16 possible cross-group matchings in that labeling have the same unique surviving mask 15. Thus the three occupied labels may be taken as 1,2,3, with 0 omitted. This is a re-naming of both Fano fields, not an assumed symmetry of the graph.

Start from the true 10-dimensional residual Gram on the ten exclusive sign sites of the first Fano. As in the four-corner proof, each of the three orthogonal host-difference vectors of squared norm 6 has products $+1,-1$ on its two opposite-sign nonneighbors and zero elsewhere on these ten sites. The sign of the pair is irrelevant to its Gram subtraction. Remove those three vectors:
$$G'=K-TL^+T^t-\tfrac16\sum_{x=1}^3 a_xa_x^t,\qquad \operatorname{rank}G'\le7.$$
All terms at scale 3300 are computed from the physical core and the component labelings. Select four named positive and four named negative sites. It suffices to show their $8\times8$ minor never vanishes over the rationals.

For each of the 364 normalized positive labelings (three independent pentagon symmetries and permutation of the three components), try all $(5!)^3$ assignments of the five named negative labels to the same three blank shores. Drop assignments violating the actual common-neighbor upper bound with any of the five positive labels, after inclusion of both the 24-site core and the currently assigned W sites. This leaves 83,466 assignments in each positive labeling and 30,381,624 overall. In both residue fields used, the positive four-row pivot block is invertible for every labeling. Thus the eight-station Gram determinant vanishes only if the symmetric $4\times4$ Schur determinant on the negatives vanishes.

At prime 10007 exactly 3,053 assignments have vanishing minor. Only those assignments need a second reduction at prime 10009; all 3,053 have nonzero minor there. Therefore every physical possibility has a nonzero integer eight-row minor. This contradicts the real seven-dimensional remainder. The checker constructs all matrices from the signed core, inverts the block Laplacian over the rationals, and uses only reduced bounded integer products for the modular determinants.

Run `OPENBLAS_NUM_THREADS=1 python -I three-corners.py` with NumPy.
