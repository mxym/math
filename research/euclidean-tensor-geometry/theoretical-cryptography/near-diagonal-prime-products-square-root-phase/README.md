# A square-root phase transition for closely spaced prime products

It is natural to ask when the fractional part of a square root becomes uniformly spread for a family of products of two primes. The phase \(N\mapsto\sqrt N\bmod1\) is a function of the integer itself. Here we consider only its distribution in a prime-pair ensemble, not prediction of an individual label.

Write \(e(t)=e^{2\pi it}\). Fix \(\eta>0\) and \(0<\epsilon<1/3\). Choose a pair of primes uniformly subject to
\[
X<p<q\le(1+\eta)X,\qquad q-p\le H.
\]
The products are all distinct because the primes are ordered. Write \(\mu_{X,H}\) for the law of \(\sqrt{pq}\bmod1\) on the circle, \(\widehat\mu_{X,H}(h)=\int e(hz)\,d\mu_{X,H}(z)\), \(L=H/\sqrt X\), and \(w_X=(\log X)^{1/4}\). Let
\[
d\lambda_X(c)=
\frac{(\log(Xc))^{-2}\,dc}{\int_1^{1+\eta}(\log(Xu))^{-2}\,du},
\qquad 1\le c\le1+\eta.
\]
Then for any fixed \(A,B>0\),
\[
\widehat\mu_{X,H}(h)=
 \int_1^{1+\eta}\int_0^1 e\!\left(-\frac{hL^2 v^2}{8c}\right)\,dv\,d\lambda_X(c)
 +O_{\eta,\epsilon,A,B}(e^{-B w_X})
\tag{1}
\]
uniformly for real \(X,H\) with \(X^{1/6+\epsilon}\le H\le\sqrt X\,e^{A w_X}\) and integers \(|h|\le e^{A w_X}\). This is unconditional. In particular:
- If \(L\to0\), the phase law tends weakly to the point mass at \(0\) on the circle.
- If \(L\to\lambda\in(0,\infty)\), it tends to the law of \(-\lambda^2 U^2/(8C)\bmod1\), with independent uniform \(U\) on \([0,1]\) and \(C\) on \([1,1+\eta]\). This law is not uniform for any finite \(\lambda\).
- If \(L\to\infty\) in the stated band, then the discrepancy on circle arcs satisfies
\[
\sup_I\big|\mu_{X,H}(I)-|I|\big|\asymp_\eta L^{-1}.
\tag{2}
\]
More specifically, for any nonzero integer \(h\) in the same frequency range,
\[
\widehat\mu_{X,H}(h)
=\frac{e^{-i\,\operatorname{sgn}(h)\pi/4}}{L\sqrt{|h|}}
 \int_1^{1+\eta}\sqrt c\,d\lambda_X(c)
+ O_\eta\!\left(\frac1{|h|L^2}\right)
+O_{\eta,\epsilon,A,B}(e^{-Bw_X}).
\tag{3}
\]

The transition band stops at a subpower enlargement of \(\sqrt X\). No statement is made about every larger polynomial scale for \(H\), microscopic pair gaps, or individual prime pairs.

## 1. An unconditional maximal short-interval input

Use \(\vartheta(y)=\sum_{p\le y}\log p\) and
\(E_H(x)=\sup_{0\le v\le H}|\vartheta(x+v)-\vartheta(x)-v|\).
Saffari–Vaughan, Part II, Lemma 7, (6.22), together with Huxley's zero-density exponent \(12/5\), gives
\[
\int_X^{(1+\eta)X+2} E_H(x)^2\,dx
 \ll_{\eta,\epsilon} XH^2
  \exp\!\left[-c_{\eta,\epsilon}
  \left(\frac{\log X}{\log\log X}\right)^{1/3}\right]
\tag{4}
\]
in our range. In applying the original dyadic statement in a finite cover, use exponent slack \(\epsilon/2\) at the lower endpoint; the Huxley threshold \(1-2/(12/5)\) is \(1/6\). The left side is maximal in \(v\), not merely its value at \(H\). Any fixed power of \(e^{-w_X}\) is dominated by the exponential on the right of (4).

