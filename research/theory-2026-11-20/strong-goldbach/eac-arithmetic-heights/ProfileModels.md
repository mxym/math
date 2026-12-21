# Why the interval of divisor comparisons leaves both alternatives possible

This is a test of the information supplied by the divisor-logarithm comparisons, **not** a sequence of integers, a model of Dirichlet zeros, or a counterexample to Goldbach. The distinction concerns the simultaneous ranks of the two summands. A [previous one-sided parity construction](../cubic_parity_model/Proof.md) used a presieved sequence of actual integers against one genuine factorization. Here both variables are lists of positive real numbers that sum to one.

For a rank $k\ge1$ use the positive measure
$$
              d\lambda_k(\mathbf x)=
        \frac{dx_1\cdots dx_{k-1}}{k!\,x_1\cdots x_k},\qquad
        x_i>0,\quad \sum x_i=1 .
$$
The last coordinate is determined and $\lambda_1$ has unit mass at $(1)$. Let $\lambda$ be their direct sum. These measures need not have finite total mass. A coordinate stands for the logarithm of one prime divided by the logarithm of the scale. In particular a rank-one pair is the analogue of a prime pair. Use
$$
       Z_z(\mathbf x)=\prod_i(1-e^{-z x_i}),\qquad
       J_{\mathbf x}(f)=\sum_{D\subset\{1,\ldots,k\}}(-1)^{|D|}
                                 f\left(\sum_{i\in D}x_i\right).
$$

**Proposition 34.** For every $h\in[0,37/76]$ there is a joint nonnegative measure with density at most 2 relative to $\lambda\otimes\lambda$ having the following properties.

1. Its prime-pair mass is zero.
2. For every smooth compactly supported $\Phi(u,v)$ with support in $u+v<39/38$, the integral of $(J_{\mathbf x}\otimes J_{\mathbf y})(\Phi)$ is $\partial_u\partial_v\Phi(0,0)$. This is the complete limiting comparison at that level, including tests that do not factor. The comparison also holds with any fixed number of marked coordinates as described below.
3. Its diagonal integral $F(z)=\int Z_z(\mathbf x)Z_z(\mathbf y)$ has
$$
        \limsup_{k\to\infty}|F(k)/k^2-1|^{1/k}=\exp(-2+2h).            \tag{1}
$$
For $h=0$ it gives the exact second alternative of [Theorem 30](ShiftRigidity.md). For **every** $h>0$ it has positive mass on pairs of equal parity bounded away from all coordinate faces. Thus it gives the first alternative, even for $h$ arbitrarily close to zero.

The exponent interval from $e^{-2}$ through $e^{-39/38}$ is therefore fully realized in this class under the comparisons in item 2. The model does not force $n+r=N$, impose all residue constraints on the primes, or account for the interaction of different integer targets.

## 1. Two exact transforms

The two univariate identities are
$$
           \int Z_z\,d\lambda=z,\qquad
           \int (-1)^k Z_z\,d\lambda=-z e^{-z}.                     \tag{2}
$$
For a proof allow the sum of the coordinates to be $t>0$ in the definition of each simplex, with the same density convention. The two answers become $z$ and $-z e^{-zt}$. Indeed the rank-$k$ integral is the $k$-fold additive convolution of $(1-e^{-zx})/x$ on the positive line, divided by $k!$. For real $z>0$ its Laplace transform at $s>0$ is $(\log(1+z/s))^k/k!$, by integration in $z$. Summing from $k=1$ gives $z/s$ or $-z/(s+z)$ and inversion gives the claim. For fixed $t$, the bound on the absolute rank-$k$ integral is $|z|^k e^{|\Re z|t}t^{k-1}/(k!(k-1)!)$. This justifies complex continuation and convergence on compact sets.

Use
$$
  H_h(\mathbf x)=1-\sum_{x_i\le h}x_i,\qquad
  d\mu_h(\mathbf x,\mathbf y)=
       (1-(-1)^{k+l}H_h(\mathbf x)H_h(\mathbf y))
                             d\lambda(\mathbf x)d\lambda(\mathbf y).
$$
Here $k,l$ are the two ranks. Since $0\le H_h\le1$, the density lies in $[0,2]$, and equals zero at $(1),(1)$. For $h>0$ take two rank-two lists each with smaller coordinate in $(h/2,h)$ for positive mass of the indicated kind.

