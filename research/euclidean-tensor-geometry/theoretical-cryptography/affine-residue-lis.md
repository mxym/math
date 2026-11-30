# Longest increasing subsequences of binary-length affine residue lists

Let $N\ge2$, $L\ge1$, and $a,b\in\mathbb Z$ be given in binary. The list is specified implicitly by
$$
y_i=(a i+b)\bmod N,\qquad 0\le i<L,
$$
using representatives in $[0,N-1]$. Increasing means strictly increasing; no coprimality or distinctness promise is imposed.

**Theorem.** The exact longest increasing subsequence length is computable in deterministic time polynomial in the binary input size. In the same bit bound one can find an optimal subsequence in compressed form: one starting point $(i,y_i)$, at most three distinct positive step vectors $(\Delta i,\Delta y)$, and their binary repetition counts. This is a result for this implicit affine list, not for general succinct sequences.

## 1. An exact fixed-dimensional optimization

Use the lattice basis matrix
$$
B=\begin{pmatrix}1&0\\a&N\end{pmatrix},\qquad
\mathcal R=[0,L-1]\times[0,N-1].
$$
The graph of the list is the intersection of $\mathcal R$ with $(0,b)+B\mathbb Z^2$. Each first coordinate in that interval gives exactly one point, including when values repeat. Define the bounded rational polygon
$$
Q=\{z\in\mathbb R^2:1\le (Bz)_1\le L-1,\quad 1\le(Bz)_2\le N-1\},
\qquad
P=\operatorname{conv}(Q\cap\mathbb Z^2).
$$
Here $P$ is the **integer** hull of possible positive steps in lattice coordinates. Replacing it by $Q$ would not work: for $N=7,a=5,b=0,L=3$ the physical list is $0,5,3$, but the endpoint difference $(2,3)$ has both coordinates at least two and passes the two-step test with $Q$.

For $m\ge1$, the list has an increasing subsequence of length $m+1$ if and only if there are $z_0,w\in\mathbb Z^2$ with
$$
(0,b)+Bz_0\in\mathcal R,\qquad
(0,b)+B(z_0+w)\in\mathcal R,\qquad w\in mP.
$$
Necessity follows by adding the $m$ step vectors in lattice coordinates. For sufficiency, the two-dimensional integer decomposition property writes $w$ as exactly $m$ lattice points of $P$; a constructive version is given below. Each such point lies in $Q$. After applying $B$, both physical coordinates increase strictly at each step. Every intermediate point lies coordinatewise between the two endpoints, so stays in $\mathcal R$, and every point stays in the same lattice coset. This works for **any** ordering of the steps.

