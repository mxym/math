# The singleton-335 half-deficit is at least 57

Zhang, Yongxian.

Keep the [same hypotheses and unit-direction graph](README.md): actual rank 38, terminal six, no genuine 333 and exactly one genuine 335. The conclusion strengthens 55 to 57 for the 125 half-deficit δ. It does not close any full value of the 337 population by itself.

With the preceding notation (e,t), suppose δ≤56, so (e+t≤6). The graph on oriented norm-three unit directions has
```
n = 50+e−t,  minimum degree d ≥ 48−e−2t,
```
with tangency defined by dot −3. Its Gram argument forbids K₆. The inequalities below use the same normalization; multiplying the ambient form by a nonzero scalar before normalizing does not change its six-dimensional determinant squareclass.

## A bound on neighborhoods of a clique

For any K₄ of unit directions, its Gram matrix has diagonal 3, off-diagonal −3, determinant 6 and row sum 1 over F₇. A common tangent has orthogonal projection onto that four-space equal to four times the sum of its four vectors. The projection has norm 1. Its component in the orthogonal two-space must have norm 2. The four-space has nonsquare determinant while the ambient determinant is square, so the orthogonal two-space has nonsquare determinant and is split. The split binary form has exactly six vectors of each nonzero norm, so a K₄ has at most six common tangent neighbors.

If there is a K₅, no outside vertex sees all five. An outside vertex seeing four is common to exactly one of its five K₄s. Each such K₄ already has the remaining K₅ vertex as one of its at most six common neighbors. Thus at most 25 outside vertices see four members, and the sum of degrees of the K₅ is at most (20+3(n-5)+25=3n+30). But (5d-(3n+30)≥60-8e-7t>0) for (e+t≤6). Hence there is no K₅.

On the other hand, (4d-3n≥42-7e-5t>0) in this range except at (e=6,t=0). Away from that point the density exceeds the K₅-free Turán bound. At the exceptional point (n=56), (d≥42); if there is no K₅ then equality in Turán's theorem forces the complete four-partite graph with all parts of size 14.

## Equality is impossible

Pick (u,v) in one part and (x,y) in two other parts. All cross-part dots are −3. If (α=u\cdot v\ne3), the Gram matrix of the four vectors is nonsingular: the two contrast vectors (u-v,x-y) have nonzero norms and are orthogonal to each other and to (u+v,x+y). In the latter 2×2 block the (x+y) norm is zero and the cross term is nonzero. Every vertex in the fourth part is simultaneously tangent to the four chosen vectors, hence has a fixed projection onto their nondegenerate span. The complementary nonsingular binary space permits at most 13 vectors of a given norm. This bound includes zero norm: its split zero locus is two lines, while the anisotropic zero locus is just zero. This contradicts the 14 vertices of that fourth part.

Thus all dots between distinct vertices **within** a part equal 3. Fix a representative in one part and take the span H of the differences from it. Pairwise all those differences are orthogonal, so H is totally singular. Fourteen distinct points cannot fit on an affine line over F₇, hence dim H≥2. The ambient minus space has Witt index two, so H is two-dimensional. The representative of the part and all vectors in the other three parts are orthogonal to H (their dots with the chosen part are constant). A transversal K₄ therefore has its Gram form computed in (H^\perp/H), a space of dimension two. This contradicts its nonsingular dimension-four Gram.

Both cases being impossible, δ≥57.