This continuous estimate can be used at integer starting points without assuming uniform primality at special starts. For an integer \(a\) and an integer \(j\in[0,H]\), \(\vartheta(a+j)-\vartheta(a)\) equals \(\vartheta(x+j)-\vartheta(x)\) throughout \(a\le x<a+1\). Thus the maximum over integer \(j\) is bounded by \(E_H(x)\) at every such \(x\). A nonintegral \(v\) changes only the subtracted length by less than \(1\) when rounded down, since \(\vartheta\) is constant between integers. Summing over the unit intervals and absorbing an \(O(X)\) term gives
\[
\sum_{X<a\le(1+\eta)X} E_H(a)^2
 \ll_{\eta,\epsilon,D} XH^2 e^{-D w_X}
\tag{5}
\]
for every fixed \(D>0\). In particular
\(\sum_{X<p\le(1+\eta)X}E_H(p)\ll_{\eta,\epsilon,D} XH e^{-D w_X}\)
after increasing the exponent used in (5), by Cauchy–Schwarz. No PNT for intervals starting at primes is separately invoked.

At an integer starting point \(p\) in the box, put
\[
A_p(v)=\pi(p+v)-\pi(p)-\int_0^v \frac{du}{\log(p+u)}.
\]
Partial summation of the signed measure with cumulative function \(\vartheta(p+v)-\vartheta(p)-v\) gives
\(\sup_{v\le H}|A_p(v)|\ll_\eta E_H(p)/\log X\).
Thus for a continuously differentiable \(f_p\) of modulus at most one,
\[
\left|\sum_{p<q\le p+H} f_p(q-p)-
 \int_0^H f_p(v)\frac{dv}{\log(p+v)}\right|
 \ll_\eta\frac{E_H(p)}{\log X}
 \left(1+\int_0^H|f'_p(v)|\,dv\right).
\tag{6}
\]
The sum at left is over primes \(q\). The inequality follows from Stieltjes integration by parts, with \(A_p(0)=0\).

## 2. Transfer to the two-variable integral

For primes in the box and \(v=q-p\), both primes are odd once \(X>2\). Taylor's formula uniformly gives
\[
\sqrt{pq}=\frac{p+q}{2}-\frac{v^2}{8p}+O_\eta(H^3/X^2).
\]
Since the first term is integral, its exponential of integer frequency drops out. The per-pair phase error \(O_\eta(|h|H^3/X^2)\) is smaller than \(e^{-D w_X}\) for every fixed \(D\) in the stated ranges. The endpoint condition \(q\le(1+\eta)X\) can temporarily be dropped for each \(p\) still in the box: the change involves at most \(O_\eta(H^2+H+1)\) integer pairs, from the upper strip of width \(H\). This is \(O(XH(\log X)^{-2} e^{-D w_X})\) for any \(D\). Neither argument requires estimates for a single prime gap.

Apply (6) with \(f_p(v)=e(-hv^2/(8p))\). Its integrated derivative is \(O_\eta(|h|H^2/X)\), at most \(O(e^{3A w_X})\). Summing (6) over the prime starting points and using (5) therefore produces an aggregate error \(O(XH(\log X)^{-2} e^{-D w_X})\) for any fixed \(D\), with its own constants. The main term is the prime average of
\[
F_h(p)=\int_0^H e(-hv^2/(8p))\frac{dv}{\log(p+v)}.
\]
On the whole box \(\|F_h\|_\infty+\int_X^{(1+\eta)X}|F_h'(t)|\,dt
\ll_\eta (H/\log X)(1+|h|H^2/X)\)
by direct differentiation. Replace the remaining prime sum by \(\int_X^{(1+\eta)X}F_h(t)\,dt/\log t\) by partial summation and the classical PNT with error \(O_\eta(X\exp(-c\sqrt{\log X}))\) for its counting function. The error is still \(O(XH(\log X)^{-2}e^{-D w_X})\). Finally replace \((\log(t+v))^{-1}\) by \((\log t)^{-1}\) at relative error \(O_\eta(H/(X\log X))\). This is uniform on the box and much smaller than each fixed \(e^{-D w_X}\).

The main term at frequency \(0\) is therefore \(H\int_X^{(1+\eta)X}(\log t)^{-2}\,dt\), asymptotic to \(\eta XH(\log X)^{-2}\), so the pair family is nonempty for all sufficiently large \(X\). This also supplies a bound on the number of pairs when Taylor's per-pair error is applied; alternatively the crude \(O(XH)\) bound absorbs the extra logarithms. Divide by the frequency-zero count, use \(t=Xc,\ v=Hu\), and obtain (1). Keeping the weight \(\lambda_X\), rather than replacing it early by the uniform density at an \(O((\log X)^{-1})\) error, is relevant when \(L\) grows faster than any fixed power of \(\log X\).

## 3. The three limits

If \(L\) has a finite limit, pointwise formula (1) on every fixed character and \(\lambda_X\) converging to the uniform law give the asserted weak limit by Fourier approximation of continuous functions. For fixed \(c\), \(h\ne0\), and \(L>0\), rescale \(w=Lv\) and extend the resulting integral to the positive half-line. The Fresnel integral is
\[
\int_0^\infty e\!\left(-\frac{h w^2}{8c}\right)\,dw
=e^{-i\,\operatorname{sgn}(h)\pi/4}\sqrt{\frac{c}{|h|}}.
\]
This is the Gaussian integral with a positive damping taken to zero; integration by parts bounds the discarded tail after \(L\) by \(O_\eta((|h|L)^{-1})\). Dividing by \(L\) yields (3). The same computation for the limiting law with any fixed \(\lambda>0\) and large frequency \(h\) has a nonzero term of order \(|h|^{-1/2}\) and an \(O_\eta(|h|^{-1})\) remainder, showing it cannot be uniform.

For growing \(L\), the coefficient at \(h=1\) has magnitude bounded above and below by positive constants times \(L^{-1}\) for large \(X\): (3) gives this since \(1\le \int\sqrt c\,d\lambda_X(c)\le\sqrt{1+\eta}\), and one may take \(B>A+1\). Integration by parts against arc discrepancy bounds the magnitude of that coefficient by \(2\pi\sup_I|\mu_{X,H}(I)-|I||\). For the upper bound use Erdős–Turán with \(T=\lfloor e^{(A+1)w_X}\rfloor\), applying (1) with \(A+1\) to cover these frequencies. Formula (3) uniformly gives \(O_\eta(L^{-1}h^{-1/2}+L^{-2}h^{-1})\) plus the negligible exponential error. The two resulting harmonic-weighted series converge, the aggregate exponential error is \(O(w_Xe^{-B w_X})\), and \(1/T\ll L^{-1}\). This proves (2). All frequencies used are integers, and the phase is explicitly on the circle; this does not assert total-variation convergence of the discrete phase law to Lebesgue measure.

## Prior inputs

This is a research note. External review is not claimed.

- B. Saffari and R. C. Vaughan, [*On the fractional parts of \(x/n\) and related sequences. II*](https://www.numdam.org/article/AIF_1977__27_2_1_0.pdf), §6.2, Lemma 7, (6.22), for the maximal \(\vartheta\) estimate under a zero-density bound. The classical Huxley density exponent gives the stated \(1/6+\epsilon\) range. For the normalization of the corresponding non-maximal Selberg bound, see also Languasco and Settimi [Lemma 3.11](https://www.impan.pl/shop/en/publication/transaction/download/product/83272).
- The closest separate fractional-power result located in the literature concerns primes themselves, e.g. A. Malik and N. Prabhu and the earlier work cited in the introduction of [*Equidistribution of \(\alpha p^\theta\) with a Chebotarev condition and applications to extremal primes*](https://arxiv.org/abs/2012.12534). The phase here is unweighted on products with a near-diagonal two-prime restriction. The maximal Selberg transfer, transition law, and finite-band arc discrepancy are distinct from single-prime fractional-power equidistribution and from fixed prime-gap asymptotics.
