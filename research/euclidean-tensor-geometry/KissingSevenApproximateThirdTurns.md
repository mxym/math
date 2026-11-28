# Quantitative symmetry breaking above 126 points in seven dimensions

Take any three mutually orthogonal oriented planes in \(\mathbb R^7\). Let \(R_i\) be the \(120^\circ\) rotation on plane \(i\), fixing its orthogonal complement, and for a finite spherical \(60^\circ\) code \(C\) write \(e_i=\max_{x\in C}\min_{y\in C}\|R_i x-y\|\).

**Theorem.** If \(|C|>126\), then \(\sum_{i=1}^3 e_i^2>3/1501\). Thus for some generator and some point the rotated point is **farther than \(1/\sqrt{1501}\)** from the entire code, in unit-sphere chordal distance. There is no symmetry assumption on \(C\). This neither rules out 127 points nor proves the numerical constant optimal.

The new ingredient is a relaxed-angle packing result: even when the permitted inner product is increased from \(1/2\) to \(t=501/1000\), the maximum for an exactly invariant code in \(\mathbb C^3\oplus\mathbb R\) is still **126**. Attainment follows from the [exact-angle theorem and its explicit configurations](https://github.com/mxym/math/blob/d2381c12458ad5a7b0aa01c92568e54691dcf405/research/euclidean-tensor-geometry/KissingSevenThreeIndependentThirdTurns.md). We do not classify equality at the relaxed angle. In particular the two exact-angle equality cases and the [above-117 exact-angle conclusion](https://github.com/mxym/math/blob/bf671a0f09868057f11698789a5f9543308fbae2/research/euclidean-tensor-geometry/KissingFiveThreePairOrbits.md) should not be assumed at \(t>1/2\).

## Orbit counting at the relaxed angle

Each nonzero complex radius has square at least \(2(1-t)/3\), by rotating that coordinate alone. Scale coordinates by its reciprocal square root, so nonzero radii are at least one, the squared norm is \(L=1500/499\), and pairwise inner products are bounded by \(M=tL<1.507\). Supports of size 0, 1, 2, 3 have orbit sizes 1, 3, 9, 27. Count the pole points by \(p\), the single-support points on label \(i\) by \(n_i\), and the two-support orbits on \(ij\) by \(k_{ij}\). Put \(n=\sum n_i,\ k=\sum k_{ij}\). A triple orbit has scaled height of magnitude at most \(\sqrt{L-3}\).

The three-dimensional section containing axis \(i\) and the common fixed line has \(p+n_i\le12\): [Musin and Tarasov's solution for 13 points](https://arxiv.org/abs/1002.1439) gives optimal least angle below \(58^\circ\), whereas \(\arccos(t)>58^\circ\). Hence \(p+n\le36\). In any five-dimensional section the linear-programming bound is at most 48 at this angle. Indeed
\[
 P(x)=(x+1)(x+2/3)^2(x+1/10)^2(x-501/1000)
\]
is nonpositive on \([-1,t]\); its degree-\(\le6\) expansion in dimension-five normalized Gegenbauer polynomials has positive coefficients and \(P(1)/P_0=105663250/2163333<49\), with \(P_0\) the constant-basis coefficient. Summing \(P\) over all ordered pairs, positive semidefiniteness of these zonal kernels gives \(N^2P_0\le NP(1)\). The replay performs the expansion over the rationals. Consequently \(3p+2n+9k\le144\).

At most **two pair orbits** on one support can be in one closed height hemisphere even at this relaxed angle. In scaled coordinates a same-side pair of radius-height profiles satisfies \(aa'+bb'+2hh'\ge1+\sqrt2\). To see it, first minimize a positive linear functional at fixed height on the permitted circular arc; the minimum occurs when a radius is one. On each resulting arc varying the height again gives a concave function. Minimizing in turn over the two profiles reduces to the three possibilities \((1,\sqrt{L-1},0),(\sqrt{L-1},1,0),(1,1,\sqrt{L-2})\); since \(L\ge3\) the claim follows. For any three phases on a circle of length \(120^\circ\) the sum of the cosines of their three nearest distances is at least 2 (minimize the third phase on each arc cut by the two antipodes, then minimize \(\cos d+\cos(60^\circ-d)\)). Thus for three same-side orbits, separating each cosine as \(1/2\) plus a nonnegative remainder and using \(aa',bb'\ge1\) gives a sum of the three maximal cross products at least \(\tfrac32(1+\sqrt2)+1>3M\). This is impossible.

There are at most four pair orbits per support and \(k\le12\). With no triple the size satisfies \(2N\le144+9k-p\le252\).

## A triple forbids duplicate same-side pair orbits

Fix a triple. For a pair on a chosen support parametrize its scaled radii and unsigned height by
\[
 a^2=1+(L-2)A,\quad b^2=1+(L-2)B,\quad h^2=(L-2)(1-A-B).
\]
Here \(A,B\ge0,\ A+B\le1\). For the two nearest phase distances \(\alpha,\beta\in[0,60^\circ]\) from the triple, whose radii are at least one, necessarily
\[
 \sqrt{1+A}\cos\alpha+\sqrt{1+B}\cos\beta
 \le 1.507+0.078\sqrt{1-A-B},
\]
since \(\sqrt{(L-3)(L-2)}<0.078\), with either height sign. For a second pair orbit on the same support and same closed side, its largest cross product with the first is at least
\[
 \sqrt{(1+A)(1+A')}\cos d(\alpha,\alpha')+
 \sqrt{(1+B)(1+B')}\cos d(\beta,\beta')+
 \sqrt{(1-A-B)(1-A'-B')},
\]
where \(d(x,y)=\min(x+y,120^\circ-x-y)\) is the larger of the two favorable relative phase distances; in particular it dominates \(|x-y|\). Therefore this expression must be at most \(1.507\).

The exact [standard-library verifier](verify_kissing_seven_approximate_third_turns.py) rules out those three necessary inequalities on the closed radius/phase boxes. It lower-bounds each left side using the appropriate squared-radius, height and phase endpoints, and upper-bounds the individual right sides at the lower \(A,B\) endpoints. Square roots use directed integer rounding; cosines use a lower Taylor polynomial at the outward rational angle. Identical boxes are included as unordered pairs with replacement. Widths \(1/4,1/8,1/16,1/32\) leave **376, 100, 14, 0** candidate box pairs. Thus in the presence of a triple \(k\le6\). With exactly one triple \(N\le27+54+36=117\).

## Two almost opposite triples

For two triples the three nearest phase distances \(\delta_i\) satisfy \(\sum_i\cos\delta_i\le M+L-3\), since scaled radii are at least one and the height product is at least \(-(L-3)\). Each distance then exceeds \(59^\circ\), because the other two terms are at least \(1/2\). Three triples would thus require three phases pairwise separated by more than \(59^\circ\) on a \(120^\circ\) circle, impossible. In the two-triple case the two phase centers on each coordinate differ from exact antipodes of that circle by less than \(1^\circ\).

For two centers at distance \(d\) on this circle the sum of the two nearest-distance cosines seen from any phase is at least \(1/2+\cos(60^\circ-d)\): on the arcs cut at their antipodes the sum is concave, so it suffices to test those two endpoints. Consequently each sum of two cosines for the triple centers exceeds \(1.4998\). A pair orbit of radii \(a,b\) and unsigned height \(H\), tested against both triples, yields
\[
    1.4998(a+b)<2(M+0.078)<3.170.
\]
The term \(0.078\) bounds \(\sqrt{L-3}\,H\), since \(H^2\le L-2\). Hence \(a+b<2.114\). As \(a,b\ge1\), we have \(a^2+b^2<1+1.114^2\), giving \(H>0.87\) and \(H/\sqrt L>t\).

On each of its coordinates the pair phase is within \(18^\circ\) of the first triple's phase or its antipode. Indeed, if its nearest distance to the first center is \(\alpha\), its distance to the second differs from \(60^\circ-\alpha\) by less than \(1^\circ\). By the unit Lipschitz bound for cosine in radians, the sum \(\cos\alpha+\cos(60^\circ-\alpha)\) is below \(3.170-1.4998+0.018\), whereas \(\cos18^\circ+\cos42^\circ\) is larger. Concavity rules out the closed interval \([18^\circ,42^\circ]\). If two same-height-sign edges meet a coordinate, they cannot be near the same endpoint: their cross product would exceed \(0.87^2+\cos36^\circ>M\). Their nearest circular separation is therefore at least \(24^\circ\); a single phase is within \(48^\circ\) of at least one of them.

For \(k\le4\) the total is at most \(54+36+36=126\). With five or six pair orbits, one height side occupies all three supports and the other occupies at least two. No pair can be equatorial (\(H>0.87\)). There are no poles because on either side some \(H/\sqrt L>t\). Each axis has one incident edge in each sign and at least two in one sign. For a single-support point let \(z\) be its **unscaled** unsigned height, so \(z\le\sqrt{1-1/L}<0.82\). One incident edge of the same height sign requires \(\tfrac12\sqrt{1-z^2}+0.87z\le t\sqrt L<0.869\). Two incident edges require the analogous inequality with \(\cos48^\circ\) instead of \(1/2\). The concave left sides exceed \(0.869\) at both endpoints of \([0.53,0.82]\) and \([0.27,0.82]\), respectively. Thus all singles have \(z<0.53\), and in the twice-incident sign \(z<0.27\).

Four single-support triangle orbits on one axis would have a pair at nearest phase distance at most \(30^\circ\). For equal height signs its product is at least \((1-0.53^2)\cos30^\circ>t\). For opposite signs one is in the twice-incident sign, and the lower bound is \(\sqrt{(1-0.53^2)(1-0.27^2)}\cos30^\circ-0.53\cdot0.27>t\). Thus \(n_i\le9\) and at \(k=5\), \(N\le54+45+27=126\). At \(k=6\) all signs at all axes are twice incident. Three triangle phases have a pair at distance at most \(40^\circ\); its product is at least \((1-0.27^2)\cos40^\circ-0.27^2>t\). Hence \(n_i\le6\), giving \(N\le54+54+18=126\).

## Back to arbitrary kissing codes

The [dimension-independent variance transfer](https://github.com/mxym/math/blob/5721d8eb30c21bffe76e9d736bcb5ecfb10804c0/research/euclidean-tensor-geometry/KissingSixApproximateThirdTurns.md) applies unchanged on adjoining a fixed real line. In brief, if \(\sum e_i^2\le3/1501\), then \(3e_i<1\) and \(2(e_i+e_j)<1\). Nearest labels define commuting permutations of order dividing three, hence an action \(\pi\) of \(G=C_3^3\). The orbit-averaged vectors \(b_x=\mathbb E_g g^{-1}\pi(g)x\) are equivariant and have squared norm at least \(1-v\) with \(v=\sum_i e_i^2/3\); the variance on each three-label coordinate fiber is at most \(e_i^2/3\), and product variance tensorizes. For distinct labels the centered covariance inequality gives \(\langle b_x,b_y\rangle\le1/2+v\). After normalization the inner products are therefore at most \((1/2+v)/(1-v)\le501/1000\). The normalized code has the same size, is exactly invariant and hence has at most 126 points by the preceding result. Contraposition proves the theorem.
