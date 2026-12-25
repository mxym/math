# Recovering the third prism-saturated row and charging sixty deficits per grid-full triangle

Zhang, Yongxian

For an arbitrary SRG(99,14,1,2), let P be its unordered six-site prism count, G its nine-site rook-grid count, n the number of grid-full triangles (on six grids), and t(A) the number of actual triangles having three cross edges to the disjoint triangle A. Then
```
 P ≤ min(693+3G, 1386−30n) ≤ 1074 .
```
In particular if G=130 the two remaining macro-inventories n=15 and 16 have **P≤936 and 906** respectively. This is all-rank, with no Fano or marking hypotheses. We are not excluding G=130 or constructing any equality case.

## 1. A prism-saturated triangle gives a true 33-triangle spread

Write saturated for t(A)=12, distinct from grid-full. For a saturated A the three cross-colour matchings on its twelve sites per colour close at every site. Thus its 36 neighbours partition into twelve triangles matched to A. There are no disjoint triangles with exactly two cross edges to A, by a₂=36−3t(A). Every remote site has exactly six neighbours in this 36-set, two for each of the three sites of A. They are independent: two in the same colour if adjacent have their unique cap on A, not at the remote site; two of different colours if adjacent have a triangle with this remote cap and exactly two cross edges to A. In the seven-edge matching on the neighbours of the remote site these six have six distinct remote partners. The remaining two remote neighbours form a matched pair. Thus the sixty remote sites partition into twenty genuine triangles, and A, its twelve matched lines and its twenty far lines form a spread (33 pairwise vertex-disjoint triangles covering all 99 sites). This uses saturation, not the stronger six-grid assumption.

## 2. Two parallel grid-full rows force saturation on the third

Let A and B be grid-full matched triangles. They are parallel rows of a true grid with third row H. Around A the neighbouring 36-set consists of six disjoint six-site prisms; B,H form one of these components. For this grid, each site exterior to its nine sites has exactly one neighbour on the grid, by the zero grid field (3I−A)1_grid+1=0. Each of the sixty sites far from A therefore has exactly one neighbour on B∪H. Each of the three B sites has exactly ten such remote neighbours (one neighbour on A and three inside its component, out of fourteen).

A triangle matched to B other than A,H is necessarily one of the twenty remote triangles of A: the component B∪H and A form a six-component beside B (comprising A,H); every other matched triangle to B lies in a different component of N(B), disjoint and anticomplete to A. Since B is full it has exactly ten such remote matched triangles. Their thirty different sites use **all** 3·10 slots adjacent to B. The other ten remote triangles of A therefore have all three sites adjacent to H, to three different H sites by the triangle cap rule. These ten, A and B give **t(H)=12**, regardless of g(H). Do not infer g(H)=6. More generally this step only needs saturation of B, provided A is full and they are the two named rows of a grid.

For completeness the row signature of this grid is defined on all 99 actual sites: the row of a core site, or of the unique neighbour on the grid. Label its three rows by the three elements of the field with three elements. Every graph triangle has row labels summing to zero. Indeed one disjoint from the grid cannot have exactly two crosses to any one row, since all three rows are saturated. At a triangle meeting the grid at just one point both other sites have that point as their unique neighbour on the grid. A triangle on the grid is a row or column. This conclusion no longer needs all three rows to be grid-full.

## 3. Charge actual prism deficits without double-paying

Set δ(A)=12−t(A). For a full C the previously proved [three-homogeneous-prism theorem](https://github.com/mxym/math/commit/2ed26f06aa13e0aee412297ae442d2d998ee7f66) says
```
 Σ_{A matched to C} (t(A)−2) ≤ 60,  hence  Σ_{A matched to C} δ(A) ≥ 60 .
```
The point is how to add these demands. For two distinct full lines, a shared matched neighbour can occur only for a matched pair of fulls, and the sole shared neighbour is then the third parallel row of their grid ([matching-component argument](https://github.com/mxym/math/commit/bd10cd46f3ff327d945d3d133a7e6ed134d1304c)). Section 2 proves that this row costs **zero** deficit, even for a two-full component with an ordinary third row. Full rows themselves cost zero as well. Hence each positive δ(A) is charged at most once by all full C:
```
 2772−2P = Σ_A δ(A) ≥ 60 n.
```

For the global number use the [root-tile side bound](https://github.com/mxym/math/commit/1b3f41208d288a9bf87ec13894dbcb4eb23c7bb2) P≤693+3G. With D the ordinary grid-deficit stock the [all-rank vertex theorem](https://github.com/mxym/math/commit/9fc62e68e6f20a692c5e65906b454f9e655f739b) gives D=924+2n−6G and 3D≥594−6n (in fact with the additional nonnegative term from double-full sites). Thus G≤121+2n/3. For n≤10 this gives G≤127 and hence P≤1074. For n≥11 the new tariff gives P≤1056. The separate 130-grid inventory from the same theorem has only the two stated n after its double-full obstruction.

Run `python3 -I -B verify.py` for the integer counts.
