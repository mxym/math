# A signed secant-parity constraint at every singular point, without a support-size bound

Zhang, Yongxian

Let X be the rank-38 nonsingular projective support of odd combined multiplicity of the five real marking species 020,024,026,335,337. Its directions have a common norm square type and every maximal singular generator H meets their perpendicular set with even height h(H). Fix **any** source x and **any** singular point K perpendicular to x. The unit quotient normals of all co-perpendicular sources in the elliptic four-space K-perp/K define 8-point circles on its 50-point quadric. Their binary sum is zero since the 50 coordinates are the 50 generators through K. In fact the following works for any multiset of zero-XOR circles of this type and any test circle C of the same type, whether or not C itself occurs.

Relative to C there are 84 circles meeting it in two points (secants), 48 in one (transversal tangents), 42 disjoint and C itself. The tangents have an intrinsic unordered two-color partition, of sizes 24 and 24. For every actual zero-XOR family,
    
    number of secants ≡ number of tangents of the first color
                       ≡ number of tangents of the second color  (mod 2).

Multiplicity is retained; arbitrary copies of C and all disjoint circles contribute nothing. In particular any family with no transverse tangent must have an even number of secants, without requiring the disjoint inventory to vanish. This strengthens the older unsigned fact that the tangent count is even. It applies uniformly across all colors, Fano supports, and budgets.

## Explicit 15-point detector

By similarity take the elliptic quotient form diag(1,1,1,3) over F7 and the chosen source class to have norm 1. The two square types are interchangeable by a similarity (a hyperbolic plane plus an anisotropic binary plane admits every multiplier, using norm surjectivity in its quadratic extension); for fixed type orthogonal transitivity fixes x=(0,0,1,0). For any tangent unit normal y, orient y so its inner product with x is 1. Then v=y−x is nonzero singular in the ternary x-perp. Choose Witt vectors e=(0,1,0,3), e'=(0,4,0,2), n=(1,0,0,0) with e·e'=n²=1. Put c=v·e. The tangent is of the first color if c is a nonzero square, or, when c=0, if −2(v·e') is a nonzero square. In coordinates v=Ae+B n+C e', this is the square class of its scalar lift on the rational conic: for finite u its representative is −u²e/2+u n+e', and at infinity −e/2. Thus the construction is the usual single square class of scalar lifts of the Veronese conic. Under change of Witt parameters, the conic parameter undergoes a projective linear substitution, whose homogeneous quadratic lift changes scalars by squares, apart from one common factor. Reversing the orientation of x interchanges both colors. Alternatively one may simply transport the specified detector from this coordinate model by any one isometry; the parity equation below does not require a canonical ordering of its two colors.

List the 50 nonzero singular rays by their lexicographically ordered first-nonzero-coordinate-one vector, numbering from zero. The bit mask **0x7644ea082080** selects fifteen. The companion standard-Python verifier tests every one of the 175 projective unit normals and obtains the following table for the parity of its intersection with the fifteen points:

| Type | Parity zero | Parity one |
|---|---:|---:|
| Disjoint | 42 | 0 |
| Transversal tangent | 24 (second color) | 24 (first color) |
| Secant | 0 | 84 |
| C | 1 | 0 |

Pairing a zero-XOR family with that detector proves the first congruence. Pairing it with C itself counts all tangents modulo two, proving the second. The fifteen points are a test set, not a claim that any particular selection occurs in the unknown graph.

## Exact interpretation for the real partner lines

For x,K above let g_K count its good co-perpendicular partners, n_K the transversal tangent partners (radical collinear to but distinct from K), and m_K the tangent partners whose radical is K, so their quotient circle is C. Let Q_K be the sum of (h(H)−2)/2 over the eight generators H in x-perp through K. Counting actual partner-generator incidences gives

    8+2Q_K = 2g_K + n_K + 8m_K.

The secant law determines the parity of the true local defect:
    
    Q_K ≡ n_K/2 + number of first-color transverse tangents  (mod 2).

For example, pair up the n_K projected tangent displacements v (orient each full tangent source so x·y=1 and take v=y−x). For two nonparallel directions v,w in the ternary quotient, the quadratic character of their color scalars' product is χ(−2 v·w). Indeed the product of their Veronese representatives is −(u−u')²/2, including the point at infinity with homogeneous coordinates. If all pairs in the pairing are nonparallel, this yields the coordinate-free relation

    (−1)^{Q_K} = χ(product over paired v,w of their scalar products v·w).

For a parallel pair w=λv instead use the lift ratio χ(λ) before cancelling the global sign χ(−2) per pair. The original color-count version has no nonparallel requirement.

One concrete universal consequence concerns the symplectic partner-line defect d at x. If d=1 the high singular generators through x form exactly the eight-generator pencil at a point e0 in x-perp (the [spread-defect lemma](https://github.com/mxym/math/commit/a27755da7244a261086d565359392430cf8bcf2f)). At each of the 56 singular neighbors K of e0, exactly one high pencil line occurs, so Q_K=1. The new parity then forces at least two transverse tangent partners at each such K. If e0 itself were not a tangent radical of x, every tangent radical would have at most eight common neighbors with e0, counting multiplicities. Hence x would need **at least fourteen tangent partners**. In particular at all budgets with t≤12 a one-defect pencil is centered at an actual tangent radical. No prior absence of zero partners is needed.

The same counting applies if d=2 and the high defect consists of two distinct complete pencils through the index of a common height-six generator. Let e0,e1 be their distinct, collinear singular centers. Among the neighbors of e0, the 49 outside its common line with e1 and not neighboring e1 have Q_K=1. If e0 is not a tangent radical, at least 98 incidences are needed and each other radical can supply at most eight, requiring at least 13, hence at least 14 since the tangent degree is even. The same holds for e1. This supplies a previously missing geometric restriction on each of the two actual roots. These are local necessities on real candidate graphs, not a full exclusion.