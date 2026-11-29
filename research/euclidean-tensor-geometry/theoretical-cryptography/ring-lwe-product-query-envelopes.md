# Relative integration for product queries on a supplied ring forward law

We study the integrals of a **family** of predeclared positive product tests against a completely supplied forward law. A common finite Fourier envelope controls all tests at once, even when there are exponentially many grid translates, or continuously many allowed shapes. We give an exact rational calculation for the expected envelope error, a simple sufficient condition for replacing all the integrals by scalar products, and a sharp finite-window profile under a spectral softness condition. The tests, the noise and the uniform input law are specified; this is not an inverse problem.

## 1. A query family and its exact envelope

Fix an odd prime \(q\), \(1\le k<\ell\), and dyadic \(n\). Write \(R=\mathbb F_q[X]/(X^n+1)\); the coordinates of \(R^\ell\) are its \(\ell n\) coefficients. For a matrix \(A\in R^{\ell\times k}\), let \(P_A\) be the fully given law of \(Y=(AS)/q+E\bmod 1\), with \(S\) having the stipulated uniform law on \(R^k\) and with a given coordinate-product noise law \(E=\bigotimes_i E_i\) on the torus. Its reference law \(G\) has independent uniform grid shifts in every coordinate followed by this same noise. The forward observation law with common scalar heat is a special case; we will not change the noise law when comparing to the reference.

For a supplied positive product test \(h=\prod_i h_i(y_i)\), where “positive” permits zero, put
\[
    a_i(j)=\mathbb E h_i(j/q+E_i),\quad
    m_i=q^{-1}\sum_{j\in\mathbb F_q}a_i(j)>0,\quad
    w_i(j)=a_i(j)/m_i,\quad
    c_i(r)=q^{-1}\sum_j w_i(j)e^{-2\pi i rj/q}.
\]
Assume the integrals are finite. Then \(c_i(0)=1\), \(|c_i(r)|\le1\), and \(\mathbb E_G h=\prod_i m_i\). Let \(\beta_i:\mathbb F_q\to[0,1]\) be a supplied symmetric envelope, with \(\beta_i(0)=1\). We allow all queries with \(|c_i(r)|\le\beta_i(r)\). Define
\[
 D_A(\beta)=\sum_{\substack{u\in R^\ell,\ u\ne0\\ A^*u=0}}\ \prod_i\beta_i(u_i),
 \qquad B_i=\sum_r\beta_i(r),\qquad U=q^{-kn}\prod_i B_i.                         \tag{1}
\]
Here \(A^*\) is the transpose with each entry sent through \(X\mapsto X^{-1}\), the adjoint for the usual coefficient dot product. Finite Fourier inversion gives simultaneously for **every** allowed query
\[
                    \left|\frac{\mathbb E_{P_A}h}{\prod_i m_i}-1\right|
                            \le D_A(\beta).                                   \tag{2}
\]
Indeed individual Fourier characters average to zero on the supplied grid image unless they annihilate that image. There is no union bound over the family. If it includes an aligned template having \(c_i(r)=\beta_i(r)\) in every coordinate, all the surviving terms have the same sign, so the supremum in (2) is exactly \(D_A\). Each such template is possible in the abstract finite-grid model with zero noise whenever the envelope is itself the Fourier transform of a probability law. With positive wrapped noise not every envelope is realizable, so the supremum equality is stated only when there is such a template. The upper bound needs no realizability.

## 2. Exact computation of the mean and a sharp macroscopic regime

