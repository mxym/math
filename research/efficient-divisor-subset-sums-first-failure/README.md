# The first failure of distinct divisor subset sums

**Research note, 1 December 2026.** Analytic proof checked internally, not externally refereed. All logarithms are natural.

Call a positive integer \(n\) *efficient* if its positive divisors have pairwise distinct subset sums, including the empty sum. Let \(\mathcal B\) be the integers that are not efficient but all of whose proper divisors are efficient. Set \(b(n)=\min\{m:m\mid n,\ m\in\mathcal B\}\), with \(b(n)=\infty\) if this set is empty. Write \(D\) for the natural density of efficient integers and \(D_X\) for the density of \(b(n)>X\), where \(b(n)=\infty\) is included.

**Theorem.** As \(X\to\infty\),
$$
D_X-D=(\log X)^{-\delta+o(1)},\qquad
\delta=1-\frac{1+\log\log 2}{\log 2}=0.08607133\ldots .
$$
In fact, for every real \(X\ge3,\ T\ge1\), with an absolute constant,
$$
\frac1T\#\{1\le n\le T:\ \text{some }m\in\mathcal B\text{ with }m>X\text{ divides }n\}
\ll(\log X)^{-\delta}.
\tag{1}
$$
The upper bound covers the union over **all** large minimal failures, even when a small one also divides \(n\). The lower bound is for the stricter event \(X<b(n)<\infty\). It holds for all sufficiently large \(X\), not just along a subsequence.

## Context

