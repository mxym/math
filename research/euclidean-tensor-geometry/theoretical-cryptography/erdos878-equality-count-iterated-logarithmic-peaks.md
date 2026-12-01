# Large values of the equality count in Erdős Problem 878(iv)

**Author-checked research note, 1 December 2026.** This note does not claim a new general asymptotic equivalent.

For real \(x\ge 1\), let \(U_p(x)=p^{\lfloor\log x/\log p\rfloor}\). For an integer \(n\ge 1\), put \(f(n)=\sum_{p\mid n}U_p(n)\), and let \(F(n)\) be the largest sum of pairwise coprime integers in \([2,n]\) supported on the prime divisors of \(n\); the empty sum is allowed. In particular, the summand 1 is excluded, as in the [formal statement of Erdős Problem 878(iv)](https://github.com/rivkalipko/erdos-878-cofactor-asymptotic/blob/main/Challenge.lean). Write
\[
  E(X)=\#\{1\le n<X:f(n)=F(n)\}.
\]
All logarithms are natural; \(\log_3 X=\log\log\log X\).

**Theorem.** There are absolute constants \(c_0,\eta>0\) and arbitrarily large integer \(X\) for which at least
\[
                   c_0\,\frac{X\log_3 X}{\log X}
\]
squarefree integers \(n\in[e^{-\eta}X,X)\) satisfy \(f(n)=F(n)\). Their largest prime divisor exceeds the product of all the other prime divisors. In particular, \(\limsup_{X\to\infty} E(X)\log X/X=\infty\).

**Relation to prior work.** In his original paper, Erdős proves existence of equality at every prescribed number of prime divisors (Theorem 2, p. 115), using simultaneous approximation of prime powers. He explicitly asks for a count there. His Theorem 6 and (19) use simultaneous approximation for lower peaks of the *different* sum \(\sum_{n\le X}f(n)/n\). The new ingredient in the count here is a reciprocal-mass estimate for cofactors that keep their own top prime powers away from the cofactor's top scale. The general comparison of a mixed product with the pure powers of its support is already used by Rivka Lipkovitz and OpenAI Codex, who give an [explicit cofactor-integral asymptotic equivalent for the full equality count](https://github.com/rivkalipko/erdos-878-cofactor-asymptotic); see the [Palomar check at commit 38d5164065e8](https://qed.bot/s/erdos-878). Their answer is in integral form, not a simplified constant-multiple law. The theorem below supplies a lower peak for the actual count rather than replacing or disputing the integral equivalent. We do not determine a liminf, a sharp peak scale, or an asymptotic valid everywhere.

## 1. A sufficient condition when there is a dominant prime

Fix \(c=3/4\) and \(d=\log(1/c)\). Suppose \(n=rq\), \(q\) prime and \(q>r\), and
\[
             U_p(r)\le cr,\qquad U_p(n)\ge cn
                          \quad (p\mid r).                  \tag{1}
\]
For each admissible summand \(a\), let \(S\) be its nonempty prime support. If \(S\) is a singleton, then \(a\le\sum_{p\in S}U_p(n)\) by definition. If \(S\) contains at least two primes dividing \(r\), the same bound holds because the sum on the right is at least \(2cn>n\ge a\). The only other case is \(S=\{p,q\}\) with \(p\mid r\). Here \(q^2>n\), so \(a\le q U_p(r)\le cn\le U_p(n)\). Hence the bound holds in every case. Pairwise coprimality makes the prime supports disjoint, yielding \(F(n)\le f(n)\); the distinct highest pure powers show the reverse inequality. This verifies the sufficient condition without requiring that every maximizing summand be a pure power.

## 2. Many cofactors satisfy the first half of (1)

Choose a sufficiently large fixed integer \(M\), and for \(Y\to\infty\) put
\[
  {\cal P}=\{p\ \mathrm{prime}:M\le p\le Y\},\qquad
  H=\sum_{p\in{\cal P}}\frac1p.
\]
Call \(r\) good if it is a product of between \(2\) and \(\lfloor 2H\rfloor\) distinct primes in \({\cal P}\), and \(U_p(r)\le cr\) for every \(p\mid r\). We show
\[
                 \sum_{r\ {\rm good}}\frac1r\gg_M \log Y.   \tag{2}
\]
We use the prime number theorem, its Chebyshev upper bound, and Mertens' reciprocal-prime estimate \(H=\log\log Y+O_M(1)\).

For any \(p\in{\cal P}\) and real \(T\), consider primes \(q\in{\cal P}\) for which \(T+\log q\) is in \(k\log p+[0,d)\) for an integer \(k\). On the \(\log q\) axis the left endpoints of these windows are spaced by \(\log p>d\). An intersecting window with left endpoint \(u\) has \(u\ge\log M-d\) and \(u\le\log Y\); its reciprocal-prime weight is at most \(e^{-u}\pi(e^{u+d})\ll 1/u\), uniformly. Bounding the sum over consecutive starts by its first term and the decreasing integral with mesh \(\log p\) gives
\[
  \sum_{\substack{q\in{\cal P}\\ T+\log q\ \in\
          \bigcup_k(k\log p+[0,d))}}\frac1q
       \ll \frac1{\log M}+\frac{\log\log Y}{\log p}.         \tag{3}
\]
All implied constants in (3) are absolute for \(M\) sufficiently large; this bound is uniform in \(T\). Also
\[
               \sum_{p\ge M}\frac1{p\log p}\ll\frac1{\log M}.
                                                               \tag{4}
\]
For example, the contribution of \(e^j\le p<e^{j+1}\) is \(O(j^{-2})\) by the same prime-count upper bound, and summing covers (4), including the first partial interval.

For \(2\le j\le \lfloor 2H\rfloor\) weight each ordered tuple in \({\cal P}^j\) by \(1/\prod_i p_i\). Its total weight before exclusions is \(H^j\). The weight of repeated labels is at most
\[
         \binom j2 H^{j-2}\sum_{p\ge M}p^{-2}\ll H^j/M.
\]
For a chosen coordinate \(i\), choose any different coordinate and call their respective primes \(p,q\). Fixing the other \(j-2\) coordinates gives a shift \(T\) equal to the sum of their logarithms. The bad condition at \(i\) is precisely \(T+\log q\in k\log p+[0,d)\) for some integer \(k\): the additional term \(\log p\) in the log of the entire product is immaterial modulo \(\log p\). This uses the strict bad inequality \(U_p(r)>cr\), so the right endpoint is correctly excluded. By (3) and (4), the bad weight at \(i\), even allowing repeats, is at most
\[
 \ll H^{j-2}\left(\frac{H}{\log M}
      +(\log\log Y)\sum_{p\ge M}\frac{1}{p\log p}\right)
 \ll \frac{H^{j-1}}{\log M}.
\]
In the last bound take \(Y\) sufficiently large for the fixed \(M\) so that \(\log\log Y\le 2H\); its constant can then be taken absolute. The union over \(j\le 2H\) plus repeats loses at most an absolute \(O(1/\log M+1/M)\) fraction of the mass. Fix \(M\) large enough that this is at most \(1/2\). A good product with \(j\) primes is counted by exactly \(j!\) retained ordered tuples, all of the same weight. Thus
\[
 \sum_{r\ {\rm good}}\frac1r
 \ \ge\ \frac12\sum_{2\le j\le 2H}\frac{H^j}{j!}
 \ \gg\ e^H\ \asymp_M\ \log Y.
\]
For the middle inequality, a Poisson variable of mean and variance \(H\) lies between \(2\) and \(\lfloor 2H\rfloor\) with probability tending to one, by Chebyshev's inequality. This is just an evaluation of the exponential-series mass, not an independence claim about the discarded conditions. Finally, all these cofactors satisfy \(\log r\le 2H\log Y=o(Y)\) uniformly.

## 3. Placing the whole cofactor collection in one proportional window

Fix \(\epsilon>0\) with \(3\epsilon<d\). Let \(B=\lceil Y\rceil\), \(K_p=\lceil 4\log p/\epsilon\rceil\), \(K=\prod_{p\in{\cal P}}K_p\). Divide the unit cube with coordinates indexed by \({\cal P}\) into \(K\) half-open boxes, using \(K_p\) equal subintervals for coordinate \(p\). Two of the \(K+1\) points
\[
              \bigl(\{jB/\log p\}\bigr)_{p\in{\cal P}},
                       \qquad 0\le j\le K,
\]
belong to one box. Their positive index difference gives \(1\le k\le K\) and integers \(\ell_p\) with \(|Bk-\ell_p\log p|\le \epsilon/4\) for all \(p\in{\cal P}\); no independence of the logarithms is required.

Set \(t=Bk+2\epsilon\) and first use the real endpoint \(X_0=e^t\). If \(x\in[e^{-\epsilon}X_0,X_0)\), then
\[
       3\epsilon/4\le\log x-\ell_p\log p\le 9\epsilon/4<d .
\]
Since \(d<\log p\), this gives \(U_p(x)\ge cx\) for *all* \(p\in{\cal P}\) on the entire common window. The pigeonhole bound also supplies the size control needed for the iterated logarithm:
\[
 Y\le t\le B K+2\epsilon,\qquad
 \log t\ll \log Y+\pi(Y)\log\log Y\ll Y .
\]
Here \(K_p=O_\epsilon(\log Y)\), and \(\epsilon\) was fixed. Consequently \(\log_3 X_0=\log\log t\le\log Y+O(1)\).

For each good \(r\), now take any prime \(q\) in
\[
             [e^{-\epsilon}X_0/r,\ X_0/r).
\]
Since \(t\ge Y\) and \(\log r=o(Y)\) uniformly, all such \(q\) exceed \(r\) when \(Y\) is sufficiently large. Each \(n=rq\) is squarefree, satisfies both halves of (1), and lies in the prescribed window. The prime number theorem for this fixed proportional interval gives \(\gg_\epsilon X_0/(r\log X_0)\) such primes, uniformly for all good \(r\). Indeed \(X_0/r\) tends uniformly to infinity, \(\log(X_0/r)\sim\log X_0\) uniformly, and the difference of the two principal terms is comparable to \((X_0/r)/\log(X_0/r)\). Endpoint changes contribute at most two primes per cofactor and are absorbed in this estimate. Products from different good \(r\) are distinct: \(q\) is always the unique largest prime divisor.

Summing over \(r\) by (2) gives \(\gg X_0\log Y/\log X_0\), and hence \(\gg X_0\log_3 X_0/\log X_0\), witnesses along these endpoints. To obtain integer endpoints, take \(X=\lceil X_0\rceil\) and \(\eta=2\epsilon\). For all sufficiently large \(X_0\), the witness interval is contained in \([e^{-\eta}X,X)\), and the normalizing factors are asymptotically unchanged. This proves the theorem.

## Finite checks of the sufficient criterion

As a finite check separate from the asymptotic proof, use \(r\) formed from \(2,3,\) or \(4\) distinct primes between \(5\) and \(29\) inclusive. There are \(104\) such \(r\) passing the first half of (1). Over these cofactors and primes \(r<q<8192\), there are \(42{,}395\) pairs to test and \(358\) pass both halves of (1). In each passing case an independent optimization enumerates each supported product \(a\le n\), records the largest product \(b(S)\) of each nonempty exact support \(S\), and computes
\[
   D(\varnothing)=0,\qquad
   D(T)=\max\bigl(0,\ \max_{\varnothing\ne S\subseteq T,\ b(S)>0}
                               (b(S)+D(T\setminus S))\bigr).
\]
It gives \(D(\{p:p\mid n\})=f(n)\) in every case. For larger support the same independent optimization gives, for example, \(n=62{,}760{,}035=(5\cdot 13\cdot 83)\cdot 11{,}633\) with value \(159{,}046{,}596\), and \(n=118{,}588{,}336{,}993=(7\cdot17\cdot37\cdot67)\cdot401{,}993\) with value \(400{,}867{,}548{,}199\). Pure-power comparisons can be made entirely in integers by testing \(4U_p\) against \(3r\) or \(3n\). None of these finite checks is used in the proof.

## References

- P. Erdős, [On two unconventional number theoretic functions and on some related problems](https://www.renyi.hu/~p_erdos/1984-16.pdf), Calcutta Mathematical Society Diamond-cum-Platinum Jubilee Commemoration Volume, Part I (1984), pp. 113–121, especially Theorem 2 and (10)–(11), and separately Theorem 6 and (19).
- R. Lipkovitz and OpenAI Codex, [An asymptotic formula for the equality count in Erdős Problem 878(iv)](https://github.com/rivkalipko/erdos-878-cofactor-asymptotic), with formal record registered 19 November 2026.
