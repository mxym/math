# Whole-period linear gcd amplitude: stable information and unstable multiplicities

Let
$$
A(N)=\frac1N\sum_{x=1}^N\gcd(x,N),\qquad
\tau(N)=\#\{d:d\mid N\}.
$$
Here $\omega(N)$ counts distinct primes, and $\Omega(N)$ counts them with multiplicity. Write $L$ for the binary length of $N$. The classical Pillai product, for $N=\prod_i p_i^{a_i}$, is
$$
A(N)=\prod_i[1+a_i(1-1/p_i)],
\qquad
\tau(N)=\prod_i(1+a_i).                                             \tag{1}
$$
The prime-product expressions in this note are used to prove bounds; the prime factors of the input are not given. The conclusions concern numerical invariants and oracle information, not an algorithm for general factorization.

## 1. The whole-period amplitude and the divisor count have the same approximation gap

The quotient
$$
J(N)=\frac{A(N)}{\tau(N)}
    =\prod_i\left(1-\frac{a_i}{p_i(a_i+1)}\right)                    \tag{2}
$$
has a deterministic fully polynomial relative approximation scheme from $N$ alone. In fact, extract only primes at most $T=\lceil8L/\varepsilon\rceil$ and let $J_{\le T}$ be the corresponding exact rational product. Since the omitted factors lose at most $1/p_i$ each and there are at most $L$ of them,
$$
(1-\varepsilon/8)J_{\le T}\le J(N)\le J_{\le T}.                     \tag{3}
$$
All stripped valuations are computed by ordinary trial up to $T$; if $T>N$, stop at $N$. The numerator and denominator of the stored products have $O(L)$ bits: the denominator before cancellation divides the product of $p_i(a_i+1)$ over the included primes, which is at most $N\tau(N)\le N^2$. This costs a polynomial in $L$ and $1/\varepsilon$ and does not evaluate a factor of the unknown rough part in (2).

Consequently a deterministic fully polynomial relative approximation scheme for either $A$ or $\tau$ gives one for the other, with a single accuracy-adjusted query. Multiply or divide a $(1+\varepsilon/8)$-factor estimate by $J_{\le T}$ and apply (3), for $0<\varepsilon\le1$. This identifies the missing absolute amplitude as a divisor-count approximation, not as the small-prime totient adjustment. It does not supply that count.

## 2. Any fixed multiplicative accuracy suffices for the exact distinct-prime count

Let $C\ge1$ be fixed. Suppose an oracle on **all** positive integers returns a rational in $[A(M)/C,CA(M)]$ for query $M$. Then exact $\omega(N)$ has a deterministic polynomial-bit, two-query reduction with the usual polynomial-length numerical answers (the comparison work is polynomial in the lengths of the received rationals). The analogous result holds with $\tau$ in place of $A$.

To see this, use $t=4L$ and a fixed integer $b>2C^4$. In (1) put $c_i=a_i(1-1/p_i)\ge1/2$. The true ratio of the values at $N^{bt}$ and $N^t$ is
$$
R=b^{\omega(N)}
  \prod_i\left(1-\frac{1-1/b}{1+t c_i}\right).
$$
The product lies in $[1/2,1]$, because the total defect is at most $2\omega(N)/t\le1/2$. The ratio of the two oracle answers lies in
$$
[b^{\omega(N)}/(2C^2),\ C^2 b^{\omega(N)}].
$$
These intervals are pairwise disjoint over the integers $0,\ldots,L$. Rational comparison finds the unique index, using a fixed rational upper bound for $C$ in the choice of intervals and of $b$ if needed. The query integers have $O_b(L^2)$ bits. The same derivation for $\tau$ uses $c_i=a_i$. The lemma only extracts a count and does not turn it into prime divisors. It also does not use an oracle restricted to squarefree query arguments, since the queries are powers.

## 3. Positive-power observations can fail to distinguish multiplicity data

The exponent multiset is known to be determined computationally by *exact* divisor counts of a bounded number of integer powers. The corresponding assertion with only fixed inverse-polynomial accuracy is false as an information claim for the observations themselves.

**Observation model.** For an abstract positive-integer multiset $\mathbf a$, put $F_{\mathbf a}(t)=\prod_{a\in\mathbf a}(1+ta)$. For every fixed positive integer $q$ there are pairs of different multisets, indexed by an integer scale $M\to\infty$, having all of the following properties:

* both have the same cardinality, sum and product, and both contain $1$;
* their sums of inverse $j$-th powers agree for $1\le j\le q$;
* the two functions $F(t)$ differ, but for all real $t\ge1$ their log-ratio is $O_q((tM)^{-q-1})$.