Let the public \(A\) now have independent uniform entries in \(R\). For an ideal \(I\le R\), define the weighted partition function and its exact-ideal version
\[
  d_I=\dim_{\mathbb F_q}I,\quad
  Z_I=\sum_{u\in I^\ell}\prod_i\beta_i(u_i),\quad
  Z_I^\circ=\sum_{\sum_j R u_j=I}\prod_i\beta_i(u_i);
\]
in the last summation \(u_j\) denotes the \(j\)-th whole ring row, not a scalar coordinate. A nonzero \(u\) with generated ideal \(I\) has \(A^*u=0\) with probability \(q^{-k d_I}\): each of the \(k\) equations has independent uniform left side on \(I\), because its map from the \(A\)-column onto \(I\) has equal fibers. Thus
\[
                 \mathbb ED_A=\sum_{0\ne I\le R} q^{-k d_I}Z_I^\circ .         \tag{3}
\]
For fixed \(q\), (3) is **exactly computable in deterministic bit-polynomial time** for rational envelope entries, even with arbitrary variation from coordinate to coordinate. Choose a fixed dyadic \(n_0\) so the irreducible factors of \(X^n+1\) are the lifts \(F(X^{m})\), \(m=n/n_0\), of the irreducible factors of \(X^{n_0}+1\) for all \(n\ge n_0\). Such \(n_0\) exists by the repeated-squaring formula \(v_2(q^{2^j}-1)=v_2(q-1)+v_2(q+1)+j-1\), as the root order is \(2n\) and the factor degree doubles at every late doubling. Match an ideal \(I\) to its base ideal \(I_0\) by choosing the same generator factors. Its additive decomposition is
\[
            I=\bigoplus_{j=0}^{m-1}X^j I_0(X^m).
\]
This follows by expanding a multiplier of the ideal generator in exponent classes modulo \(m\). Therefore each \(Z_I\) is a product of \(\ell m\) scalar-weight partition functions on the indicated copies of \(I_0\), each of constant size. Subtraction in the finite ideal inclusion poset recovers \(Z_I^\circ\) from the \(Z_J\). Products contain only linearly many factors of polynomial total precision; the exact rational denominators can also be bounded by the product of all supplied denominators in each disjoint coordinate block. All stages take polynomial bit complexity. The finite starting dimensions \(n<n_0\) are absorbed in the constant. In particular, evaluating (3) and applying Markov gives a finite confidence certificate for (2) with any prescribed tolerance. When an aligned template exists, (3) is the exact mean of the worst query error.

There is a simpler sufficient condition that does not need the finite base computation. In any ideal \(I\) of dimension \(d\), each cyclic interval of \(d\) consecutive scalar coordinates is a pivot set, meaning projection onto it is bijective. For the final \(d\) coordinates this follows from multiplying an arbitrary polynomial of degree \(<d\) by the monic ideal generator of degree \(n-d\); the leading triangular matrix has unit diagonal. Multiplication by \(X\) rotates the pivot intervals up to signs, and is invertible. Drop the weights on all nonpivot coordinates, which are at most one. Average the logarithm of the resulting product bound over the \(n\) pivot intervals independently in each row to obtain
\[
                    Z_I\le\prod_i B_i^{d_I/n},\qquad
                    \mathbb E D_A\le\sum_{0\ne I\le R}U^{d_I/n}.              \tag{4}
\]
The nonzero ratios \(d_I/n\) are bounded below by a positive constant. Thus if \(\log U\le-c n\) for fixed \(c>0\), with probability \(1-e^{-\Omega(n)}\) (over \(A\)), every allowed query has only \(e^{-\Omega(n)}\) relative error when evaluated by the scalar product \(\prod_i m_i\). This bound holds for all envelopes, including ones that do not define positive templates.

For the aligned template, direct real summation over the supplied grid gives the complementary deterministic lower bound
\[
       1+D_A=q^{-kn}\sum_{s\in R^k}\prod_i w_i((As)_i)\ge U,                   \tag{5}
\]
by just the stipulated zero label, for which \(w_i(0)=B_i\). Thus \(\log U\ge c n\) obstructs that same reference already on one test. This statement only compares two fully specified integrals; it does not compute any unknown label.

## 3. A finite-window theorem for heterogeneous soft tables

We impose the following extra hypotheses on the envelopes, all in the fixed-\(q\) model.

* Each \(\beta_i\) is either the all-one table or the singleton table \(1_{\{0\}}\), or has all nonzero entries \(\ge a>0\), its nonzero-frequency entries at most \(1-a\), and its inverse Fourier probability table bounded below pointwise by \(a\). Zeros at some nonzero frequencies are allowed in this third case.
* Partition each row into the \(m\) base exponent classes used in §2. In at least \(\eta m\) row-blocks across all rows, every scalar table is of the third kind and every entry is positive. Here \(a,\eta>0\) are fixed independently of \(n\).

