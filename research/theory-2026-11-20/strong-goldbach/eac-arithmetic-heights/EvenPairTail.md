# A two-sided bound at the actual square roots and a reduction to even numbers of prime factors

**Theorem 23 (unconditional).** Use the [unit central pairs](BothComposite.md) $n+r=N$, $N/3\le n,r\le2N/3$, $(n,N)=1$, at a prescribed even $N$. Let $L=\log N$, $U=N\mathfrak S(N)/L^2$, and let $G(N)$ count the prime pairs in this range. For $n>1$ put
$$
          A(n)=\sum_{d\mid n}\mu(d)\left(1-\frac{2\log d}{\log n}\right)_+,
          \qquad k(n)=\omega(n).
$$
In all sums below require both $n,r$ squarefree. For any $1<b<3/(2\sqrt2)$ and $0<\rho<3/2-b\sqrt2$,
$$
 \sum_{n+r=N} b^{k(n)+k(r)} |A(n) A(r)| \ll_b U .                     \tag{1}
$$
With $P^-(n)\le N^\sigma$ required the bound improves to $O_{b,\rho}(\sigma^\rho U)$ for $0<\sigma\le1$. A further condition $P^-(r)\le N^\tau$ gives an additional factor $\tau^\rho$. Either condition may be used alone.

For $K\ge2$ let $E_{K,\sigma}(N)$ be the sum of $A(n)A(r)$ on the stated squarefree unit pairs with
$$
             2\le k(n),k(r)<K,\qquad
             k(n),k(r)\ \text{both even},\qquad P^-(nr)>N^\sigma .
$$
Then, uniformly,
$$
          |G(N)-E_{K,\sigma}(N)|
             \ll_{b,\rho} U\left(L^{-.002}+b^{-K}+\sigma^\rho\right). \tag{2}
$$

The two-composite identity at moving square roots is related to the [existing unmasked linear identity](../critical_linear/Proof.md). The earlier [one-sided stopping estimate](../FixedPowerStoppingSieve.md) and [largest-prime moment](../true_even_cusp_rank_tail/MomentAddendum.md) use a genuine prime on the other side. Here we bound the **absolute product** of the two actual signed divisor sums, with no prime on either side required. The main extra step is a count of four remaining factors by the modular hyperbola when both sides simultaneously need a divisor near their square roots. The smoother [Theorem 21](BothComposite.md) gives faster decay in $K$ but does not discard all odd composite ranks.

The weights on semiprimes are positive, but the sum in (2) is signed. For example, writing $u_i=\log p_i/\log n$ in increasing order for $n=\prod p_i$, we have
$$
 k=2:\ A(n)=2u_1,\qquad
 k=4:\ A(n)=-4\min\{u_1,(1/2-u_4)_+\}.
$$
This follows by pairing complementary subsets, splitting the four-factor case at $u_1+u_4=1/2$ when $u_4<1/2$. If $k$ is odd, complementary divisors have opposite Möbius signs. Thus $A(n)$ equals half the full affine sum, namely $\Lambda(n)/\log n$, and vanishes on odd squarefree composites. No lower bound for the signed sum exceeding the right side of (2) is proved.

## 1. Set-up for the absolute estimate

We prove (1) also when independently on either side we replace $A$ by
$$
        A_T(n)=T^{-1}\sum_{d\mid n}\mu(d)(T-\log d)_+
$$
with $T$ fixed in $[.499L,.5L]$. For the original $A$ use $T=(\log n)/2$ on that side. All constants are uniform in these choices for large enough $N$.

Fix the two ranks and let $R$ be their maximum. Put
$$
       \delta=10^{-8},\qquad Z=\delta L/R,\qquad z=\exp Z .
$$
The bound $R!\le N$ gives $R\ll L/\log L$, so $Z$ tends to infinity uniformly on nonempty sums. Write $n=a n'$ with $a$ the product of **all** primes of $n$ up to $z$. Put $s=k(a)$, $h=k(n')$, using $k(1)=0$. Then $a\le N^\delta$. Use $\tilde a,\tilde s,\tilde h$ on the other side. All these products are squarefree. The two sets of primes are disjoint by the unit condition.

For $s\ge2$ put
$$
               F_a(w)=\sum_{e\mid a}\mu(e)(w-\log e)_+ .