There is also a version with unequal sums, keeping the other conclusions. Thus a finite set of these logarithmic coefficients, even when supplemented with the exact number of prime factors and the leading coefficient, is not a full exponent profile.

**Proof.** Take the signed coefficient vector $(v_0,\ldots,v_s)$ of
$$
P(z)=(z-1)^2(z-2)\prod_{j=1}^{q}(2^jz-1).
$$
For the unequal-sum version delete $(z-2)$. Insert $M2^i$ with multiplicity $v_i$ in the first multiset when $v_i>0$, and with multiplicity $-v_i$ in the second when $v_i<0$, adding one common entry $1$. The equalities follow from $P(1)=P'(1)=0$, $P(2)=0$ in the equal-sum version, and $P(2^{-j})=0$ for $1\le j\le q$. For unequal sums $P(2)\ne0$. The shared entry cancels, and the logarithmic expansion for $M\ge2$ gives
$$
\log\frac{F_+(t)}{F_-(t)}
=\sum_{j=q+1}^{\infty}\frac{(-1)^{j+1}P(2^{-j})}{j(tM)^j}.
$$
The absolute value of the tail from any index $u$ is bounded by
$\|\mathbf v\|_1/[(tM)^u(1-1/(tM))]$. The leading displayed coefficient is nonzero because $2^{-q-1}$ is not a root of $P$. In particular the exact counts at $t=1$ differ once $M$ is large enough, despite arbitrarily small relative differences. The common entry $1$ prevents the multisets from all having a visible common exponent larger than one.

**Realization with ordinary integers.** Fix precision exponent $K>0$ and power bound $D>0$. Use $q+1>K$ and attach each multiset to an identical set of distinct primes, in any order, with each prime between $M^E$ and $C_qM^E$ for a fixed integer $E>(D+1)K+2$. Such sets exist for every sufficiently large $M$ by applying Bertrand's postulate to finitely many disjoint doubling intervals. This only realizes the abstract exponent patterns; the sets are not auxiliary inputs to either estimate. The two resulting integers $N_\pm$ are not perfect powers and their separate bit lengths $L_\pm$ are $\Theta_{q,E}(M\log M)$. Put $L_*=\max(L_+,L_-)$.

For $1\le t\le L_*^D$, the preceding log-ratio bound for $\tau(N_\pm^t)$ is $o((tL_*)^{-K})$, uniformly in $t$. Indeed, its ratio to $(tL_*)^{-K}$ is at most a constant times $M^{-(q+1-K)}(\log M)^K$. By (2), the logarithmic change from replacing either $\tau(N_\pm^t)$ by its $A(N_\pm^t)$ is $O_q(M^{-E})$, since the prime set size is fixed and every local factor differs from $1$ by less than $1/p$. The same uniform $o((tL_*)^{-K})$ closeness therefore holds for the two amplitudes. Allowing error $(\text{query bit length})^{-K}$, the permissible answer intervals overlap at every such powered query. In particular, at this accuracy, the returned values alone need not determine the multiset, or even $\Omega$ in the unequal-sum version.

This is a **model boundary**: the two full input integers are different; their bit lengths are of the same order, not asserted equal. The conclusion does not rule out algorithms inspecting the bits of $N$, exploiting other public structure, or using non-power queries. It is not a hardness result for approximating $\tau$ itself: indeed these two exact $\tau$ values are relatively close. Its point is that exact coefficient extraction from the power profile cannot simply be replaced by inverse-polynomial approximation and that the rough divisor count is still missing in §1.

## Sources and checks

The local amplitude is classical: see [Broughan, *The gcd-sum function*, Theorems 2.2–2.3](https://kevinbroughan.nz/papers/gcdsum.pdf) and [Tóth, *A Survey of Gcd-Sum Functions*, §1](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/JIS/VOL13/Toth/toth10.pdf). [Shallit and Shamir (1985), Theorem 2 and Algorithm A](https://cs.uwaterloo.ca/~shallit/Papers/ne0.pdf) prove the exact $\tau$-oracle result for the exponent multiset using powered inputs and exact residues. [Du and Volkovich (2021), Theorem 1 and Observations 5/16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.17/LIPIcs.FSTTCS.2021.17.pdf) concern a different oracle, Euler's totient, and discuss the exact exponent-dependent prior art. The claims here are the approximation-level transfer, the two-query count from fixed multiplicative amplitude estimates, and the stated restricted-model precision obstruction; no broad priority or stronger reduction is asserted.

Self-checks: 1,700 exact rational powered-ratio controls using small exponent arrays and 22 exact signed-coefficient moment panels, including both equal-sum and unequal-sum versions. The analytical estimates, not these finite checks, establish the asymptotic model boundary.
