# The near-real transition of the symmetric semiprime canonical product

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

Let $E_2=\{n\ge1:\Omega(n)=2\}$, including prime squares, and let
$$
 F(z)=\prod_{n\in E_2}(1-z^2/n^2).
$$
The product converges locally uniformly and has precisely the prescribed simple zeros $n,-n$. The problem is to resolve its growth where the leading off-axis indicator vanishes, not to locate zeros of a Dirichlet series.

**Theorem.** Fix $C,\varepsilon>0$. As $x\to\infty$ one has, uniformly for $0\le y\le Cx/\log x$ whenever $\operatorname{dist}(x+iy,E_2)\ge\varepsilon$,
$$
 \log|F(x+iy)|=
 \frac{x\log\log x}{(\log x)^2}
 \left(\frac{\pi^2}{2}+\pi\frac{y\log x}{x}+o(1)\right).
 \tag{1}
$$
The same formula for negative $y$ uses $|y|$. In particular the real-axis term $\pi^2/2$ persists at every fixed positive distance from the zeros, for example on all half-integers. Both terms in (1) matter on scale $y\asymp x/\log x$; simply extrapolating the leading off-axis term would miss the real-axis term. Independently,
$$
 \log\max_{|z|=r}|F(z)|=\log F(ir)\sim \pi\,r\frac{\log\log r}{\log r}.
 \tag{2}
$$
Thus $F$ has order one, zero exponential type, and belongs to the Cartwright class, meaning here finite exponential type and integrable $\log^+|F(x)|/(1+x^2)$ on the real axis.

## 1. Two kernel moments

Set $L=\log x$, $B=\log\log x$, and $\eta=y/x$. Use the kernel
$$
 K_\eta(u)=\log|1-(1+i\eta)^2/u^2|
 =\tfrac12\log((u-1)^2+\eta^2)+\tfrac12\log((u+1)^2+\eta^2)-2\log u,\quad u>0 .
$$
For $0\le\eta\le1$, it is bounded in absolute value by a constant times $1+|\log u|$ near $0$, $1+|\log|u-1||$ near $1$, and $u^{-2}$ near infinity, outside the single integrable singularity. These bounds also integrate after multiplication by any fixed power of $|\log u|$. They follow from the factored expression near 0 and 1 and the expansion of $\log(1-w)$ at infinity.

For $0<s<2$, integration by parts, deleting a symmetric interval about 1, gives
$$
 \int_0^\infty K_0(u)u^{s-1}\,du
 =-\frac2s\,\mathrm{PV}\int_0^\infty
      \frac{u^{s-1}}{u^2-1}\,du
 =\frac{\pi}{s}\cot(\pi s/2).
$$
Indeed $K'_0(u)=2/(u(u^2-1))$, the difference of the interior boundary terms is $O(\delta|\log\delta|)$ for deleted half-width $\delta$, and the outer terms vanish. Substitution $v=u^2$ and the standard cotangent principal-value integral give the last equality; it also follows by splitting at 1, inverting the upper half, and using the digamma reflection formula. It yields $\int K_0=0$ and $\int K_0(u)\log u\,du=-\pi^2/2$, with differentiation under the integral justified by the stated kernel bounds for $s$ near 1. For $\eta\ge0$, $K_\eta-K_0$ is the sum of half-logs $ \tfrac12\log(1+\eta^2/(u-1)^2)$ and its analogue at $-1$. Their integrals on $u>0$ combine by symmetry into $\int_{\mathbb R}\tfrac12\log(1+\eta^2/v^2)\,dv=\pi\eta$, the latter by scaling and integration by parts. Hence
$$
 \int_0^\infty K_\eta=\pi\eta,\qquad
 \int_0^\infty K_\eta(u)\log u\,du=-\pi^2/2+o(1)\quad(\eta\to0).
 \tag{3}
$$
The second assertion uses dominated convergence.

## 2. Discrete-to-smooth approximation at the required order

Write $N(t)=\#(E_2\cap[1,t])$. The classical semiprime expansion (Delange; [Crișan–Erban, Eq. (1.5), Theorem 2.5](https://people.maths.ox.ac.uk/erban/papers/paperDCRE.pdf)) gives
$$
 N(t)=D(t)+O(t\log\log t/(\log t)^3),\qquad
 D(t)=t\!\left(\frac{\log\log t+C_0}{\log t}
                  +\frac{\log\log t+C_1}{(\log t)^2}\right)
 \tag{4}
$$
for suitable constants and all large real $t$; rounding an integer argument changes the expression and count by $O(1)$. The square terms are included. No error smaller than (4) is used.

Take $U=L^5$. In the discrete sum $\log|F(x+iy)|=\sum_{n\in E_2}K_\eta(n/x)$, remove the tails $u<1/U,\ u>U$ and the central piece $|u-1|<1/U$. Even counting all integers, the tails are $O(x(1+\log U)/U)$ using the kernel bounds and summing $\log(x/n)$ below $x/U$. More precisely only large-$u$ terms require the bound $O(x^2/n^2)$. The central piece is $O_\varepsilon((x/U+1)\log x)$, since for every semiprime in it the factor $|u-1-i\eta|=|n-x-iy|/x$ is at least $\varepsilon/x$; the other factor and $u$ are bounded away from zero there. All these discarded terms are $o(xB/L^2)$. One may choose the cutoff sides slightly off integers (by $O(1/x)$ in $u$) so there is no endpoint ambiguity, or count each endpoint separately, with the same bounds.

