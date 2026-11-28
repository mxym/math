# Verification record

Two author-external checks were made on fixed research snapshots. This is an internal independent audit, not journal peer review.

1. On [47e5951e](https://github.com/mxym/math/commit/47e5951edb92f801e7eea8b02ddfc81bcf275bc1), the reviewer independently checked the pair-support count without a triple; the single-triple 36° phase bound and obstruction to joining two occupied axes; and why any E₆ completion containing one triple must contain its negatives and all 18 axial difference roots, even when the completion is not assumed to preserve the marked planes.
2. On [4b782c9c](https://github.com/mxym/math/commit/4b782c9cb9f76b74fbb231d9fce0c91e7523a83d), the reviewer independently recalculated the single-triple obstruction at 60. The upper envelope quadratic on the triangle has vertex values 2/3−√3/2 and 25/24−5√3/8. Both are negative. The forced radii and phases at the zero-triple 60-point equality case and the remaining coordinate conjugations were also checked.

The independently written standard-Python program checks the root set in a different coordinate scaling, including all 5,184 ordered root reflections and the 18 completion directions. It checks all 1,770 pairs of the non-root witness, including inner product 1/3, and all 1,596 pairs of the 57-point witness using four-basis arithmetic in Q(√2,√3). Both programs were re-run in normal Python on the fixed material. The author program separately verifies a simple-root diagram and its 72-point Weyl orbit.

The three witnesses are not an upper-bound certificate on their own. The interval-free, analytic phase and counting proof is the part of the manuscript that applies to arbitrary continuous radii and phases.

## Seven dimensions

A different non-author reviewer read [d2381c12](https://github.com/mxym/math/commit/d2381c12458ad5a7b0aa01c92568e54691dcf405) separately. They re-derived the height and phase equalities for each of the populated layers, the non-equatorial single-support bounds (5/12 and the 40°/30° estimates), and the two equality configurations; no E₆ equator was assumed. They checked the use, but not the original semidefinite proof, of the cited five-dimensional kissing-number bound. They verified Novgorodtsev's theorem statement and identification of C₇–126c against the prior paper.

For the two-orbit exclusion they independently enumerated full closed grids, rather than subdividing the author's surviving pairs of cells. With different trigonometric enclosures (π<22/7 and a degree-six lower Taylor polynomial) and integer scale 100,000, mesh denominators 18 and 20 leave respectively 6,137 and 8,980 individual cells but zero candidate pairs, including coincident cells. Those counts and the original 163/16/0 tree were re-run on the pinned material. The auxiliary independent grid program requires NumPy and must run with assertions enabled. Its signed 64-bit operations are within range.

## Five-dimensional local packing and six-dimensional stability

A non-author reviewer checked the [five-dimensional supplement](https://github.com/mxym/math/commit/bf671a0f09868057f11698789a5f9543308fbae2), including the third-phase endpoint minimum on antipode-cut arcs, the height/coordinate symmetries at ties, signed rounding, closed boxes, and integer bounds. The original verifier replayed 12,800 starting cells and candidate counts 51,160 / 14,065 / 1,845 / 39 / 0. The 27-point witness and the three section bounds 102, 103 and 101 were also checked. The >117 structure uses the previously checked two-triple theorem, not an unrestricted bound in dimension seven.

A different non-author reviewer checked the [six-dimensional quantitative supplement](https://github.com/mxym/math/commit/5721d8eb30c21bffe76e9d736bcb5ecfb10804c0). They re-derived the phase reduction, direction of the trigonometric bounds, unique nearest permutations and group relations, the 1/3 fiber variance factor and normalization including its closed boundary. Their independent subdivision of one of six coordinates at a time with half-angle sine bounds and integer scale one billion exhausted 8,863 closed boxes through depth 54. The author's separate recursion gives 102/27/38/75/40/36/6/0. This proves quantitative asymmetry, not the unrestricted kissing number.
