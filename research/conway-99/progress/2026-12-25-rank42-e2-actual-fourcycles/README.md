# Signed angle-nine four-cycles, common-root classes, and an actual 022 output

Zhang, Yongxian

Work at the selected rank-42 determinant-49, no-Fano, G333=412, unique-extra-123 endpoint, continuing the [actual-star theorem](https://github.com/mxym/math/commit/1ea9f93211fb56285392e86683bd2ef5300dacec). These conclusions concern genuine unoriented 022 axes. They do not require a shared graph vertex, an e=2 matching, or p=14 unless expressly stated. The terms low (0 or 1) and high (7 or 8) refer to the oriented product of two leaves facing one common root. On the residual norm-one circle over F7, leaves towards a fixed root of direction (1,0) have coordinates (2,±2); within a leaf direction products are 1 or 8, between directions 0 or 7.

## An actual four-cycle cannot be low on both diagonals unless its signs are frustrated

Write u,v for one diagonal and r,s for the other. All four cross absolute products are 9. No assumption is made on the diagonal products. Call the cycle coherent if the product of its four edge signs is positive: orient three consecutive edges positively and the fourth then also has product +9. Let d=u·v, d'=r·s in this orientation. Both are nonnegative by the star theorem. The true neutral field
```
(r+s)−(u+v)     has square    16+2(d+d').
```
If both diagonals were low its nonzero square would be at most 20, below the floor 22. Thus a coherent cycle must have a high diagonal.

In a frustrated cycle orient r,s toward u and orient v toward r. Now s·v=−9. In the basis with u=(1,0), r,s lie in the two (2,±2) directions. Their reductions cannot be equal, since their products with v have opposite, nonzero residues. Thus r·s is 0 or 7. Interchanging the diagonals and using the basis of the r-root gives the analogous alternatives for u,v. If either diagonal were high, its product would have to be nonnegative facing one root and nonpositive facing the other after the forced sign reversal, a contradiction by the star theorem. Both diagonal products are therefore exactly **zero**. This is a structural statement about allowable phases; frustrated cycles are not all excluded.

## All common roots of a fixed pair

Fix two axes u,v which admit common angle-nine roots, oriented towards one such root, and orient each further common root r by u·r=9.

* If u·v=1, their reductions coincide, so r·v=9 for every r. All pairs of common roots are high by the coherent-cycle obstruction.
* If u·v=0, separate the common roots by r·v=+9 or −9. Each sign class has a single residual direction: the two perpendicular reductions u,v specify both coordinates of r. Within each class all distinct pairs have product **8** (coherent cycle and same direction). Across the two classes all pairs have product **0** (frustrated cycle). The classes need not both occur.
* If d=u·v=7 or 8, again all r·v=9. Otherwise (u−v)−r would be a nonzero neutral field of square 30−2d, namely 16 or 14. When d=7, u,v have perpendicular reductions, so all the common roots lie in the same oriented residual direction.

For a mutually low set of m common roots write b for the number of their same-direction pairs. Then
```
(sum r_i−u−v)² = 22m+2b+44+2d−36m.
```
For d=7 all low products are 1. Four low roots give the forbidden positive square 14 (88+12+58−144). For d=8 three low roots give either b=3 or b=1 and square 24 or 20, both forbidden. Thus an inner-product-eight pair admits **at most two mutually low common roots**, an inner-product-seven pair **at most three**. These are independence bounds, not unconditional upper bounds on the total number of common roots. For example, if the total is k and all common-root signs are oriented as above, the number of high pairs among them is at least the minimum of sum binom(n_i,2) over a balanced partition of k into 2 or 3 parts respectively, by Turán's theorem applied to the low-pair graph.

## The third low common root of a seven-pair produces another 022

At d=7 and m=3 all three low products are 1, and
```
w=r_1+r_2+r_3−u−v
```
is a genuine nonzero neutral square-22 field. Its product with each r_i is 6, and its products with u,v are both −2. It is a new axis distinct up to sign from all five input axes. If all inputs vanish on N[x], so does w; its own matching size is not specified. The orientation of the output is fixed by w·u=w·v=−2.

For fixed u,v,w let S=u+v+w. Every representing root triple sums to exactly S, and r·S=24 for each constituent. The product of an outside common root with each member of a representing triple is 1 or 8. Their sum can be 24 only if **all three products are 8**. Thus different representing triples, if any, are disjoint (a shared root would need to have product 1 with the other two roots of its own triple), and every cross pair between two distinct triples has product 8. In particular fixing one further constituent root determines the triple uniquely. Unmarked uniqueness is not asserted.

There are at most 20 such triples for fixed u,v,w, or at most 13 if the representing axes are required to vanish at one common closed neighborhood N[x] along with u,v. Indeed each triple spans a two-dimensional plane of root differences (diagonal 22, off-diagonal 1). Distinct planes are orthogonal by the constant cross product 8, and each is perpendicular to the three independent neutral vectors u,v,w, whose Gram has diagonal 22 and off-diagonals 7,−2,−2. The neutral −4 eigenspace of the SRG has dimension 44. For a common blank vertex its subspace vanishing on N[x] has dimension 30: the Gram of the projected 15 station columns there is a positive multiple of 27I+J−9A_N[x]. The near14 matching has 13 nonscalar modes with eigenvalues ±1 before the shift, all nonsingular after it; on the center and constant-near block this Gram acts by the rank-one matrix [[28,−112],[−8,32]], hence has rank 14 in all. The two bounds follow by counting dimensions, not by assuming the other pairs are low.

Replay: `python3 -I -B verify.py` (standard Python only). The graph as a whole and the N=412 endpoint remain open.
