# At most one missing real dimension in the native-Hoffman 018 frame

Zhang, Yongxian

Use the [J=1 assumptions](../2026-12-30-first-native-hoffman-dichotomy/): rank 38, at least one genuine 018, no ordinary 016 or genuine 020,024,026,226, and a unique original-native Hoffman coclique C. Neither a Fano hypothesis nor the absence of 228 is imposed. The N unoriented 018s span **42 or 43 real dimensions** of the 43-space E perpendicular to the centered C in the real minus-four eigenspace. Indeed every two-dimensional subspace of E sees (has some nonzero pairing with) **at least 24 different 018s**. If the span is 42, then **2005 ≤ N ≤ 2029**, at least 1348 genuine 121s occur, and at least 135 of the 154 physical triangles meeting C have all edges occupied by a 121. With no Fano the last two numbers are 1358 and 140. These are necessary bounds, not an exclusion of either dimension.

At the other extreme, **if no full triangle meets C**, the 018s span all 43 dimensions, every unit vector in E has 018-frame energy more than 517.45, and every physical site occurs on at least **212** different 018 supports inside C, **229** outside C.

## The original-coordinate prices

Write M=sum bb^T, using one actual signed representative per unoriented 018, and let a_j be the actual number of unordered pairs at absolute product j. All b lie in E by the native-Hoffman dichotomy: a nonzero signed C-product would force a genuine 226. Put
~~~
T=tr M=18N,  S=tr(M²)=324N+2 sum j²a_j,  D_k=T²/k−S.
~~~
The finite kernel below and nonnegative rows of the published J=1 model give **D_41>672286**, unconditionally here. Under the necessary nonnegative row −D_42≥0 for span at most 42, three more exact prices give g>1346, N>2004 and −N>−2030. A fourth gives g>1356 if there is no Fano. Such g is even, and the physical full C triangle count is at least g/2−539 by the [occupied triangle partition](../2026-12-30-hoffman-inner-triangle-frame/). Conversely, under the necessary g≤1078 for no full C triangle, another exact price gives **D_42>645307**, without assuming span ≤42. The verifier checks that these conditional rows are never used on the wrong branch. No step sets the raw 026 shell to zero.

The finite construction uses the same [original six-dimensional sphere and kernel-square principle](../2026-12-30-kw-018-span-lower/) but a different signed weight and different hypotheses. In the norm-4 sphere of the square-determinant six-dimensional dot space over F7, use classes 0..6 for the field scalar product of distinct nonopposite points, 7 for equality, 8 for opposition. Their ordered-pair orbits follow from Witt extension, including a degenerate span. The odd symmetric matrix taking the values (0,−283,0,−200,200,0,283,10000,−10000) on the nine classes has positive semidefinite square. Its entries in all nine classes are recomputed by summing over all 16856 middle vectors. After normalization at the diagonal and multiplication entrywise by the real Gram fraction (b·b')/18, the pullback is positive semidefinite. Its all-ones quadratic form is a nonnegative row on actual unoriented lines: changing the representative flips both odd factors on every incident pair. In the positive-angle orientation only j=4 and j=3 can have coincident/opposite reductions, respectively. Their original c4,c3 correct exactly these two entries, not all pairs with those angles. Supplement with the actual tangent rows N²−2tN+t²≥0; N²=N+2Σa_j.

## Why the spectral gap counts actual supports

For an r-plane in E, let s be the trace of M on that plane. Cauchy on the two diagonal blocks and nonnegativity of the squared cross block give
~~~
S ≥ s²/r+(T−s)²/(43−r).
~~~
Consequently (43−r) D_(43−r) ≤ 2Ts−43s²/r. For r=2 use N≤2078 and the unconditional D_41 price: the right side is too small for s≤418.88 (substitute this rational endpoint and use monotonicity there). Each single 018 contributes at most its squared norm 18, so at least 24 different lines are needed. In particular there cannot be two missing directions. For r=1 under no full C triangle use the [existing N≤2073](https://github.com/mxym/math/commit/a83a8d3a6c41d2f5fd8667a341aa6804e29f4df3) and D_42: the same test gives s>517.45.

For a site x center its station d_x=3e_x−A_x by adding the constant 1/9 and project into E. Before removing the C-direction the squared norm is 196/9. The centered C has square 154/9 and the centered product is 49/9 for x in C, −14/9 otherwise, since all outside sites have four neighbors in C. Thus the projected station norm squared is 441/22 or 238/11. Its product with b is still 7b(x). The unnormalized energy is exactly 49 times the number of actual 018 lines containing x (both shores counted once). The one-dimensional bound gives the two integer lower bounds. No transitivity, distributional independence, or equal number through different sites has been assumed.

Run python3 -IB verify.py in the checkout. A detached run takes the same six arguments as the published J=1 price packages (upstream J=1 verify.py with sibling helpers, atlas.zip, original base verifier, three-stock checker, station archive, 337 flag generator). The checker uses Python's standard library, not an optimizer or a saved floating model.
