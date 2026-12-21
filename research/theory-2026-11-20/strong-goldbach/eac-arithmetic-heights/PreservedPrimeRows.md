# Exact agreement with prime rows carrying small factors can coexist with opposite answers

**Theorem 22 (unconditional).** For each sufficiently large even $N$ put
$$
 L=\log N,\qquad H=\log L,\qquad z=N^{1/H},\qquad
 U_N=N\mathfrak S(N)/L^2
$$
with the [usual binary singular series](BothComposite.md). Write $\mathbb P_N$ for the primes in $[2,N-2]$. There are two sets $A_0,A_1\subset[2,N-2]\cap\mathbb Z$ with all of the following properties.

1. For **every** $x$ such that $y=N-x$ is composite and has a prime factor $\le z$, both sets agree exactly with $\mathbb P_N$ at $x$. In particular the agreement holds for every individual row $N=x+a q$ with $1<a\le z$ and $q$ prime, with no restriction on how the rows are weighted, grouped or tested. Neither set adds a composite $x$ with a prime factor $\le z$.
2. For $i=0,1$, $|A_i\mathbin{\triangle}\mathbb P_N|\ll H U_N$. For every fixed $\epsilon>0$, $C\ge0$, $B>0$ the same sets satisfy
$$
  \sum_{q\le N^{1/2-\epsilon}}\tau(q)^C
      \max_{\substack{b\bmod q\\(b,q)=1}}\max_{J}
 \left|\sum_{\substack{x\in J,\ x\equiv b\bmod q}}
         \log x\,({\bf1}_{A_i}(x)-{\bf1}_{\mathbb P_N}(x))\right|
                       \ll_{\epsilon,C,B} NL^{-B},                 \tag{1}
$$
where $J$ ranges over subintervals of $[2,N-2]$.
3. Write $R(A,D)=\#\{x\in A:N-x\in D\}$. Then
$$
 R(A_0,\mathbb P_N)=R(A_0,A_0)=0,\qquad
 R(A_1,\mathbb P_N)\sim R(A_1,A_1)\sim U_N .                       \tag{2}
$$

The sets can depend on the target. They are sets of integers, not sets consisting exclusively of primes. The theorem limits the use of (1) together with all the exact data in part 1 to force a positive representation count. It does not give a counterexample to Goldbach. For example, a test using the factors of $y-1$ instead of $y$ may see a difference. The proof does not guarantee any other Type II or convolution identity for the surrogates.

The [earlier weighted parity construction](../cubic_parity_model/Proof.md) changes rows carrying small factors and has real-valued weights. Here we retain the true prime decision on every marked row, impose a bound on the number of changes, and obtain binary sets with simultaneous statements for their own reflected pairs and for pairs with genuine primes. The underlying parity idea goes back to the [classical parity obstruction](https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/).

## 1. A short expansion valid at this threshold

Put $W=\prod_{p\le z}p$, $R(t)={\bf1}_{(t,W)=1}$, $V=\phi(W)/W$ and $\lambda(t)=(-1)^{\Omega(t)}$. For any fixed $\delta>0$ and $D=N^\delta$,
$$
 R(t)=\sum_{\substack{d\mid (t,W)\\d\le D}}\mu(d)
       +O\left(\sum_{\substack{d\mid (t,W)\\D<d\le Dz}}1\right).     \tag{3}
$$
In the exact subset expansion order the selected primes increasingly and stop at the first partial product above $D$. For each such prefix the sum over all remaining choices is 0 or 1 before the prefix sign, which proves (3).

For fixed $B,c>0$,
$$
                \sum_{\substack{d\mid W\\d>D}}\frac{c^{\omega(d)}}d
                         \ll_{\delta,B,c} L^{-B}.                    \tag{4}
$$
Take $t=(\log H)/(2\log z)$ in Rankin's bound $D^{-t}\prod_{p\le z}(1+c p^{t-1})$. We have
$$
 \sum_{p\le z}\frac{p^t-1}p
 \le t z^t\sum_{p\le z}\frac{\log p}p\ll\sqrt H\log H.
$$
The rest of the log product is $O_c(H)$, whereas $-t\log D=-\tfrac12\delta H\log H$. This proves (4).

For a progression modulo $q$ and a compatible coprime extra divisor $d$ on $x$ or $y$, the count is at most $N/(dq)+1$. For $q\le N^{1/2-\epsilon}$, with $\delta<\epsilon/4$, the error of (3) on those progressions therefore costs
$$
                       O_B((N/q)L^{-B}+Dz)                          \tag{5}
$$
in absolute count. The sum of (5) with any fixed divisor weight on $q$ still has arbitrary log saving. We will only use (5) where compatibility implies $(q,d)=1$.

