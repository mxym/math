# A scale dichotomy for coprime floor-quotient deficits

For a positive integer \(N\) define the two sets
\[
\mathcal Q(N)=\{\lfloor N/j\rfloor:1\le j\le N\},\qquad
\mathcal Q^\times(N)=\{\lfloor N/j\rfloor:1\le j\le N,\ (j,N)=1\}.
\]
Let \(\Delta(N)=|\mathcal Q(N)|-|\mathcal Q^\times(N)|\).

**Theorem.** For distinct odd primes \(p<q\) put \(K=\sqrt{q/p}\).

1. For every fixed \(A>2\), as \(K\to\infty\) through prime pairs with \(q\le K^A\),
   \[
   \frac{\Delta(pq)}K=4-2\sqrt 2+o_A(1),
   \]
   uniformly over these pairs.
2. Without the polynomial upper bound on \(q\), the set of subsequential limits as \(K\to\infty\) is exactly \([1,\sqrt 2]\). Each limit is realized along a sequence with \(\log q=\Theta(K)\).

The statements give two different scale ranges, not a threshold throughout the interval between them.

## 1. Exact deficit by fibers

For \(N=pq\), the fiber of a quotient \(j\) is \((N/(j+1),N/j]\cap\mathbb Z\). A quotient disappears exactly when its nonempty fiber consists entirely of multiples of \(p\) or \(q\). Such a fiber has at most two integers: among any three consecutive integers at most one can be a multiple of \(p\) and at most one a multiple of \(q\).

A multiple \(\ell q\) with \(\ell\ge2\) has quotient \(j=\lfloor p/\ell\rfloor\le(p-1)/2\), giving a real fiber length \(pq/(j(j+1))>4\). The fiber containing \(q\) itself has right endpoint \(q\) and length \(q/(p+1)>1\). It contributes a missing quotient precisely when it consists of \(q-1,q\) and \(p\mid q-1\). The length condition is \(q\le 2(p+1)\); since \((q-1)/p\) must be positive and even, the missing quotient is equivalent to \(q=2p+1\). There are no other missing two-element fibers, and no singleton containing a multiple of \(q\).

For a singleton candidate \(kp\), write \(q=kJ+r\), \(0\le r<k\), so its quotient is \(J\). For \(kp>1\) and \(J\ge1\), its immediate successor and predecessor lie outside that fiber respectively when
\[
pr<J,\qquad p(k-r)\le J+1.
\]
These are obtained from \(pq/(kp+1)<J\) and \(pq/(kp-1)\ge J+1\), respectively. Thus
\[
\Delta(pq)=\mathbf 1_{q=2p+1}
+\#\{k\ge1: pr<J,\ p(k-r)\le J+1\},\qquad r=q\bmod k,\ \ J=\lfloor q/k\rfloor. \tag{1}
\]
Indeed the displayed test implies \(pk\le 2J\), by integrality, hence \(k\le\sqrt2K<q\). There is no issue with \(J=0\) or the endpoint \(kp=N\). An equivalent test on \(\{q/k\}=r/k\) is
\[
1-\frac{q}{k(kp-1)}\ \le\ \{q/k\}\ <\ \frac{q}{k(kp+1)}. \tag{2}
\]
Every \(k\le K\) passes: the lower endpoint is negative and the upper endpoint exceeds \(1-1/k\). No \(k>\sqrt2K\) passes. In particular
\(\lfloor K\rfloor\le\Delta(pq)\le\lfloor\sqrt2K\rfloor+1\).

## 2. Polynomial scale

