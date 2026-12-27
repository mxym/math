# The determinant class of a full-rank station Gram block modulo seven

Zhang, Yongxian.

Let A be the adjacency matrix of a hypothetical strongly regular graph with parameters (99,14,1,2). On the mod-seven Seidel rank 38 face set
```
G = 3I − A + 4J   over F₇.
```
If the principal submatrix on any literal set of vertices has rank 38, the ordinary determinant of its nondegenerate quotient is a **nonzero square** (residue 1, 2, or 4). Equivalently any invertible principal 38×38 minor has square determinant. If one's convention is signed discriminant (−1)^{38·37/2}det, that quantity instead is nonsquare. No corresponding square restriction follows by this argument when the observed rank is below 38.

**Proof.** The [graph-lattice construction](https://github.com/mxym/math/tree/main/research/conway-99/maximal-marked-lattice) supplies marks with Gram matrix 3I−A+J/9 and their rank-44 even positive definite difference lattice L. On this face det L=7⁶ and the elementary discriminant group has dimension six. Over the 7-adic integers the marks generate exactly L⊗Z₇: their differences generate it and 3 times each mark is in L (alternatively, sum of all marks is zero and 99 is a unit). Reduction of the rational Gram is G since 1/9=4 modulo seven.

Take a 7-adic Jordan splitting of the Gram form of L as U ⊥ 7V, with U and V unimodular and of ranks 38 and 6. The determinant of the discriminant pairing on L*/L as an F₇-space is that of V^{-1} up to squares. Multiplying a convention for the quadratic form by 2 or 1/2 has no effect on determinant square class in dimension six. The cited graph-lattice theorem gives two hyperbolic planes and an anisotropic plane in that space (equivalently Milgram's normalized Gauss sum for rank 44 is −1). Each hyperbolic plane has ordinary determinant class −1; an anisotropic plane over F₇ has square ordinary determinant, because −1 itself is nonsquare and isotropy of a binary form is equivalent to minus its determinant being square. Multiplying the three determinants shows det(V^{-1}), and hence det(V), is square. Since (det L)/7⁶=1 and 7-adic basis changes multiply the determinant by a square, det(U) is likewise square modulo 7.

Finally, the full mark Gram form is pulled back from L/7L by a surjective mark map. Its nondegenerate quotient is U mod 7. A subset reaching rank 38 spans this whole nondegenerate quotient: the image dimension there is at least the observed Gram rank and at most 38. Its own radical is precisely the kernel of that induced map, so its nonsingular quotient is isometric to U mod 7. This proves the claimed test without any assumption on 018/026, other marker inventories, or coordinates of the marks.
