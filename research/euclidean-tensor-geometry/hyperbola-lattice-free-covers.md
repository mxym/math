# Sharp lattice-free covers of hyperbola arcs

Let $N\ge2$ be an integer and $I=[A,B]\subseteq[1,N]$ a positive-length rational interval. Set
$$
\Gamma_N(I)=\{(x,N/x):x\in I\}.
$$
A cover in this note consists of convex sets disjoint from **all** of $\mathbb Z^2$, including on their boundaries. We count the sets in a cover of the real arc, not the number of lattice points below the curve.

## 1. Results

Write $R=N^{1/3}$. If the arc contains no lattice point, it has a convex lattice-free cover of size $O(R\log N)$. There are two sharp regimes:

- **Fixed relative width in a balanced window.** If $A,B\asymp\sqrt N$ and $B-A\gg \sqrt N$ with fixed comparison constants, the minimum cover size is $\Theta(R)$.
- **Many dyadic scales.** If $I$ contains $[2\lceil R\rceil,\lfloor\sqrt N\rfloor]$ for large $N$, the minimum cover size is $\Theta(R\log N)$.

The lower bounds allow arbitrary convex sets, with no assumptions on their descriptions, whether they are closed, or whether they meet the arc in a single interval. If there is a lattice point on the arc there is no such cover.

For the upper bounds one can use bounded rational polygons with a constant number of halfplanes each and one designated strip of constant width in a primitive integer direction. Each piece has $O(\log N+\operatorname{size}(A,B))$ bits. A deterministic verifier runs in time polynomial in the **combined** binary length of $N$, the endpoints, and the explicit list of pieces. The existence proof does not supply a short list or a construction running in time polynomial in the binary length of $N$ alone. The bounds concern this geometric certificate format, not general computation or compressed proofs.

## 2. Lower bound from flatness and tangent slopes

Let $f(x)=N/x$. For one convex covering set, discard it from the measure calculation if it meets the arc in at most two points. Otherwise take the closed convex hull of its hit points. It is compact, with nonempty interior by strict convexity of $f$. Its interior agrees with that of the hull before taking closure, which is contained in the original convex set, so it has no interior lattice point. Planar flatness puts this hull, and thus all of the original hit points, in a strip
$$
a x+b y\in[L,L+w],\qquad (a,b)\in\mathbb Z^2\text{ primitive},\quad w\le W,
$$
where $W$ is an absolute constant; $W=3$ suffices. We henceforth use the strips as supersets, regardless of the geometry of the original intersections.

Consider a band $[X,2X]$ with $X\ge R$ and $2X\le\sqrt N$. The same argument works for a fixed-length-fraction subinterval of $[X,2X]$ when $X\asymp\sqrt N$. Write
$$
S=\frac N{X^2},\qquad h=\frac{KX}{R},
$$
where $K$ is a sufficiently large fixed constant. In the first regime $S\ge1$; in the second it is bounded below by a fixed positive constant.

Set $g(x)=a x+b f(x)$. The inverse image of the strip along the arc has at most two interval components, since $g$ is linear or strictly convex or concave. If $b=0$, this preimage has length at most $W$. Otherwise reverse signs to arrange $b>0$. Suppose a component in the specified band has length at least $h$. Every $x$ in the component belongs to a length-$h$ subinterval of it. On that interval $g''\ge bN/(4X^3)$. For a function of second derivative at least $\mu$, the average of the endpoint values exceeds the midpoint value by at least $\mu h^2/8$. Since the range of $g$ here has width at most $W$,
$$
b\le Q:=\frac{32W X^3}{Nh^2}=\frac{32W X}{K^2R}.
$$
The mean value theorem supplies a point $t$ in the subinterval with $|g'(t)|\le W/h$. Because $|t-x|\le h$ and $|f''|\le 2N/X^3$, this gives
$$
\left|\frac ab-\frac N{x^2}\right|\le \frac{W}{bh}+\frac{2Sh}{X}.
$$

