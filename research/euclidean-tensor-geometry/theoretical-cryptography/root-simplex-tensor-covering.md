# Covering radii of root and simplex-dual tensors with an arbitrary fixed base

Let \(L\) be any fixed Euclidean lattice of rank \(d\ge1\) in its real span \(V\). Put
\[
   \rho=\rho(L),\quad f(x)=\operatorname{dist}(x,L)^2,\quad
   M(L)=\int_{V/L} f\,d\mathrm{Haar}.
\]
Thus \(M(L)\) is the total mean squared quantization error in one Voronoi cell, not divided by the dimension. For any integer \(N\ge2\) let \(A=A_{N-1}=\mathbb Z^N\cap\mathbf1^\perp\), \(A^\vee=P_N\mathbb Z^N\). Use unscaled root and simplex-dual factors, and Euclidean tensor norms.

**Theorem.** The tensors have two different asymptotic covering laws:
\[
\begin{split}
 (N-1)\rho^2
   &\ \le\ \rho(A\otimes L)^2\
         \le\ (N+\max(0,d-2))\rho^2, \\
 \rho(A^\vee\otimes L)^2
   &= N M(L)-D_N(L),
\end{split}
\tag{1}
\]
where, with constants depending on \(L\) only,
\[
 \frac{c_L}{N}\ \le\ D_N(L)\
 \le\ C_L\,
        \mathfrak d(N)^{1+1/d}N^{-1/d}(1+\log N)^{d-1}.
\tag{2}
\]
Here \(\mathfrak d(N)\) is the divisor count. In particular \(D_N(L)=o(1)\) for all integers \(N\to\infty\), not only for primes or perfect powers. If \(L\) is orthogonal with basis lengths \(a_1,\ldots,a_d\), then \(D_N(L)=M(L)/N=(\sum_i a_i^2)/(12N)\) exactly. If \(d\le2\) and a deep-hole class \(h\in V/L\) satisfies \(Nh=0\), the root-tensor radius in (1) is exactly \(N\rho^2\).

Thus on the root side one replicates the squared worst distance of the base, to bounded error, whereas on the simplex-dual side one replicates its average squared distance, to **vanishing additive error**. No metric rationality or assumptions on the base Voronoi combinatorics are needed.

## 1. Conditioning an aggregate zero by bounded-dimensional rounding

The lattice \(A\otimes L\) consists of the tuples in \(L^N\) whose actual sum is zero, since \(e_i-e_N\) form an integral basis of \(A\). Its real span consists of \(y=(y_i)\in V^N\) of actual sum zero. If the first \(N-1\) coordinates equal a lift of a base deep hole and the last is their negative sum, the first \(N-1\) terms of the squared distance each cost at least \(\rho^2\). This proves the lower bound. If the deep-hole class \(h\) is annihilated by \(N\), all \(N\) coordinates can be chosen in that class with actual sum zero (shift one coordinate by a base lattice element), and the lower bound improves to \(N\rho^2\).

For the upper bound, choose for each \(y_i\) a Delaunay cell containing it, with vertex set \(V_i\subset L\) on an empty sphere of center \(c_i\) and radius \(\rho_i\le\rho\). This is the classical Delaunay decomposition; boundary and nonsimplicial cells are allowed. A random vertex \(X_i\) with mean \(y_i\), using barycentric weights, satisfies
\[
    \mathbb E\|X_i-y_i\|^2
       =\rho_i^2-\|y_i-c_i\|^2\le\rho^2 .
\]
Allow the weights independently in each \(V_i\) but impose only the \(d\) global equations \(\sum_i\mathbb E X_i=0\), and minimize the sum of the expected costs \(\mathbb E\|X_i-y_i\|^2\). The barycentric weights are feasible and give cost at most \(N\rho^2\). An optimal extreme point of this finite compact polytope uses at most \(N+d\) positive weights: otherwise a nonzero signed perturbation in the kernel of the block probability equations and the \(d\) mean equations contradicts extremality. Since every block needs one positive weight, at most \(d\) blocks are fractional.

