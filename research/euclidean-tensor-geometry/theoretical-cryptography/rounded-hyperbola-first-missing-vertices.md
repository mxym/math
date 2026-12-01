# The first missing vertices of the rounded reciprocal curve

Let \(N\) be a positive integer, \(L=N^{1/3}\), and \(P_k=(k,\lceil N/k\rceil)\) for integer \(k\ge1\). Define \(\mathcal H_N\) to be the convex hull of the positive lattice points with \(xy\ge N\). Let \(k_*(N)\) be the least \(k\ge1\) for which \(P_k\) is not a vertex of \(\mathcal H_N\). Only the initial region of this unbounded convex set is considered.

## Statements

1. For each fixed \(1<a<b<2^{1/3}\), as \(N\to\infty\) through all positive integers,
\[
 \#\{k\in\mathbb Z:aL\le k\le bL,\ P_k\text{ not a vertex of }\mathcal H_N\}
 =L\int_a^b (1-t^{-3})^2\,dt+o(L).
\]
There is no averaging over \(N\). Together with the known vertex property for \(k\le L\), this implies \(k_*(N)/N^{1/3}\to1\).
2. The following is a separate subsequence statement, not a scale bound for general \(N\):
\[
 \liminf_{L\to\infty,\ L\in\mathbb N}\frac{k_*(L^3)-L}{\sqrt L}=\frac1{\sqrt3}.
\]
In particular for \(j\in3\mathbb N\), \(L=3j^2-j+1\), and \(j\) sufficiently large, the first missing vertex is exactly at \(k=L+j\).
3. The use below of an adjacent chord to decide all vertices is proved only in the specified range. It cannot be applied unrestrictedly: for \(N=16,k=6\), the three successive heights are \(4,3,3\), whose centered second difference is positive, but \(P_6=(6,3)\) lies on the chord between \(P_4=(4,4)\) and \(P_8=(8,2)\) and is not a vertex.

## Localization: ruling out every non-adjacent chord

Write \(f(x)=N/x\) and \(y_k=\lceil f(k)\rceil\). For \(i<k<j\), the chord between \((i,f(i))\) and \((j,f(j))\) at \(x=k\) has height exceeding \(f(k)\) by exactly
\[
 \frac{j-k}{j-i}f(i)+\frac{k-i}{j-i}f(j)-f(k)
 =\frac{N(k-i)(j-k)}{ijk}.
\]
Put \(u=k-i\), \(v=j-k\). For fixed \(k\), the gap \(N/k\cdot u/(k-u)\cdot v/(k+v)\) is strictly increasing in either positive distance while the other is held fixed. If \((u,v)\ne(1,1)\), the minimum is therefore at \((1,2)\) or at \((2,1)\), the latter if it exists. Their gaps are \(2N/[k(k-1)(k+2)]\) and \(2N/[k(k-2)(k+1)]\), respectively; the former is the smaller. For \(2\le k\le bL\), \(b<2^{1/3}\) fixed, even this smaller gap is at least \(2/(b^3+b^2/L)>1\) for sufficiently large \(L\). This estimate also covers \(k=2\), when the second candidate does not exist. Since rounding the two endpoints up cannot reduce their chord height and \(y_k<f(k)+1\), all chords except the adjacent one are strictly above \(P_k\).

For precision, at \(1<k<N\), the point \(P_k\) is a vertex exactly when every discrete chord from \(i<k\) to \(j>k\) is strictly above it. If one chord passes at or below it, express \(P_k\) as a convex combination of the endpoints, or if necessary of vertically raised endpoints still in the convex hull (each vertical ray above a lowest lattice point lies in the hull). Conversely the largest slope from a point \(P_i\) on the left is attained, and the smallest slope to \(P_j\) on the right is also attained among finitely many indices: \(P_N=(N,1)\) yields a negative slope, whereas the slopes for \(j\ge N\) tend to zero from below. Strict chord inequalities say the first extremum is smaller than the second. A line through \(P_k\) with slope strictly between them strictly supports it on every other vertical lattice line. Points on the same vertical line above \(P_k\) are also strictly above it. Thus \(P_k\) is an exposed vertex. The point \(P_1=(1,N)\) is a vertex since the set lies in \(x\ge1\) and height \(N\) is the unique lowest point in that section.