Mark a coordinate in the sum defining $1-H_h$. At total mass 1 the other coordinates sum to $1-x>0$ since $h<1$. By (2) at that mass,
$$
 \int (-1)^k H_h Z_z\,d\lambda
   =-z e^{-z}-z\int_0^h (1-e^{-zx})e^{-z(1-x)}\,dx
   =-z\int e^{-zu}\,d\nu_h(u),
$$
where $\nu_h=(1-h)\delta_1+{\bf1}_{[1-h,1]}du$ is a probability measure. The marking cancels the choice of one position against $k!$, and the factor $x$ cancels the denominator of the marked coordinate. Consequently
$$
 \int Z_z(\mathbf x) Z_v(\mathbf y)\,d\mu_h
        =zv\left(1-\widehat\nu_h(z)\widehat\nu_h(v)\right),
 \qquad
 \widehat\nu_h(z)=(1-h)e^{-z}+(e^{-(1-h)z}-e^{-z})/z .                \tag{3}
$$
At $z=0$ take the continuous value. The diagonal gives (1), and $F(z)/z^2$ has value zero at the origin by continuity.

## 2. Arbitrary joint tests and marked factors

For precision in applying Fourier inversion, the integral of $|Z_{iy}|$ against $\lambda$ grows at most polynomially. In each simplex choose a largest coordinate, at least $1/k$, and bound its numerator by 2. Bound the other coordinates by independent integrations over $(0,1)$, dropping the constraint on their sum. This gives the upper series
$$
              \sum_{k\ge1}\frac{2k^2}{k!}
              \left(\int_0^1 |1-e^{-iyx}|\,dx/x\right)^{k-1}.
$$
The integral is at most $2\log(2+|y|)+O(1)$. The same proof works at a total mass in a fixed compact subset of $(0,1]$. Thus (3) and Fourier inversion give the exact expression
$$
  \int (J_{\mathbf x}\otimes J_{\mathbf y})(\Phi)\,d\mu_h
   =\partial_u\partial_v\Phi(0,0)
     -\iint\partial_u\partial_v\Phi(u,v)\,d\nu_h(u)d\nu_h(v).          \tag{4}
$$
The correction is supported where $u+v\ge2-2h\ge39/38$. Each individual coordinate of its support is at least $39/76>1/2$. Thus short single-leg tests with the other leg replaced by any integrable profile weight give the independent main term as well, provided the other-leg integral exists absolutely.

Now fix an ordered list of distinct marked positions on each side. Equivalently sum over all choices of such injections, so the residual simplex carries the factorial of its own rank, with each prescribed coordinate integrated against $dx/x$. Restrict the marks to a compact subset of positive coordinates and leave positive residual totals $t_1=1-s_1$, $t_2=1-s_2$ bounded away from zero, where $s_i$ are the sums of the marked coordinates. Apply the divisor tests on the **remaining** coordinates, adding $s_i$ to their respective arguments as in a modulus containing the marked product.

For a residual total $t$ the signed transform remains a combination of $z e^{-zt}$ and $z e^{-z(t-x)}$ for $0<x\le\min(h,t)$, with coefficients depending on the marks, plus a possible contribution from the single residual coordinate $t\le h$. The latter contribution to the marked sum is a multiple of $1-e^{-zt}$ and is supported at 0 and $t$ in the test variable. To verify this directly, the already prescribed coordinates in $H_h$ multiply (2) by a constant. For a newly selected coordinate $x<t$ use the same integral as in section 1 with residual total $t-x$; $x=t$ gives the exceptional rank-one case. Thus the signed correction in residual coordinates is supported at or above $t-h$ in each slot. After adding the marked sums its support starts at $1-h$ in each slot. This proves the marked assertion of item 2. The independent part is the mixed derivative at the two marked sums, by (2).

In particular for $h=0$, if the first leg has $j$ prescribed coordinates and each remaining list is a singleton, the factor in the density is exactly $1-(-1)^j$. This reproduces the doubling and zero in [Theorem 33](MarkedRigidity.md). The model has no primes of subpower size and gives no estimates in a regime where the smallest marked coordinate shrinks with the target.
