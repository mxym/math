# Integral polynomial maps between fixed product fibers

## Formulation

Given a positive integer $N\ge2$, the product fiber $\prod_{i=1}^r x_i=N$ has obvious integral points such as $(N,1,\ldots,1)$. One might try to move such a point to a different multiplicative decomposition by a polynomial transformation satisfying the product relation identically. The following classifies this particular class of transformations, without a degree bound.

Write
$$
R_{r,N}=\mathbb Z[x_1,\ldots,x_r]/(x_1\cdots x_r-N),\qquad r\ge2.
$$
A tuple of elements of $R_{r,N}$ with product $M$ describes an integral polynomial map to the product-$M$ fiber. This is an identity in the coordinate ring, not merely an equality checked on a finite set of integer inputs.

**Proposition.** Let $M\ge1$, and suppose $f_1\cdots f_s=M$ in $R_{r,N}$. There are unique integers $b_j\ne0$ and vectors $u^{(j)}\in\mathbb Z_{\ge0}^r$ with $\min_i u_i^{(j)}=0$ such that
$$
f_j=b_j x^{u^{(j)}}.
$$
Moreover there is an integer $k\ge0$ with
$$
\sum_{j=1}^s u_i^{(j)}=k\quad(1\le i\le r),\qquad
N^k\prod_{j=1}^s b_j=M.
$$
Conversely these conditions suffice.

**Proof.** Every monomial reduces to $N^a x^u$ with $\min_i u_i=0$ by removing the common exponent $a$ from all variables. These reduced monomials are a basis over $\mathbb Z$. Indeed the substitution
$$
x_r\ \longmapsto\ N/(x_1\cdots x_{r-1})
$$
sends $x^u$ to $N^{u_r}$ times the Laurent monomial of exponent vector $(u_1-u_r,\ldots,u_{r-1}-u_r)$. Distinct nonnegative $u$ with minimum zero give distinct exponent vectors, so their images are independent. The same substitution after adjoining $\mathbb Q$ gives the full Laurent ring $\mathbb Q[x_1^{\pm1},\ldots,x_{r-1}^{\pm1}]$.

Because $M\ne0$, each $f_j$ is a unit in this rational Laurent ring. A Laurent unit has just one supported monomial: order the exponent vectors lexicographically, so in a product the least and greatest exponents add, with nonzero extreme coefficients. The range between those exponents cannot vanish unless the range of each factor vanishes. Applying the integral basis description to a one-monomial Laurent element gives the unique $b_j,u^{(j)}$ above. The exponent of the product is zero, so for every $i<r$ the sum of the $i$th coordinates of the $u^{(j)}$ equals the corresponding sum for coordinate $r$. Write this common value as $k$. The product is then $N^k\prod_j b_j$ in the integral ring, proving necessity. The same multiplication shows sufficiency. $\square$

## Consequences and scope

When $M=N$, necessarily $k=0$ or $1$.

- If $k=0$, every output is a constant and the constants already specify a multiplicative decomposition of $N$.
- If $k=1$, each original variable occurs exactly once among the output monomials, with exponent one, and all $b_j=\pm1$ with product one. Thus the outputs group disjoint subsets of the original factors, possibly with empty groups and signs. At $(N,1,\ldots,1)$ any all-positive output is again trivial: its entries are one copy of $N$ and the rest ones.

More generally, at $(N,1,\ldots,1)$ an output coordinate in the proposition is $b_j N^{u^{(j)}_1}$. For a readout by gcd with $N$, a positive exponent gives gcd $N$; an exponent zero contributes exactly the gcd already present in $b_j$. So permitting a different target product $M$ does not make the monomial part supply a new proper gcd.

This is a restriction on identities holding on the full affine fiber. It is not a statement about arbitrary algorithms, rational computations with denominators allowed to vary with the input point, reduction and division modulo an integer, or polynomials tailored to agree only on finitely many integer points. It is not an integer-factorization algorithm or complexity lower bound. The rational-torus Laurent description is standard (see Cox–Little–Schenck, *Toric Varieties*, [Section 1.1](https://pi.math.cornell.edu/~tsh/cornell-only/cox-little-schenck-toric.pdf)); the integral normalization and exact consequences are proved above directly.
