# The smooth limiting law of the starred prime reciprocal sum

**Research note, 1 December 2026. Author-checked; not externally peer-reviewed.**

For a positive integer \(n\), write
\[
 S(n)=\sum_{\substack{p\le n\\2(n\bmod p)>p}}\frac1p,\qquad
 R(n)=S(n)-\frac12\sum_{p\le n}\frac1p .
\]
The remainder in the indicator is the ordinary integer remainder. The pointwise asymptotic conjecture about \(S(n)\) is from [Erdős–Graham–Ruzsa–Straus, Math. Comp. 29 (1975), printed p. 90](https://www.renyi.hu/~p_erdos/1975-27.pdf#page=8), and is [Erdős Problem #726](https://www.erdosproblems.com/726). Here we determine a limiting law for the centered sum. This does not prove the conjecture for all \(n\).

Let \(\xi_2=0\) deterministically, and independently for odd primes let \(\xi_p\) be Bernoulli of mean \((p-1)/(2p)\). Define
\[
 Z=\sum_p\frac{\xi_p-1/2}{p}.
\]
This converges almost surely and in \(L^2\), with a bounded smooth density. Uniformly over real \(t\) and large \(X\),
\[
 \left|\frac{\#\{n\le X:R(n)\le t\}}{\lfloor X\rfloor}
           -\mathbb P(Z\le t)\right|
 \ll (\log X\,\log\log X)^{-1/3}.
 \tag{1}
\]
The first and second moments also converge; the limiting mean and variance are
\[
 \mathbb E Z=-\frac14-\frac12\sum_{p>2}p^{-2},\qquad
 \operatorname{Var} Z=\frac14\sum_{p>2}(p^{-2}-p^{-4}).
 \tag{2}
\]
In particular, the asymptotic of #726 holds along a set of integers of natural density one, but (1) does not preclude exceptional sequences.

More precisely, let \(B_{\rm pr}\) be the constant in Mertens' prime reciprocal formula, let \(\gamma\) be Euler's constant, and set
\[
 C_+=B_{\rm pr}/2-1/2,\qquad C_-=B_{\rm pr}/2,\qquad
 Y_\pm(t)=\exp\!\bigl(\exp(2(t-C_\pm))\bigr).
\]
The two tails of the *limiting* law obey
\[
 -\log\mathbb P(\pm Z>t)
 \ \sim\ \frac{\pi}{4e^\gamma}\,
           \frac{Y_\pm(t)}{\log Y_\pm(t)}
 \qquad (t\to\infty).
 \tag{3}
\]
The constants \(C_\pm\) differ because \(p=2\) has no upper-half residue under the strict condition. Equation (3) takes the arithmetic limit first; we do not assert a relative tail approximation uniform in \(t\) for finite \(X\). With the alternative centering \(\tfrac12\log\log n\), the limiting variable is \(Z+B_{\rm pr}/2\).

## 1. Prime blocks and the limiting distribution

Let \(\mu_p=(p-1)/(2p)\) for odd \(p\), and \(\mu_2=0\). These are the exact proportions of upper-half residues. The means and variances of the summands \((\xi_p-1/2)/p\) are absolutely summable, since the means for odd \(p\) are \(-1/(2p^2)\) and the variances are at most \(1/(4p^2)\). The standard convergence theorem for independent centered variables with summable variances gives convergence almost surely and in \(L^2\), and summing the means and variances gives (2).

The density assertion follows from the characteristic function. For each odd \(p\), the squared absolute value of the factor at argument \(u\) is
\[
 1-4\mu_p(1-\mu_p)\sin^2\!\left(\frac{u}{2p}\right).
\]
On \(|u|\le p\le2|u|\) and \(|u|\) large, this is bounded away from 1 by an absolute constant. The prime number theorem then gives total decay
\[
 |\mathbb E e^{iu Z}|\le\exp(-c|u|/\log|u|).
 \tag{4}
\]
This is integrable with every fixed power of \(u\), so Fourier inversion gives a bounded \(C^\infty\) density with all derivatives bounded.

For the arithmetic model, sample integers \(1\le n\le X\) uniformly and let
\[
 f_p(n)=\mathbf1_{2(n\bmod p)>p}-\mu_p .
\]
For a prime block \(P<p\le P'\le 2P\), expand \(f_p\) in its finite Fourier series modulo \(p\). The zero coefficient vanishes and the sum of squares of its coefficients is at most 1 by Parseval. The nonzero frequencies \(a/p\) among these primes are distinct and separated on the circle by at least \((2P)^{-2}\). The dual form of the [Montgomery–Vaughan large sieve, Theorem 1](https://doi.org/10.1112/S0025579300004708) gives
\[
 \frac1{\lfloor X\rfloor}\sum_{n\le X}
   \left|\sum_{P<p\le P'}\frac{f_p(n)}p\right|^2
 \ll \left(1+\frac{P^2}{X}\right)\sum_{P<p\le P'}p^{-2}
 \ll \frac1{P\log P}+\frac{P}{X\log P}.
 \tag{5}
\]
Every bound here also applies to a partial dyadic block. Summing the \(L^2\) norms over dyadic blocks from \(z\) to \(Y\le X\) gives
\[
 \left\|\sum_{z<p\le Y}\frac{f_p(n)}p\right\|_2^2
 \ll \frac1{z\log z}+\frac{Y}{X\log Y},
 \tag{6}
\]
since each of the two sums is geometric up to the displayed logarithms.

Take \(z=\frac12\log X\) and \(Y=X/(\log X)^2\). Write
\(R_z(n)=\sum_{p\le z}(\mathbf1_{2(n\bmod p)>p}-1/2)/p\)
without any \(p\le n\) cutoff in this truncated variable. For \(n\ge Y\), one may replace the moving cutoff \(p\le n\) by \(p\le Y\) at a deterministic cost
\[
 \ll \sum_{Y<p\le X}1/p\ll\frac{\log\log X}{\log X}.
\]
The proportion of \(n<Y\) is \(O((\log X)^{-2})\), and even there both \(R(n),R_z(n)\) are \(O(\log\log X)\). Thus the square cost of trimming, including this exception, is \(O((\log\log X)^2/(\log X)^2)\). Applying (6) to the remaining centered terms and adding the mean bias \(O(\sum_{p>z}p^{-2})\) proves
\[
 \|R-R_z\|_2^2\ll(\log X\,\log\log X)^{-1}.
 \tag{7}
\]

Reduction of \(n\) modulo \(\prod_{p\le z}p\) gives a law within \(O((\prod_{p\le z}p)/X)=X^{-1/2+o(1)}\) in total variation of a uniform residue, by simple counts per residue and the prime number theorem. Under this uniform law the truncated bits are independent by CRT and agree in law with \(Z_z=\sum_{p\le z}(\xi_p-1/2)/p\). The independent remainder \(Z-Z_z\) has squared \(L^2\) norm \(\ll 1/(z\log z)\), since the tail variance is bounded by \(\sum_{p>z}p^{-2}\ll1/(z\log z)\) and the squared mean is smaller. Here and in (5)–(6) only a prime-counting upper bound on each dyadic block is needed for the tails.

Compare the distribution functions by allowing displacement \(\eta\) between \(R\) and \(R_z\) and between \(Z_z\) and \(Z\). Markov's inequality for the squared errors gives total exceptional probability \(O((\log X\log\log X)^{-1}\eta^{-2})\), plus the CRT error. The bounded density of \(Z\) from (4) bounds the cost of shifting a distribution threshold by \(2\eta\) by \(O(\eta)\). Taking \(\eta=(\log X\log\log X)^{-1/3}\) proves (1). For moments of order at most two, use the same \(L^2\) approximations and the CRT total variation bound: both finite sums have deterministic sup norm \(O(\log\log z)\), so the squared-moment cost of the CRT error tends to zero. This proves (2) in the stated limiting sense.

## 2. Logarithmic moment generating functions

Let \(\Phi_\pm(s)=\log\mathbb E e^{s(\pm Z)}\) for \(s\ge0\). The defining product converges locally uniformly, because the logarithm at each high prime and its first two derivatives are \(O_D(p^{-2})\) on a bounded real \(s\)-interval \(D\). This also follows by truncation and uniform exponential moment bounds for the tail, using its summable means and the bounded-variable exponential inequality. In particular the derivatives are tilted means and variances. Away from \(p=2\), each factor before taking logarithms is
\(\cosh(s/(2p))\mp p^{-1}\sinh(s/(2p))\). The \(p=2\) factor contributes \(\mp s/4\) to the logarithm. The sum of the log bias factors \(\log(1\mp p^{-1}\tanh(s/(2p)))\) has absolute value \(O(\log\log s)\): sum \(O(1/p)\) for \(p\le s\), and \(O(s/p^2)\) for \(p>s\). The sum of its derivatives is bounded by \(O(\sum_p p^{-2}\operatorname{sech}^2(s/(2p)))=O(1/(s\log s))\), as one sees by dyadic blocks below and above \(s\).

Define
\[
 g(v)=\log\cosh(1/(2v))-(2v)^{-1}\mathbf1_{v\le1},\qquad
 h(v)=\frac{\tanh(1/(2v))-\mathbf1_{v\le1}}{2v},
 \qquad K=\int_0^\infty g(v)\,dv.
\]
Both \(g,h\) are bounded near zero and \(O(v^{-2})\) near infinity. For either of these functions \(G\), the prime number theorem gives
\[
 \sum_{p>2}G(p/s)=\frac{s}{\log s}\left(\int_0^\infty G(v)\,dv+o(1)\right).
 \tag{8}
\]
Indeed on a fixed compact subinterval of \((0,\infty)\) this is the weak convergence of the rescaled prime counting measures, using piecewise continuity. The lower discarded range \(p<\epsilon s\) costs \(O(\epsilon s/\log s)\) in the limit for each fixed \(\epsilon>0\), by boundedness; the upper range \(p>As\) costs \(O(s/(A\log s))\) by the prime square-reciprocal tail. This proves (8) by letting \(\epsilon\downarrow0\) and \(A\uparrow\infty\).

For derivative calculations, \(h(v)=-vg'(v)\) away from the jump at \(v=1\); the jump of \(g\) there is \(1/2\). Integration by parts on both intervals gives \(\int_0^\infty h=K+1/2\). Taking out the term \((s/2)\sum_{2<p\le s}1/p\) from the log cosh sum, and the corresponding harmonic term from its derivative, then using (8) and [Rosser–Schoenfeld, Theorem 5](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7) in the form \(\sum_{p\le s}1/p=\log\log s+B_{\rm pr}+O((\log s)^{-2})\), shows
\[
 \Phi_\pm(s)
  =s\left(\frac12\log\log s+C_\pm+\frac{K+o(1)}{\log s}\right),
 \qquad
 \Phi_\pm'(s)
  =\frac12\log\log s+C_\pm+\frac{K+1/2+o(1)}{\log s}.
 \tag{9}
\]
The derivative formula is obtained directly using \(h\), not by differentiating an unspecified asymptotic error. Each one-prime tilted variance is \(O(p^{-2}e^{-s/p})\), since the ratios of the original two sign probabilities are bounded above and below for all odd \(p\). The \(p=2\) contribution is deterministic. Again dyadic prime bounds give
\[
 \Phi_\pm''(s)\ll(s\log s)^{-1}.
 \tag{10}
\]

## 3. Tail calculation and the constant

Fix the sign and omit it in the notation. There is a unique \(s_t>0\) with \(\Phi'(s_t)=t\) for large \(t\), since the tilted variance is strictly positive and (9) makes the derivative tend to infinity. Put \(Y=\exp(\exp(2(t-C)))\). Subtracting the defining equation \(t=\tfrac12\log\log Y+C\) from the derivative formula gives first \(\log s_t/\log Y\to1\), then
\[
 \log s_t-\log Y=-2K-1+o(1).
\]
Consequently \(s_t\sim e^{-2K-1}Y\). Chernoff's inequality with \(s_t\) gives
\[
 -\log\mathbb P(\pm Z>t)\ \ge\ s_t t-\Phi(s_t)
 =\left(\frac12+o(1)\right)\frac{s_t}{\log s_t}.
 \tag{11}
\]
For the reverse bound put \(\epsilon_t=(\log Y)^{-2}\), and choose \(s'\) by \(\Phi'(s')=t+\epsilon_t\). The same inversion gives \(s'\sim s_t\), because replacing \(t\) by \(t+\epsilon_t\) changes \(\log Y\) by \(o(1)\). Under the law tilted by \(e^{s'(\pm Z)-\Phi(s')}\), (10) and Chebyshev show \(\pm Z\in(t,t+2\epsilon_t]\) with probability \(1-o(1)\). Returning to the original law bounds its probability below by
\(\exp(\Phi(s')-s'(t+2\epsilon_t))(1-o(1))\).
By (9) and \(s'\epsilon_t=o(s'/\log s')\), this gives the reverse of (11) at the same leading order. The coefficient of \(Y/\log Y\) is thus \(e^{-2K-1}/2\).

To evaluate it, substitute \(r=1/(2v)\) in \(2\int h=2K+1\), and integrate by parts on either side of \(r=1/2\):
\[
 2K+1
 =\int_0^\infty\frac{\tanh r-\mathbf1_{r>1/2}}r\,dr
 =\log(1/2)-\int_0^\infty(\log r)\operatorname{sech}^2r\,dr.
\]
The classical expansion of \(\operatorname{sech}^2r\) into \(4\sum_{m\ge1}(-1)^{m-1}m e^{-2mr}\) gives the Mellin integral
\[
 \int_0^\infty r^{s-1}\operatorname{sech}^2r\,dr
 =2^{2-s}\Gamma(s)\eta(s-1),
 \qquad \eta(z)=(1-2^{1-z})\zeta(z).
\]
Termwise integration is absolute for \(\Re(s)>2\), and both sides are analytic on \(\Re(s)>0\) (the eta function cancels the pole), so the identity holds there. At \(s=1\) differentiation yields
\(\int_0^\infty(\log r)\operatorname{sech}^2r\,dr=\log(\pi/4)-\gamma\),
using \(\eta(0)=1/2\), \(\eta'(0)=\tfrac12\log(\pi/2)\) from the usual zeta values at zero. Hence \(2K+1=\log(2e^\gamma/\pi)\), and \(e^{-2K-1}/2=\pi/(4e^\gamma)\), proving (3).

## 4. Scope and checks

The [#726 discussion](https://www.erdosproblems.com/forum/thread/726) already mentions an \(O(X)\) centered second-moment bound. The new conclusions above are the full smooth limiting law with an effective CDF error, exact limiting moments, and the asymptotic of the two limiting tails with the explicit exponential coefficient. The pointwise large-prime argument in the [July 2026 working report](https://erdosproblemaday.com/report/726) and the [conditional pointwise result of Zeraoulia](https://doi.org/10.5281/zenodo.21882603) concern a different quantifier. Neither is used here.

An exact finite CRT check for \(p\le17\) matched all 510,510 residue classes and the 64 attained weighted cells against an independent Bernoulli convolution, including the exceptional \(p=2\). Separately, numerical integration of the convergent hyperbolic-tangent integral gave \(\pi/(4e^\gamma)=0.4409692472\ldots\), agreeing with the symbolic evaluation. These are checks of endpoints and constants, not substitutes for (1) or (3).
