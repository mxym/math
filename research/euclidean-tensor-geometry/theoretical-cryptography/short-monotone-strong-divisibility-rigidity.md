# Short monotone maps that preserve greatest common divisors

Let \(F:\mathbf Z_{>0}\to\mathbf Z_{>0}\) satisfy
\[
\gcd(F(a),F(b))=F(\gcd(a,b))                                        \tag{1}
\]
for every pair of indices. Such a sequence is called a strong divisibility sequence. This note gives a rigidity criterion that does not assume a linear recurrence.

**Theorem.** Suppose \(F\) is eventually nondecreasing. If \(F\) is not of the form \(F(1)n^j\) for an integer \(j\ge0\), there are \(k,\ell\ge2\) with \(F(k\ell)F(1)\ne F(k)F(\ell)\). For every such pair,
\[
\liminf_{n\to\infty}\frac{\log F(n)}{(\log n)^2}
 \ \ge\ \frac{1}{2\log(k\ell)}.                                   \tag{2}
\]
In particular, if this liminf is zero, the normalized function \(F(n)/F(1)\) is an integral power of the index throughout its domain.

All logarithms are natural. Only ordinary exact positive-integer outputs are considered; no assertion is made about a succinct representation of longer values.

## 1. Adjacent equal ratios

By (1) with \(a=1\), every \(F(n)\) is divisible by \(F(1)\). Divide out this constant and write \(f(n)=F(n)/F(1)\), so \(f(1)=1\). Strong divisibility is unchanged. The integer
\[
r_s(n)=f(sn)/f(n)\ \ge 1
\]
exists because \(n\mid sn\) and hence \(f(n)\mid f(sn)\). If \(r_s(n)=r_s(n+1)=r\), then
\[
f(s)=\gcd(f(sn),f(s(n+1)))=r\,\gcd(f(n),f(n+1))=r.               \tag{3}
\]
No statement about individual ratios at the point of a jump is needed.

Let \(x,y\) be positive integers, \(x\le y\), past the point of monotonicity, and put \(g=\log f\) and \(D=g(y)-g(x)\). Take any integer interval \(J\) such that \(n,sn\in[x,y]\) for every \(n\in J\). Then \(1\le r_s(n)\le e^D\). Along \(J\), the total variation of \(\log r_s(n)=g(sn)-g(n)\) is at most \(2D\): each of the two monotone sequences varies by at most \(D\). Distinct positive integers at most \(e^D\) have logarithms differing by at least \(e^{-D}\) (integrate \(1/t\) between them). There are thus at most \(2D e^D\) changes of the ratio along \(J\). For each \(n\in J\) other than its last element, \(r_s(n)\ne f(s)\) forces a change before \(n+1\), by (3). So
\[
\#\{n\in J:r_s(n)\ne f(s)\}\ \le\ 2D e^D+1.                      \tag{4}
\]

## 2. A single multiplication defect forces growth

Fix a pair \(k,\ell\ge2\) with \(f(k\ell)\ne f(k)f(\ell)\), and take any fixed real \(K>k\ell\). Choose a fixed \(\delta>0\) with \((1+\delta)k\ell<K\). For integer \(x\) large let \(y=\lfloor Kx\rfloor\) and \(J=[x,\lfloor(1+\delta)x\rfloor]\cap\mathbf Z\).

Apply (4) to \(r_\ell\) and \(r_{k\ell}\) on \(J\), and to \(r_k\) on the whole integer interval \([\ell x,\ell\lfloor(1+\delta)x\rfloor]\). All indices and their necessary dilations are in \([x,y]\). The third exceptional count also bounds the number of \(n\in J\) for which \(r_k(\ell n)\ne f(k)\), since \(n\mapsto\ell n\) is injective. If any \(n\) avoids these three exceptions, the exact identity
\[
r_{k\ell}(n)=r_k(\ell n)\,r_\ell(n)
\]
would give the forbidden equality \(f(k\ell)=f(k)f(\ell)\). Hence \(|J|\le 3(2D e^D+1)\), with \(D=g(\lfloor Kx\rfloor)-g(x)\). Since \(|J|\) is a fixed positive multiple of \(x\) to leading order, it follows that
\[
g(\lfloor Kx\rfloor)-g(x)\ge\log x-\log\log x-O_{k,\ell,K}(1).      \tag{5}
\]
For if \(D\ge\log x\) there is nothing to prove; otherwise \(D\le\log x\) and \(D e^D\gg_{k,\ell,K} x\) give (5).

Start at a sufficiently large integer \(x_0\) and set \(x_{i+1}=\lfloor Kx_i\rfloor\). This sequence is strictly increasing and \(x_i\asymp K^i\): the accumulated floor error divided by \(K^i\) is bounded by \(1/(K-1)\), less than \(x_0\). Summing (5) gives
\[
g(x_i)\ \ge\ \tfrac12 i^2\log K-O_{k,\ell,K,x_0}(i\log(2+i)).
\]
For \(x_i\le n<x_{i+1}\), monotonicity supplies \(g(n)\ge g(x_i)\) and \(\log n\le (i+1)\log K+O(1)\). Thus the liminf in (2) is at least \(1/(2\log K)\). Since this holds for every \(K>k\ell\), it implies (2).

## 3. If all products agree

If there is no pair of the above kind, then \(f\) is completely multiplicative. Put \(\alpha=\log f(2)/\log2\ge0\). For fixed \(n>1\), compare \(n^m\) with the consecutive powers of two that bracket it, where \(m\) tends to infinity. By eventual monotonicity and complete multiplicativity,
\[
f(2)^{\lfloor m\log_2 n\rfloor}
 \ \le f(n)^m\ \le f(2)^{\lceil m\log_2 n\rceil}
\]
for all sufficiently large \(m\). This gives \(f(n)=n^\alpha\); it also holds at \(n=1\).

To verify that \(\alpha\) is an integer, if it is not, take \(h=\lfloor\alpha\rfloor+1\). The \(h\)-th forward difference of \(t^\alpha\) at integer \(n\) is the integral of its \(h\)-th derivative at \(n+t_1+\cdots+t_h\) over \(0\le t_1,\ldots,t_h\le1\), by repeated use of the fundamental theorem of calculus. That integrand is strictly positive and tends uniformly to zero as \(n\to\infty\), since \(\alpha-h<0\). The difference must nevertheless be an integer, as each \(f(n+i)\) is integral. This is a contradiction. Thus \(f(n)=n^j\) as claimed. Conversely, every \(F(1)n^j\) has (1) and zero liminf.

## 4. Scope and relation to existing work

There is a classical strong-divisibility literature, including [Kimberling's work on recurrent sequences](https://www.fq.math.ca/Scanned/17-1/kimberling1.pdf) and [Browning et al. on sieve methods for such sequences](https://doi.org/10.1112/mtk.12269). The statement here concerns general eventually monotone sequences rather than recurrences or growth of largest prime factors. Its quantitative step is the adjacent-ratio variation bound (4). No literature-wide priority is asserted.

As a complexity consequence, a fixed eventual-monotone transformation of arbitrary integers preserving GCD cannot return a non-power exact output of uniformly subquadratic bit length in the input bit length. In the permitted power case, normalization removes only the fixed multiplier and the output has the same prime support as the input if \(j>0\), or none if \(j=0\). Thus this route does not produce a new way to select a proper divisor of a general input. It does not exclude transformations that are nonmonotone, have longer or succinct outputs, or do not preserve GCD. The monotonicity assumption is material: \(n\mapsto n\,2^{v_2(n)}\) satisfies (1) and has linear output bit length but is not eventually monotone.