It follows that for \(2\le k\le bL\) and large \(N\), the vertex test is exactly \(D_k=y_{k-1}+y_{k+1}-2y_k>0\). The continuous adjacent chord gap is \(N/[k(k^2-1)]\), already greater than 1 for every \(2\le k\le L\), so the known initial vertex statement follows directly. In the band \(aL\le k\le bL\) in statement 1, the unrounded centered second difference
\[
 \delta_k=f(k-1)+f(k+1)-2f(k)=\frac{2N}{k(k^2-1)}
\]
lies uniformly in a compact subinterval of \((1,2)\) for large \(N\). The rounding errors lie in \([0,1)\), so \(D_k>\delta_k-2>-1\). Thus within the band \(D_k\) is a nonnegative integer, and exactly \(D_k=0\) marks missing vertices.

## Two-dimensional distribution, and the area

Write \(g(k)=f(k+1)-f(k)\), \(U_k=\{f(k)\}\), and \(V_k=\{g(k)\}\). The empirical measures of \((k/L,U_k,V_k)\) in the band, normalized by \(1/L\), converge to \(dt\,dU\,dV\) on \([a,b]\times[0,1)^2\). To check this, first fix any subinterval \([a',b']\subseteq[a,b]\) of positive length. For each nonzero fixed \((h_1,h_2)\in\mathbb Z^2\), put \(\Phi(x)=h_1f(x)+h_2g(x)\), and sum \(e^{2\pi i\Phi(k)}\) over that subinterval in \(k/L\). On the entire band, \(f'''(x)=-6N/x^4\) is of size \(L^{-1}\) and \(g'''(x)=-6N[(x+1)^{-4}-x^{-4}]\) is \(O(L^{-2})\). If \(h_1\ne0\), the main derivative from \(h_1f\) therefore has constant sign and is comparable to \(|h_1|/L\) uniformly, with comparability constants depending only on the fixed band and, for the lower bound, with \(N\) sufficiently large for the fixed frequencies. The van der Corput third derivative test gives \(O_{a,b,h_1,h_2}(L^{5/6}+L^{2/3})=o(L)\). When \(h_1=0\) and \(h_2\ne0\), \(g''(x)=2N[(x+1)^{-3}-x^{-3}]\) is negative of size \(L^{-1}\), and the second derivative test gives \(O_{a,b,h_2}(L^{1/2})\). These bounds apply to every fixed subinterval, with phase comparability uniform across endpoints; convergence divided by the number of indices is asserted for fixed positive subinterval length, not arbitrarily shrinking intervals. Weyl's criterion now gives convergence on rectangular boxes in \((k/L,U,V)\), which implies the claimed product weak limit by step function approximation. The argument works along every sequence \(N\to\infty\).

Because \(f(k+1)=f(k)+g(k)\) and \(f(k-1)=f(k)-g(k)+\delta_k\), integer parts cancel and
\[
 D_k=\lceil U_k+V_k\rceil+\lceil U_k-V_k+\delta_k\rceil-2\lceil U_k\rceil .
\]
At \(0<U<1\) and \(0\le V<1\), both arguments inside the first two ceiling functions are positive for \(\delta>1\), while \(\lceil U\rceil=1\). Consequently \(D=0\) means both arguments are at most \(1\), or
\[
 U+\delta-1\le V\le1-U.
\]
As \(1<\delta<2\), these inequalities contain \(0\le V\le1\) automatically and allow exactly \(0<U\le(2-\delta)/2\) (endpoints may be included without affecting area). The full area is
\[
 \int_0^{(2-\delta)/2}(2-\delta-2U)\,dU
 =\frac{(2-\delta)^2}{4}.
\]
The set \(U=0\) has limit measure zero and is not assigned this formula. Uniformly over the band, \(\delta_k=2(k/L)^{-3}+O(L^{-2})\). Replacing the moving parameter by \(2t^{-3}\) changes the predicate only near the boundary hyperplanes \(U=0\), \(U+V=1\), and \(U-V+2t^{-3}=1\), which have product measure zero. More explicitly for any fixed positive strip width, sufficiently large \(N\) limits any difference to those strips, whose limiting measure tends to zero as their width tends to zero. The integral in statement 1 follows. Its value is strictly positive for every fixed \(a<b\) in the stated band. For any fixed \(\epsilon>0\), choose such a band contained in \((1,1+\epsilon)\); it contains a missing vertex for all large \(N\). Since \(k_*(N)>\lfloor L\rfloor\), the ratio conclusion follows.