The tables can be completely different even in a single block. In this case, uniformly for all such heterogeneity,
\[
                  \mathbb E_A |D_A-U|
                      \le O\!\left(\frac{(\log n)^{3/2}}{\sqrt n}\right)(1+U).
                                                                             \tag{6}
\]
In particular \(U\to u\in[0,\infty)\) gives \(D_A\to u\) in mean, and \(U\to\infty\) gives \(D_A/U\to1\) in mean. If a realizing aligned template is present, this is an additive or relative profile for the true supremum in (2); otherwise it is the computed envelope upper error. Merely knowing the single product \(\prod B_i\) without a softness hypothesis does not guarantee (6), as shown below.

For the proof put \(\beta_{i,\theta}(r)=\beta_i(r)^\theta\) with the zero entries left zero, and take \(1-\epsilon_0\le\theta\le1\) for a fixed sufficiently small \(\epsilon_0>0\). Use subscripts \(\theta\) on \(D,Z,U\). The hard tables remain unchanged and every other table has a uniformly positive inverse Fourier distribution at \(\theta=1\); by the uniform logarithm bound on its nonzero entries and finiteness of the Fourier alphabet, it remains a probability table for these \(\theta\). Hence (5) holds for \(D_\theta,U_\theta\) even if the tilted tables are not themselves available as queries for the same torus noise.

