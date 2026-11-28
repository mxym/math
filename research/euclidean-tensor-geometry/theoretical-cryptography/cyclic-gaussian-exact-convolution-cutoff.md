# Parity-dependent exact convolution on a discrete Gaussian circle

A discrete Gaussian on the integers is usually not an exact additive convolution factor of one with larger width. On a finite circle the negative coefficients that obstruct exact factorization can cancel. We locate the sign transition of the unique signed correction, including the logarithmic shift and constant on each of the four modulus classes. The model consists of two fully specified forward noise distributions and independent additive correction only.

## 1. Statement

Let \(D_T\) be the law on \(\mathbb Z\) proportional to \(e^{-\pi j^2/T}\); \(T\) is the squared width, not the exact variance. Let \(\mu_{T,q}\) be its image on \(\mathbb Z/q\mathbb Z\). Given a fixed \(r>1\), ask whether there is a probability distribution \(K\) on that finite circle such that
\[
                              \mu_{T,q}*K=\mu_{rT,q}.                  \tag{1}
\]
Here \(q\) is any positive integer, not necessarily prime. The unique signed solution always exists, is real, and has mass one.

If \(r\) is an odd integer, an exact probability solution exists for all \(q,T\), by wrapping the exact Jacobi factor on \(\mathbb Z\). Otherwise write \(a=r-1>0\), \(s=\operatorname{sgn}\cos(\pi r/2)\), and define the positive function and two constants
\[
 \begin{split}
 g(x)&=\big|\operatorname{Re}\operatorname{sech}(\pi x-i\pi r/2)\big|,\\
 C_{\rm e}&=2\sum_{\ell\ge0}g((\ell+1/2)a),\\
 C_{\rm o}&=-2\sum_{\ell\ge0}(-1)^\ell g'((\ell+1/2)a).
 \end{split}                                                          \tag{2}
\]
Both constants are finite and strictly positive. As \(T\to\infty\):

* If \(\limsup q/T<a\), all signed coefficients are eventually strictly positive. If \(\liminf q/T>a\), there is eventually a negative coefficient.
* When \(q/T\to a\), the transition occurs at
\[
 \begin{array}{ll}
 q=aT+(\log T)/\pi+O(1),&q\text{ even},\\
 q=aT+3(\log T)/\pi+O(1),&q\text{ odd}.
 \end{array}                                                         \tag{3}
\]
More precisely, set \(\beta=1\) for even \(q\), \(\beta=2\) for odd \(q\), and \(\xi_T=q-aT-(2\beta-1)(\log T)/\pi\). If \(\xi_T\to-\infty\) there is eventually a positive correction, and if \(\xi_T\to+\infty\) there is eventually none.
* For fixed \(q\bmod4\) and \(\xi_T\to\xi\in\mathbb R\), let \(y_0\) be the smallest nonnegative integer (even \(q\)) or positive half-integer (odd \(q\)) for which \(s(-1)^{q/2-y_0}=-1\); the exponent is always integral. Put
\[
   \xi_c=\frac2\pi\log\!\left(\frac{2\cosh(\pi y_0)}
                                {\sqrt a\,C_{\rm e}}\right)
                      \quad(q\text{ even}),\qquad
   \xi_c=\frac2\pi\log\!\left(\frac{2\cosh(\pi y_0)}
                                {\sqrt a\,C_{\rm o}y_0}\right)
                      \quad(q\text{ odd}).                             \tag{4}
\]
If \(\xi<\xi_c\) every signed coefficient is eventually strictly positive; if \(\xi>\xi_c\) the coefficient at \(q/2-y_0\) is negative. The exact equality in (4) is not asserted.

The difference in the two logarithms comes from a genuinely exact cancellation: for an odd circle, the alternating pole component is antisymmetric at the half-circle and loses another factor \(T^{-1}\) there. There is no such cancellation when the circumference is even.

## 2. The signed solution and a uniform coefficient decomposition