$$
Its support is in $[0,\log a]$ by cancellation of both the constant and linear terms. Open the remaining divisors only:
$$
       A_T(n)=T^{-1}\sum_{v v'=n'}\mu(v) F_a(T-\log v).              \tag{3}
$$
Take absolute values **after** retaining each $F_a$. On its support $v,v'$ are both between $N^{.495}$ and $N^{.505}$ for large $N$. We call this a split side. For $s=0,1$ do not split. Use instead $|A_T(n)|\le C 2^h J_a$ with $J_1=1$, $J_p=\log p/L$ for a prime $p$, by the Lipschitz property of the positive part.

To recover a bound exponential in the actual ranks, select the $m=\lfloor\delta h\rfloor$ smallest primes of $n'$. Their product $M$ is at most $N^\delta$ by averaging logarithms, also when $m=0$. In (3) allocate them between $v,v'$, writing $v=M_1 D,\ v'=M_2 F$ with $M_1 M_2=M$. On an unsplit side just write $n'=M F$. Do the same on the other side. Set $A_0=aM,\ B_0=\tilde a\tilde M$, each at most $N^{2\delta}$. They are coprime to each other and $N$. Dropping all ordering constraints after this choice only enlarges a positive upper bound. Each remaining factor is $z$-rough, meaning all its prime factors exceed $z$.

## 2. A count when both sides split

In this case we have
$$
                         A_0 D F+B_0 E G=N.                          \tag{4}
$$
All four variables lie in $[N^{.49},N^{.51}]$. Partition $D,E,G$ into full multiplicative intervals of ratio $1+\Delta$ with $\Delta=N^{-.01}$, retaining boxes meeting the original range and conditions. One can start the grid at 1 and keep the full last intervals. In these boxes $B_0 EG$ lies in $[N/4,3N/4]$, and the three indicated variables lie strictly inside the displayed power bounds for sufficiently large $N$ by the slack after (3). Keep $(D,NB_0)=1$. Put
$$
                 W(j)=\prod_{p\mid j}(1+20/p).
$$
If $D_*,E_*,G_*$ are the three left endpoints, we claim that each box contains at most
$$
       \ll \frac{N\mathfrak S(N) W(A_0 B_0)}{A_0 B_0 Z^4}\Delta^3     \tag{5}
$$
solutions with all factors $z$-rough.

Fix a permissible $D$ in the box. Put $q=A_0D$. Then $E G\equiv N\overline{B_0}\bmod q$, with a unit right hand side. For squarefree $j\le N^{.001}$ coprime to $q$ and fixed residues for $E,G$ modulo $j$, the count with just this hyperbola condition is
$$
          \frac{\phi(q)}{q^2}\frac{|I_E||I_G|}{j^2}
                  +O(N^{.31}),                                      \tag{6}