The bounded two-dimensional integer hull is computable by [Harvey, *Computing Two-Dimensional Integer Hulls*](https://doi.org/10.1137/S009753979528977X), with polynomial-size inequalities; once $P=\{z:Cz\le d\}$ is known, $w\in mP$ uses $Cw\le md$. Empty, singleton, and segment cases can also be distinguished by two-variable integer optimization: after a feasibility test, coordinate extrema either give a singleton or identify two distinct points, and testing extrema normal to their joining line determines whether all points are on that line. In the collinear case optimizing along the line supplies the two endpoints. Equalities can be retained as pairs of inequalities. Alternatively, the polynomial vertex bound of [Cook, Hartmann, Kannan and McDiarmid](https://www.math.uwaterloo.ca/~bico/papers/ippoints.pdf) and two-variable integer optimization suffice to obtain the full hull: for each edge of a tentative hull of known true vertices, maximize its outward normal over the integer points of $Q$, breaking ties lexicographically. If the edge misses any points, this returns a new true vertex. Each round adds a vertex or certifies all edges, so the number of calls is polynomial. The endpoint test is an integer linear program in four integer variables, covered by [Lenstra's fixed-variable theorem](https://doi.org/10.1287/moor.8.4.538). It is monotone in $m$ by deleting points from a chain. Binary search over $0\le m\le\min\{L-1,N-1\}$ and one optimal endpoint witness give the exact length $m+1$. When $P$ is empty or the optimum is $m=0$, the first list element suffices as the witness.

## 2. Constructing a three-step certificate without a full triangulation

The following planar fact gives a constructive form of the decomposition used above. Let $P$ be an integral polygon with binary vertices, $m\ge1$ binary, and $w\in mP\cap\mathbb Z^2$. We seek at most three points of $P\cap\mathbb Z^2$ with multiplicities adding to $m$ and weighted sum $w$. Work with the target $u=w/m$.

For a point the assertion is immediate. For a segment with endpoints $v_0,v_1$, use the primitive direction $e=(v_1-v_0)/g$, with $g$ the gcd of the absolute coordinate differences. Write $w-mv_0=j e$ with integral $j$, since the direction vector is primitive. Express $j$ as $m k+r$ with $0\le r\le m$ and $0\le k<g$, allowing $k=g-1,r=m$ at the upper endpoint. The adjacent lattice points $v_0+k e$ and $v_0+(k+1)e$ with weights $m-r,r$ give the desired result.

Otherwise triangulate the polygon using its **listed vertices only** by a fan, and retain one triangle $T=(v_0,v_1,v_2)$ containing $u$. No lattice points in its interior have been enumerated. Put $D=|\det(v_1-v_0,v_2-v_0)|$. If $D>1$, choose an ordinary coordinate basis vector $e_i$ not in the sublattice spanned by the two edge vectors; one must exist since the index is $D$. Reduce it into the half-open fundamental parallelogram by subtracting the floors of its two coordinates in the edge basis. The remainder has coordinates $\alpha,\beta\in[0,1)$, not both zero. If $\alpha+\beta\le1$, translate the remainder by $v_0$; otherwise take its complement in the parallelogram and translate by $v_0$. This gives a nonvertex lattice point $x\in T$.

We can make every barycentric coordinate of $x$ at most $2/3$. If one at vertex $v_j$ is larger, write it as $1-\eta$ with $0<\eta<1/3$. Replace $x$ by
$$
v_j+h(x-v_j),\qquad h=\left\lfloor\frac{2}{3\eta}\right\rfloor .
$$
Here $1/3<h\eta\le2/3$, so the new $v_j$ coefficient and each of the other two coefficients are at most $2/3$, and the new point still lies in the triangle. Subdivide at this point, discarding degenerate children. Each child determinant is its opposite barycentric coordinate times $D$. Retain a positive-area child containing $u$; its determinant is at most $2D/3$.

All subsequent vertices remain within the initial triangle; arithmetic uses exact determinants, rational coordinates and integer floors. Thus all coordinate bit sizes stay polynomial, and after $O(1+\log D)$ refinements the retained triangle has determinant $1$. This tracks only the triangle containing the target, not a full unimodular triangulation. For its vertices $v_0,v_1,v_2$, the edge-basis coordinates $k_1,k_2$ of $w-mv_0$ are now integers. Containment of $u$ gives $k_1,k_2\ge0$, $k_1+k_2\le m$. The weights $m-k_1-k_2,k_1,k_2$ are the three required multiplicities.

Apply this to the optimal endpoint witness. Report the starting point, the physical vectors $Bv_j$ and their nonzero counts. Both the number of calls to fixed-dimensional arithmetic procedures and the bit length of this output are polynomial in the binary input. No expansion into $m+1$ explicit list positions is part of the claim.

## Context and checks

The two-dimensional integer decomposition property follows from the standard unimodular-triangulation fact, e.g. [Bruns, Gubeladze and Trung, Proposition 1.2.4](https://page.mi.fu-berlin.de/lapinou/lehre/bgt.pdf). Harvey's hull construction and Lenstra's integer optimization are established subroutines. General fixed-dimensional multiset-sum problems can also be treated with [Goemans and Rothvoß's integer-cone framework](https://arxiv.org/abs/1307.5108). This note uses the specific reduction of affine-list chains to endpoints and the planar determinant-reducing refinement to construct at most three step types. It makes no claim about general sequence representations or integer factorization.

For $2\le N\le18$, all $a,b\bmod N$ and $1\le L\le N+3$, explicit list dynamic programming agreed with the endpoint/integer-hull characterization in 35,564 cases. Separately, exact reconstruction was tested on 2,600 lattice triangles with rational targets given as averages of lattice points with large binary weights. In 2,000 tests the edge parameters could have 80 bits, and the maximum observed refinement depth was 168. These are supplementary checks, not a proof by enumeration.
