# Sharp logarithmic tails for prime-indexed Bernoulli sums

Research note, 1 December 2026. Author checked.

Let \(B=\sum_p B_p\), where the \(B_p\) are independent Bernoulli variables indexed by primes, with success probabilities \(w_p\sim c p^{-\alpha}\) for fixed \(\alpha>1\) and \(c>0\). Let
\[
 C_{\alpha,c}=\frac{\pi c^{1/\alpha}}{\sin(\pi/\alpha)}.
\]
Then, for all integers \(m\to\infty\),
\[
 \log\mathbb P(B=m)
 =-\alpha m\left(
       \log m+\log\log m+\log\frac{\alpha}{C_{\alpha,c}}-1+o(1)
                     \right),                              \tag{1}
\]
and \(\mathbb P(B\ge m)\sim\mathbb P(B=m)\). An implicit saddle-point formula with relative error \(o(1)\) is proved below.

In particular, for fixed \(k\ge2\), let \(e_{k,m}\) be the natural density of integers with exactly \(m\) distinct prime factors of multiplicity exactly \(k\). Then
\[
 \log e_{k,m}
 =-k m\left(\log m+\log\log m+
                 \log\frac{k\sin(\pi/k)}{\pi}-1+o(1)\right). \tag{2}
\]
In [Elma–Martin (2024), Theorem 1.3 and Remark 1.7](https://personal.math.ubc.ca/~gerg/papers/downloads/DNPFGM.pdf), the Bernoulli representation has \(w_p=(p-1)/p^{k+1}\). Their Corollary 1.4 gives the upper leading rate, and Remark 1.5 reports the matching leading rate along infinitely many \(m\) and asks about all \(m\). Formula (2) gives the rate and its next logarithmic and linear terms as \(m\to\infty\) through all integers, for each fixed \(k\). Their Proposition 3.2 estimates the growth order of a related prime product; retaining its full prime-scale kernel gives the constant here.

There is an elementary uniform statement as well. If \(p_m\) is the \(m\)-th prime and \(\vartheta(u)=\sum_{p\le u}\log p\), then
\[
           \log e_{k,m}=-k\vartheta(p_m)+O(m)
             \qquad \text{for all }k\ge2,\ m\ge1,             \tag{2a}
\]
with an absolute implied constant. Thus \(\log e_{k,m}/(km\log m)\to-1\) uniformly over all integers \(k\ge2\) as \(m\to\infty\); the more precise linear term in (2) remains a fixed-\(k\) statement. The estimate (2a), unlike the saddle-point prefactor, uses no local limit theorem.

There is also an application to consecutive divisor counts. Write \(\tau_{\rm odd}(n)\) for the largest odd divisor of \(\tau(n)\), and set
\[
 R(n)=\frac{\tau_{\rm odd}(n+1)}{\tau_{\rm odd}(n)}.
\]
For any fixed real \(y>0\), the set \(R(n)\ge3^y\) has a natural density \(D(y)\), and for any fixed nonnegative integer \(m\), the set \(R(n)=3^m\) has a natural density \(a_m\). As \(y\to\infty\) and \(m\to\infty\), respectively,
\[
 \begin{aligned}
 \log D(y)&=-2y\left(\log y+\log\log y+\log(2/\pi)-1+o(1)\right),\\
 \log a_m&=-2m\left(\log m+\log\log m+\log(2/\pi)-1+o(1)\right).
 \end{aligned}                                               \tag{3}
\]
This describes the tail of the limiting odd-part ratio, not the tail of the unmodified ratio in [Erdős #964](https://www.erdosproblems.com/964). The relevant odd-part atom is the probability used to define the local-limit coefficient \(c_{\tau,3^m}\) of [Tao–Teräväinen, Remark 4.2](https://arxiv.org/pdf/2512.01739#page=44). The sample-size limit in the definition of the densities precedes the large-\(m\) or large-\(y\) limit. No result on their exceptional set of sample scales for the full divisor-count ratio, or on its local limits for a growing odd ratio, is asserted.

## 1. Prime-sum saddle

Put \(K(t)=\log\mathbb E e^{tB}\) and \(x=e^{t/\alpha}\). All sums and products here converge absolutely for each fixed \(t\), since \(\sum_p w_p<\infty\). The tilted success probabilities are
\[
 b_p(t)=\frac{w_p e^t}{1+w_p(e^t-1)},\qquad
 K'(t)=\sum_p b_p(t),\qquad
 K''(t)=\sum_p b_p(t)(1-b_p(t)).
\]
The equalities follow by termwise differentiation on compact intervals, with all summands \(O_t(w_p)\) except finitely many. The prime number theorem gives, as \(t\to\infty\),
\[
 \begin{aligned}
 K(t)&\sim C_{\alpha,c}\frac{x}{\log x},\\
 K'(t)&\sim \frac{C_{\alpha,c}}{\alpha}\frac{x}{\log x},\\
 K''(t)&\sim\frac{C_{\alpha,c}}{\alpha^2}\frac{x}{\log x}.
 \end{aligned}                                               \tag{4}
\]
Here are the integral and endpoint details. On each compact \(p/x\) interval \([\epsilon,A]\subset(0,\infty)\), the three local summands tend uniformly to the functions
\[
 \log(1+c u^{-\alpha}),\quad
 \frac{c}{u^\alpha+c},\quad
 \frac{c u^\alpha}{(u^\alpha+c)^2},\qquad u=p/x.
\]
The prime number theorem replaces the sum on such an interval by \(x/\log x\) times the integral of the displayed function, with an \(o(x/\log x)\) error; ordinary Riemann sums using the asymptotic count in each fixed subinterval suffice. For \(p<\sqrt{x}\) the log summands are \(O(\log x)\) each and the derivative summands are bounded, so their sum is negligible. For \(\sqrt{x}\le p\le\epsilon x\), dyadic subdivisions \(x2^{-j-1}<p\le x2^{-j}\) give \(O(x2^{-j}/\log x)\) primes per bin and log summands \(O(1+j)\), so the normalized bound tends to zero as \(\epsilon\downarrow0\). The derivative summands cost no more. For \(p>Ax\), all three summands are bounded by \(O((x/p)^\alpha)\), and partial summation with \(\pi(z)\ll z/\log z\) gives \(O(A^{1-\alpha}x/\log x)\) for \(A\ge1\). Thus the integrals extend over \((0,\infty)\).

The integral of \(c/(u^\alpha+c)\) is \(c^{1/\alpha}\pi/(\alpha\sin(\pi/\alpha))\), by scaling and Euler's beta integral. Integration by parts shows that the log kernel has \(\alpha\) times this integral, and the third kernel has \(1/\alpha\) times this integral (it is \(-u/\alpha\) times the derivative of the second kernel). The boundary terms vanish by \(\alpha>1\). This proves (4).

Since \(K'\) is continuous, strictly increasing and unbounded, for sufficiently large integer \(m\) there is a unique \(t_m>0\) with \(K'(t_m)=m\). Let \(s_m=t_m/\alpha=\log x_m\). The second relation of (4) yields \(m\sim (C_{\alpha,c}/\alpha)e^{s_m}/s_m\). Taking logarithms first gives \(s_m\sim\log m\), then
\[
 s_m=\log m+\log\log m+\log(\alpha/C_{\alpha,c})+o(1),\qquad
 K(t_m)\sim\alpha m,\qquad K''(t_m)\sim m/\alpha.             \tag{5}
\]

## 2. Exact mass by exponential tilting

Under the measure tilted by \(e^{t_m B-K(t_m)}\), the Bernoulli variables are still independent with success probabilities \(b_p(t_m)\); this follows by factoring expectations on finite cylinders. Put \(\sigma^2=\sum_p b_p(t_m)(1-b_p(t_m))\sim m/\alpha\). The tilted mass at its integer mean is
\[
                   \mathbb P_{t_m}(B=m)
                       \sim (2\pi\sigma^2)^{-1/2}.           \tag{6}
\]
For completeness, Fourier inversion of the centered variable proves this directly. For small \(u\), the Taylor formula for
\(\log(1+b_p(e^{iu}-1))-i b_pu\) has quadratic term
\(-b_p(1-b_p)u^2/2\) and error \(O(b_p|u|^3)\) uniformly in \(b_p\in[0,1]\), by expanding the logarithm once \(|e^{iu}-1|\le1/2\). Summing the errors gives \(O(m|u|^3)\), which is \(o(1)\) uniformly on \(|u|\le m^{-2/5}\). The central integral is therefore \((1+o(1))(2\pi\sigma^2)^{-1/2}\) after the Fourier normalization. On \(m^{-2/5}\le|u|\le\pi\) the exact identity
\[
 |1-b_p+b_pe^{iu}|^2=1-4b_p(1-b_p)\sin^2(u/2)
\]
bounds the product in absolute value by \(\exp(-2\sigma^2\sin^2(u/2))\le\exp(-c_0 m^{1/5})\) with \(c_0>0\). This contributes \(o(m^{-1/2})\). The infinite product and inversion are valid since the tilted sum of success probabilities is finite.

Undoing the tilt proves the implicit equivalent
\[
       \mathbb P(B=m)\sim
       \frac{\exp(K(t_m)-t_m m)}{\sqrt{2\pi K''(t_m)}}.        \tag{7}
\]
Moreover the probability strictly above \(m\), after dividing by \(\exp(K(t_m)-t_m m)\), is at most \(e^{-t_m}\) by the support on integers. By (5) this is \(o(m^{-1/2})\). The tail equivalent follows from (6); inserting (5) into the logarithm of (7) proves (1).

The formula also applies directly to the three variants in Elma–Martin's Corollaries 1.14–1.15, with \(c=1\) and \(\alpha=2,2,3\), respectively. In the original exact-multiplicity application, their uniform Theorem 1.1 gives a finite-sample consequence: for each fixed \(k\ge2\) and \(0<\epsilon<1/(2k)\), the count of \(n\le X\) with exactly \(m\) primes of valuation exactly \(k\) is \((1+o(1))Xe_{k,m}\) uniformly for integers
\[
 0\le m\le \left(\frac1{2k}-\epsilon\right)
                   \frac{\log X}{\log\log X}.
\]
Indeed (2) gives \(e_{k,m}\ge X^{-1/2+k\epsilon/2}\) on this range for all sufficiently large \(X\), using positivity for the finitely many small \(m\). The relative \(O(X^{1/2}\log X)\) count error therefore tends to zero. No claim that this cutoff in \(m\) is optimal is made.

## 2a. Uniform bound across all multiplicities

For \(w_p=(1-1/p)p^{-k}\) and \(m\ge1\), one event in \(B=m\) is that precisely the first \(m\) primes succeed. Its probability is at least
\[
 \prod_{p\le p_m}\frac{p^{-k}}2\prod_{p>p_m}(1-p^{-2})
 \ \ge\ \zeta(2)^{-1}\exp\bigl(-k\vartheta(p_m)-m\log2\bigr).
\]
For the upper bound use \(z=p_m^k\) and
\[
 \begin{aligned}
 \log\mathbb P(B=m)
 &\le -m\log z+\log\mathbb E z^B\\
 &\le -k\vartheta(p_m)+m\log2+\sum_{p>p_m}(p_m/p)^2.
 \end{aligned}
\]
Indeed when \(p\le p_m\), the local factor is at most \(1+(p_m/p)^k\le2(p_m/p)^k\), whereas above \(p_m\) its logarithm is at most \((p_m/p)^k\le(p_m/p)^2\). On dyadic shells above \(p_m\), the usual \(\pi(u)\ll u/\log u\) bound shows the last sum is \(O(p_m/\log p_m)=O(m)\), with absolute constants. This proves (2a), and the prime number theorem gives its stated uniform leading-rate consequence.

## 3. The consecutive odd-part ratio

The local law for the valuations \((v_p(n),v_p(n+1))\) at a fixed prime is
\[
 \mathbb P((0,0))=1-\frac2p,\qquad
 \mathbb P((e,0))=\mathbb P((0,e))=(1-1/p)p^{-e}\quad(e\ge1).
                                                               \tag{8}
\]
These pairs are independent across primes in the limiting model, as follows from CRT after truncating all valuations at fixed cutoffs. For each \(p\) let \(Y_p\) be the signed base-3 logarithm of the odd part of \(e+1\) in (8), positive when the positive valuation belongs to \(n+1\), negative when it belongs to \(n\), and zero for \((0,0)\). Then \(L=\sum_pY_p\) has almost surely finitely many nonzero summands because the probability of \(e\ge2\) is \(2/p^2\).

For sampling \(n\le X\), the fraction for which either \(n\) or \(n+1\) is divisible by some \(p^2\) with \(p>P\) is \(O(1/P+X^{-1/2})\), from the floor count at primes \(p\le\sqrt{X+1}\) and the sum of \(p^{-2}\). The probability of the corresponding model event is \(O(1/P)\). At the finite set \(p\le P\) the finite truncated valuation patterns converge in total variation by CRT; the discarded high valuations have arbitrarily small probability by the geometric tails (or their elementary integer divisibility counts). It follows that the distribution of \(R(n)\) converges in total variation on the positive odd rationals to the law of \(3^L\). In particular the natural densities defined above exist even at atoms. The map \(r\mapsto\log r/\log2\bmod1\) is injective on reduced positive ratios of odd integers, since their quotient cannot be a nontrivial power of two; thus the odd atom in (3) is Tao–Teräväinen's \(c_{\tau,3^m}\).

To lower bound the atom \(L=m\), condition on the event \(Y_p\in\{0,1\}\) for *all* \(p\). This event has fixed positive probability: the omitted local probabilities sum to a finite number, and none is one. The conditioned variables are independent with
\[
 w_p=\frac{\mathbb P(Y_p=1)}
           {\mathbb P(Y_p=0)+\mathbb P(Y_p=1)}
       \sim p^{-2}.
\]
Here the positive exponent \(e=2\) is the leading way to have odd part \(3\), and the next possible \(e\) is \(5\). The probability of any other nonzero local value is \(O(p^{-2})\), so the denominator tends to one. Formula (1) for \(\alpha=2,c=1\) supplies the lower logarithmic asymptotic for \(a_m\), and taking the atom at \(\lceil y\rceil\) gives the same lower bound for \(D(y)\).

For the upper bound, write \(x=e^{t/2}\) and let \(o_e\) denote the odd part of \(e+1\). The local factor of \(\mathbb E e^{tL}\) is
\[
 1+(1-1/p)\sum_{e\ge2}p^{-e}
                  \left(o_e^{\,t/\log3}+o_e^{-t/\log3}-2\right).
\]
For fixed \(t\), convergence and the product identity follow by first dominating with \(\mathbb E e^{|t|\sum_p |Y_p|}\), whose Euler product converges by \(O_t(p^{-2})\) local errors. The \(e=2\) term is \((1-1/p)p^{-2}(x^2+x^{-2}-2)\). Choose any fixed
\[
 \frac{2\log4}{3\log3}=\gamma<\beta<1 .
\]
Since \((e+1)^{1/e}\) decreases with \(e\ge1\), for \(e\ge3\) one has \((e+1)^{t/\log3}\le x^{\gamma e}\). For \(p\ge x^\beta\), summing their local contributions is bounded by \(O((x^\gamma/p)^3)\); summing over these \(p\) costs \(O(x^{3\gamma-2\beta})=o(x/\log x)\). This bounds the error in the sum of the logarithms as well, since all local factors are at least one for real \(t\). The factors with \(p<x^\beta\) contribute at most \(O(x^\beta t\log(2+t))=o(x/\log x)\): uniformly at each such prime the log of the local factor is \(O(t\log(2+t))\) by bounding \(p^{-e}\le2^{-e}\) and maximizing \((e+1)^{t/\log3}2^{-e/2}\) before summing the remaining geometric series.

The leading local factor \(1+(1-1/p)p^{-2}(x^2+x^{-2}-2)\) can be replaced by \(1+x^2/p^2\) for \(p\ge x^\beta\). Its logarithmic error per prime is \(O((1/p+x^{-2})\min\{1,x^2/p^2\})\), and the sum is \(o(x/\log x)\), since \(\sum_{n\ge1}\min\{1,x^2/n^2\}=O(x)\). The missing small primes in the simplified factors also contribute \(O(x^\beta\log x)\). Applying the log-kernel calculation of §1 now shows that
\[
                  \log\mathbb E e^{tL}\sim\frac{\pi x}{\log x}.
\]
Markov's inequality at \(t=2(\log y+\log\log y+\log(2/\pi))\) gives the upper bound in (3), because then \(x=(2/\pi)y\log y\) and this logarithmic moment is \((2+o(1))y\). The same bounds the atom at \(y=m\). Rounding \(y\) up for the lower bound changes the logarithmic expression by \(O(\log y)=o(y)\), completing the proof.