For a proper nonzero ideal, let \(d_0\in(0,n_0)\) be its base dimension. In a fully soft block the pivot bound is strict by a uniform ratio. In fact each nonpivot coordinate is a nonzero linear form of the pivot values, because a nonzero ideal is invariant under the signed cyclic shift and hence has nonzero projection on every single coordinate. Choose one pivot vector on which that coordinate is nonzero. Its pivot weight is at least \(a^{d_0}\), and the omitted nonpivot weight at that vector is at most \(1-a'\) for a fixed \(a'>0\) for all the \(\theta\) in question. The entire pivot sum is at most \(q^{d_0}\). Thus the pivot bound gains a factor at most \(1-a'(a/q)^{n_0}<1\), independently of the pivot interval. Average over cyclic intervals **in that base block** exactly as in (4). The other blocks keep the non-strict bound. Consequently, uniformly in \(\theta\),
\[
 q^{-k d_I}Z_{I,\theta}
      \le e^{-c_1 n}U_\theta^{d_I/n}\quad (0<I<R),\qquad
 W_\theta:=\sum_{0<I<R}q^{-k d_I}Z_{I,\theta}
      \le C e^{-c_1 n}\max(1,U_\theta).                                       \tag{7}
\]
Only factors belonging to the proper ideals are counted in \(W_\theta\); no concentration of \(D_A\) has been used. By (3),
\[
            -q^{-kn}\le\mathbb ED_\theta-U_\theta\le W_\theta.                 \tag{8}
\]
Indeed the full unconditioned weighted sum costs \(q^{-kn}\) per tuple, and the true mean subtracts this cost at zero and replaces it by a larger cost at each nonzero proper-ideal tuple.

Define the energy of a tuple with nonzero weight as \(e(u)=-\sum_i\log \beta_i(u_i)\). Let \(\nu_\theta\) be the product distribution on these tuples proportional to \(e^{-\theta e(u)}\). Its energy is a sum of independent bounded scalar terms. For any \(L\ge\mathbb E_{\nu_\theta}e\), the expected part \(H_\theta\) of \(D_\theta\) with energy \(>L\) is bounded, by (3) again, by \(U_\theta\Pr_{\nu_\theta}(e>L)+W_\theta\). On tuples of energy at most \(L\), \(D_1\)'s term is at least \(e^{-(1-\theta)L}\) times \(D_\theta\)'s term. By (5), pointwise in \(A\),
\[
           D_1\ge e^{-(1-\theta)L}(U_\theta-1-H_\theta).
\]
In particular the explicit finite estimate
\[
 \mathbb E|D_1-U|
 \le W_1+2\big(U-e^{-(1-\theta)L}U_\theta\big)_+
       +2e^{-(1-\theta)L}
            \big(1+U_\theta\Pr_{\nu_\theta}(e>L)+W_\theta\big)                 \tag{9}
\]
also works without the full-soft-block hypotheses whenever the inverse tables along the tilt are probabilities. This uses \(\mathbb E|D_1-U|=(\mathbb ED_1-U)+2\mathbb E(U-D_1)_+\).

To deduce (6), if \(U<n^{-1}\) use (7)–(8) directly. Otherwise set \(h=C_2\log(n)/n\), \(\theta=1-h\), and \(L=\mathbb E_{\nu_\theta}e+C_3\sqrt{n\log n}\). Because a positive fraction of the scalar coordinates are fully soft, \(\mathbb E_{\nu_\theta}e\ge c_2 n\) uniformly: each such coordinate contributes a strictly positive bounded-below amount. The derivative of \(\log U_\theta\) is \(-\mathbb E_{\nu_\theta}e\) and its second derivative is the energy variance \(O(n)\). Taking \(C_2\) large ensures \(U_\theta\ge n^2\). Taylor's formula gives
\[
       0\le\log U-\log(e^{-hL}U_\theta)
            \le C_3h\sqrt{n\log n}+O(nh^2).
\]
By Hoeffding take \(C_3\) large so \(\Pr_{\nu_\theta}(e>L)\le n^{-3}\). Insert this, (7), and \(e^{-hL}\le U/U_\theta\) into (9). This proves (6). In particular no assertion of independence of different annihilator tuples is needed.

## 4. Why the soft hypothesis matters, and examples with wrapped noise

Without softness, set \(\beta_i\equiv1\) at the coordinates of \(k\) complete rows and \(\beta_i=1_{\{0\}}\) elsewhere. Now \(U=1\) exactly, but \(1+D_A=|\ker(A_L^*)|\) for the square ring submatrix \(A_L\) on those rows. Each field factor of the CRT has size \(q^{\Omega(n)}\), so over each the square uniform matrix is invertible with probability \(1-e^{-\Omega(n)}\) and \(D_A=0\) with high probability. In contrast \(\mathbb ED_A\to 2^r-1\), where \(r\) is the number of fixed-base CRT factors. Indeed, in a field of size \(Q\), the mean size of the kernel of a square uniform \(k\times k\) matrix is \(1+(Q^k-1)Q^{-k}=2-Q^{-k}\), and the CRT factors are independent. The example is an abstract envelope limit, not an exact hard query in a positive heat model. It exhibits an actual difference between the quenched and annealed window at the same nominal \(U\).

For an example with genuine wrapped noise \(E_i\) of common heat \(t>0\), use nonnegative translated scalar tests from centered finite trigonometric polynomials with nonnegative coefficients (the constant coefficient is chosen large enough to ensure positivity), or centered scalar heat kernels with independent query heats. Convolution and discrete Fourier summation show that the normalized tables for these aligned tests have nonnegative Fourier coefficients. Their \(q\)-grid translates keep the absolute values unchanged, and one may take any coordinatewise positive linear combination of such translates, since the normalized coefficients then combine convexly. The aligned template is one of the available queries. Constant scalar tests are also allowed. A fixed quantitative floor on the chosen template tables and positive nonzero-frequency coefficients in a positive fraction of base blocks gives the soft hypotheses. This need not be an iid query shape or even a translation family alone. For these tests \(\prod m_i\) is evaluable to any additional relative precision in deterministic time polynomial in the query description and the precision bits, by finite trigonometric sums or scalar heat tails. Concretely, with fixed compact positive noise/query heat ranges the scalar means are bounded below after normalizing each test to integral one; with nonnegative trigonometric coefficients of integral one they are at least one for aligned translates by grid points, and remain so for their convex combinations. Thus the relative multiplication cost is controlled by \(O(\log(\ell n+2))\) extra precision bits per factor. The theoretical exponential error of (4) is separate from numerical roundoff.

The ordinary Fourier smoothing and order-infinity capacity literature includes [Debris-Alazard–Ducas–Resch–Tillich](https://arxiv.org/abs/2205.10552) and [Pathegama–Barg](https://arxiv.org/abs/2308.11009). The [earlier homogeneous ring heat supremum](ring-lwe-grid-pointwise-window.md) proves an origin identity after phase normalization, with a scalar heat tilt, and treats binary ramification as well. The extension here uses arbitrary heterogeneous nonnegative Fourier envelopes on finite scalar query tables, exact finite mean calculation through base ideals, and a tilt on the tables themselves. It neither reproves the phase–heat extremum nor claims the homogeneous profile as new. All conclusions concern only supplied forward laws, product tests, and the indicated ensemble of public designs; they do not give algorithms to recover an unknown label or address a deployed system.