## 2. Two weights before imposing the reflected restriction

Write $\Lambda_1(x)=(\log x){\bf1}_{\mathbb P_N}(x)$ on our interval. For $\alpha=0,1$ consider
$$
                M_\alpha(x)=V^{-1}R(x)(1+\alpha\lambda(N-x)).
$$
Both $M_\alpha-\Lambda_1$ satisfy (1) with the summand replaced by this difference. Here are the details.

For the unsigned part use (3) on $x$ in a reduced class mod $q$. Only $(d,q)=1$ is possible. With (4)–(5), the main coefficient per unit length is
$$
 \frac{1}{Vq}\prod_{p\le z,\ p\nmid q}(1-1/p)
            =\frac{1+O(L/z)}{\phi(q)}.
$$
Mertens gives $V^{-1}\ll L$ and the rounding errors are as in (5). The actual prime weight has the same main term by [Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf), with the divisor weights inserted by Cauchy as in [§6.2](BothComposite.md#62-cancellation-with-external-divisors-and-squarefree-restrictions). Proper prime powers cost at most $N^{1-\epsilon+o(1)}$ on summing the crude count per modulus.

For the signed part we use
$$
 \sum_{m\le X^{1/2-\rho}}\tau(m)^C
       \max_{b\bmod m}\max_{J\subset[1,X]}
          \left|\sum_{a\in J,\ a\equiv b\bmod m}\lambda(a)\right|
                       \ll_{\rho,B,C} X(\log X)^{-B}.                \tag{6}
$$
For reduced classes this follows from the maximal Möbius theorem of Siebert and Wolke, restated in [Murty–Vatwani, Proposition 3](https://www.researchgate.net/publication/326030164_A_remark_on_a_conjecture_of_Chowla) ([journal record](https://www.mathjournals.org/jrms/2018-033-002/2018-033-002-001.html)). In $\lambda=\mu*{\bf1}_{\rm squares}$ split the square root $j$ at $(\log X)^E$. For smaller $j$ coprime to $m$ use the Möbius result at $X/j^2$ with a fixed remaining power gap; the divisor weights cost fixed log powers by Cauchy. For larger $j$ the count in a reduced class is at most $\sum_{j>(\log X)^E}^{\sqrt X}(X/(mj^2)+1)$. Take $E$ sufficiently large. For general classes put $h=(m,b)$ and divide by $h$. By complete multiplicativity the residual class is reduced with modulus $m/h$ and interval scale $X/h$. Bound the maximum over $h\mid m$ by a sum, use the reduced case at that scale and sum $\tau(h)^C/h$, costing a further fixed log power. This proves (6).

Apply (3) to $R(x)$ in the signed part. For each $d\le D$ the variable $N-x$ runs through an interval in a residue class modulo $qd$, possibly nonreduced. Each modulus occurs at most $\tau(qd)$ times and $qd\le N^{1/2-\epsilon/2}$. Thus (6) and (5) suffice.

## 3. Restoring all marked primes

We use this stability observation. If $F$ is supported on $R(x)=1$, is bounded by a fixed power of $L$, and has arbitrary log saving in the zero-main-term norm (1) at every fixed power gap, then so does $R(N-x)F(x)$.

Indeed, if a prime $\le z$ divides both $q$ and $N-b$, the restricted sum in the class $b\bmod q$ vanishes. Otherwise use (3) on $y=N-x$. Every contributing $d$ is coprime to $q$, and necessarily to $N$ by the support of $F$. Thus $x\equiv b\bmod q,\ x\equiv N\bmod d$ specifies a **reduced** class modulo $qd$. Use the hypothesis with half the power gap, the divisor bound on multiplicity and (5). This proves the observation, also for the maximum over classes.

Take $F=M_\alpha-\Lambda_1 R(x)$; replacing $\Lambda_1$ by $\Lambda_1 R(x)$ cost only $O(zL)$ per modulus. We have shown that
$$
          \Lambda_1(x)+R(y)\big(M_\alpha(x)-\Lambda_1(x)\big)
$$
differs from $\Lambda_1$ by a sequence satisfying (1). The discrepancy due to $x\le z$ is harmless. In particular the change on $R(y)=0$ is exactly zero.

## 4. Size of the region being changed

We record the two rough counts on the full interval:
$$
 \sum_x R(x)R(y)=(1+o(1))N\mathfrak S(N)V^2,\qquad
 \sum_x\Lambda_1(x)R(y)=(1+o(1))N\mathfrak S(N)V .                   \tag{7}
$$
For the first, apply (3) to $xy$ with a small fixed $\delta$, say $.1$. The number of congruence classes is $\nu(d)=\prod_{p\mid d}\nu_p\le2^{\omega(d)}$. The total rounding error through $Dz$ is $N^{.1+o(1)}$ and (4) controls the harmonic tail. The resulting Euler product is $\prod_{p\le z}(1-\nu_p/p)$. After division by $V^2$, completing the singular series costs relative $O(L/z)$ by comparing the local factors above $z$.

For the second, omit $x\le z$ at cost $O(zL)$ before applying (3) to $y$. Only $(d,N)=1$ contributes. For the tail use (5) at $q=1$ with the log weight, and for $d\le D$ use prime Bombieri–Vinogradov in the reduced class $N\bmod d$ (the omission of $x\le z$ costs at most $O(DzL)$). Extend the Euler product by (4) using $d/\phi(d)\le2^{\omega(d)}$. It is $\prod_{p\le z,\ p\nmid N}(1-1/(p-1))$, giving the same singular series after division by $V$. This proves (7). The logs can be replaced by $L$ with relative $o(1)$ in the positive asymptotics by discarding $x<N/L^5$ or $y<N/L^5$ first. Such endpoint losses are negligible even at scale $U_N$. In particular $V\asymp H/L$.

## 5. Rounding to sets while controlling both kinds of pairs

Assign desired inclusion probabilities for $A_i$ as follows. Use $\alpha=1-i$.

* If $y$ is composite with $R(y)=0$, take the true prime decision at $x$.
* If $R(y)=1$ and $x>\sqrt N$, take probability $M_\alpha(x)/\log x$.
* Otherwise take zero. At $x=y$ take zero in all cases (a composite central value cannot be prime).

With the log weights, the expectation still differs from the prime sequence by a discrepancy satisfying (1). Relative to §3 the alterations are confined to $y$ prime at most $z$, to $x\le\sqrt N$, and to the single midpoint. Their total cost after summing over moduli is $O(N^{1-\epsilon+o(1)})$. The nondeterministic probabilities are $O(1/H)$ and in particular below $1/2$ for sufficiently large $N$. If $i=0$ and $y$ is a real prime the assigned probability is zero, by the small-prime exception or $1+\lambda(y)=0$.

For $A_0$ sample independently across unordered pairs $\{x,y\}$, choosing at most one member with the prescribed marginals. Their sum is at most one: if either has probability one it is a prime, so the other has probability zero. For $A_1$ sample independently at each integer. This proves both zero statements deterministically. It also gives exact agreement on all marked rows. The only additions to either set are rough integers.

For $A_1$, the expected count opposite real primes is asymptotic to $U_N$ by the second formula of (7) after interchanging $x,y$ and inserting $1/(V\log x)$. A small prime $y\le z$ is excluded and the discarded endpoints are negligible. For its own pair count no row where one summand is nonrough contributes: that summand is either composite and unavailable, or it is a small prime whose partner is excluded. On the remaining pairs above $\sqrt N$ the product of the probabilities is $1/(V^2\log x\log y)$. The first formula of (7) gives expected count $(1+o(1))U_N$. Both counts concentrate to within $o(U_N)$ by independence across unordered pairs and the $O(N)$ variance bound.

For each set, the number of primes that can be lost is $O(HU_N)$ by (7), including $O(z+1)$ small-partner and midpoint exceptions. The expected number of additions is $O(HU_N)$ by the first formula of (7) and the $O(1/H)$ probability bound. Again the variance is $O(N)$. Thus both symmetric differences have the claimed size with probability tending to one.

Finally, for a fixed interval and class mod $q\le\sqrt N$, the random log discrepancy from expectation is a sum over $O(N/q)$ independent unordered pairs with range at most $2L$ for each. Hoeffding's inequality and a union bound over the polynomial number of intervals, moduli and residues show that with probability tending to one every such discrepancy is $O(L^2\sqrt{N/q})$ simultaneously. Its total cost in (1) is $O_C(N^{3/4}L^{O_C(1)})$. This single event works for every fixed power gap and log precision. Intersecting the high-probability events proves the existence of both sets.

## Implication for a direct proof

Even exact knowledge of the true primality decision at every $x=N-aq$ in part 1, plus all the progression bounds (1), permits a sequence with no pairs against true primes and one with the expected order of magnitude. This remains the case if those decisions are tested jointly with arbitrary information about the fixed target and the factorization of $aq$. An argument must use additional information on the remaining rows or a further property linking them to the marked rows. In particular the [polylogarithmic multiplier count](../polylog_prime_multiplier/Proof.md) by itself cannot be continued to multiplier one using only these data. The construction makes no assertion about indicators required to be supported exclusively on primes.