Put \(\Delta=aT\) and \(S=rT\). With \(A_U(z)=\sum_{h\in\mathbb Z}e^{-\pi U(z+h)^2}\), the characteristic function of \(D_U\) is \(\phi_U(z)=A_U(z)/A_U(0)\), by Poisson summation. It is positive on the real line. Consequently the signed solution of (1) has discrete transform \(\phi_S(\ell/q)/\phi_T(\ell/q)\), with normalization one at \(\ell=0\). Its coefficients are the aliases
\[
 K_q(j)=\sum_{\ell\in\mathbb Z}b_{j+\ell q},\qquad
 b_k=\int_0^1 B(x)e^{2\pi i kx}\,dx,\qquad B(z)=\phi_S(z)/\phi_T(z).       \tag{5}
\]
There is absolute convergence by analyticity in a strip about the real line. Since \(B\) is even and real there, \(b_k=b_{-k}\in\mathbb R\), and \(K_q(j)=K_q(-j)\). The odd integer \(r\) case follows from the [exact factorization of the unwrapped Gaussian](https://github.com/mxym/math/blob/a9c89476ebb8f52f6bca17a10f6165f9c49925db/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-gaussian-additive-factorization.md), or by deleting the matching Jacobi signed-Bernoulli factors. Below \(r\) is not an odd integer.

We first keep the saddle contribution **and** the poles rather than retain only a tail asymptotic. Shift the integral for \(b_k\), \(k\ge0\), from \([0,1]\) to height \(Y\ge0\) with \(TY\) an integer; the sides cancel by periodicity, and the integral at the bottom is the one at height \(Y\) plus the enclosed residues. After the shift the horizontal integral can be recentered to real parts in \([-1/2,1/2]\). For \(z=x+iY\) there, factor \(e^{-\pi\Delta z^2}\) out of \(B(z)\). In the denominator the remaining Gaussian terms are
\[
      1+\sum_{h\ne0}e^{-\pi T(h^2+2hx)}\ge1
\]
since the alias phases are all one. The numerator aliases in modulus are bounded by the corresponding sum with \(S\) in place of \(T\), at most the denominator's alias sum. Both sums are \(O(e^{-\pi T(1-2|x|)})\); the normalization \(A_T(0)/A_S(0)=1+O(e^{-\pi T})\) has absorbed constants. Thus the error from replacing \(B(z)\) by \(e^{-\pi\Delta z^2}\) is bounded by a constant times its modulus times \(e^{-\pi T(1-2|x|)}\). The quantity
\(\min_{0\le u\le1/2}(a u^2+1-2u)\) is positive. Gaussian tails outside that real interval are also exponentially small under the same shift. Integrating over the horizontal line gives its main contribution \(G(k)=\Delta^{-1/2}e^{-\pi k^2/\Delta}\), by the Gaussian Fourier integral, and remainder
\[
                 |R(k,Y)|\le C\exp(-cT+\pi\Delta Y^2-2\pi kY)         \tag{6}
\]
for some \(c=c(r)>0\).

The denominator has simple zeros in this upper strip at \(z_\ell=1/2+i y_\ell\), \(y_\ell=(\ell+1/2)/T\), \(\ell=0,1,\ldots\), modulo integer real translations, by the [Jacobi zeros](https://dlmf.nist.gov/20.2.iv) and product. As in the [unwrapped pole argument](https://github.com/mxym/math/blob/85a3dc2be93c692b62d78618df5d177e9abaa0cd/research/euclidean-tensor-geometry/theoretical-cryptography/lattice-gaussian-additive-tv-barrier.md), pair terms with real parts \(\pm(h+1/2)\) in the Gaussian sum. At a zero, the lowest pair for \(A_T'\) is
\(2\pi iT(-1)^\ell e^{-\pi T/4+\pi T y_\ell^2}\), with remaining relative error \(O(e^{-2\pi T})\). The common \(iy_\ell\) term cancels because \(A_T\) vanishes there; successive derivative pairs bring at most the factor \(2h+1\). For \(A_S\) the lowest pair is \(2e^{-\pi S/4+\pi S y_\ell^2}\cos(\pi S y_\ell)\) with absolute remainder \(O(e^{-\pi S/4+\pi S y_\ell^2-2\pi S})\). All errors are uniform in \(\ell\) because the other phase factors have modulus one. It follows that the \(2\pi i\) residue of \(B(z)e^{2\pi i k z}\) is exactly
\[
    \frac{(-1)^k}{T}e^{-\pi\Delta/4}\,
      r_\ell(T) e^{-2\pi(k/T)(\ell+1/2)+\pi a(\ell+1/2)^2/T},
 \qquad
    r_\ell(T)=2(-1)^\ell\{\cos(\pi r(\ell+1/2))+O(e^{-c_1T})\}.          \tag{7}
\]
The coefficients are real and independent of \(k\), even when a zero is removable and the residue is zero.

Choose \(\delta>0\) sufficiently small depending only on \(r\), in particular \(\delta<a/8\) and \(\pi\delta<c/3\) for (6). Put \(k_{\min}=(a/2-\delta)T\). For all \(k\ge k_{\min}\), use \(Y=\lfloor T/2\rfloor/T\), the same height for every \(k\), to obtain
\[
 \begin{split}
 b_k&=G(k)+(-1)^k T^{-1}e^{-\pi\Delta/4}\,p_T(k/T)+R(k,Y),\\
 p_T(x)&=\sum_{\ell:y_\ell<Y}r_\ell(T)\,
                 e^{-2\pi x(\ell+1/2)+\pi a(\ell+1/2)^2/T}.             \tag{8}
 \end{split}
\]
Uniformly for \(x\ge a/2-\delta\), \(p_T(x)\to f(x)=s g(x)=\operatorname{Re}\operatorname{sech}(\pi x-i\pi r/2)\), and the convergence holds for both functions and first derivatives after weighting by \(e^{\pi x}\). Indeed \(y_\ell\le1/2\), so the summands and their derivatives, after weighting, are bounded by a summable geometric sequence times \(1+\ell\), using \(2(a/2-\delta)-a/2>0\). For fixed \(\ell\) the convergence is uniform after weighting. The sum of the limits is \(f\) by the geometric series. From (6), the remainder in (8) is bounded by
\[
                C e^{-\pi\Delta/4-c_2T}e^{-c_3(k-k_{\min})}            \tag{9}
\]
for positive \(c_2,c_3\), since \(Y=1/2+O(1/T)\).

For \(0\le k<k_{\min}\), use instead \(Y=\lfloor k/a\rfloor/T\), within \(1/T\) on the lower side of the saddle \(k/\Delta\). Formula (6) bounds the horizontal error by \(C e^{-\pi k^2/\Delta-cT+O(1/T)}\). The residues have total absolute value \(O(e^{-\pi\Delta/4})\), since \(\Delta y_\ell\le k\) for poles below the shift, the exponential \(e^{-\pi(2k-\Delta y_\ell)y_\ell}\le1\), and there are \(O(T)\) poles. The main \(G(k)\) exceeds this residue scale exponentially, with a uniform gap at \(k_{\min}\). Thus \(b_k=(1+o(1))G(k)>0\) uniformly in this region.

This also proves an important **central positivity** for the wrapped coefficients, for any modulus. If the centered representative \(j\) has \(|j|<k_{\min}\), its own central \(b_j\) dominates all possible negative contributions. The other central \(b_k\)'s are positive, and for the large aliases use the exponential residue bound \(\sum_{\ell:|j+\ell q|\ge k_{\min}} |p_T(|j+\ell q|/T)|=O(1+T/q)\) and sum (9). As \(q\ge1\), the total negative part of all the large aliases is \(O(e^{-\pi\Delta/4})\). This proves the claim, including bounded or sublinear \(q\).

## 3. A recurrence of signs on larger circles

We need that \(g\) is strictly decreasing and strictly convex on \(x\ge a/2\). Write \(b=|\cos(\pi r/2)|\in(0,1]\) and \(z=\sinh^2(\pi x)\). Then
\[
                           g(x)=\frac{b\cosh(\pi x)}{z+b^2}.
\]
Its first derivative is strictly negative on the positive line. Direct differentiation shows that the sign of its second derivative is the sign of
\(z^2+6(1-b^2)z+b^4-2b^2\). For \(x\ge a/2\), \(z>b^2\) because \(b=|\sin(\pi a/2)|\le\pi a/2<\sinh(\pi a/2)\). At \(z=b^2\) the polynomial is \(4b^2(1-b^2)\ge0\), and it is strictly increasing for \(z>0\) if \(b\le1\). This gives the convexity and also exponential decay of \(g,g'\) by the displayed formula. In particular \(C_{\rm o}>0\) in (2) by the alternating series of the positive, strictly decreasing magnitudes of \(g'\).

If \(\limsup q/T<a\), shrink \(\delta\) if necessary and all centered representatives are in the central region of Section 2. Suppose next \(q/T\to\alpha>a\) (finite), choosing \(j/T\to x\in(a/2,\alpha/2)\) with \(s(-1)^j=-1\). Every alias magnitude is at least \(j\), so the periodized saddle and the summed remainders are \(o(e^{-\pi\Delta/4}/T)\) by (8)–(9). For example the Gaussian alias tail beyond \(j>aT/2\) is bounded by a fixed polynomial factor times \(e^{-\pi j^2/\Delta}\). The limiting folded pole amplitude, after removing the sign \(s(-1)^j\), is the positive sum of \(g(|x+\ell\alpha|)\) when \(q\) is even. For odd \(q\) group it as
\[
       \sum_{\ell\ge0}(-1)^\ell
               \{g(\ell\alpha+x)-g((\ell+1)\alpha-x)\}.
\]
The brackets are positive and strictly decrease in \(\ell\) by the positivity and strict decrease of \(-g'\); hence the alternating sum is positive. The coefficient is negative in either parity. When \(q/T\to\infty\) use any \(x>a/2\); all aliases except \(\ell=0\) vanish from the folded limit so the conclusion also holds. Passing to subsequences of \(q/T\) in the extended line and to constant parity proves the stated eventual failure if \(\liminf q/T>a\).

## 4. The sharp window and its uniformity

Suppose \(q/T\to a\). For a nonnegative centered representative \(j\), write \(y=q/2-j\), so \(y\) is an integer for even \(q\) and a positive half-integer for odd \(q\). The case \(j<k_{\min}\) was settled in Section 2. Otherwise all alias magnitudes are at least \(j\), \(y\le(\delta+o(1))T\), and (8)–(9) give
\[
 K_q(j)=\sum_{\ell\in\mathbb Z}G(j+\ell q)
  +(-1)^j T^{-1}e^{-\pi\Delta/4}
     \sum_{\ell\in\mathbb Z}(-1)^{\ell q}p_T(|j/T+\ell q/T|)
  +O(e^{-\pi\Delta/4-c_2T}).                                          \tag{10}
\]
The pole sum is uniformly \(O(1)\) for even \(q\), and for fixed \(y\) tends to \(s C_{\rm e}\). For odd \(q\), writing \(\alpha_T=q/T\) and
\(P(x)=\sum_\ell(-1)^\ell p_T(|x+\ell\alpha_T|)\), the exact symmetry
\[
                             P(\alpha_T-x)=-P(x)
\]
gives \(P(\alpha_T/2)=0\). Between \(x=j/T\) and this midpoint, all arguments of \(p_T\) stay in its controlled range. The weighted \(C^1\) convergence in Section 2 gives a uniform derivative bound there, so \(|P(j/T)|\le C y/T\). Its derivative at points tending to the midpoint converges to
\[
               2s\sum_{\ell\ge0}(-1)^\ell g'((\ell+1/2)a)=-s C_{\rm o}.
\]
The sign here uses the derivative of the negative-index absolute value and its alternating sign. Thus for fixed \(y\), \(P(j/T)=s C_{\rm o} y/T+o(T^{-1})\). In particular the whole folded pole term in (10), normalized by \(T^\beta e^{\pi\Delta/4}\), tends to \(s(-1)^j C_{\rm e}\) for even \(q\) or \(s(-1)^j C_{\rm o}y\) for odd \(q\), and its magnitude is uniformly bounded by a constant times \(1\) or \(y\), respectively.

Let \(x_0=(q-\Delta)/2=o(T)\). The two nearest Gaussian aliases are at magnitudes \(\Delta/2+x_0-y\) and \(\Delta/2+x_0+y\), including both at the even midpoint. For fixed \(y\) and finite limit \(\xi\) of \(\xi_T\), every other alias is exponentially negligible at the midpoint scale, and these two give
\[
 T^\beta e^{\pi\Delta/4}\sum_\ell G(j+\ell q)
                   \ \longrightarrow\ \frac{2}{\sqrt a}
                                             e^{-\pi\xi/2}\cosh(\pi y).
                                                                         \tag{11}
\]
Indeed \(x_0=(2\beta-1)\log T/(2\pi)+\xi_T/2\) and \(x_0^2/\Delta=o(1)\) in this window. To keep the proof uniform across all residues, the first Gaussian alias alone gives the normalized lower bound
\[
       a^{-1/2} T^{\beta-1/2}e^{-\pi x_0-\pi x_0^2/\Delta}\,
                                    e^{\pi y/2}                       \tag{12}
\]
whenever \(j\ge k_{\min}\) and \(T\) is large. In fact its exact ratio to the prefactor is
\(e^{\pi y+2\pi x_0y/\Delta-\pi y^2/\Delta}\), which dominates \(e^{\pi y/2}\) since \(x_0=o(T)\) and \(\delta<a/8\). For bounded \(\xi_T\) the prefactor in (12) is bounded away from zero, so for all sufficiently large \(y\) this positive saddle dominates the pole bound uniformly, not just for fixed \(y\).

For the remaining finitely many \(y\)'s, use (10)–(11). A pole with positive sign poses no obstacle. For the negative sign, in the even case the smallest saddle-to-pole ratio is at the smallest such \(y=y_0\) because \(\cosh(\pi y)\) increases. In the odd case \(\cosh(\pi y)/y\) also increases on \(y\ge1/2\), since \(\pi y\tanh(\pi y)>1\) already at \(1/2\). Thus the limiting ratio first drops below one at the value in (4). A strict gap below gives positive coefficients at all the finitely many \(y\)'s and (12) takes care of the rest; a strict gap above gives a negative coefficient at \(y_0\).

If \(\xi_T\to-\infty\), the prefactor in (12) diverges: for \(x_0\le0\), \(-\pi x_0-\pi x_0^2/\Delta\ge0\) eventually, and for \(x_0>0\) we have \(x_0=O(\log T)\) so the stated conclusion follows directly from \(\xi_T\to-\infty\). This dominates the pole uniformly. If \(\xi_T\to+\infty\), the Gaussian contribution at the fixed \(y_0\) tends to zero after the normalization in (11), now just using \(T^{\beta-1/2}e^{-\pi x_0-\pi x_0^2/\Delta}\to0\). The nonzero negative pole limit then proves failure. The finitely many parity classes may be handled along subsequences. This completes (3)–(4).

## 5. Comparison and scope

In the unwrapped case the individual coefficients beyond the saddle boundary retain alternating negative tails for nonodd \(r\). The new feature here is the exact alias of all those coefficients and its controlled first derivative across the midpoint. Results on approximate convolution under smoothing hypotheses, such as [Genise–Micciancio–Peikert–Walter](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf), and the theta formulation of [Agostini–Améndola](https://arxiv.org/abs/1801.02373) are useful context; neither the unwrapped tail nor a small approximation error settles positivity of the unique finite correction. Here exact existence and exact nonexistence are about independent addition to two prescribed scalar forward laws only. We do not assert the behavior at equality in (4), an efficient exact sampler, a conversion for arbitrary centers or general lattices, or a security statement.

The companion check uses high-precision direct finite Fourier inversion on both sides of all four parity windows, along with derivative and asymptotic-fold spot checks. It illustrates the sign transition and does not replace the proof of the uniform limits.