At that extreme point independently draw the vertices, including the deterministic choices. Let \(R=\sum_iX_i\in L\), with \(\mathbb ER=0\). In any one fractional block \(\ell\) replace \(X_\ell\) by \(X_\ell-R\); the new tuple belongs to the zero-sum lattice. Put \(\sigma_i^2=\mathbb E\|X_i-\mathbb EX_i\|^2\le\rho^2\), again by the common sphere. The increase in expected cost from that replacement is exactly
\[
   \mathbb E\|R\|^2-2\mathbb E\langle X_\ell-y_\ell,R\rangle
                         =\sum_i\sigma_i^2-2\sigma_\ell^2 .
\]
The equalities use independence and zero aggregate mean. Select a block of maximum variance. With \(k\) fractional blocks the increase is at most \((k-2)\rho^2\) for \(k\ge2\), and is nonpositive for \(k\le1\) (when \(k=0\) no correction is required). This proves the upper bound by existence of an outcome of cost at most its expectation. The argument bounds a covering radius; it does not compute a nearest lattice point.

## 2. Balancing translates of a whole Voronoi function

For the other tensor, \(A^\vee\otimes L=P_N(L^N)\), since projected coordinate vectors generate the first factor. For any \(y\in V^N\),
\[
 \operatorname{dist}(P_Ny,A^\vee\otimes L)^2
      =\min_{z\in V/L}\sum_{i=1}^N f(y_i-z).
\tag{3}
\]
Indeed squared norm after projection is the minimum over subtraction of a common vector. Minimizing separately over the \(N\) original lattice entries gives the right side; the common vector can then be reduced modulo \(L\). Hence the covering radius is the maximum, over \(N\) points in \(V/L\) with repetitions permitted, of the minimum in (3). The maximum exists by compactness. The average in \(z\) of the sum is \(N M(L)\); thus \(D_N\ge0\).

For a uniform strict deficit, for a given tuple let \(F(z)=\sum_i f(y_i-z)\) and let \(m=\min F\). The union of its translated Voronoi walls has \(r\)-neighborhood of Haar measure at most \(C_L N r\) for sufficiently small \(r\): there are finitely many bounded flat walls in a period, and each has linear tube bound. Set \(r=c/N\) for a fixed sufficiently small \(c>0\), below the injectivity radius of the base torus. A set \(S\) of measure at least \(1/2\) thus has all its radius-\(r\) balls disjoint from the walls. Within each such ball \(F\) is quadratic of Hessian \(2N I\), since every nearest point is constant for each site in local lifts. Convolution with normalized ball measure \(\omega_r\) gives on \(S\)
\[
          (F*\omega_r)(z)=F(z)+N\,\frac{d}{d+2}r^2 .
\]
The convolution of \(\mathbf 1_S\) with \(\omega_r\) is bounded by 1, and \(F-m\ge0\). Hence
\[
          N M(L)-m
             \ge \int_S(F*\omega_r-m)
             \ge\frac12 N\frac{d}{d+2}r^2 .
\]
This is uniform over all tuples, proving the lower bound in (2).

## 3. Fourier tails of squared distance to an arbitrary lattice

Let \(\widehat f(k)\) be the Haar Fourier coefficient at \(k\in L^\vee\). The distributional Laplacian of \(f\) is \(2d\) away from the walls and has only surface-measure jumps at the walls. Indeed \(f\) is continuous, and the gradients \(2(x-v)\) and \(2(x-w)\) across a face have jump \(-2\|v-w\|\) in the outgoing normal direction from the cell of \(v\). Integrating by parts cell by cell gives \(\Delta f\) equal to \(2d\) minus a finite positive sum of wall measures in a period (with fixed normalization constants). Edges of faces have no additional terms, since this calculation uses the piecewise gradient, not another derivative on the faces. Thus for \(k\ne0\), \(|\widehat f(k)|\) is bounded by \(C_L\|k\|^{-2}\) times the sum of absolute Fourier transforms of finitely many bounded \((d-1)\)-dimensional facets.