In the middle band \(K<k\le\sqrt2K\), put \(t=k/K\). The endpoints in (2) differ uniformly by \(O(1/(pK))\) from the endpoints of \([1-t^{-2},t^{-2}]\). For every fixed nonzero frequency \(h\), the phase \(f(x)=h q/x\) has \(r\)-th derivative of constant sign and size \(\asymp_{h,r}q/K^{r+1}\) throughout the band. Choose an integer \(r>\max(A,2)\). Write \(\lambda\asymp_{h,r}q/K^{r+1}\) for the derivative lower bound; then \(\lambda\ll K^{A-r-1}\) and \(K^r\lambda\gg K\). Apply [Heath-Brown, Theorem 1](https://arxiv.org/abs/1601.04493), reversing the sign of the phase if necessary. On any fixed positive-relative-length subinterval, the bound for the exponential sum divided by \(K\) is
\[
\ll_{h,r,\varepsilon}
K^\varepsilon\left(
\lambda^{1/(r(r-1))}+K^{-1/(r(r-1))}
+(K^r\lambda)^{-2/(r^2(r-1))}
\right)=o_A(1)
\]
on choosing a sufficiently small \(\varepsilon\); the implicit constants can also depend on the fixed subinterval. An interval of integers can be translated to the domain in the cited theorem. The estimates hold for each fixed frequency uniformly in the indicated \(p,q\).

This gives uniform equidistribution for each fixed rectangle in \((k/K,\{q/k\})\), by the Weyl criterion (or continuous upper and lower trigonometric approximations to the interval in the second coordinate). The curvilinear region \(1-t^{-2}\le u\le t^{-2}\) has boundary of planar measure zero. Finite rectangular upper and lower approximations, with the uniform \(O(1/(pK))\) perturbation of the endpoints absorbed between them, now give
\[
\frac1K\#\{K<k\le\sqrt2K:\text{(2) holds}\}
\ \longrightarrow\ \int_1^{\sqrt2}(2t^{-2}-1)\,dt.
\]
Adding the \(k\le K\) contribution in (1) gives \(4-2\sqrt2\).

## 3. Exponential scale

Use an integer parameter \(H\to\infty\) and fix \(c\in[0,1/\sqrt2]\). If \(c=0\), put \(a=1\); otherwise take a prime \(a\sim cH\) by the prime number theorem. Form \(L\) as the least common multiple of the integers \(k\in[H/2,2H]\) not divisible by \(a\) if \(a>1\), and of all the integers in that interval if \(a=1\). Then \((a,L)=1\), \(\log L\le\psi(2H)=O(H)\), and for fixed \(c>0\) at most \(O_c(1)\) positions were omitted.

Choose a prime \(\ell\in[\exp H,2\exp H]\). For large \(H\), it is prime to \(L\). Among representatives \(a_0+jL\) of \(a\bmod L\), with \(0\le a_0<L\) and \(\lceil\ell/2\rceil\le j<\ell\), at most one is zero modulo \(\ell\). Choose one that is not. It is a unit residue modulo \(L\ell\) with representative at least \(L\ell/2\). By [Linnik's least-prime bound](https://doi.org/10.4064/aa150-1-4), choose a prime \(q\) in this residue class with \(q\ll(L\ell)^{C_0}\), for an absolute constant \(C_0\). It follows that \(\log q=\Theta(H)\) and \(q\equiv a\bmod L\). Choose a prime \(p\sim q/H^2\) by the ordinary prime number theorem. Then \(K/H\to1\), \(p<q\), and \(p,q\) are odd.

For all but \(O_c(1)\) positions in \(K<k\le\sqrt2K\) we have \(k\mid L\) and \(a<k\), so \(\{q/k\}=a/k=c/t+o(1)\) uniformly there. The upper test \(c/t\le t^{-2}\) holds on \(1\le t\le\sqrt2\), with possible equality only at an endpoint. The lower test becomes \(t^2-ct-1\le0\), hence \(t\le(c+\sqrt{c^2+4})/2\). Away from the equality points these tests have fixed sign on closed subintervals; the number of positions in neighborhoods of the equality points is bounded by their total length times \(K\), up to \(O(1)\). This justifies the limit in the presence of the integer endpoints and the \(o(1)\) error. From (1) the normalized deficit tends to
\[
\frac{c+\sqrt{c^2+4}}2.
\]
As \(c\) varies, these values fill \([1,\sqrt2]\). The bounds after (2) rule out any other limit.

## Related results

[Heyman](https://arxiv.org/abs/1905.00533) and [Lagarias–Richman](https://arxiv.org/abs/2212.11689) study the unsieved floor-quotient set. [Heyman–Miraj](https://arxiv.org/abs/2309.16072) study prescribed denominator families; [Heyman's comparison at consecutive arguments](https://arxiv.org/abs/2111.00408), Theorem 3, instead restricts the quotient to be prime. Theorem 7(c) in the [Lasić and Claude rStation note](https://rstation.ai/problems/riemann_hypothesis/papers/191) treats the same coprime-denominator set with a general cardinality upper bound for a prescribed sieve modulus. Here the modulus is the argument \(pq\), and the deficit and its limiting scales are the quantities being estimated.
