# Prime-support witnesses near full density

Research note, 1 December 2026. Author checked. Let \(f(k,x)\) have the meaning in [Erdős Problem 983](https://www.erdosproblems.com/983): the least integer \(r\) such that every \(k\)-element subset \(A\subseteq[1,x]\) has more than \(r\) elements supported on one set of \(r\) primes. Write \(L=\log\log x\), \(d=x-k\), and assume \(1\le d<x\). If
\[
 \tau=\log(x/d)\longrightarrow\infty,\qquad \tau=o(L),
\]
then
\[
 f(k,x)=L-(1+o(1))\sqrt{2L\tau}.
 \tag{1}
\]
This complements the upper-\(\omega\)-tail formula in the [separate sparse-density note](https://github.com/mxym/math/blob/2fd089ca111d59e26a246270ad09e0f42045b73c/research/euclidean-tensor-geometry/theoretical-cryptography/erdos983-sparse-prime-support-witnesses.md). The fixed-density precedent is Erdős's [1970 paper, pp. 141–144](https://users.renyi.hu/~p_erdos/1970-20.pdf); in particular the product pigeonhole is due to Erdős. The endpoint where the number of omitted integers is of order \(x/\log x\) is not covered.

Put \(s=\sqrt{2L\tau}\) and \(I(v)=v\log v-v+1\), so \(I(1+u)=u^2/2+O(|u|^3)\) near \(1\). Fix \(0<\xi<1\).

## 1. Lower bound: not too many integers below the lower cutoff

Let \(r=\lfloor L-(1+\xi)s\rfloor\). Take \(y=\exp((\log x)/L^3)\), \(W=\log\log y=L-3\log L\), and track all primes in \((10,y]\) with distinct-prime count \(\omega_P\). We have \(W\log y=o(\log x)\), \(r/W\to1\), and \(0<r<W\) for large \(x\) because \(s/\log L\to\infty\). Write \(t=r/W\). An even Bonferroni truncation gives
\[
 x^{-1}\sum_{a\le x} t^{\omega_P(a)}
 \le \exp(-(1-t)W+O(1))+O(e^{-2W})+x^{-1+o(1)} .
 \tag{2}
\]
For precision this estimate is uniform for \(0<t\le1\). Expand the product \(\prod_{10<p\le y}(1-(1-t){\bf1}_{p\mid a})\) through a sufficiently large even multiple of \(W\), rounded to an even integer \(J\). The omitted main-term error is bounded by \((\sum_{10<p\le y}1/p)^{J+1}/(J+1)!\), and the total average rounding error is at most \((J+1)y^J/x=x^{-1+o(1)}\). The full main product is bounded by \(\exp(-(1-t)W+O(1))\) by Mertens with a uniform \(O(1)\). The upper truncation and next-term bounds follow by the usual Bonferroni inequalities for independent Bernoulli events with the indicated probabilities.

Since \(\omega_P\le\omega\), Markov's inequality applied to (2) with \(t=r/W<1\) gives
\[
 x^{-1}\#\{a\le x:\omega(a)\le r\}
 \le \exp(-W I(r/W)+O(1))+ \exp(-2W+o(L))+x^{-1+o(1)}
 =\exp(-(1+\xi)^2\tau+o(\tau)).
\]
Indeed \(t^{-r}=\exp(O(s))=\exp(o(L))\), and \(W-r=(1+\xi)s+O(\log L)\) gives the rate. The resulting count is \(o(d)\). Choose \(A\) of size \(x-d\) among the integers with \(\omega(a)>r\). No support of size at most \(r\) contains even one of its elements. Hence \(f(k,x)>r\).

## 2. Upper bound: enough of the lower tail remains inside every \(A\)

Put \(u=L-(1-\xi)s\). The classical Sathe–Selberg estimate for the distinct-prime function, in [Hildebrand–Tenenbaum, (1.1)–(1.2)](https://tenenb.perso.math.cnrs.fr/PPP/pi_k%28x%29.pdf#page=1), gives
\[
 x^{-1}\#\{a\le x:\omega(a)=j\}
 \asymp L^{-1/2}\exp(-L I(j/L))
\]
uniformly as \(j/L\to1\). Sum over the \(\asymp\sqrt{L/\tau}\) integers from \(\lfloor u\rfloor-\lfloor\sqrt{L/\tau}\rfloor\) to \(\lfloor u\rfloor\). Each satisfies \(L I(j/L)=(1-\xi)^2\tau+o(\tau)\), uniformly, since the last displacement changes the rate by \(O(1)\). Thus the number of integers \(\omega(a)\le u\) is at least \(x\exp(-(1-\xi)^2\tau+o(\tau))\gg d\). Every \(A\) of size \(x-d\) omits at most \(d\) integers. Consequently it contains a subset of size \(\gg d\) with \(\omega(a)\le u\).

For the product step now use a different scale \(W_1=100(\tau+\log L)\), \(y_1=\exp(e^{W_1})\), and track the primes \(P_1\) in \((10,y_1]\). Here \(W_1=o(L)\) and \(W_1\log y_1=o(\log x)\). Use (2) at this scale with \(t=1/2\) to discard \(o(d)\) integers with \(\omega_{P_1}(a)<W_1/2\). The rate is at least \((1/2-(\log2)/2)W_1+O(1)\), which is more than \(\tau\) by a diverging margin. Let \(A'\) be the remaining subset of \(A\); it still has size \(\gg d\). Multiply \(a\in A'\) by all \(b\le y_1\) with \(0.9W_1\le\omega_{P_1}(b)\le1.1W_1\), of which there are \((1-o(1))y_1\) by the usual normal order. Each product \(m=ab\le xy_1\) has \(\Omega_{P_1}(m)\ge1.4W_1\), where multiplicities are counted and the function is completely additive. Also \(\omega(m)\le u+1.1W_1+4\).

The nonnegative divisor expansion of \(z^{\Omega_{P_1}(m)}\), at \(z=1.4\), shows
\[
 \#\{m\le xy_1:\Omega_{P_1}(m)\ge1.4W_1\}
 \ll xy_1\exp(-I(1.4)W_1).
\]
Indeed the average is bounded by the Euler product \(\prod_{p\in P_1}(1+(z-1)/(p-z))\ll e^{(z-1)W_1}\), since every tracked prime exceeds \(10\), and Markov gives the display. As \(I(1.4)>0.07\), pigeonholing the \(\gg d y_1\) pairs into this pool gives one \(m\) with \(\gg\exp(I(1.4)W_1-\tau)\gg L^2\) different \(A'\)-divisors; distinct pairs give different \(a\) because \(b=m/a\). They all have their prime support in the primes of \(m\). Pad to the common ceiling \(\lceil u+1.1W_1+4\rceil\) if needed; the number of covered elements exceeds it.

Finally \(W_1=o(s)\), since \(\tau=o(L)\) and \(\log L=o(s)\). The upper bound is therefore \(L-(1-\xi+o(1))s\). Combining with §1 and letting \(\xi\downarrow0\) proves (1). The additive \(\Omega_{P_1}\) step does not assume disjoint supports.
