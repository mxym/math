# Joint differential independence of dilated semiprime series

Let \(\Omega(n)\) count prime factors with multiplicity and let
\[
F(z)=\sum_{\Omega(n)=2}z^n,\qquad |z|<1.
\]
Prime squares are included. The derivatives in the statement below are derivatives of the composite function \(F(z^a)\) with respect to \(z\).

**Theorem.** For any distinct positive integers \(a_1,\ldots,a_m\), the family
\[
\left\{\left(\frac{d}{dz}\right)^kF(z^{a_i}):1\le i\le m,\ k\ge 0\right\}
\]
is algebraically independent over \(\mathbb C(z)\). In fact no finite subset has a nonzero polynomial relation even with coefficients meromorphic at \(z=1\), as functions on a common one-sided neighborhood inside the unit disk.

In particular, \(F(z)\) and \(F(z)/(1-z)\) (the generating function of the semiprime counting sequence) are differentially transcendental. For every integer \(b\ge2\), \(F(z),F(z^b),\ldots,F(z^{b^j})\) satisfy no nontrivial polynomial Mahler relation with rational-function coefficients, even if derivatives are allowed. These are characteristic-zero statements about ordinary generating functions.

## 1. Radial expansions and their logarithmic coefficient

Write \(C(x)=\#\{n\le x:\Omega(n)=2\}\). The counting expansion of Crișan and Erban, equation (1.5) and Theorem 2.5 in [1], supplies for each fixed \(J\ge1\)
\[
\frac{C(x)}x=
(\log\log x)\sum_{j=0}^{J-1}\frac{j!}{(\log x)^{j+1}}
+\sum_{j=0}^{J-1}\frac{c_j}{(\log x)^{j+1}}
+O_J\!\left(\frac{1+\log\log x}{(\log x)^{J+1}}\right)
\quad (x\longrightarrow\infty).
\tag{1}
\]
The error as written follows from the full expansion by taking one more order. The constants \(c_j\) will not be used.

For \(a>0\), let \(G_a(t)=F(e^{-at})\), \(t>0\). Set \(L=\log(1/t)\) and \(v=at\). Direct termwise differentiation at positive \(t\), followed by Stieltjes integration by parts, gives
\[
t^{k+1}G_a^{(k)}(t)
 =\frac{(-1)^k}{a}\int_0^\infty
    (y^k-ky^{k-1})e^{-y}\,v C(y/v)\,dy .
\tag{2}
\]
The term containing \(k\) is zero if \(k=0\). There is no lower boundary term because \(C(x)=0\) near \(0\), and none at infinity since \(C(x)\le x\).

We claim that (2) has an all-orders expansion
\[
t^{k+1}G_a^{(k)}(t)
 \ \sim\ (\log L)\,\widehat A_{a,k}(L)+\widehat B_{a,k}(L)
\tag{3}
\]
with formal series \(\widehat A_{a,k},\widehat B_{a,k}\in L^{-1}\mathbb C[[L^{-1}]]\). Here and below the meaning is that truncating at inverse power \(J\) has error \(O_{a,k,J}((1+\log L)L^{-J-1})\). The Borel transform of the first series, with \(\mathcal B[L^{-j-1}]=u^j/j!\), is the germ at zero
\[
\mathcal B\widehat A_{a,k}(u)=(-1)^k a^{u-1}\Gamma(k+1-u).
\tag{4}
\]

To justify (3), restrict integration to \(e^{-L/2}\le y\le e^{L/2}\). Since \(v C(y/v)\le y\), the omitted small-\(y\) integral is \(O(e^{-L/2})\), and the other omitted integral is smaller still. In the retained interval \(T=\log(y/v)=L+\delta\), \(\delta=\log y-\log a\), satisfies \(|\delta|\le 0.6L\) for large \(L\). Insert (1) with \(x=y/v\) and expand \(T^{-j-1}\) and \(\log T=\log L+\log(1+\delta/L)\) to the needed finite order in \(1/L\). The integrated remainder obeys the asserted bound because
\[
\int_0^\infty e^{-y}(y^{k+1}+ky^k)(1+|\log y-\log a|)^M\,dy<\infty
\]
for every fixed \(M\); extending the resulting moment integrals to the full axis costs an exponentially small error in \(L\) times at most a fixed power of \(L\). Thus (3) is obtained by separately treating every differentiated function through (2); no differentiation of an uncontrolled asymptotic remainder is needed.

The coefficient of \(\log L\) in (3) comes only from the \(\log L\) summand of \(\log T\) and the formal series \(\widehat h(T)=\sum_{j\ge0}j!T^{-j-1}\). Its Borel transform after shifting \(T=L+\delta\) is \(e^{-u\delta}/(1-u)\), by formal binomial expansion. Inserting this in (2) gives the germ
\[
\begin{aligned}
\mathcal B\widehat A_{a,k}(u)
&=\frac{(-1)^k a^{u-1}}{1-u}
  \int_0^\infty e^{-y}(y^{k+1-u}-ky^{k-u})\,dy\\
&=\frac{(-1)^k a^{u-1}}{1-u}
  \bigl(\Gamma(k+2-u)-k\Gamma(k+1-u)\bigr)
 =(-1)^k a^{u-1}\Gamma(k+1-u).
\end{aligned}
\]
Coefficientwise integration is legitimate by the logarithmic moments just bounded; the displayed integral is analytic for \(u\) near zero. This proves (4).

## 2. Independence of the formal logarithmic coefficients

For a fixed finite set \(I\) of distinct pairs \((a,k)\), put
\[
b_{a,k}(u)=(-1)^k a^{u-1}\Gamma(k+1-u).
\]
Fix \(0<\theta<\pi/2\), and for each sign define the vector \(A_\pm(L)\) by integration componentwise:
\[
(A_\pm(L))_{a,k}=\int_{0}^{\infty e^{\pm i\theta}} e^{-Lu}b_{a,k}(u)\,du
\qquad (L>0).
\tag{5}
\]
The functions \(b_{a,k}\) are analytic near the two open rays and at the origin. Along either ray, the gamma reflection formula and Stirling's formula in a right half-plane sector show decay \(\exp(-c_\theta |u|\log|u|+O_{a,k,\theta}(|u|))\) for some \(c_\theta>0\). Indeed one may use
\(\Gamma(k+1-u)=\pi/(\sin(\pi(k+1-u))\Gamma(u-k))\); the inverse gamma factor provides the decay and the sine reciprocal is bounded for large \(u\) on either ray. The same bound holds in sufficiently small angular neighborhoods of the rays, with a possibly smaller \(c_\theta\). The integrals converge absolutely. Taylor expansion near the origin and exponential suppression away from it (Watson's lemma) show \(A_\pm(L)\sim\widehat A(L)\) in powers of \(L^{-1}\).

We will use the following precise product property. For series with zero constant term in \(L^{-1}\), the formal Borel transform converts multiplication to convolution
\[
(b_1*b_2)(u)=\int_0^u b_1(w)b_2(u-w)\,dw.
\]
This follows on monomials by the beta integral. For continuations along either ray, the segment integral defines an analytic continuation of this convolution: one may use a disk at zero union a thin open wedge around the ray, so the whole segment remains in the chosen domain. Each convolution has at most exponential growth on the ray (a polynomial in \(|u|\) times a common exponential bound suffices). Absolute Fubini on a product of two copies of the ray now shows that its Laplace integral equals the product of the individual integrals, for sufficiently large real \(L\). The same holds for each finite iterated convolution. Consequently, if \(Q(\widehat A)=0\) for a polynomial \(Q\) with complex coefficients, its constant term must vanish, and the Borel transform of the remaining formal expression is zero as an analytic germ. Analytic continuation along each ray and the product property give \(Q(A_\pm(L))=0\) for all sufficiently large real \(L\). This argument uses standard Borel–Laplace summation properties as in [2], but does not require a general theorem about resurgent singularities.

There is an explicit jump formula. The two rays can be closed using the segment \(\Re u=M+1/2\) from the lower ray to the upper one. On this segment the modulus of the sine in the reflection formula is \(\cosh(\pi\Im u)\ge1\), and \(\arg(u-k)\) stays in a fixed proper right-half-plane sector for large \(M\). Stirling gives the uniform bound \(\exp(-M\log M+O_{a,k,\theta,L}(M))\) on \(e^{-Lu}b_{a,k}(u)\), so the segment integral vanishes as \(M\to\infty\). The positive orientation is out along the lower ray and back along the upper ray. A residue at \(u=n\ge1\) is zero for \(n\le k\), and otherwise equals \((-1)^n a^{n-1}/(n-k-1)!\) for \(b_{a,k}\). Therefore
\[
A_-(L)-A_+(L)=\sum_{n\ge1}c_n e^{-nL}v_n,\qquad
c_n=\frac{2\pi i(-1)^n}{(n-1)!},\qquad
(v_n)_{a,k}=a^{n-1}(n-1)_{\underline{k}}.
\tag{6}
\]
Here \(s_{\underline 0}=1\), and \(s_{\underline k}=s(s-1)\cdots(s-k+1)\) for \(k>0\); it vanishes at the nonnegative integers \(s<k\). For any fixed \(n\), the tail after the \(n\)-th term is \(O_{I,n}(e^{-(n+1)L})\) as \(L\to+\infty\), by factorial decay of the coefficients.

Suppose there is a nonzero relation \(Q(\widehat A)=0\), with \(Q\) chosen of minimum total degree. We prove by induction on \(n\ge1\) that \(\partial_{v_n}Q\) vanishes identically as a polynomial. If this holds for \(j<n\), then \(Q(x+\lambda v_j)=Q(x)\) for every complex \(\lambda\) and every \(x\): the derivative of this polynomial in \(\lambda\) is identically zero. Thus those first \(n-1\) jump terms can be subtracted exactly from the argument of \(Q\); they need not be estimated. Since both lateral sums satisfy \(Q=0\), (6) gives
\[
0=Q\bigl(A_+(L)+c_ne^{-nL}v_n+O_{I,n}(e^{-(n+1)L})\bigr)-Q(A_+(L)).
\]
The vector \(A_+(L)\) is bounded as \(L\to\infty\). Taylor expansion for the polynomial and division by \(c_ne^{-nL}\) give \((\partial_{v_n}Q)(A_+(L))=O_{I,n,Q}(e^{-L})\), since \(2n\ge n+1\). Its full inverse-power expansion is therefore zero. A nonzero polynomial \(\partial_{v_n}Q\) would be a relation of smaller total degree, which is impossible. This closes the induction, including the case \(n=1\).

Lastly the \(v_n\) span \(\mathbb C^I\). A linear functional annihilating all of them would give an identity \(\sum_a a^s P_a(s)=0\) for every integer \(s\ge0\), in which each \(P_a\) is a linear combination of the falling factorials at that \(a\). If some polynomial is nonzero, take the largest such \(a\), divide by \(a^s\) and by \(s^{\deg P_a}\), and let \(s\to\infty\). Only the nonzero leading coefficient of \(P_a\) remains. Hence all \(P_a\) must vanish, and the distinct degrees of the falling factorials give the zero functional. All directional derivatives of \(Q\) now vanish, making \(Q\) a constant, a contradiction. This proves algebraic independence of the formal series in (4) over \(\mathbb C\).

## 3. Passage from the profiles to the functions

Suppose there is a nonzero polynomial relation among finitely many \(G_a^{(k)}(t)\) with coefficient germs meromorphic at \(t=0\). After combining identical monomials, write it
\[
\sum_\nu c_\nu(t)\prod_{(a,k)\in I}(G_a^{(k)}(t))^{\nu_{a,k}}=0,
\qquad c_\nu(t)=t^{j_\nu}(d_\nu+O(t)),\quad d_\nu\ne0,\quad j_\nu\in\mathbb Z .
\]
Take \(R=\max_\nu\left(\sum_{(a,k)}(k+1)\nu_{a,k}-j_\nu\right)\) and let \(\mathcal M\) be the indices achieving this maximum. Multiply by \(t^R\). By (3), terms outside \(\mathcal M\), and nonleading parts of coefficients within \(\mathcal M\), are flat in \(L^{-1}\), because \(t=e^{-L}\). The leading formal relation is consequently
\[
\sum_{\nu\in\mathcal M}d_\nu
  \prod_{(a,k)\in I}
    \bigl((\log L)\widehat A_{a,k}(L)+\widehat B_{a,k}(L)\bigr)^{\nu_{a,k}}=0.
\tag{7}
\]
For clarity, an all-orders expansion in integer powers of \(L^{-1}\), with a polynomial in \(\log L\) as each coefficient and degree bounded by the fixed degree of the original relation, is unique: at the first nonzero inverse power, its leading log monomial dominates every later inverse power with bounded log degree. Taking sufficiently many terms in (3) justifies this uniqueness for the finite products in (7).

Let \(D=\max_{\nu\in\mathcal M}\sum_{(a,k)}\nu_{a,k}\). Extract the coefficient of \((\log L)^D\) in (7). It is \(\sum_{\nu\in\mathcal M,\ |\nu|=D}d_\nu \widehat A^\nu\). The corresponding polynomial in independent symbols is nonzero, because the monomials are distinct and the \(d_\nu\) nonzero. This contradicts Section 2.

The variable change \(z=e^{-t}\) injects the field of meromorphic germs at \(z=1\) into that of meromorphic germs at \(t=0\). For each \(a\), the \(z\)-derivatives of \(F(z^a)\) become, in order \(k\), a triangular system of linear combinations of \(G_a^{(j)}(t)\), \(j\le k\), because \(\partial_z=-e^t\partial_t\). The top coefficient is \((-1)^k e^{kt}\), hence a unit. On adjoining missing lower-order derivatives this is an invertible polynomial change of variables over the coefficient field, so it cannot turn a nonzero polynomial into zero. The contradiction above proves the theorem.

## Sources and scope

1. Dragos Crișan and Radek Erban, [On the counting function of semiprimes](https://arxiv.org/abs/2006.16491), *Integers* 21 (2021), A122, equation (1.5) and Theorem 2.5. They state the log-leading coefficient as part of Delange's earlier asymptotic and compute the other coefficients explicitly.
2. David Sauzin, [Introduction to 1-summability and resurgence](https://arxiv.org/abs/1405.0356), for standard Borel–Laplace algebra and summation. Here only two explicit rays and a residue computation are needed.
3. Jouni Helminen, [The Stokes–Vandermonde criterion and differential transcendence of prime-counting series](https://doi.org/10.5281/zenodo.24504211), 2026 preprint, as described in Section 12.2 of [Differential transcendence of cubic and quartic polynomial series](https://hexagonmath.org/2611.01088v2). This is the closest known parallel for the Stokes mechanism. The latter source describes the single prime-indicator/prime-counting series conclusion, a part of Igor Pak's [Conjecture 2.5](https://arxiv.org/abs/1803.06636). The Zenodo full text was not independently accessible in the literature check; no theorem from that preprint is needed here.
4. Thomas Dreyfus, Charlotte Hardouin and Julien Roques, [Hypertranscendence of solutions of Mahler equations](https://doi.org/10.4171/JEMS/810), for differential independence of specific Mahler solutions and their iterates via a different method. The present series is shown not to satisfy even a nonlinear finite Mahler relation.

The literature check did not locate the joint statement for the semiprime indicator. This proof concerns formal and analytic function relations, not values at individual algebraic arguments or the complexity of any algorithm.