[Erdős, *Some extremal problems in combinatorial number theory* (1970), §3, Theorem 2, pp. 130–132](https://www.renyi.hu/~p_erdos/1970-21.pdf) proves \(D>0\). His proof already deletes the largest prime from a minimal non-efficient integer and counts the large prime divisors of signed sums of the remaining divisors; this is the premise of §1 below. The new statement here is the sharp logarithmic exponent for the truncation error. The upper bound uses a joint moment for the prime-factor count and the size of the smooth part, and the lower bound changes measure differently before and after \(X\) to rule out early failures while forcing a later one. The constant \(\delta\) is the same as in [Ford's divisor-interval theorem](https://annals.math.princeton.edu/wp-content/uploads/annals-v168-n2-p01.pdf), but that theorem is not used. [Pollack–Thompson, §5](https://nyjm.albany.edu/j/2013/19-7p.pdf) discuss a polynomial analogue; [Hughes](https://arxiv.org/abs/2609.25446) and [Kruer–Kohlmeyer](https://hexagonmath.org/pdf/2611.00776v1) study the density for a fixed target sum, not the first divisor with any collision. A focused search found no source giving the two-sided exponent here.

This does **not** decide the convergence of \(\sum_{m\in\mathcal B}1/m\) in Erdős's (34), the distinct-subset-sum companion to [Benkoski–Erdős's primitive pseudoperfect question](https://www.renyi.hu/~p_erdos/1974-24.pdf). A density of a union of multiples is not the sum of the densities of those multiples.

## 1. The signed-sum deletion argument

Let \(N_y(n)=\prod_{p\le y}p^{v_p(n)}\), and let \(K_y(n)=\Omega(N_y(n))\) count prime factors with multiplicity. For a positive integer \(u\), let \(\mathcal S(u)\) be the set of **nonzero** signed sums of its divisors, with coefficients in \(\{-1,0,1\}\).

If \(m\in\mathcal B\) and \(m=tp\) with \(p\nmid t\), a collision in \(m\) gives
$$
A+pB=0
$$
with \(A,B\) signed sums of divisors of \(t\). Neither coefficient vector can be zero: if either were, the other would be a nontrivial zero sum on \(t\), contrary to efficiency of \(t\). For the same reason both \(A\) and \(B\) are nonzero. Thus \(p\) divides an element of \(\mathcal S(t)\). In particular, if \(t\mid u\), then \(p\) divides some element of \(\mathcal S(u)\). This is true even when \(u\) is not efficient, since it is this specific nonzero signed sum of divisors of \(t\) that is extended by zero coefficients.

Put
$$
a=\frac1{\log 2},\qquad Q(z)=z\log z-z+1,\qquad
k(P)=a\log\log P-4.
$$
If \(u\) has all prime factors \(\le P^2\) and \(\Omega(u)\le k(P)\), then
$$
\tau(u)\le 2^{\Omega(u)}\le \frac{\log P}{16},\qquad
\log u\le 2\Omega(u)\log P.
$$
There are at most \(3^{\tau(u)}\) signed sums. Any one of them that is nonzero has absolute value \(\le\sigma(u)\le u\tau(u)\) and at most \(\log\sigma(u)/\log P\) distinct prime divisors larger than \(P\). Consequently, for all large \(P\) the number of primes \(p>P\) dividing *some* element of \(\mathcal S(u)\) is
$$
\ll (1+\log\log P)P^{(\log 3)/16}\ll P^{1/2}.
\tag{2}
$$
The endpoint \(P\) need not be an integer.

## 2. An upper bound uniform in the counting endpoint

We use the standard Mertens estimates \(\sum_{p\le y}1/p=\log\log y+O(1)\) and \(\sum_{p\le y}(\log p)/p\ll\log y\). For \(z\in\{1,a\}\), \(s=1/\log y\) and all sufficiently large \(y\), the following bound is uniform in \(T\ge1\):
$$
\frac1T\sum_{n\le T} z^{K_y(n)}N_y(n)^s
\le \prod_{p\le y}\frac{1-p^{-1}}{1-zp^{s-1}}
\ll (\log y)^{z-1}.
\tag{3}
$$
Indeed, write the multiplicative weight as \(\sum_{d\mid n}h(d)\) where the local coefficients for \(p\le y\) are \(h(1)=1\) and \(h(p^j)=(zp^s)^j-(zp^s)^{j-1}\) for \(j\ge1\); for \(p>y\) the positive-power coefficients are zero. All coefficients are nonnegative. Replace \(T^{-1}\lfloor T/d\rfloor\) by \(1/d\) and sum the Euler factors. For large \(y\), \(zp^{s-1}\le a\,2^{s-1}<1\) with a uniform gap, and \(p^s\le e\) for \(p\le y\). Consequently the log of the Euler product is
$$
(z-1)\sum_{p\le y}\frac1p+
 O\!\left(1+s\sum_{p\le y}\frac{\log p}{p}\right)
=(z-1)\log\log y+O(1).
$$
The same estimate holds with an empty sum for \(0<T<1\).

Fix a sufficiently large absolute \(P_0\) and take \(P=P_j=P_0^{2^j}\), \(j\ge0\); these give the disjoint blocks \((P,P^2]\). Write \(U=\log X\). If a witness \(m\mid n\) in (1) has no prime factor above \(P_0\), then \(N_{P_0}(n)>X\), costing \(\ll\exp(-U/\log P_0)\) by (3). In a block, suppose \(p\in(P,P^2]\) is the largest prime factor of a witness \(m\). Necessarily \(N_{P^2}(n)>X\). There are three cases.

1. If \(K_{P^2}(n)>k(P)\), use (3) with both the size factor and \(z=a\). The proportion is
   $$
   \ll a^{-k(P)}(\log(P^2))^{a-1}\exp[-U/(2\log P)]
   \ll(\log P)^{-Q(a)}\exp[-U/(2\log P)].
   \tag{4}
   $$
2. If \(p^2\mid n\), write \(n=p^2j\). Then \(N_{P^2}(j)>X/P^4\) because multiplication by \(p^2\) multiplies the smooth part by \(p^2\le P^4\). For each possible \(p\), (3) with \(z=1\) over \(j\le T/p^2\) gives an upper bound \(O(p^{-2}\exp[-U/(2\log P)])\) for the proportion, absorbing \(e^2\). Sum over \(p>P\) to get \(O(P^{-1}\exp[-U/(2\log P)])\).
3. Otherwise \(p\) divides \(n\) exactly once and \(K_{P^2}(n)\le k(P)\). Write \(n=pj\). A witness is \(m=pt\) with \(t\mid u=N_{P^2}(j)\). We have \(u>X/P^2\) and \(\Omega(u)\le k(P)\). Count \(j\le T/P\) first. Bound (3) with \(z=1\) shows that at most \(O((T/P)\exp[-U/(2\log P)])\) such \(j\) can satisfy the size condition (the \(e\) from \(P^2\) is absorbed). Each eligible \(j\) permits \(O(P^{1/2})\) possible primes by §1. The proportion is therefore \(O(P^{-1/2}\exp[-U/(2\log P)])\).

All these estimates are just upper bounds; if \(n\) has several witnesses it causes no problem. The geometric scale \(v_j=\log P_0\cdot 2^j\) satisfies
$$
\sum_{j\ge0}v_j^{-\delta}e^{-U/(2v_j)}\ll U^{-\delta},
\tag{5}
$$
since for \(v_j\ge U\) the terms \(v_j^{-\delta}\) themselves form a geometric tail, while for \(v_j<U\) the ratios \(U/v_j\) grow geometrically and the exponential dominates. Here \(Q(a)=\delta\). The terms \(P_j^{-1/2}\) and \(P_j^{-1}\) are bounded by constant multiples of \(v_j^{-\delta}\), so (4)–(5) prove (1).

For finite \(X\) the avoidance condition defining \(D_X\) is periodic. Estimate (1) shows that its count and the count for completely efficient integers differ by at most \(O(T(\log X)^{-\delta})\), uniformly in \(T\). Taking \(T\to\infty\) and then \(X\to\infty\) also proves existence of \(D=\lim_X D_X\); positivity is Erdős's result. The difference \(D_X-D\) is the natural density of \(X<b(n)<\infty\).

## 3. Forcing a late failure without permitting an early one

Fix a small \(\kappa>0\) and set
$$
c=a-\kappa^2,\qquad d=a+2\kappa,\qquad
Y=\exp((\log X)^{1+\kappa}),\qquad L=\log\log X,
$$
taking \(\kappa\) small enough that \(1<c<a<d<2\). The ordinary limiting joint law, for the finitely many primes \(p\le Y\), has independent geometric exponents \(V_p\) with \(\Pr(V_p=v)=(1-1/p)p^{-v}\), \(v\ge0\). The Chinese remainder theorem proves this for any fixed vector, and also for every event on these finitely many variables: for a finite box truncate the exponents, and bound the density and probability of its complement by \(\sum_{p\le Y}p^{-r}\) when all truncated exponents must be \(<r\). We use this only with \(X,Y\) fixed when taking the natural density.

Under an auxiliary law \(\mathbb Q\), force \(V_p=0\) for \(p\le B\) where \(B\) is a large fixed constant chosen after \(\kappa\). For \(B<p\le Y\) take independent geometric exponents with parameter \(\theta_p/p\), that is, probabilities \((1-\theta_p/p)(\theta_p/p)^v\). Put \(\theta_p=c\) for \(p\le X\) and \(\theta_p=d\) for \(p>X\). We will show that with probability bounded away from zero under \(\mathbb Q\), the entire part with primes \(\le X\) is efficient but the part with primes \(\le Y\) is not. This controls \(b(n)\) because every divisor \(m\le X\) uses only primes \(\le X\).

### 3.1. Early avoidance

For every \(X\ge B\), all \(p\in(B,X]\) have the same parameter \(c/p\). The probability that any of these \(V_p\ge2\) is \(O(1/B)\). Partition \(p>B\) into \((P,P^2]\) with \(P=B^{2^j}\), and in a block use the truncated random prefix \(N_y=\prod_{p\le y}p^{V_p}\), \(y=\min(P^2,X)\). Write \(K_y=\Omega(N_y)\). For any fixed \(c'\) between \(c\) and \(a\), put \(z=c'/c>1\). By the product geometric moment and Mertens's estimate,
$$
\mathbb E_{\mathbb Q}z^{K_y}\ll_{c,c'}(\log(P^2))^{c(z-1)}.
$$
This follows by expanding the log of each ratio \((1-c/p)/(1-zc/p)\), with an \(O_{c,c'}(p^{-2})\) error and \(B\) sufficiently large. Increasing \(B\) if necessary, \(k(P)\ge c'\log\log(P^2)\) for every block. Consequently
$$
\mathbb Q(K_y>k(P))\ll_{c,c'}(\log P)^{-I},\qquad
I=c'\log(c'/c)-c'+c>0.
\tag{6}
$$

If there is a minimal failure \(m\mid N_X\) whose largest prime \(p\) lies in this block, suppose \(V_p=1\) and \(K_y\le k(P)\), since the other cases have just been bounded. Delete \(p\) from \(N_y\), obtaining \(u\) with \(\Omega(u)\le k(P)\); by §1, \(p\) must divide an element of \(\mathcal S(u)\). For this prime, the event on \(u\) alone has the same description when \(V_p=0\), and
$$
\mathbb Q(V_p=1)=\frac{c}{p}\mathbb Q(V_p=0).
$$
Thus in summing over \(p\) we may replace \(V_p=1\) by \(V_p=0\) and pay a weight \(\le c/P\) per prime. More explicitly, for each \(p\) sum over the other exponents, keep both \(\Omega(u)\le k(P)\) and the condition \(p\mid A\) for some \(A\in\mathcal S(u)\), and use the displayed ratio. The resulting sum is an expectation under the **same** law for \(N_y\) with a condition \(V_p=0\); in a single configuration all such \(u\)'s equal this \(N_y\). Hence (2) bounds the number of eligible \(p\)'s by \(O(P^{1/2})\) and the total cost in this block is \(O(P^{-1/2})\). This step does not assume that the prefixes with different deleted primes are independent.

The geometrically summable bounds in (6), the \(O(P^{-1/2})\) bounds, and the square probability can be made smaller than \(1/10\) in total by choosing \(B\) large enough, uniformly in \(X\). Any non-efficient \(N_X\) contains a minimal failure, so
$$
\mathbb Q(N_X\ \text{is efficient})\ge9/10.
\tag{7}
$$

### 3.2. Late forcing and the likelihood cost

Let \(W=\#\{p\le Y:V_p\ge1\}\) and \(m_Y=\prod_{p\le Y:V_p\ge1}p\), the squarefree part obtained by keeping each prime only once. Then
$$
\mathbb E_{\mathbb Q} W=(c+\kappa d)L+O_B(1)
= \big(a(1+\kappa)+\kappa^2\big)L+O_B(1),\qquad
\operatorname{Var}_{\mathbb Q} W=O(L).
$$
These follow from the Bernoulli probabilities \(\theta_p/p\) and Mertens on the two ranges. With probability \(1-o(1)\), we have \(W\ge [a(1+\kappa)+\kappa^2/2]L\) and \(W=O(L)\), by Chebyshev. But the number of subset sums with multiplicity for \(m_Y\) is \(2^{\tau(m_Y)}\), and
$$
\log(2^{\tau(m_Y)})=(\log 2)2^W,\qquad
\log(\sigma(m_Y)+1)\le \log2+W\log(1+Y).
$$
On the above event the former grows faster than the latter, as \(\log Y=\exp((1+\kappa)L)\). There are only \(\sigma(m_Y)+1\) possible integer sums, so \(m_Y\) is not efficient. Together with (7) this gives an event of \(\mathbb Q\)-probability bounded away from zero on which the first failure is later than \(X\) but finite.

For the ordinary law \(\mathbb P\), the log likelihood of \(\mathbb Q\) on its support is
$$
Z=\log\frac{d\mathbb Q}{d\mathbb P}
= -\sum_{p\le B}\log(1-1/p)
 +\sum_{B<p\le Y}\left[V_p\log\theta_p+
       \log\frac{1-\theta_p/p}{1-1/p}\right].
$$
Under \(\mathbb Q\), each summand with \(p>B\) has expectation \(Q(\theta_p)/p+O(p^{-2})\), since \(\mathbb E V_p=\theta_p/(p-\theta_p)\), and variance \(O(p^{-1})\). The constants can be taken uniform for the two fixed parameter values. Consequently
$$
\mathbb E_{\mathbb Q}Z=[Q(c)+\kappa Q(d)]L+O_B(1),\qquad
\operatorname{Var}_{\mathbb Q} Z=O(L).
$$
For any fixed \(\eta>0\), restrict the event of early efficiency and late failure to \(Z\le[Q(c)+\kappa Q(d)+\eta]L\). It still has \(\mathbb Q\)-probability at least \(1/2\) for all sufficiently large \(X\). Multiplying by \(e^{-Z}\) gives an ordinary probability, and hence a natural density, of at least
$$
\tfrac12\exp\big(-[Q(c)+\kappa Q(d)+\eta]L\big)
$$
for this finite-prime sufficient event. In particular this is a lower bound for \(D_X-D\). Finally take \(X\to\infty\) with \(\kappa,B,\eta\) fixed, then let \(\eta,\kappa\downarrow0\). The coefficient tends to \(Q(a)=\delta\), proving the theorem with (1).

## Finite checks (not used in the proof)

An exact subset-sum count through \(30{,}000\) yielded \(1{,}197\) minimal failures, beginning \(6,20,28,45,63,70,88,99,104,105\), in agreement with the first terms of [OEIS A119425](https://oeis.org/A119425). A separate set-based subset-sum calculation matched the result on all integers up to \(1{,}000\). On all \(1{,}192\) tested minimal failures where the largest prime occurs exactly once, signed sums on the quotient \(t\) included a nonzero \(A\) divisible by that prime with \(-A/p\) also a signed sum on \(t\). None of these checks asserts an asymptotic or replaces the estimates above.
