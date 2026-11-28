# No affine hyperplane section of the nine-dimensional real projector example fails Borsuk in dimension eight

Let \(\mathcal P=\{xx^{\mathsf T}:\ x\in\mathbb R^4,\ \|x\|=1\}\), with the Frobenius metric. Let \(H\) be any proper affine hyperplane of the trace-one real symmetric matrices. If \(X=\mathcal P\cap H\) has positive diameter, then its Borsuk number is at most **nine**: it is covered by nine sets of diameter strictly smaller than \(\operatorname{diam}(X)\). In particular, this entire class of eight-dimensional sections does not extend the [nine-dimensional projector counterexample of OpenAI](https://github.com/openai/math/tree/main/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026) to dimension eight.

The balanced two-plane section
\[
 \mathcal C=\{xx^{\mathsf T}:x=(u,v),\ \|u\|^2=\|v\|^2=1/2,\
                                       u,v\in\mathbb R^2\}
\]
has affine dimension exactly eight and Borsuk number exactly **seven**. The proof of seven pieces works for all closed or nonclosed covers with strictly smaller diameter, not just square tilings of its angular parametrization.

These statements concern **sections** with the inherited metric. A projection of the whole \(\mathcal P\) has a different distance rule. We make no claim about all subsets of smaller diameter inside a section, other eight-dimensional sets, or finite counterexamples not belonging to this class. Strictly smaller diameter permits taking closures of pieces within the compact section. Such finite covers also give partitions by assigning overlaps to one piece.

## 1. Translating to a real projective quadric

Write \(H\cap\mathcal P=\{xx^{\mathsf T}: \|x\|=1,\ x^{\mathsf T}Bx=0\}\) for a nonzero symmetric matrix \(B\): subtract the affine hyperplane level times \(I_4\) from any representing symmetric matrix. Identify \(x\) and \(-x\). The metric is
\[
       \|xx^{\mathsf T}-yy^{\mathsf T}\|_{\mathrm F}^2
          =2-2(x\cdot y)^2.
\]
Hence if the section contains an orthogonal pair, its diameter is \(\sqrt2\). A compact set of lines with no orthogonal pair then has strictly smaller diameter. Whenever we use a sign orthant, its image in projective space includes the closure (all weak inequalities); opposite orthants have the same image, so there are eight such compact images in four dimensions. For any two representatives in one orthant, all coordinate products are nonnegative, and orthogonality occurs only when their coordinate supports are disjoint.

## 2. Nonsingular indefinite matrices

### One sign space is a line

After multiplying by \(-1\) if necessary, write \(x=(t,z)\) with \(\lambda t^2=z^{\mathsf T}Dz\), where \(\lambda>0\) and \(D\) is positive definite in dimension three. Use the representative \(t>0\) and put \(w=z/t\), so \(w^{\mathsf T}Dw=\lambda\), and \(x=(1,w)/\sqrt{1+\|w\|^2}\). Let \(R>0\) be the largest Euclidean norm on this ellipsoid. Within each of the eight closed sign orthants for \(w\), the inner product of any two unit representatives is at least \(1/(1+R^2)>0\).

If \(R\ge1\), there is an orthogonal pair: for a largest-norm \(w\), the dot product with the points corresponding to \(w\) and \(-w\) has opposite weak signs. The ellipsoid is path-connected, so a zero is attained. If \(R<1\), the exact least inner product in the whole section is \((1-R^2)/(1+R^2)>0\). The angle of each representative with the positive \(t\)-axis is at most \(\arctan R<\pi/4\); the angular triangle inequality gives the bound, and the pair corresponding to opposite maximal-norm \(w,-w\) attains it. Then \(1/(1+R^2)\) is strictly larger than the global minimum, so the same eight pieces have strictly smaller diameter also in this case.

### Both sign spaces are two-planes

In orthonormal coordinates for the positive and negative spaces the equation is \(u^{\mathsf T}Pu=v^{\mathsf T}Nv\), with \(P,N\) positive definite of order two. Choose the bases so that no diagonal value of \(P\) equals a diagonal value of \(N\), unless both are identical positive scalars. In fact if either restriction is nonscalar its two diagonal values can be varied simultaneously by a planar rotation, each taking a full interval of values; avoid the finitely many forbidden equalities with the other fixed diagonal. If both are unequal scalars there is no equality to avoid. The equal-scalars case is \(\mathcal C\), treated in Section 5.

A vector on the quadric has a nonzero component in both planes. Two vectors with disjoint coordinate supports must thus each use exactly one coordinate per plane, and the second pair of coordinates complements the first. These orthogonal pairs also show the full section has diameter \(\sqrt2\). Let \(T\) consist of the finitely many lines supported on the first coordinate of the positive plane and either one coordinate of the negative plane. They form a set with no orthogonal pair. Indeed, two supports with distinct negative coordinates have the common positive coordinate as the only overlap, and on the same support the two distinct relative signs would yield an orthogonal pair only if the two squared coordinate magnitudes were equal. In the quadric equation, that equality is equivalent to the forbidden matching of the two diagonal values; off-diagonal entries have no effect on these supports.

Take a compact neighborhood of \(T\) in the section containing no orthogonal pair, for example the union of sufficiently small closed metric neighborhoods of its finitely many points. Also take each of the eight closed orthant images after deleting the interior of that neighborhood (relative to the section). Any disjoint-support pair in one orthant would have one member on the first positive coordinate and in \(T\), which was removed. Each of the resulting nine compact sets is therefore of strictly smaller diameter and they cover.

## 3. Singular indefinite matrices

The section attains diameter \(\sqrt2\): a line in the kernel is orthogonal to a line formed by a mixture of a positive and a negative eigenvector. There are two types up to sign and exchange of coordinates.

### A one-dimensional kernel

The nonzero part has signature \((1,2)\). Away from a fixed neighborhood of the kernel line, the coordinate from the sole sign direction is bounded in magnitude below by a positive constant. Indeed, on the quadric this coordinate vanishes only when all nonzero spectral coordinates vanish. Choose a small closed neighborhood of the kernel line with no orthogonal pair. Remove its relative interior from each of the eight orthant images. On the remaining sets the common unique-sign coordinate is bounded away from zero, and its product in each orthant is positive. The nine sets cover and have strictly smaller diameter.

### A two-dimensional kernel

Write \(Z=\ker B\). In \(Z^\perp\) the zero condition is a union of two distinct lines with unit directions \(e_+\) and \(e_-\), so the full section is the union of the projector planes of \(Z\oplus\mathbb R e_+\) and \(Z\oplus\mathbb R e_-\). Orient the two axes so \(e_+\cdot e_-\ge0\).

If that scalar product is positive, cover a small neighborhood of the common projective line \(\mathbb P(Z)\) by three pieces as follows. Divide \(\mathbb P(Z)\), with angles modulo \(\pi\), into three closed intervals of angular length \(\pi/3\). In each piece with \(|t|\le\delta\), where \(x=z+t e_\pm\), use the representative whose normalized \(z\) lies in the prescribed oriented lift of its interval. Then for any two representatives in this piece, whether in the same or different branches,
\[
           x\cdot y\ \ge\ \tfrac12(1-\delta^2)-\delta^2>0
\]
for small \(\delta>0\). On the remaining part use \(t\ge\delta\) as a gauge, and the four closed sign quadrants of \(z\) in a fixed orthonormal basis of \(Z\). The two branches share these four pieces: the dot product is at least \(\delta^2\min(1,e_+\cdot e_-)>0\). Thus seven pieces suffice in this subcase.

If the two branch axes are orthogonal, use the six projective caps from a regular icosahedron on each branch. Here are the cap sizes and how to share three of them. Put \(\phi=(1+\sqrt5)/2\) and use the twelve vertices proportional to the cyclic coordinate permutations of \((0,\pm1,\pm\phi)\), in each branch's Euclidean three-space. Take the branch axis along \((1,1,1)/\sqrt3\). There are six opposite pairs of unit vertices; orient them to have positive height along the axis. Three have height
\[
 h=\frac{1+\phi}{\sqrt{3(\phi+2)}},\qquad
 \text{and three have height}\quad s=\frac{\phi-1}{\sqrt{3(\phi+2)}} .
\]
The six projective caps \(|x\cdot c|\ge h\) cover the whole projective plane. To verify the inradius underlying this familiar cap cover, the icosahedron before normalization has the eight face normals \((\pm1,\pm1,\pm1)\) and the twelve cyclic permutations of \((0,\pm\phi,\pm\phi^{-1})\), all of norm \(\sqrt3\). For each, the supporting value on the twelve candidate vertices is \(1+\phi\), with equality at precisely three affinely independent vertices; for the first type at \((0,1,\phi),(\phi,0,1),(1,\phi,0)\) for all-positive signs, and for the second at \((0,1,\phi),(\pm1,\phi,0)\) for its positive signs. Independent coordinate sign changes and cyclic permutations preserve the vertex set. These twenty facets exhaust the faces by the bound \(2\cdot12-4=20\) for a three-dimensional polytope on twelve vertices. Normalization divides by \(\sqrt{\phi+2}\) and gives inradius \(h\). Thus every unit direction has scalar product at least \(h\) with some signed unit vertex, as claimed.

Each such cap is acute as a set of oriented representatives: \(h>1/\sqrt2\), so the maximal angle between representatives is at most \(2\arccos h<\pi/2\). Use the same three low-height cap directions projected to \(Z\) on the two branches, by choosing the constructions related by an isometry fixing \(Z\) and mapping the first branch axis to the second. A point in one of the low caps, oriented toward its center \(c\), has nonzero projection to \(Z\) and that projection lies at angle less than \(\pi/4\) from \(c_Z\). Indeed, if the projection were zero or made angle at least \(\pi/4\), Cauchy–Schwarz on the vertical and projected components would give
\[
          x\cdot c\ \le\ \sqrt{s^2+(1-s^2)/2}\ <\ h .
\]
The strict inequality follows from \(2h^2-s^2>1\), substituting \(\phi^2=\phi+1\). For two different branches in corresponding low caps, their dot product is their \(Z\)-dot product because the axes are orthogonal, and is positive because their projected angles differ by less than \(\pi/2\). Thus corresponding low caps can be shared, giving three shared pieces plus the six unshared high caps, a cover by nine compact acute pieces in projective space.

## 4. Semidefinite matrices

If \(B\) is semidefinite, the slice consists exactly of lines in its kernel, of dimension at most three. There is no positive-diameter section for a kernel of dimension zero or one. Otherwise the above six icosahedral projective caps cover it after isometrically embedding the kernel into three-space and intersecting with those caps. The diameter \(\sqrt2\) is attained and each cap intersection has strictly smaller diameter. Definite matrices yield the empty section.

## 5. The balanced Clifford projector section needs exactly seven pieces

Use the unit representative
\[
 x=\frac1{\sqrt2}(\cos a,\sin a,\cos b,\sin b).
\]
Its line identifies \((a,b)\) with \((a+\pi,b+\pi)\). The angles \(U=a+b,\ V=a-b\), taken modulo \(2\pi\), give one-to-one coordinates on the resulting torus: the map has precisely those two kernel elements on the original angle torus. For two points,
\[
             |x\cdot x'|
                =\left|\cos\frac{U-U'}2\,\cos\frac{V-V'}2\right|.
\]
Thus on the unit torus (divide angles by \(2\pi\)), a pair is at full diameter exactly when **one or both** of its coordinates differ by \(1/2\) modulo one. The section really has affine dimension eight. Its two fixed diagonal sums leave at most eight dimensions, and its eight remaining matrix coordinates, after invertible linear recombination and constant shifts, are the real and imaginary harmonics of the four distinct angles \(U,V,U+V,U-V\); these harmonics are linearly independent by Fourier orthogonality.

In any cover by strict smaller-diameter sets, take their closures and let \(A_i,B_i\) be the respective first and second coordinate projections. These are compact, and each is disjoint from its translate by \(1/2\). Its normalized length is **strictly** below \(1/2\): a nonempty compact set and its translated copy are disjoint, and by connectedness do not exhaust the circle, leaving a nonempty open complement. For every first coordinate \(u\), at least three of the \(A_i\) contain \(u\), since the second coordinate on that fiber would otherwise be covered by at most two \(B_i\)'s of total length strictly less than one. Integrating this multiplicity gives \(\sum_i|A_i|\ge3\), so there must be at least seven pieces. This argument does not assume square, connected, or measurable original covering pieces.

For a matching upper bound, use the seven closed toroidal squares of side \(3/7\) with centers \((j/7,2j/7)\), \(j=0,\ldots,6\). At each first coordinate, some three consecutive centers lie within \(3/14\) in that coordinate. The three corresponding second centers have successive gaps \(2/7,2/7,3/7\) modulo one, so their closed intervals of radius \(3/14\) cover the second circle. These squares cover and no two points in a square differ by \(1/2\) in either coordinate. In fact the absolute inner product within a piece is at least \(\cos^2(3\pi/7)>0\).

## Related work and scope

The [OpenAI projector counterexample, Theorem 1.1](https://github.com/openai/math/tree/main/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026) concerns the *whole* nine-dimensional set, and its lower bound uses topology rather than finite graph coloring. [Grinsztajn's dimension-63 finite counterexample](https://github.com/maaxgrin/borsuk-63-counterexample) and the separate known compact examples address different minimum-dimension questions. The 1973 paper [*Covering tori with squares*](https://doi.org/10.1016/0097-3165(73)90069-1) already gives the square-count upper bound used at \(3/7\); the extra lower step here applies to all strict-diameter covering sets of the projector section. The Clifford torus in the [four-dimensional Borsuk work](https://arxiv.org/abs/2611.17375) is used with the Euclidean metric of \(\mathbb R^4\), not this projector distance. The [CP2 remark for the complex projector model](https://github.com/acprk/openai-math-remarks) is another eight-dimensional comparison, not one of these real hyperplane sections. No novelty claim is made for the toroidal square construction or the six icosahedral caps by themselves.

An optional standard-library sanity check, `python3 verify_factor_borsuk_projector_hyperplanes.py`, uses exact arithmetic in the ring of golden-ratio integers for the icosahedron and rational endpoints/midpoints for the seven-square cover. The other arguments are analytic.