For completeness, one can bound a facet transform by a sum over its face flags. If \(P\) has tangent space \(U\) in its affine span, write \(k_U\) for the projection of \(k\). For \(\|k_U\|\ge1\), the divergence theorem in that span applied to the exponential times the vector \(k_U/(2\pi i\|k_U\|^2)\) bounds its Fourier magnitude by \(C/\|k_U\|\) times the sum of absolute transforms of its codimension-one faces. For \(\|k_U\|<1\), the raw volume bound suffices. In that case all projections on the lower-dimensional tangent spaces of any of its flags have norm \(<1\), so the product of the factors \((1+\|k_{U_j}\|)^{-1}\) is bounded below by \(2^{-\dim P}\); use the same type of flag bound with a larger constant. Induction from point faces therefore gives a sum of flag bounds \(\prod_j(1+\|k_{U_j}\|)^{-1}\). Throughout the affine location of a face contributes only a phase. Choosing a unit vector \(b_j\in U_j\cap U_{j-1}^{\perp}\) on each flag yields
\[
 |\widehat f(k)|\le \frac{C_L}{\|k\|^2}
          \sum_{\mathcal F}
          \prod_{j=1}^{d-1}\frac1{1+|\langle k,b_{\mathcal F,j}\rangle|}.
\tag{4}
\]
The \(b_{\mathcal F,j}\) are orthonormal in a flag. For \(d=1\) the product is empty. No alignment between the face directions and the lattice is required.

On a dyadic shell \(U\le\|k\|<2U\) with \(U\ge1\), bin each of the \(d-1\) coordinate factors \(1+|\langle k,b_j\rangle|\) in dyadic intervals. A rectangle in that flag's orthogonal coordinates has side lengths \(O(2^{h_j})\) on those axes and \(O(U)\) on the remaining axis. The number of \(L^\vee\) points in it is at most \(C_L U\prod_j2^{h_j}\), by disjoint small balls and enlargement of the rectangle; all lengths are at least constant. The product of reciprocal factors cancels the \(\prod_j2^{h_j}\). There are \(O_L((1+\log U)^{d-1})\) bins. It follows that the shell sum is \(O_L(U^{-1}(1+\log U)^{d-1})\); in particular the Fourier series is absolutely summable. Exactly the same argument, applying (4) to \(b k\) and using that multiplying by the integer \(b\ge1\) increases the denominators in the product, gives the uniform tail bound
\[
   \sum_{\substack{k\in L^\vee\setminus\{0\}\\ \|k\|>K}}
          |\widehat f(bk)|
       \le \frac{C_L}{b^2}\,
                 \frac{(1+\log(2+K))^{d-1}}{1+K}
               \qquad(K\ge0,\ b\ge1).
\tag{5}
\]
The contribution from bounded shells can be absorbed in the constant. These bounds prove absolute convergence for the original continuous \(f\), since a uniformly convergent series with the same Fourier coefficients equals that function.

## 4. One cyclic design, including composite orders

Fix a basis of \(L\). Choose \(a\) uniformly in \((\mathbb Z/N)^d\) and take the \(N\) sites \(j a/N\bmod L\), \(0\le j<N\), interpreted in that basis. For a dual vector \(k\) with integer coordinates in the dual basis, a character survives the site sum exactly when \(k\cdot a\equiv0\bmod N\). Its probability is \(\gcd(N,k_1,\ldots,k_d)/N\), by the number of fibers of this linear map. The identity \(g=\sum_{b\mid g}\varphi(b)\) gives
\[
 \mathbb P(\text{at least one }0<\|k\|\le K\text{ survives})
 \le \frac1N\sum_{b\mid N}\varphi(b)
        \#\{k\in L^\vee:0<\|k\|\le K/b\}
 \le \frac{C_L K^d\mathfrak d(N)}{N}.
\tag{6}
\]
For the last estimate a nonzero count is at most \(C_L (K/b)^d\) by lattice-point packing; also \(\varphi(b)/b^d\le1\). Take \(K=c_L(N/\mathfrak d(N))^{1/d}\) for a sufficiently small fixed constant. For all sufficiently large \(N\), with probability at least \(1/2\) no such mode survives.

