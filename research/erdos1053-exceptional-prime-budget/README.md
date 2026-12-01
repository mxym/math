# An exceptional-prime budget for the multiplier of a multiperfect number

Let \(\sigma\) be the sum-of-divisors function and let \(n\ge3\) satisfy \(\sigma(n)=kn\) for an integer \(k\). Erdős #1053 asks whether \(k=o(\log\log n)\) along all such \(n\). We prove a uniform tradeoff between the multiplier and the large prime factors supplied by prime powers whose exponent plus one contains \(2\) or an odd prime above a cutoff. This yields the desired saving when that exceptional contribution is small, but does not control that contribution for arbitrary multiperfect numbers.

Write
$$
Y=\log n,\qquad L=\log Y=\log\log n.
$$
For real \(z\ge3\) put
$$
P_z=\prod_{3\le r\le z,\ r\ {\rm prime}} r,\qquad
V_z=\prod_{r\mid P_z}\left(1-\frac1{r-1}\right).
$$
Separate the exact prime powers \(p^a\parallel n\) into two groups. A power is **regular** at \(z\) if every prime factor of \(a+1\) divides \(P_z\); in particular \(a\) is then even. Let \(n_{\mathrm{exc},z}\) be the product of all other exact prime powers, with empty product \(1\). Define the budget
$$
H_z(n)=
\sum_{\substack{\ell>z,\ \ell\ {\rm prime}\\
  (\ell-1,P_z)=1,\ \ell\mid\sigma(n_{\mathrm{exc},z})}}\log\ell.
$$
This counts each prime at most once. In particular \(0\le H_z(n)\le\log\sigma(n_{\mathrm{exc},z})\). Use \([v]_+=\max(v,0)\) and
$$
T_z=\exp\big(10(\log z)^2\big),\qquad W_z(n)=\max(T_z,H_z(n)).
$$

**Theorem.** There are absolute constants \(C\) and \(z_0\) such that, uniformly for all multiperfect \(n\) and all \(z\ge z_0\),
$$
\log\frac{k}{L}
\le C-(1-\epsilon(z))V_z
      \left[\log L-\log\log W_z(n)\right]_+,
\qquad 0\le\epsilon(z)\ll(\log z)^{-6}.                         \tag{1}
$$
For fixed \(z\ge3\), a separate version is
$$
\log\frac{k}{L}
\le C_z -V_z
 \left[\log L-\log\log\max(3,z,H_z(n))\right]_+.                 \tag{2}
$$
No optimization of the absolute constants is intended.

For example, let \(z=z(n)\to\infty\) with \(\log z=o(\log L)\). If \(H_z(n)\le\exp(L^\theta)\) for a fixed \(0<\theta<1\), then
$$
k\ll L\exp\!\left(
 -(1-\theta+o(1))\,2e^{-\gamma}C_2\frac{\log L}{\log z}
\right)=o(L),                                                 \tag{3}
$$
where \(C_2=\prod_{r>2,\ r\ {\rm prime}}(1-1/(r-1)^2)\). The same hypothesis with \(\log\sigma(n_{\mathrm{exc},z})\) in place of \(H_z\) is sufficient. For fixed \(z\) under the corresponding budget hypothesis one obtains \(k\ll_z L^{1-(1-\theta)V_z}\).

Conversely, if \(k\ge cL\) for some fixed \(c>0\), then for any such growing \(z\), there is a constant \(A_c>0\) depending only on \(c\) such that
$$
 H_z(n)\ \ge\ \exp\!\big(L/z^{A_c}\big)                         \tag{4}
