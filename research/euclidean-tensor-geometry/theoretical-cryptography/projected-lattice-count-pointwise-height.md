# Pointwise height of exact projected lattice-point counts

Mathematical research note. The statement concerns the numeral returned by a single fixed-format exact count and its direct or greatest-common-divisor readout. It is not a factoring or circuit complexity lower bound.

## Statement

Fix nonnegative visible and hidden dimensions $t,s$, constraint count $m$, and RHS degree $d$. At a particular integer $N\ge2$, choose integral $A,B,b_0,\ldots,b_d$ with $m$ rows, $s$ columns in $A$, $t$ columns in $B$, and entries bounded in magnitude by $H\ge2$. Let

$$
P_N=\{(x,y)\in\mathbb R^s\times\mathbb R^t: Ax+By\le b(N)\},\quad b(X)=\sum_{j=0}^d b_jX^j,
$$

which need not be bounded as a real polyhedron. Define

$$
G_N=\#\{y\in\mathbb Z^t:\ \exists x\in\mathbb Z^s,\ (x,y)\in P_N\}.
$$

Assume the set of projected integer points is finite. There is a constant $C$, depending only on the fixed format, so that
$G_N=L(N)/D$ for some $L\in\mathbb Z[X]$, $D\in\mathbb Z_{>0}$, with $\deg L\le td$ and $\|L\|_1,D\le(H+1)^C$. This is pointwise, with no common parameter progression or stabilization threshold. The matrices can be chosen anew at every $N$, by any process, subject only to the height bound, and the representing $L,D$ may also vary.

In particular, for composite $N$ with every prime factor exceeding $2(H+1)^C$, neither $G_N$ itself nor $\gcd(N,G_N)$ is a proper divisor. For $H\le(1+\log N)^a$ with fixed $a$, this includes every sufficiently large semiprime whose two factors are fixed positive powers of $N$ or larger. The hypothesis does not apply to arbitrary binary coefficient sizes or to an unbounded number of child variables, constraints, or coefficient stages.

## 1. Finite projections and unbounded hidden fibers

The count is zero if there are no integral feasible points. Otherwise, a finite set of projected integer points forces the **real** projection to be bounded. Indeed, the recession rays of a rational polyhedron may be taken rational, and its projection is unbounded only if some such ray projects nontrivially, by the finite vertex-and-ray representation of polyhedra. An integer multiple of that ray could be added repeatedly to any feasible integral point, giving infinitely many different projected integer points.

For bounded real projection, eliminate the $s$ hidden variables by Fourier–Motzkin. Since the format is fixed, the visible inequalities have small-height normals and RHS polynomials still of degree $\le d$. Cramer's rule on the bounded visible polytope gives $\|y\|_\infty\le H^{O(1)}(1+N)^d$.

Take any such integral $y$ with an integral witness $z$. Intersect the fiber with the closed coordinate orthant containing $z$. The intersection has a real vertex: the linear functional given by the sum of the absolute coordinate values on that orthant attains its minimum on a compact face, whose vertex is also a vertex of the intersection. The active rows at this vertex give $\|v\|_\infty\le H^{O(1)}(1+N)^d$ by Cramer's rule. The sign-cone rounding argument of Section 3 then gives a feasible integer point within $H^{O(1)}$ of $v$; that argument only needs a real vertex, an integer point, and full column rank, which the orthant rows ensure. It does not require a bounded fiber.

Thus adding the single uniform coordinate box $|x_i|\le H^{O(1)}(N+1)^d$ preserves the projected integer set. Its bound can be taken to be an integer polynomial with the same degree and coefficients of height $(H+1)^{O(1)}$. The real visible variables were already bounded. The remaining proof works with this bounded replacement of the original polyhedron.

## 2. Ordinary lattice counts with a common denominator for fixed normals

For fixed $t,d$ and a fixed bound on the size of a pool of integral normals $\mathcal A\subset\mathbb Z^t$, consider any bounded polytope in $\mathbb R^t$ using those normals and RHS polynomials in $N$ of degree $\le d$ with integer coefficients of magnitude at most $K$. Assume the normals have magnitude at most $K$ as well. The ordinary lattice count has a representation $F(N)/D_{\mathcal A}$ with $\deg F\le td$, numerator height $K^{O(1)}$, and a positive **common** denominator $D_{\mathcal A}\le K^{O(1)}$ depending only on the normals and dimension, not the right-hand sides or $N$. Constants may depend on the format. To see this:

* Let $\Delta$ be the product of the nonzero absolute determinants of all rank-$t$ subsets of the normal pool (empty product 1). A real vertex has $t$ independent active rows: otherwise a sufficiently short two-sided displacement in their common kernel contradicts extremality. Its coordinates therefore have the form $v_i=P_i(N)/\Delta$, with degree at most $d$ and small integer coefficients, by Cramer's rule.
* The primitive rays at every vertex occur in a fixed pool $\mathcal U$ consisting of the two orientations of the one-dimensional kernels of independent sets of $t-1$ normals. Each is an integral cofactor vector up to division by its content, so its coordinates are bounded by $K^{O(1)}$. This applies to lower-dimensional tangent cones in ambient dimension $t$ as well: at a relative interior point of a one-dimensional face, the active normals have ambient rank $t-1$. The zero-dimensional cone has no rays.
* A pointed tangent cone admits a ray-preserving simplicial fan triangulation by a triangulation of a transverse compact section. Partition into relative interiors of fan cones, including the origin. The number of components is constant because the ray pool size is. For a nonzero relative interior simplicial cone with independent generators $u_1,\ldots,u_r$, its lattice transform after translation by $v$ is

$$
\frac{\sum_{y\in(v+\Pi)\cap\mathbb Z^t}z^y}{\prod_{i=1}^r(1-z^{u_i})},\qquad
\Pi=\left\{\sum_{i=1}^r\theta_i u_i:\ 0<\theta_i\le1\right\}.
$$

Indeed each positive ray coefficient decomposes uniquely as a nonnegative integer plus a number in $(0,1]$. For $r=0$, the same convention gives either $z^v$ or zero. The number of lattice points in the numerator is $K^{O(1)}$. For each numerator point $y$, the difference $y-v$ has magnitude $K^{O(1)}$, and denominator dividing $\Delta$ since $y$ is integral. Thus each coordinate of $y$ is also a small-height degree-$d$ polynomial evaluated at $N$ and divided by $\Delta$.
* Choose $w\in\mathbb Z^t$ of bounded size, depending on the finite ray pool, so $w\cdot u\ne0$ for every possible $u$ (a bounded grid larger than the number of hyperplanes suffices). In the Brion rational-function identity specialize $z_i=\exp(w_i u)$, and take the Laurent constant at $u=0$. The finite left-hand transform is regular and gives the count. A typical right-hand monomial has the form

$$
\frac{\exp(a u)}{\prod_i(1-\exp(c_i u))},\quad a=w\cdot y,\quad c_i=w\cdot u_i.
$$