The unconditional expected **unnormalized** Fourier error from surviving modes with \(\|k\|>K\), by the same divisor expansion and (5), is at most
\[
\begin{split}
 \sum_{b\mid N}\varphi(b)
            \sum_{\substack{k\ne0\\ \|k\|>K/b}}
                             |\widehat f(bk)|
 &\le C_L(1+\log(2+K))^{d-1}
        \sum_{b\mid N}\frac{\varphi(b)}{b^2(1+K/b)} \\
 &\le C_L(1+\log(2+K))^{d-1}
                          \frac{\mathfrak d(N)}{K}.
\end{split}
\]
The first line already incorporates the factor \(N\) from the sum of \(N\) sites; in the last line each addend is at most \(1/(b+K)\). Conditioning on no low modes costs at most a factor of 2 in this bound. Therefore there is a choice of the sites for which \(F(z)\) differs from \(N M(L)\) by at most that error, **uniformly over all shifts** \(z\), by absolute Fourier summability. Use (3) and the value of \(K\) to prove the upper bound in (2). The standard \(\mathfrak d(N)=N^{o(1)}\) (for any fixed \(\epsilon>0\), bound prime powers of primes \(p>2^{1/\epsilon}\) by \(e+1\le p^{\epsilon e}\), and handle finitely many smaller primes by a polylogarithmic factor) shows this is \(o(1)\). The proof does not require the sites to be distinct. For prime \(N\) the divisor factor is constant.

## 5. Orthogonal examples and context

On the unit circle, let \(F\) be the sum of \(N\) translates of the squared distance to \(\mathbb Z\); write its distinct breakpoints in circular order with gap lengths \(\ell_i\). There are at most \(N\) gaps, and on each gap \(F''=2N\). A quadratic of this curvature has integral above its local minimum at least \(N\ell_i^3/12\) on an interval of length \(\ell_i\), with the smallest integral when centered. The local minimum is at least the global one. Summing and using \(\sum\ell_i^3\ge N^{-2}\) gives \(D_N(\mathbb Z)\ge1/(12N)\). Equally spaced sites attain equality: the function is periodic with period \(1/N\), its gap quadratics are centered by symmetry and have equal minima. Scaling gives the result for \(a\mathbb Z\). For an orthogonal \(L\), the functions in independent axes add, and one can choose equally spaced sites in each coordinate simultaneously. This proves the exact formula in the statement, consistent with the scalar \(A^\vee\) covering radius \((N^2-1)/(12N)\) in squared units.

The root-type tensor geometry is classical. For example, [Ducas–van Woerden, §4.3 Lemma 8](https://ir.cwi.nl/pub/25527/25527.pdf) give a coarser radius upper bound for two \(A\) factors in a different, algorithmic setting. Here one factor can be an arbitrary lattice, and our statement concerns covering only. We use the standard [Delaunay/Voronoi duality, e.g. Dutour Sikirić–Schürmann–Vallentin](https://arxiv.org/abs/1008.4751). The facet method (4) is a bounded-projection version of [iterated polytope Stokes expansions](https://arxiv.org/abs/1602.08593), and the elementary character selection in (6) is classical [rank-one quadrature](https://web.maths.unsw.edu.au/~josefdick/preprints/DKS2013_Acta_Num_Version.pdf). The point here is that the anisotropic envelope and divisor estimate give vanishing **unnormalized**, shift-uniform discrepancy for the exact piecewise-quadratic Voronoi function and thereby the stronger tensor covering law (1).

The companion checker verifies the exact scalar extremizer, composite-modulus fiber formula, and finite variance-correction identities. It does not compute nearest points of general lattices or deduce a cryptographic result.