On the two remaining intervals insert (4) into the Stieltjes integral. There $t=xu$ has $\log t=L+O(\log U)$, so $|N(xu)-D(xu)|\ll xu B/L^3$. Integration by parts leaves the error
$$
 \ll (xB/L^3)\left[
  \sum_{\rm endpoints}u|K_\eta(u)|
  +\int_{\rm retained}u|K_\eta'(u)|\,du\right]
 \ll xB(1+\log U)/L^3=o(xB/L^2).
$$
For the last bound, near 1 differentiate the factored expression and dominate the central derivative by $1/|u-1|$; near 0 the derivative is $O(1/u)$; near infinity it is $O(u^{-3})$ by differentiating the convergent logarithm expansion. All bounds are uniform in the stated $y$-range. It remains to evaluate $x\int_{\rm retained} K_\eta(u)D'(xu)\,du$.

Put $\psi(v)=D'(e^v)$, so explicitly $\psi=h+h'$, where $h(v)=(\log v+C_0)/v+(\log v+C_1)/v^2$. Then
$$
 \psi(L)=B/L+O(1/L),\quad
 \psi'(L)=-B/L^2+O(1/L^2),\quad
 \psi''(v)=O(B/L^3)\quad (|v-L|\le 6\log L).
$$
Taylor expand at $L$ with increment $\log u$. The integrated remainder is $O(xB/L^3)$, by the kernel's integrability against $(\log u)^2$. In the two surviving moments the retained intervals can be extended to the whole positive line: their omitted kernel integrals are $O((1+\log U)^2/U)$ for $K_\eta$ and $K_\eta\log u$, by the same uniform bounds. As $\eta\le C/L$, these steps and (3) give
$$
 x\bigl(\psi(L)\pi\eta+\psi'(L)(-\pi^2/2+o(1))\bigr)
 =\frac{xB}{L^2}\bigl(\pi L\eta+\pi^2/2+o(1)\bigr).
$$
This is (1).

## 3. Maximum modulus and Cartwright property

Termwise $|1-z^2/n^2|\le1+r^2/n^2$ for $|z|=r$, with equality simultaneously at $z=ir$, proving the exact maximum assertion. Put $J(u)=\log(1+u^{-2})$; then $\int_0^\infty J(u)\,du=\pi$ by integration by parts. Using the same outer truncation $L^{-5}\le u\le L^5$ with $L=\log r$, the discrete tail is negligible by the all-integer bounds from §2. There is no central deletion, and the same integration by parts with (4) approximates the sum by $r\int J(u)D'(ru)\,du$ on the truncation; here the weighted derivative integral is bounded uniformly because $u J'(u)=-2/(1+u^2)$. Uniformly there $D'(ru)\sim(\log\log r)/\log r$, proving (2). In particular the growth order is one and the type at order one is zero.

For every real $x$, every factored term of $|F(x+iy)|$ is nondecreasing in $|y|$, so $\log^+|F(x)|\le \log^+|F(x+i)|$. Apply (1) at $y=1,\varepsilon=1$, which gives $O(x\log\log x/(\log x)^2)$ for large $x>0$. Evenness handles negative $x$; bounded intervals are harmless. The resulting integrable upper bound proves the asserted Cartwright property.

## 4. Scope and source comparison

- The arithmetic input is the standard Delange expansion as specialized in [Crișan–Erban, On the counting function of semiprimes, Eq. (1.5) and Theorem 2.5](https://people.maths.ox.ac.uk/erban/papers/paperDCRE.pdf). It is quoted, not re-proved.
- The general relation between canonical-product logarithmic growth and its radial zero count is classical; compare [Levin, Distribution of Zeros of Entire Functions](https://books.google.com/books/about/Distribution_of_Zeros_of_Entire_Function.html?id=pIHEvAEACAAJ), and the even real-zero estimates discussed in [Eremenko et al., Boris Yakovlevich Levin (1906–1993)](https://www.math.purdue.edu/~eremenko/dvi/goldberg.pdf). [N. A. Bowen, On the zeros of a class of canonical products of integral order](https://www.cambridge.org/core/journals/proceedings-of-the-edinburgh-mathematical-society/article/on-the-zeros-of-a-class-of-canonical-products-of-integral-order/BFACBE8072AE8C1CE0B9308ADB1A0E4D) studies related integral-order Tauberian questions. Neither the use of Stieltjes integrals nor the Mellin cotangent kernel is a novelty claim.
- Targeted searches did not locate the explicit semiprime near-real transition or its $\pi^2/2$ term. The main claim is (1), not the general canonical-product method or a new semiprime estimate. There is no assertion uniform at arbitrarily small distance from real zeros.
