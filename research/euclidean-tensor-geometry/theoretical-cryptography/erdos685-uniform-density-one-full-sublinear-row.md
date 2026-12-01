# A single density-one normal order over the full sublinear row: Erdős #685

Research note, 1 December 2026. Author checked.

Let \(\omega(m)\) count distinct prime factors, and for \(1\le k<n\) write
\[
 W(n,k)=\omega\!\left(\binom nk\right),\qquad
 D(n,k)=\sum_{k<p\le n}\frac1p .
\]
There is a set \(\mathcal N\) of natural density one such that
\[
 W(n,k)=(1+o(1))\,kD(n,k)
 \tag{1}
\]
as \(n\to\infty\) through \(\mathcal N\), for **every** integer choice \(1\le k=k(n)<n\) with \(k(n)=o(n)\). Equivalently, for each positive upper bound \(u(n)=o(n)\), the error is uniform on this same set over all integers \(1\le k\le u(n)\) (with nothing to assert when the range is empty). This includes bounded \(k\) and all lower logarithmic scales. The region \(n^{9/10}\le k=o(n)\) is pointwise, with no exceptional set. The result holds with \(p<n\) instead of \(p\le n\) as well.

The result is a simultaneous normal order in rows, not the pointwise conjecture of [Erdős Problem 685](https://www.erdosproblems.com/685). [Erdős (1979), p. 77](https://www.renyi.hu/~p_erdos/1979-23.pdf#page=7) asks for pointwise uniformity and mentions logarithmic values of \(k\). [Erdős–Gupta–Khare (1976)](https://www.renyi.hu/~p_erdos/1976-29.pdf) give an averaged first-moment result. [Weatherhead (2026), Theorem 3 and Proposition 16](https://www.researchgate.net/publication/409471385_Erdos_Problem_685_at_Density_One_An_Unconditional_Proof_of_the_Erdos-Gupta-Khare_Second-Moment_Conjecture) obtains fixed \(k=\lfloor n^\theta\rfloor\) and a class of slowly varying subpolynomial \(k\), with a bounded-multiplicity linearization for the former. His discussion explicitly differentiates those results from a single uniform result over arbitrary \(k(n)\). Here the separating step is the elementary one-sided maximal estimate, used both with a fixed-exponent mesh and with a geometric reciprocal-mean mesh; the nearby [pointwise quotient-window note](https://github.com/mxym/math/blob/eb5f2b60260c9f1f77cd0b1783aa6e94f21cb89b/research/erdos-685-pointwise-prime-divisor-count/README.md) treats wider ranges without exceptional \(n\) when \(k\) is polynomially bounded away from \(n\).

## 1. Two elementary reductions

For real \(y\ge1\), define \(F_y(m)=\#\{p>y:p\mid m\}\). Since a prime \(p>k\) divides at most one member of \((n-k,n]\cap\mathbb Z\), and never divides \(k!\), one has the exact identity for the large-prime part and the remainder bound
\[
 0\le W(n,k)-\sum_{m=n-k+1}^n F_k(m)\le \pi(k).
 \tag{2}
\]
This is the large-prime/additive-function identity also used by Weatherhead.

We use the one-sided discrete maximal estimate. If \(e(m)\ge0\) is finitely supported on \(\mathbb Z\) and \(J\) is a finite set of integer endpoints, then
\[
 \#\left\{n\in J:\sup_{h\ge1}\frac1h\sum_{m=n-h+1}^n e(m)>v\right\}
 \le \frac1v\sum_m e(m)\qquad(v>0).
 \tag{3}
\]
Choose one witnessing interval for each endpoint in the displayed set. Select the largest endpoint not covered by previously selected intervals and its witness, until all endpoints are covered. The chosen intervals are disjoint: the new endpoint is to the left of all previously chosen intervals. Their lengths sum to at least the number of endpoints, and the sum of \(e\) over them exceeds \(v\) times their total length. This proves (3).

It suffices initially to consider \(X\le n\le2X\) and all \(1\le k\le n^{9/10}\). Take \(X\) to be a large integer (later powers of 2 suffice) and write
\[
 M_X(y)=\sum_{y<p\le2X}\frac1p .
\]
Uniformly for \(k\) in this range,
\[
 D(n,k)=M_X(k)+O(1/\log X),\qquad M_X(k)\gg1.
 \tag{4}
\]
The upper-half reciprocal mass is \(O(1/\log X)\) by the prime number theorem; the positive lower bound follows by Mertens from \((2X)^{9/10}<X^{0.91}\) for large \(X\). Thus it will suffice to approximate the average in (2) by \(M_X(k)\) uniformly with arbitrarily small relative error outside \(o(X)\) endpoints.

## 2. Large reciprocal mean: all lengths at once

For every \(y\ge1\) there is an absolute second-moment bound
\[
 \sum_{m\le2X}|F_y(m)-M_X(y)|^2
 \ll X(1+M_X(y)).
 \tag{5}
\]
Here is an elementary bounded-range Turán–Kubilius argument. Let \(Z_0=2X\) and split the prime factors at \(\sqrt{Z_0}\). For primes up to \(\sqrt{Z_0}\), use \(\mathbb P_{m\le Z_0}(p\mid m)=1/p+O(1/Z_0)\) and \(\mathbb P_{m\le Z_0}(pq\mid m)=1/(pq)+O(1/Z_0)\) for distinct \(p,q\). The errors over pairs total \(O(\pi(\sqrt{Z_0})^2/Z_0)=O(1)\). The diagonal part is at most the sum of the involved reciprocal primes; the errors from centering the first moment are also \(O(1)\), as this reciprocal sum is \(O(\log\log Z_0)\) and there are at most \(\sqrt{Z_0}\) primes. Above \(\sqrt{Z_0}\), each integer has at most one such prime divisor and the reciprocal sum is \(O(1)\) by Mertens. Adding these squared errors proves (5).

Fix a small tolerance \(0<\eta<1/4\). Choose any \(A\ge 10/\eta\), to be held fixed first and sent to infinity after the limit in \(X\). For \(s_j=A(1+\eta)^j\le M_X(1)\), let \(y_j\) be the smallest positive integer with \(M_X(y_j)\le s_j\). The jump size is at most \(1/2\); hence \(s_j-1/2\le M_X(y_j)\le s_j\). Also add \(y=1\) as the top-mean endpoint. If this grid is empty the large-mean case is absent. By Cauchy–Schwarz and (5), for each grid point \(y\) with \(\mu=M_X(y)\ge A-1/2\),
\[
 \sum_{m\le2X}\frac{|F_y(m)-\mu|}{\mu}\ll \frac X{\sqrt\mu}.
\]
Apply (3) to these normalized absolute errors (extended by zero outside \([1,2X]\)). The union of endpoints in \([X,2X]\) where some backwards interval has an average error greater than \(\eta\) at a grid point has size
\[
 \ll \frac X\eta\sum_{\rm grid}\mu^{-1/2}
 \ll \frac{X}{\eta^2\sqrt A}.
 \tag{6}
\]
The upper endpoint \(y=1\) adds at most one term of this size. If \(M_X(k)\ge A\), it is bracketed by consecutive actual grid means whose ratio is at most \(1+O(\eta+1/A)\); \(F_y(m)\) is decreasing in \(y\), so its backwards average for \(y=k\) is bracketed too. Equality of actual means causes no ambiguity, since then there is no intermediate prime at most \(2X\). Outside (6), for every such \(k\) the average in (2), divided by \(k\), equals \((1+O(\eta))M_X(k)\). Also \(\pi(k)/k\le1\le M_X(k)/A\), which handles the remainder for the same relative tolerance.

## 3. Bounded reciprocal mean: one short smoothing scale suffices

Now suppose \(M_X(k)<A\). Put \(a=\exp(-(A+2))\). Since \(M_X(X^a)=-\log a+o(1)>A\) by Mertens, choices in this case have \(k>X^a\) for large \(X\). Fix a finite grid of exponents in \([a,0.92]\) including its endpoints, fine enough that \(-\log\alpha\) changes by at most \(\eta\) on any mesh interval. Its size depends only on \(A,\eta\). Use prime thresholds \(y=X^\alpha\) at grid points. For all \(m\le3X\), \(F_y(m)\) is bounded by an integer \(J\) depending only on \(a\) (the product of the \(F_y(m)\) primes divides \(m\)).

We use [Matomäki–Radziwiłł, Annals 183 (2016), Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v183-n3-p06-p.pdf#page=1), uniformly in the real-valued bounded multiplicative function. For each \(y\) and each of \(J+1\) distinct fixed \(r\)'s in \((0,1]\), the function \(r^{F_y(m)}\) is multiplicative and lies in \([0,1]\) on all positive integers. On \(0\le F_y(m)\le J\), the value \(F_y(m)\) is a fixed real linear combination of these powers by Vandermonde inversion; the coefficients depend only on the chosen \(r\)'s. This is the bounded-multiplicity step of Weatherhead's fixed-exponent argument. Apply the uniform theorem at the single length \(H=\lfloor\log X\rfloor\) on both dyadic blocks \([X/2,X]\) and \([X,2X]\), and combine the finitely many functions. The long means of \(F_y\) on both dyadic blocks are \(M_X(y)+o(1)\): directly sum prime-divisibility indicators over each block, with total floor error \(O(\pi(2X))=o(X)\) and discrepancy at most \(O(1/\log X)\) in the upper limit of the reciprocal prime sum. Thus for each mesh point \(y\) the smoothed means
\[
 f_{y,H}(m)=\frac1H\sum_{i=0}^{H-1}F_y(m+i)
\]
have \(\sum_{X/2\le m\le2X}|f_{y,H}(m)-M_X(y)|=o_{A,\eta}(X)\). The theorem supplies convergence in measure to the long average, which gives this \(L^1\) bound because \(F_y\) is bounded here. An interval endpoint shift by at most one changes a length-\(H\) average by \(O(J/H)\), so the integer form has no endpoint effect.

Apply (3) to these smoothed absolute errors, setting them zero outside the displayed interval for \(m\). Apart from \(o_{A,\eta}(X)\) endpoints, the backwards means of each \(f_{y,H}\) differ from the corresponding \(M_X(y)\) by at most \(\eta\) **simultaneously for all lengths** whose intervals stay in \([X/2,2X]\). In the application they do stay there since \(k\le n^{9/10}\). Undoing the smoothing in a backwards interval of length \(k\) costs \(O(JH/k)=o_A(1)\), by shifting each term's window by \(0,\ldots,H-1\) and bounding the two ends. Finally, \(k\in[X^a,X^{0.91}]\) is bracketed by the fixed mesh thresholds; their prime reciprocal means differ by at most \(\eta+o_A(1)\) by Mertens. Monotonicity therefore gives an \(O(\eta)\) absolute error for \(F_k\)'s backwards mean. By (4) this is also an \(O(\eta)\) relative error, and \(\pi(k)/k=o_A(1)\).

Combining the two cases, for a fixed error tolerance the limiting relative measure of exceptions is \(O_\eta(A^{-1/2})\) on \([X,2X]\) for every fixed sufficiently large \(A\). Send \(A\) to infinity **after** \(X\) to obtain an exceptional proportion tending to zero. Summing the dyadic blocks gives convergence in natural density of the maximal relative error in (1), over all \(k\le n^{9/10}\), to zero. In particular there is one density-one set on which this maximal error tends to zero. To see this last step directly, pick increasing \(N_j\) so that for every \(N\ge N_j\) at most \(2^{-j}N\) integers \(n\le N\) have maximal error \(>1/j\). Delete these bad integers in each block \([N_j,N_{j+1})\). For every \(j_0\), a finite initial range plus at most \(N\sum_{j\ge j_0}2^{-j}\) deletions occur below \(N\).

## 4. The top of the sublinear row, without exceptions

For \(n^{9/10}\le k\le n/3\), put \(q=\lfloor n/k\rfloor\). The relevant primes \(p>k\) counted in (2) occur once, by quotient, in
\[
 \left((n-k)/m,\ n/m\right],\qquad 1\le m\le q .
\]
For \(m\le q-1\) the full window is above \(k\); the last window is truncated at \(k\). All full windows have length \(k/m\ge k^2/n\ge n^{4/5}\), and lower endpoint at least \((2/3)k\). Thus the ordinary all-interval prime asymptotic is more than enough, uniformly. For example, apply [Guth–Maynard, Corollary 1.3](https://arxiv.org/pdf/2405.20552) after partitioning each full window into subintervals of length \(\lfloor n^{7/10}\rfloor\): all starting points are in \([(2/3)k,n]\), so the corollary's length hypotheses \(x^{17/30+\varepsilon}\le y\le x^{0.99}\) hold with fixed \(\varepsilon=1/20\), and the last remainder has \(O(n^{7/10})=o((k/m)/\log n)\) integers. This subdivision also covers the full last window if used as an upper bound. Within each window \(\log t=\log(n/m)+O(1)\), since \(k\le n/3\). The count of primes in a full window is therefore \((1+o(1))k/[m\log(n/m)]\), uniformly.

The truncated last window contributes \(O(k^2/(n\log n))\), using \(q\asymp n/k\), and primes \(p\le k\) contribute \(O(k/\log n)\). Comparing the decreasing function \(t\mapsto [t\log(n/t)]^{-1}\) with its integral (the missing endpoints cost \(O(1/\log n)\)) gives
\[
 W(n,k)
  =(1+o(1))\, k\int_1^{n/k}\frac{dt}{t\log(n/t)}
        +O(k/\log n)
  =(1+o(1))\,k\log\frac{\log n}{\log k}+O(k/\log n).
 \tag{7}
\]
All error terms are uniform in this range. By partial summation of the prime number theorem,
\[
 D(n,k)=(1+o(1))\log\frac{\log n}{\log k}+O(1/\log n)
\]
there as well: the endpoint errors are bounded by \(O(1/\log k)\), and the integral error is \(o(1)\) times the main integral uniformly for \(t\ge k\). If \(n/k\to\infty\), the logarithmic main term is at least \(\log(n/k)/\log n\), and the \(O(k/\log n)\) error in (7) is relatively \(O(1/\log(n/k))\). This proves the pointwise patch and leaves the density-one set from §3 unchanged. Dropping \(p=n\) changes \(D(n,k)\) by at most \(1/n\), negligible in both ranges.

For finite bookkeeping, the \(p>k\) identity in (2) was checked directly against exact binomial coefficients for all 45,149 pairs \(2\le n\le300,\ 1\le k\le n\). This is a check on the indexing and the distinction between large and small prime factors, not an input to any asymptotic step.