$$
for all sufficiently large \(n\) along that subsequence. Thus a near-maximal multiplier forces many prime contributions on the logarithmic scale in the displayed sum, not merely the presence of an exponent of the wrong parity. With fixed \(z\), (2) gives \(H_z(n)\ge\exp(c_z' L)\) for some \(c_z'>0\) also depending on \(c\).

## 1. Which prime factors need an exceptional source?

Let \(\ell>z\) be a prime with \((\ell-1,P_z)=1\). If \(p^a\parallel n\) is regular, then
$$
\ell\nmid\sigma(p^a).
$$
To see this, if \(p=\ell\) the geometric sum is \(1\bmod\ell\). If \(p\equiv1\bmod\ell\), it is \(a+1\bmod\ell\), which is nonzero because all its prime divisors are at most \(z\). In every other case, divisibility would imply that the multiplicative order of \(p\bmod\ell\) is greater than one and divides both \(a+1\) and \(\ell-1\). Some prime factor of that order would divide \(P_z\), contradicting \((\ell-1,P_z)=1\).

Thus, since \(n\mid\sigma(n)\) and \(\sigma\) is multiplicative, any such \(\ell\) dividing \(n\) must divide \(\sigma(n_{\mathrm{exc},z})\). For every \(W\ge\max(3,z,H_z(n))\),
$$
\sum_{\substack{\ell>W,\ \ell\ {\rm prime}\\
  (\ell-1,P_z)=1,\ \ell\mid n}}\frac1\ell
\le \frac{H_z(n)}{W\log W}\le \frac1{\log W}.                   \tag{5}
$$
Indeed each summand is at most \(\log\ell/(W\log W)\), and its logarithmic weight occurs in \(H_z\). We do not need to track the number of exceptional prime powers individually, or any multiplicities of their output primes.

## 2. Convert missing primes into a multiplier saving

The ordinary Euler-product upper bound and Mertens' prime product theorem give
$$
\begin{aligned}
\log k
  &\le \sum_{p\mid n}\log(1-1/p)^{-1}\\
  &\le \log L+O(1)
       -\sum_{\substack{p\le Y,\ p\ {\rm prime}\\p\nmid n}}\frac1p .
\end{aligned}                                                 \tag{6}
$$
Indeed the contribution of \(p>Y\) is at most \(2/Y\) per prime, and there can be at most \((\log n)/\log Y=Y/L\) such distinct prime factors. For the missing primes at most \(Y\), use \(-\log(1-1/p)\ge1/p\). Together (5) and (6) yield, for \(Y>W\ge\max(3,z,H_z(n))\),
$$
\log(k/L)
 \le O(1)-\sum_{\substack{W<\ell\le Y,\ \ell\ {\rm prime}\\
                (\ell-1,P_z)=1}}\frac1\ell.                   \tag{7}
$$
If \(Y\le W\), use the upper bound with an empty sum. The implied constant is absolute. This is the arithmetic part of the argument; the remaining work is to estimate the displayed prime sum, uniformly when \(P_z\) is far too large for direct progression estimates.

## 3. Uniform relative prime counts above the cutoff

For \(t\ge2\) put
$$
Q_z(t)=\#\{\ell\le t:\ell\ {\rm prime},\ (\ell-1,P_z)=1\}.
$$
For \(z\to\infty\), uniformly in real \(t\ge T_z\), we claim
$$
 Q_z(t)=V_z\operatorname{Li}(t)\big(1+O((\log z)^{-6})\big).    \tag{8}
$$
Here \(V_z\sim2e^{-\gamma}C_2/\log z\), since
$$
 1-\frac1{r-1}=\left(1-\frac1r\right)
               \left(1-\frac1{(r-1)^2}\right)
\qquad(r>2)
$$
and the unrestricted Mertens product includes the factor \(1/2\) from \(r=2\).

To prove (8), use an even Bonferroni cutoff \(J\) with \(\log z\le J<\log z+2\), and the odd cutoff \(J-1\). For each prime \(\ell\) the avoided events are \(r\mid\ell-1\), \(r\mid P_z\). The upper and lower truncated counts are therefore sums over \(d\mid P_z,\ \omega(d)\le J\) or \(\le J-1\), respectively, of
$$
\mu(d)\pi(t;d,1).
$$
The sign convention comes from the indicator of no events: truncating after an even number of events gives the upper bound and after an odd number the lower bound. Each modulus retained is at most \(z^J\le t^{1/3}\) for \(z\) sufficiently large and \(t\ge T_z\). Apply the [Bombieri–Vinogradov theorem](https://doi.org/10.1112/S0025579300005313) in its prime-counting form. Summing the absolute progression errors over all \(d\le t^{1/3}\) gives \(O(t/(\log t)^5)\); this majorizes the errors for both of the restricted, unweighted sums, because the coefficients have absolute value at most one. This uses the ordinary theorem at \(1/3\) rather than any extra uniformity for particular residue classes.

The full sum of main terms divided by \(\operatorname{Li}(t)\) is the product \(V_z\). For either truncation, the omitted coefficient sum in absolute value is bounded by
$$
\sum_{m\ge J}\frac{(\sum_{r\mid P_z}(r-1)^{-1})^m}{m!}.
$$
By Mertens the inner sum is \(\log\log z+O(1)\), and \(J\ge\log z\). The tail is \(o((\log z)^{-B})\) for any fixed \(B\): after its first term the terms decrease geometrically, and \(m!\ge(m/e)^m\) bounds that first term. Finally, the relative progression error is \(O(\log z/(\log t)^4)=O((\log z)^{-7})\). These estimates prove (8), with a relative error uniform over the full range. In particular the argument does not use a pointwise prime theorem modulo the whole primorial \(P_z\).

Partial summation of (8) gives, for \(Y>W\ge T_z\),
$$
\sum_{\substack{W<\ell\le Y,\ \ell\ {\rm prime}\\(\ell-1,P_z)=1}}\frac1\ell
=V_z(\log\log Y-\log\log W)
 +O\!\left(\frac{V_z}{(\log z)^6}
   \left(\log\log Y-\log\log W+\frac1{\log W}\right)\right).    \tag{9}
$$
In fact the main terms combine exactly to \(V_z\int_W^Y dt/(t\log t)\), including the endpoint terms \(\operatorname{Li}(Y)/Y-\operatorname{Li}(W)/W\). The endpoint errors are \(O(V_z/((\log z)^6\log W))\). If \(z\) is fixed, the prime number theorem in each reduced class modulo \(P_z\), partial summation and CRT give the analogous formula with absolute error \(O_z(1)\) for every \(Y>W\ge\max(3,z)\). In this fixed case each prime \(r\mid P_z\) removes one of its \(r-1\) reduced classes, so their combined relative proportion is exactly \(V_z\). This fixed-modulus calculation also works for any fixed finite set of odd primes in place of the primes up to \(z\), with \(z\) in the lower cutoff replaced by its largest prime.

## 4. Apply the estimates

Now use \(W=W_z(n)\) in (7) and (9). It satisfies the conditions of (7), and for \(Y\le W\) the plus sign in (1) makes its saving zero. Since \(\log\log Y=\log L\), this proves (1). The fixed-modulus calculation with \(W=\max(3,z,H_z(n))\) gives (2).

For (3), \(\log\log T_z=\log 10+2\log\log z=o(\log L)\). The assumption on \(H_z\) hence gives \(\log\log W_z\le(\theta+o(1))\log L\), and the main-term formula for \(V_z\) gives the displayed bound. With fixed \(z\), use (2). For (4), \(k\ge cL\) and (1) imply
$$
[\log L-\log\log W_z]_+\ll_c 1/V_z\ll_c\log z.
$$
Consequently \(\log W_z\ge L/z^{A_c}\) after choosing a suitable \(A_c\). Since \(\log z=o(\log L)\), this lower bound exceeds \(\log T_z=10(\log z)^2\) for all sufficiently large \(n\). Therefore \(W_z=H_z(n)\). With fixed \(z\), the same argument with (2) gives (4)'s stated fixed-\(z\) alternative.

## Context and scope

The use of prime factors of exponent-plus-one and cyclotomic divisibility in this setting is classical; see [Yamada, §§2–3](https://arxiv.org/abs/math/0511410) and [Fletcher, Nielsen and Ochem, §2](https://doi.org/10.1090/S0025-5718-2011-02576-7), which use related restrictions to bound the smallest prime factor with fixed parameters. Their finite-set-of-exponents conditions and smallest-prime conclusions are not being claimed here. The contribution is an explicit weighted obstruction for the **variable multiplier** in terms of its exceptional source budget, including growing \(z\). The missing-prime viewpoint for the unrestricted question is discussed in [this #1053 working report](https://erdosproblemaday.com/report/1053). Our estimate supplies missing-prime mass under a budget, and forces a large budget if \(k\) nearly reaches its general maximal order. It does not prove that all multiperfect numbers satisfy a small-budget condition, prove existence or nonexistence of odd multiperfect numbers, or settle #1053. As a separate finite check, the elementary exclusion and truncation signs were tested on 446,810 small cyclotomic-divisibility instances and 468 finite Bonferroni cases, respectively, together with the CRT local density for four small cutoffs. These checks do not test the analytic error estimate. This is a written proof, not independently externally refereed or formalized.