## Cubes: a separate subsequence refinement

Let \(N=L^3\) with integer \(L\). For an integer \(i\ge0\), polynomial division gives
\[
 \left\lceil \frac{L^3}{L+i}\right\rceil
 =L^2-Li+i^2-\lfloor\varphi(i)\rfloor,\qquad
 \varphi(i)=\frac{i^3}{L+i}.
\]
For \(x\ge0\), the function \(\varphi\) is increasing, and
\[
 0\le\varphi'(x)=\frac{x^2(3L+2x)}{(L+x)^2}\le\frac{3x^2}{L}.
\]
Thus for \(1\le i\) and \(i+1<\sqrt{L/3}\), the two neighboring differences of \(\varphi\) belong to \([0,1)\); the corresponding floor differences each belong to \(\{0,1\}\). This forces \(D_{L+i}=2-\Delta^2\lfloor\varphi(i)\rfloor\ge1\). Localization applies since \(L+i=L+O(\sqrt L)\), and establishes the liminf lower bound.

For the upper bound let \(j=3m\ge3\), \(L=3j^2-j+1\). In this construction \(\varphi'(j)<1\): subtracting its numerator \(j^2(9j^2-j+3)\) from its denominator \((3j^2+1)^2\) yields \(j^3+3j^2+1>0\). Also \(\varphi''(x)=2-2L^3/(L+x)^3\ge0\), so every neighboring difference before \(j\) is less than 1. Hence every \(P_{L+i}\) with \(i<j\) is a vertex (and the already known initial result covers \(i\le0\)). On the other hand \(\lfloor\varphi(j-1)\rfloor=\lfloor\varphi(j)\rfloor=m-1\) and \(\lfloor\varphi(j+1)\rfloor=m+1\): the first is \(m-1+(3j-1)/(3j^2)\) before flooring, the second is \(m-j/[3(3j^2+1)]\), and the last exceeds \(m+1\) by \((7j/3-1)/(3j^2+2)\) before flooring, a number in \((0,1)\). Thus \(D_{L+j}=0\) and \(k_*(L^3)=L+j\). Since \(j/\sqrt L\to1/\sqrt3\), this is the matching sequence. There is no claim on a general upper bound of order \(\sqrt L\), even on all cubes.

## Prior work and checks

[D. Alcántara, M. Blanco, F. Criado, and F. Santos, *On the convex hull of integer points above the hyperbola*](https://arxiv.org/abs/2501.19193) studied this integer hull; [A. Balog and I. Bárány, *The integer hull of the set \(\{(x,y)\in\mathbb R^2:xy\ge N\}\)*](https://doi.org/10.1007/s44146-026-00287-w) explicitly used the initial chain with \(k\le N^{1/3}\) in their introduction. The fixed-band proportion here is a local result. [S. W. Graham and G. Kolesnik, *Van der Corput's Method of Exponential Sums*](https://doi.org/10.1017/CBO9780511661976.002), Chapter 2, provides the classical derivative estimates. No priority claim.

Direct lower-hull construction agreed with the localized criterion on 2,913 selected pairs \(1000\le N\le1250,\ 2\le k<1.2599N^{1/3}\). The equality construction for cubes was checked at all 333 positive multiples \(j=3,\ldots,999\). As a numerical check only, on the band \([1.05,1.25]\), the integral equals about \(0.02413975\); for \(N=100000^3+1999\) the exact normalized missing count is about \(0.02355\) (up to the negligible endpoint change from replacing \(N^{1/3}\) by 100000). The limits and cube bounds come from proofs, not these examples.