$$
where $I_E,I_G$ are the real intervals. Indeed multiply both coordinates by the inverse of $j$ mod $q$. The resulting residues each run through consecutive integers, up to a fixed shift, with the right hand side changed by the inverse of $j^2$. Split at length $q$ if needed. For two fixed intervals of at most $q$ consecutive integers, expand their indicators in finite Fourier series. The zero frequency pair supplies the area term. At frequencies $l,m$ of absolute value at most $q/2$ the normalized coefficients are $O((1+|l|)^{-1}(1+|m|)^{-1})$. The [complete Kloosterman bound, Shparlinski (1)](https://arxiv.org/pdf/1103.2879) is $q^{1/2+o(1)}(l,m,q)^{1/2}$ since the hyperbola residue is a unit. For the nonzero frequency pairs with $d\mid l,m$, the sum of those coefficient bounds is $\ll (\log(2q))^2/d$, counting both axes too. Summing $d^{1/2}$ times this over $d\mid q$ gives $q^{o(1)}$. Thus the error is $q^{1/2+o(1)}$ per rectangle. There are $O((1+N^{.51}/q)^2)$ rectangles and $N^{.49}\le q\le N^{.511}$, which gives the claimed error. Replacing integer lengths by real lengths costs $O(1+N^{.51}/q)$, also covered.

Sieve $E,G,F=(N-B_0 EG)/q$ by primes $p\le z$ outside $A_0 B_0$. Such primes do not divide $q$. The proportion of residue pairs forbidden by $p\mid E G F$ is
$$
         \alpha_p=\begin{cases}
               (2p-1)/p^2,&p\mid N,\\
               (3p-2)/p^2,&p\nmid N .
              \end{cases}                                           \tag{7}
$$
Indeed the two zero axes give $2p-1$ pairs, and the additional hyperbola gives $p-1$ disjoint pairs when $p\nmid N$. The survival proportions are $(1-1/p)^2$ and $(1-1/p)(1-2/p)$ respectively. All are positive since $N$ is even. The proportions multiply by CRT.

Use the [Selberg calculation in §3 of Theorem 20](BothComposite.md#3-uniform-sieve-after-fixing-some-factors) with local densities (7) and weights supported through $w=z^{100}$. Indeed $\sum_{p\le z}\alpha_p\log p\le(3+o(1))\log z$, so the same Markov bound for the sieve denominator applies. Every lcm $j$ of two weight indices is $\le w^2<N^{.001}$. For each, sum (6) over at most $j^2$ residue pairs. The total error over the weight pairs is $O(w^6N^{.31})$. The resulting upper bound at fixed $D$ is
$$
             \ll\frac{|I_E||I_G|}{q}
                     \frac{\mathfrak S(N) W(A_0 B_0)}{Z^3}.          \tag{8}
$$
In fact the product of the survival proportions is bounded as displayed by Mertens and (7); deleting a prime costs at most $1+20/p$. The error is absorbed since $|I_E||I_G|/q\gg N^{.98-.02-.511}$ and $w^6\le N^{600\delta}$. There are $\ll \Delta D_*/Z$ possible rough $D$ by the same dimension-one upper sieve, whose remainder $O(w^4)$ is harmless. Since $E_*G_*\asymp N/B_0$, this gives (5).

If just the first side splits, partition $D,F$ instead, with $A_0 D F+B_0 G=N$. At fixed $D$ coprime to $NB_0$, the variable $F$ runs in one class modulo $B_0$. The two forms $F,G$ in the progression parameter have one forbidden root at $p\mid N$ and two elsewhere, for $p\le z$ outside $A_0B_0$. This time the progression length is $\gg N^{.49-.01-2\delta}$, so the same two upper sieves give (5) with $\Delta^2/Z^3$ replacing $\Delta^3/Z^4$. The reflected case follows by interchanging the two sides in the calculation. If neither splits, the equation $A_0 F+B_0 G=N$ has progression length $O(N/(A_0B_0))$ and the same two-root sieve gives (5) with $1/Z^2$ instead. These arguments count a superset of the original factorizations. They do not presume independence of the actual prime factors.

## 3. Integrating the two signed blocks

Define
$$
           J_a=\frac{\|F_a\|_1}{LZ}\quad(s\ge2),
$$
using Lebesgue measure in $w$. Keep the values for $s<2$ defined in §1. For each fixed choice of the small factors, selected products and assignments, (5) and its variants give an upper bound for the weighted contribution to the absolute sum, before the rank multiplier, of
$$
 \ll\frac{N\mathfrak S(N)W(A_0B_0)}{A_0B_0 Z^2}
               \,C^{h+\tilde h+1} J_a J_{\tilde a},                 \tag{9}
$$
up to a total negligible error described below.

Here is the integration step for two split sides. The normalized factors $L^{-1}|F_a(T-\log(M_1D))|$ and their analogues on the other side are bounded by $O(2^R)$ and vary by $O(2^R\Delta)$ in each box. This follows from the Lipschitz bound $2^s$ for $F_a$, from $r=B_0 EG\asymp N$ and $n=N-r\asymp N$, and holds for either convention for $T$. The weight in (3) is bounded by a fixed multiple of the normalized factor. Replace the supremum of the product on each box by its average in the three logarithmic variables plus $O(4^R\Delta)$. Each full box has log volume $\asymp\Delta^3$, exactly the scale in (5).

In the resulting integral use $\log D,\log E,\log r$ as variables. The Jacobian has absolute value one. For fixed $r$, both $T$ parameters are fixed. The first normalized factor integrates in $\log D$ to at most $\|F_a\|_1/L$ and the second in $\log E$ to at most $\|F_{\tilde a}\|_1/L$. The remaining $\log r$ interval has bounded length. The two extra $1/Z$ factors in (5) give the stated $J$ weights. With just the first split, use $\log D,\log n$ in place of $\log D,\log F$. There is no integral needed when neither side splits.

For the box errors, all full grids for a fixed assignment have total logarithmic volume $\ll(1+L)^3$. The number of choices of small and selected products is $\le N^{4\delta}$ times $N^{o(1)}$ for the allocations and ranks. Also $W(A_0B_0)$, any fixed exponential in $R$ and $\mathfrak S(N)$ are $N^{o(1)}$. Even discarding the denominator gains, the total error is $O(N^{.995})$. If a least-prime condition is nonempty then its exponent is at least $\log 2/L$, so this error remains harmless for all variants of (1).

## 4. A harmonic estimate for the small prime factors

For $1<b_0<3/(2\sqrt2)$ put $\lambda=\sqrt2\,b_0$, $\eta=3/2-\lambda>0$. We show
$$
 \sum_{\substack{a\ {\rm squarefree}\\p\mid a\ \Rightarrow\ p\le z}}
      \frac{b_0^{k(a)}W(a)}a J_a\ll_{b_0}1.                           \tag{10}
$$
With the extra condition that $a$ contain a prime $\le\exp(Y_0)$, $0<Y_0\le Z$, the bound is $O_{b_0}((Y_0/Z)^\eta)$. This step can be made independently on both sides. We give the argument to track the dependence on the changing $Z$.

The empty product and the single-prime case are immediate by Mertens and the definitions. On $s\ge2$, group by
$$
                     Y/2<\log P^-(a)\le Y,\qquad Y\le Z
$$
on dyadic intervals starting at $Z$, or at $Y_0$ in the restricted case. Only $Y\ge\log2$ occurs. By Cauchy and support length $\log a$, the contribution of this layer to the sum with $\|F_a\|_1$ in place of $J_a$ is at most
$$
 \left(\sum_a \frac{\lambda^{k(a)}W(a)}a\log a\right)^{1/2}
 \left(\sum_a \frac{(b_0/\sqrt2)^{k(a)}W(a)}a\|F_a\|_2^2\right)^{1/2}.
$$
The first sum is $\ll Z(Z/Y)^\lambda$ by the Euler product on $[\exp(Y/2),z]$ and marking one prime with its logarithm.

For the second sum use Plancherel with
$$
       |\widehat F_a(t)|^2=|t|^{-4}\prod_{p\mid a}|1-p^{it}|^2.
$$
Indeed the second derivative of $F_a$ is a signed sum of point masses. The Euler product required after opening the square is bounded by
$$
 \prod_{p\le z}\left(1+\frac{b_0 W(p)}{\sqrt2\,p}|1-p^{it}|^2\right)
     \ll_{b_0}(1+Z\min(1,|t|))^\lambda(\log(3+|t|))^{C}.             \tag{11}
$$
For $|t|\le1$ the prime number theorem with classical error and partial summation replace the prime cosine sum with the integral of $\cos(tv)/v$ from $\log2$ to $Z$ with bounded error. Splitting at $1/|t|$ bounds the cosine sum below by $\log\min(Z,1/|t|)-O(1)$. For $|t|>1$ start the PNT calculation at log height $C_2\log^4(3+|t|)$ for a sufficiently large absolute $C_2$. The omitted reciprocal mass is $O(1+\log\log(3+|t|))$, even if this height exceeds $Z$. The PNT remainder is bounded since $(1+|t|)$ times the tail integral of a polynomial times $\exp(-c\sqrt v)$ from this height is bounded. The remaining cosine integral is bounded too. This proves (11) since $W(p)=1+O(1/p)$ and $|1-p^{it}|^2=2-2\cos(t\log p)$.

For $|t|\le 1/Z$ mark a prime with log at most $Y$ and a **distinct** second prime with log at most $Z$, possible since $s\ge2$. Their summed factors are $\ll t^4Y^2Z^2$ by Mertens, and the remaining product is bounded. For $1/Z<|t|\le1/Y$ mark only the first, giving $\ll t^2Y^2(1+Z|t|)^\lambda$ (the log factor is bounded here). Subsequently use (11) alone. Integrating with $|t|^{-4}$ gives
$$
            \sum_a\frac{(b_0/\sqrt2)^{k(a)}W(a)}a\|F_a\|_2^2
                         \ll_{b_0} Z^\lambda Y^{3-\lambda}.
$$
In detail the first integral is $O(Y^2 Z)$, the second is $O(Z^\lambda Y^{3-\lambda})$ since $\lambda>1$, and the integral from $\max(1,1/Y)$ to infinity is $O(Z^\lambda)$ since the log factor is integrable against $t^{-4}$. The possible interval $[1/Y,1]$ is bounded using $\lambda<3$. These estimates apply also to bounded $Y\ge\log2$.

Combining the two Cauchy factors and dividing by $L Z$ gives $\ll (Z/L)(Y/Z)^\eta$. The dyadic sum proves (10) and its restricted version.

## 5. Summing all ranks

Choose $b_0>b$ so close that $\eta=3/2-\sqrt2\,b_0>\rho$. Work at fixed ranks and $R$ as in §1. Insert $b_0^{k(n)+k(r)}$ in (9). The small products cost a bounded factor by (10), once on each side. If $P^-(n)\le N^\sigma$ is required and $\sigma L\le Z$, take $Y_0=\sigma L$ there. If $\sigma L>Z$, use the unrestricted bound. In either case we can extract a factor $(\sigma R/\delta)^\rho$. The same applies to the other side.

For the selected large primes on the first side their harmonic sum, including the at most $2^m$ allocations, is at most
$$
           \frac1{m!}\left(2\sum_{z<p\le N}\frac{W(p)}p\right)^m
                   \le\frac{(C\log(2R))^m}{m!}
$$
since $L/Z=R/\delta$. As $h<(m+1)/\delta$, the extra $(C b_0)^h$ times this bound is at most $(2R)^{C'}$ by the exponential series, with an absolute but possibly very large exponent. The second side gives the same type of bound. Also $L^2/Z^2=(R/\delta)^2$ in converting (9) to the scale $U$. There are only polynomially many choices of the ranks and the counts $s,\tilde s$ per $R$. Finally restoring $b$ from $b_0$ gives a factor at most $(b/b_0)^R$, which sums against every fixed polynomial. This proves (1), including both least-prime variants.

## 6. The fixed cutoff with unit and squarefree restrictions

Put $\theta=1/2-L^{-1/2}$, $Q=N^\theta$ and $T=\log Q$. In this section all sums are still central unit pairs and both entries squarefree. Write $V$ for the prime indicator, $A_T$ for the fixed score and $\langle\cdot,\cdot\rangle$ for the pair sum. Then
$$
 \langle A_T,V\rangle=\frac{U}{3\theta}+O(U/L),\qquad
 \langle A_T,A_T\rangle=\frac{U}{3\theta^2}+O(U/L).                  \tag{12}
$$
We include details because the factor $\tau(N)$ in a direct CRT remainder need not be smaller than $\exp(\sqrt L)$.

For $D\le N^3$ with $2\mid D$ in the second formula, and $0\le w\le O(\log L)$, we have
$$
 \sum_{(v,D)=1}\frac{\mu(v)}v\left(1-\frac{\log v+w}{T}\right)_+
       =\frac{D}{T\phi(D)}+O_A(L^{-A}),
$$
$$
 \sum_{(v,D)=1}\frac{\mu(v)}{\phi(v)}\left(1-\frac{\log v+w}{T}\right)_+
       =\frac{\mathfrak S(D)}{T}+O_A(L^{-A}).                         \tag{13}
$$
The first formula holds also for odd $D$. To see both, repeat the correction convolution in [§2 of Theorem 20](BothComposite.md#2-cancellation-of-the-three-unrestricted-moments). For correcting indices up to $N^{.1}$ the remaining log cutoff is at least $.3L$. The sums of $\mu(v)/v$ and $\mu(v)\log v/v$ to that cutoff are $0$ and $-1$, respectively, up to arbitrary log accuracy by PNT and the simple zero of $1/\zeta(s)$ at 1. Thus only the slope $1/T$ contributes. Larger correcting indices are negligible by the same half-moment bound. The two correcting Euler products are precisely $D/\phi(D)$ and $\mathfrak S(D)$.

Expand each squarefree mask using the divisibility by $a^2$ with $a\le L^J$, at a cost smaller than any prescribed log power by choosing a sufficiently large fixed $J$, as in [§6.2 of Theorem 21](BothComposite.md#62-cancellation-with-external-divisors-and-squarefree-restrictions). For the mixed sum the prime needs no such expansion. The modulus $m=[a^2,d]$, $d\le Q$, is at most $Q L^{2J}$, within the full log-reserve range of maximal Bombieri–Vinogradov. Use partial summation for unweighted primes. Divisor multiplicities cost fixed log powers by Cauchy. When $(m,N)>1$ the only possible prime contribution is the central prime divisor of $N$, which costs $N^{o(1)}$ even after expansion. For $(m,N)=1$ split $d=u v$, $u\mid\operatorname{rad}(a)$, $(v,aN)=1$ on the squarefree support of $\mu(d)$. The main factor outside the prime integral is
$$
 \frac1{\phi(a^2)}\sum_{u\mid\operatorname{rad}(a)}\mu(u)
     \left(\frac{\mathfrak S(aN)}T+O_A(L^{-A})\right)
$$
by (13). The main term vanishes for $a>1$. For $a=1$ multiply by $\int_{N/3}^{2N/3}dt/\log t=N/(3L)+O(N/L^2)$. This proves the first part of (12).

For two scores open the squarefree masks and divisors, putting $m=[a^2,d]$, $m'=[a'^2,d']$. The original units permit discarding $(mm',N)>1$ and $(m,m')>1$ from the outset. For all remaining terms the density of the progression including the unit restriction is $\phi(N)/(Nmm')$. To justify summing it, truncate the unit expansion $\sum_{c\mid(n,N)}\mu(c)$ at $c\le\exp(\sqrt L)$. The harmonic tail is bounded by
$$
        e^{-\sqrt L/5}\prod_{p\mid N}(1+p^{-4/5})
             \le \exp(-\sqrt L/5+O(L^{1/5})).
$$
This controls the omitted main terms times fixed log powers. For the actual cutoff error, the exceptional set of $n$ divisible by some omitted $c$ has cardinality bounded by $N$ times that tail. The sum of absolute original divisor multiplicities per pair, including all divisors of $(n,N)$, is bounded by fixed powers of $\tau(n)\tau(r)$. Cauchy makes this error negligible too. The remaining CRT rounding errors sum to $O(e^{\sqrt L}Q^2 L^{2J})$, beating every fixed log power.

In the main term, fixing $m$ and $a'$ with $(a',mN)=1$, use the first formula in (13) with $D=a'mN$ after splitting $d'$ over the primes of $a'$. As for the mixed sum all $a'>1$ vanish to the required accuracy. For $a'=1$ this leaves the factor $mN/(T\phi(mN))$. Together with $\phi(N)/(Nm)$ this gives $1/(T\phi(m))$ since $(m,N)=1$. The same second formula of (13) as for the mixed sum eliminates $a>1$ and leaves $\mathfrak S(N)/T^2$. Multiplying by interval length $N/3$ proves (12).

## 7. Passing to the exact center

The fixed score is 1 on primes in $I$. Expanding $A_T-V$ on each side by (12) gives
$$
       \sum_{n,r\ \mathrm{composite}} A_T(n)A_T(r)
          =G(N)+\frac U3(\theta^{-2}-2\theta^{-1})+O(U/L)
          =G(N)+O(UL^{-1/2}).                                       \tag{14}
$$
For the passage to $A$ choose the admissible $b=1.02$, $\rho=.04$. In both products discard $R>.2\log L$ by (1), with error $O(UL^{-.2\log(1.02)})$. Discard a prime factor at most $N^{L^{-.05}}$ on either side at cost $O(UL^{-.002})$. There remain at most $O(U L^{.1})$ pairs by the two-root upper sieve at this sifting limit, without prescribing any other factors. On each, the change of one normalized positive-part kernel is uniformly $O(L^{-1/2})$ per divisor by the two choices of center. Thus the change of the product is $O(4^R L^{-1/2})$, and $.1+.2\log4-1/2<-.12$. These estimates and (14) give an error $O(UL^{-.002})$ at the moving centers. Odd composite ranks now disappear identically. A final application of (1) with the requested $b,\rho$ gives (2).

The double-semiprime contribution to (2) is positive, and the two orientations mixing two and four factors are nonpositive. Formula (2) does not imply that a prescribed $N$ has any double-semiprime pair, nor that the positive contributions dominate after summation.
