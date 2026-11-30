# The primorial overshoot in Hittmeir's bit bound

Source: Markus Hittmeir, [*Integer factorization as subset-sum problem*](https://doi.org/10.1016/j.jnt.2023.02.010), J. Number Theory 249 (2023), 93–118. The proof line discussed here was checked in both author versions [arXiv:2205.10074v1](https://arxiv.org/pdf/2205.10074v1) and [v2](https://arxiv.org/pdf/2205.10074v2), in the proof of Proposition 4.4. This note counts only the jump of a prescribed integer threshold map. It does not modify the method in the source, give a factorization procedure, or analyze any distribution of numbers to be factored.

## 1. Worst case: the jump is logarithmic, not bounded

Let \(q_1=3,q_2=5,\ldots\) be the odd primes and write \(M_0=1\), \(M_j=\prod_{i=1}^j q_i\). For a positive integer threshold \(\Lambda\), the choice in the source is
\[
 m(\Lambda)=M_j,\qquad M_{j-1}\le \Lambda<M_j.
\]
In particular the inequality is strict at the upper end. The line \(m\in\Theta(\Lambda)\) is false: at \(\Lambda=M_{j-1}\) the ratio \(m/\Lambda\) equals \(q_j\), and at \(\Lambda=M_j-1\) the ratio tends to one. The exact elementary inequalities are
\[
 1<\frac{m(\Lambda)}{\Lambda}\le q_j,\qquad
 \vartheta(q_j)-\log 2-\log q_j
 \le \log\Lambda<\vartheta(q_j)-\log 2.
\]
Here \(\vartheta\) is Chebyshev's prime log-sum, and logs are natural. By the prime number theorem, \(q_j\sim\log\Lambda\) uniformly over the whole interval. Thus the quantifier-sharp upper scale is \(\Lambda\log\Lambda\):
\[
 \liminf_{\Lambda\to\infty}\frac{m(\Lambda)}{\Lambda}=1,\qquad
 \limsup_{\Lambda\to\infty}\frac{m(\Lambda)}{\Lambda\log\Lambda}=1 .
\]

This fixes the particular size comparison without changing the final bit bound of Proposition 4.4 on its stated premises. The proof's factor \(m/2^{\omega(m)}\) is at most \(q_j\Lambda/2^{\pi(q_j)-1}\), and \(q_j=O(\log\Lambda)\) is absorbed by the ignored polylogarithmic factors. Also the estimate \(\pi(q_j)\sim\log\Lambda/\log\log\Lambda\) is unchanged. Thus the logarithmic jump does not remove the leading \(\log 2\) from the saving in the stated soft bound. This is not an audit of the remaining steps of that proof. In particular the proposition is a bound for one proper factor with its supplied threshold condition; it is not a polynomial bit bound for general complete factorization.

## 2. Uniform thresholds: there is no single limit law

Let \(A_X\) be uniform on \(\{1,\ldots,X\}\), and \(R_X=m(A_X)/A_X\). Put \(X=uM_{j-1}\) in its block, with \(1\le u<q_j\), and put \(v=X/M_j=u/q_j\). Let \(W\) be the Pareto variable with \(\Pr(W>r)=1/r\) for \(r\ge1\). The full list of subsequential weak limits of \(R_X\) on \([1,\infty]\) is
\[
 \begin{array}{ll}
 u\longrightarrow a\in[1,\infty):
   & a^{-1}\mathcal L(W)+(1-a^{-1})\delta_\infty;\\[2pt]
 u\longrightarrow\infty,\ v\longrightarrow c\in(0,1]:
   & \mathcal L(W/c);\\[2pt]
 u\longrightarrow\infty,\ v\longrightarrow0:
   & \delta_\infty .
 \end{array}
\]

For the first regime, the preceding complete block
\([M_{j-2},M_{j-1}-1]\) contains a fraction tending to \(1/a\) of the sampled integers. Conditional on that block, \(A_X/M_{j-1}\) converges to a uniform variable on \([0,1]\), and \(m(A_X)=M_{j-1}\). The earlier blocks have mass at most \(M_{j-2}/X=o(1)\). On the current partial block the ratio is at least \(M_j/X=q_j/u\to\infty\). If \(u\to\infty\), the mass of all earlier blocks goes to zero. In the partial block \(A_X/X\) converges to a uniform variable on \([0,1]\); with \(m(A_X)=M_j\) this gives the two cases indexed by \(v\). Each displayed limit is attained by choosing respectively \(X\) near \(aM_{j-1}\), \(cM_j\) (take \(M_j-1\) at \(c=1\)), or \(M_{j-1}\sqrt{q_j}\). Taking subsubsequences in the compactified ranges of \(u\) and \(v\) proves exhaustiveness.

For a finite check, the exact number of thresholds with \(R_X\le r\), \(r\ge1\), is
\[
 \sum_{i=1}^j
 \big[\min(X,M_i-1)-\max(M_{i-1},\lceil M_i/r\rceil)+1\big]_+,
 \qquad [z]_+=\max(z,0).
\]
This follows by counting the integers in each block separately. The strict endpoint convention is essential in this expression.

## 3. First moment and its largest asymptotic constant

The first moment, uniformly for integer \(X\) in the block, satisfies
\[
 \mathbb E R_X
   =\frac{q_j\log u+\log q_{j-1}}{u}+o(1)\qquad (j\to\infty).
\]
Indeed, with \(H_\ell\) the \(\ell\)-th harmonic sum and \(H_0=0\), the exact numerator \(X\mathbb E R_X\) is
\[
 \sum_{i=1}^{j-1}M_i(H_{M_i-1}-H_{M_{i-1}-1})
   +M_j(H_X-H_{M_{j-1}-1}).
\]
For each complete block the parenthesis equals \(\log q_i+O(1/M_{i-1})\), by integral comparison. All complete blocks before the last complete one contribute \(O(M_{j-2}\log q_{j-1})\), using growth by factors of at least three. Dividing by \(X\ge M_{j-1}\), their contribution is \(O(\log q_{j-1}/q_{j-1})=o(1)\). The error from the last complete block is \(O(q_{j-1}/X)=o(1)\). The partial block contributes \((q_j/u)\log u\) with an error \(O(q_j/M_{j-1})=o(1)\) uniformly. These facts give the asserted expansion.

Since \(q_j\sim\log X\) uniformly and \(\log q_{j-1}/q_j\to0\), the normalized mean has
\[
 \limsup_{X\to\infty}\frac{\mathbb E R_X}{\log X}=\frac1e,
 \qquad
 \liminf_{X\to\infty}\frac{\mathbb E R_X}{\log X}=0 .
\]
The maximum of \((\log u)/u\) occurs at \(u=e\), and the lower limit is attained at \(u=1\). At a completed block endpoint \(X=M_j-1\), the mean is \(\log q_j+o(1)\) despite convergence in law to \(W\); the limit law itself has infinite mean. These are averages over the threshold variable only, not average-case bit-time statements about factorization.