For each $1\le b\le Q$, only $O(bS)$ integers $a$ can satisfy this inequality for an $x$ in the band. Indeed $N/x^2$ is between $S/4$ and $S$, $h\ge K$, $h<X$ for large $N$, and $S$ has a positive lower bound. Thus the set of all $x$ in any strip component of length at least $h$, under the map $x\mapsto N/x^2$, lies in a union of slope intervals of total length
$$
O\!\left(\frac {SQ}{h}+\frac {S^2 Q^2 h}{X}\right).
$$
The absolute derivative of this map is at least $S/(4X)$. The exceptional horizontal measure is therefore
$$
O\!\left(X\left(\frac Qh+\frac {S Q^2h}{X}\right)\right)=O(X/K^3).
$$
The second term also has order $K^{-3}$ after normalization, using $N=R^3$.

Choose $K$ so that the exceptional set has measure less than half the band length, or half the length of the fixed-fraction subinterval being considered. Outside this set each strip covers at most $2h$ of horizontal length. Covering that remaining length takes $\Omega(R)$ pieces. Any fixed relative-width balanced window contains a subinterval of this form, with its length fraction bounded below by a positive constant.

For the logarithmic bound, partition the indicated range between scales $R$ and $\sqrt N$ into $\Theta(\log N)$ whole dyadic bands. A connected component of a single strip's full inverse image along the arc cannot contain any such band. If $b=0$, its width over $[X,2X]$ would be at least $X$; otherwise the same second derivative estimate with $h=X$ forces width at least $|b|N/(32X)$. Both exceed $W$ for all large $N$ in this range. A component meeting three band interiors would contain the middle band. Each strip therefore meets the interiors of at most four bands, two per component. Counting the $\Omega(R)$ pieces needed per band proves the lower bound $\Omega(R\log N)$.

## 3. Upper bound from the lower integer hull

Consider the lower convex chain of the points
$$
(j,\lceil N/j\rceil),\qquad 1\le j\le N.
$$
Its vertices have increasing $x$ and nonincreasing $y$; after omitting collinear points the edge slopes are strictly increasing. For an edge let $\ell(x)$ be its line. Over the edge's horizontal interval there is no lattice point with $y\ge f(x)$ and $y<\ell(x)$, since each $(j,\lceil N/j\rceil)$ lies on or above the chain.

Clip each edge interval to $I$ and discard zero-length pieces. On the clipped interval the gap $\ell-f$ is strictly positive. This holds by strict convexity in the interior of the original edge; at any lattice vertex inside $I$ it holds by the assumption on the arc. The gap is concave, so its positive minimum is attained at an endpoint and is rational. Take a positive rational $\eta$ smaller than that minimum. The region
$$
K=\{(x,y):x\text{ in the clipped interval},\quad f(x)\le y\le \ell(x)-\eta\}
$$
is compact, convex, lattice-free, and contains the required subarc. Taking half the endpoint minimum for $\eta$ keeps the description lengths $O(\log N+\operatorname{size}(A,B))$.

For completeness the upper count follows from an anisotropic primitive-vector estimate. Restrict attention to edges with both endpoints in a dyadic band $[X,2X]$ and write $Y=N/X$. The sums of the positive horizontal and negative vertical displacements are respectively at most $X$ and $O(Y)$. Apart from at most one horizontal edge, the primitive edge directions $(a,b)$ are positive integral pairs and distinct. With $\tau=N^{-1/3}$, there are $O(1/\tau)$ edges whose displacement $(\Delta x,-\Delta y)$ satisfies $\Delta x/X+(-\Delta y)/Y>\tau$. The other primitive pairs lie in $[1,\tau X]\times[1,\tau Y]$, so their count is at most $\tau^2XY=R$. At most one edge crosses any band boundary in its interior. This yields $O(R\log N)$ on the entire range. A fixed balanced window uses $O(1)$ bands and at most two overhanging boundary edges, giving $O(R)$.

## 4. Rational polygons and verification