The Laurent constant is a polynomial in $a$ of degree at most $r\le t$. Indeed each inverse contributes a simple pole, and only terms through order $r$ of the analytic factors and numerator are needed. The Taylor coefficients of $u/(1-e^{c_i u})$ through this order are fixed rationals times powers $c_i^{j-1}$, so denominators are bounded by a dimension-only integer times products of the $c_i$. Substituting $a=P(N)/\Delta$, a common denominator for all atoms divides a dimension-only integer times $\Delta^t\prod_{u'\in\mathcal U}|w\cdot u'|^t$. This depends only on $\mathcal A$, is $K^{O(1)}$, and also covers the zero-dimensional case. Each numerator and the sum over $K^{O(1)}$ points have the same height class.

Use [Brion’s theorem in the section on Brion’s formula in Beck–Haase–Sottile](https://arxiv.org/abs/math/0506466). That theorem and the generating-function/constant-term conversion are standard; the role here is a denominator shared across many different RHS cells, needed for the arithmetic height conclusion.

## 3. Projection: few normals even though the number of cells grows

A nonempty bounded $P_N$ forces $A$ to have rank $s$, because $Ah=0$ for $h\ne0$ would give a full line at any feasible $(x,y)$. Fix an integer $y$ whose fibre has an integral point $z$, and a real vertex $v$ of that bounded fibre. There is always an integral point $z'$ within $H^{O(1)}$ of $v$. Here is a direct use of the classical proximity mechanism. Let $\delta=z-v$, form the cone of directions whose scalar products with every row of $A$ have the same weak sign as those of $\delta$ (force zero for zero). This cone is pointed because $A$ has full column rank. Write $\delta=\sum_j\lambda_j u_j$ with $\lambda_j\ge0$ and at most $s$ small primitive integral ray generators, by conical Carathéodory and the same cofactor bound. Then
$z'=z-\sum_j\lfloor\lambda_j\rfloor u_j=v+\sum_j\{\lambda_j\}u_j$
is integral, and in every row $A_i(z'-v)$ lies between $0$ and $A_i(z-v)$ by sign compatibility. Thus $Az'\le b(N)-By$ and $z'$ has the desired distance. This is the usual Cook–Gerards–Schrijver–Tardos type proximity argument in the feasibility case; see [Sensitivity theorems in integer programming](https://ir.cwi.nl/pub/10057).

For an invertible subsystem $J$ of $s$ rows, a vertex candidate is

$$
v_J(y,N)=(V_J(N)+C_Jy)/\delta_J,\qquad \delta_J=|\det A_J|,
$$

with integral numerator, degree at most $d$ in $N$, and small coefficient heights. Let $M$ be the product of the $\delta_J$, hence $M\le H^{O(1)}$. Fix a residue $r\in[0,M-1]^t$ and write $y=r+Mu$, $u\in\mathbb Z^t$. Then

$$
\lfloor v_J(r+Mu,N)\rfloor
=\frac{V_J(N)+C_Jr-c_{J,r,N}}{\delta_J}+\frac{M C_J}{\delta_J}u,
$$

where $c_{J,r,N}$ is the coordinatewise remainder in $[0,\delta_J-1]$. The last matrix is integral.

Use candidates $x=\lfloor v_J\rfloor+a$ with $a\in\mathbb Z^s$ of magnitude bounded by the proximity estimate plus one, and test them in *all* original inequalities. An accepted candidate always gives an integral witness; conversely proximity to a feasible vertex supplies a candidate whenever the integral fibre is inhabited. No separate check of the vertex is necessary. For fixed $r$, the accepted $u$'s are the integer points in a union of $H^{O(1)}$ bounded polytopes. Each is the set of real $u$ satisfying those inequalities after substituting the affine candidate and clearing $\delta_J$, so it is bounded since $P_N$ is. Their normals lie in one pool of fixed cardinality, indexed by the choice of $J$ and the original constraint row, and crucially independent of $a$ and $r$. Their integral RHS polynomials in $N$ have degree at most $d$ and height $H^{O(1)}$; the bounded $c_{J,r,N}$ may vary.

To count the union without counting a witness twice, remove zero-normal tests by their truth value. For each remaining integer normal $\eta$, sort its distinct integer thresholds $h_i(N)$ at this $N$, and partition integer values of $\eta\cdot u$ into $(-\infty,h_1]$, $[h_1+1,h_2]$, and so on, ending at $[h_j+1,\infty)$. Combining these intervals over the fixed number of normals makes at most $H^{O(1)}$ cells with disjoint sets of integer points. Each cell uses at most twice the normal-pool size, drawn from the pool and its negatives; each finite endpoint is one original RHS polynomial or that polynomial plus one. Every inequality has a fixed truth value on each real cell. Retain cells satisfying at least one candidate's inequalities; these cells are bounded by inclusion in that candidate polytope. The real gaps between $h_i$ and $h_i+1$ are irrelevant to integer coverage. Now apply Section 2 with the same normal pool and hence common denominator across every retained cell AND every residue $r$. The number of residues $M^t$ is polynomial in $H$. Summing these small-height polynomials preserves the stated small height and degree, without a product of $H^{O(1)}$ unrelated denominators. The $s=0$ case is Section 2, and $t=0$ is just a zero/one count.

## 4. Arithmetic readout and prior art

Write $H_0=(H+1)^C$ with $C$ chosen to dominate all height bounds. If every prime of $N$ exceeds $2H_0$, $D$ is a unit modulo $N$, and $L(N)\equiv L(0)\pmod{N}$. If $L(0)\ne0$, $|L(0)|\le H_0$, so the gcd is 1; if $L(0)=0$, the gcd is $N$. A constant-count representation is too small to give a proper divisor directly. For nonconstant $L$, leading term dominance gives $|L(N)|>N/2$, so any positive value $L(N)/D>N/(2H_0)$ is larger than the largest possible proper divisor. The argument also allows repeated prime powers and multiple prime divisors as long as all primes exceed the bound.

[Barvinok–Woods](https://arxiv.org/abs/math/0211146) (Theorem 1.7; evaluation in Theorem 2.6) prove efficient fixed-dimensional projected counting via short rational generating functions; [Verdoolaege–Woods](https://arxiv.org/abs/math/0504059) (Corollary 1.13 and its proof) connect projected counts with piecewise step-polynomial descriptions. [Bogart–Goodrick–Woods](https://arxiv.org/abs/1608.08520) (Theorem 1.15, especially properties 2–3) prove eventual quasipolynomial counting and selection for fixed one-parameter Presburger families. The [earlier fixed-schema note](./parametric-presburger-one-factor-obstruction.md) derived a one-feasible-point obstruction for fixed schemas via BGW. The claim here is narrower in syntax than general quantified Presburger but stronger in the particular counting/height direction: project distinct points, permit arbitrary per-input bounded-height integer coefficients, prove a uniform pointwise denominator and numerator bound with no shared eventual period or threshold, and read it as an immediate proper-factor/GCD obstruction. Priority not claimed beyond this checked comparison. This is not an obstruction to arbitrary post-processing of counts, to nonpolyhedral constraints, to dimension or constraint counts growing with the input, or to fixed-dimensional polytopes where coefficients, though binary-short, are numerically large enough.