We can replace each region $K$ from Section 3 by a rational polygon while keeping the same piece count. Write $n=\log N+\operatorname{size}(A,B)$. Its clipped horizontal interval has positive rational width at least $2^{-O(n)}$, as does the positive minimum vertical width of $K$. The curve and affine roof on that interval both have slopes bounded in absolute value by $N$. Centering at the horizontal midpoint and the middle of its vertical width produces an interior ball of radius at least $2^{-O(n)}$. Flatness gives a primitive integer direction $u=(u_1,u_2)$ in which $K$ has width at most $W$; the ball bounds $\|u\|$ by $2^{O(n)}$.

The extrema of $u\cdot(x,y)$ on $K$ are either rational values at endpoint or roof vertices, or an extremum on $y=N/x$. A nonendpoint extremum on the latter boundary has value $\pm 2\sqrt{u_1u_2N}$, with $u_1u_2>0$. All rational values have $O(n)$ bits. All the displayed square-root values have magnitude $2^{O(n)}$, and if one differs from a neighboring integer, its distance from that integer is at least $2^{-O(n)}$ by rationalization. Therefore we can choose rational outer strip boundaries $\alpha,\beta$, of $O(n)$ bits, without adding any new integer level of $u\cdot(x,y)$. One can take a sufficiently fine dyadic rational between an extremum and its next strictly exterior integer. This gives a strip of width at most $W+2$ containing $K$.

For each integer level $t$ inside that strip, $K\cap\{u\cdot(x,y)=t\}$ is a closed segment, possibly a point. If there are no integer levels this part is void. Because $u$ is primitive, the lattice on the corresponding line is a translate of $\mathbb Z(u_2,-u_1)$. The segment contains no lattice point, so it lies strictly between two consecutive lattice points on the line. Both points have coordinates of size $2^{O(n)}$, using the bounding box of $K$ and the spacing $\|u\|$.

Each bracketing lattice point is excluded by a rational halfplane that contains $K$. Use one of the original linear bounds if it is violated. If not, the point $z=(x_z,y_z)$ lies below the curve with $x_z\ge1$, and the tangent inequality
$$
y\ge 2N/x_z-(N/x_z^2)x
$$
is valid for $K$ and excludes $z$. The two halfplanes restricted to the line trap its feasible points strictly between the consecutive lattice points. Combining these inequalities over the constant number of levels, a bounding box, and the strip gives the required constant-facet rational polygon. The inequalities all have $O(n)$ bits.

**Verification.** Each piece specifies its rational $x$-interval and the polygon inequalities including its designated strip. Check that the declared intervals are subintervals of $I$ and the strip is properly ordered. A halfplane $a x+b y\le c$ contains the associated subarc exactly when $a x^2-cx+bN\le 0$ throughout that interval, since $x>0$. Check its endpoint values and, when the quadratic is concave and its vertex lies inside, the value at that vertex. Check primitivity of the strip normal and that its width is at most the fixed bound. There are only constantly many integer levels to examine. On each affine line, the extended Euclidean algorithm gives one integer point, and all integer points are parametrized by adding integer multiples of its primitive direction. The polygon inequalities then give an interval of rational bounds on the integer parameter, or immediate infeasibility. Rational floors and ceilings decide emptiness. Finally check that the declared subintervals cover $I$. These are exact operations on the complete binary input and certificate; they do not construct the cover.

## Related work and checks

- [Balog and Bárány's theorem on the integer hull above the hyperbola](https://doi.org/10.1007/s44146-026-00287-w), Theorem 1.1, gives the sharp global integer-hull scale used in the upper construction. Sections 6–7 also use planar flatness and dyadic scales for area estimates of specific hull-edge caps. The lower bound here concerns arbitrary convex enclosures of the arc and uses the measure of exceptional tangent slopes and the number of bands one enclosure can meet. The global hull scale and flatness theorem are not new.
- [Hurkens, *Blowing up convex sets in the plane*](https://doi.org/10.1016/0024-3795(90)90010-A), gives the planar flatness constant. The polygonal argument in Section 4 uses flatness with strict exclusion of boundary lattice points and tracks coefficient lengths for these roofs.
- Exact rational checks covered 7,700 halfplane/arc calculations on synthetic geometric parameters. A separate 6,000 affine lattice slices matched the one-parameter emptiness criterion against direct finite grid enumeration. Neither check is a premise of the proof.
