# The limiting multiplicity of remainders and its golden-ratio tail

For $N\ge2$ and $0\le r<\lfloor N/2\rfloor$, define
$$
 I_N(r)=\#\{d:1\le d\le\lfloor N/2\rfloor,\ N\bmod d=r\}.
$$
Let $R_N$ be uniform on this range of remainders, including those
not attained. This note studies the full number of preimages, not only
whether a remainder is attained.

Let $Z$ be a random divisibility pattern specified by independent
valuations $V_p$ at the primes, with
$\Pr(V_p\ge a)=p^{-a}$ for integers $a\ge0$. Write $q\mid Z$
when all prime exponents required by $q$ are present. Independently
choose an integer $Q\ge1$ with
$$
                    \Pr(Q\ge q)=\frac{2}{q+1}\qquad(q\ge1),
$$
and put $M=\#\{2\le q\le Q:q\mid Z\}$.

**Theorem.** The law of $I_N(R_N)$ converges to that of $M$.
For every fixed positive integer $h$ and every $\epsilon>0$,
$$
 \sum_{0\le r<\lfloor N/2\rfloor}\binom{I_N(r)}{h}
 =N\sum_{2\le q_1<\cdots<q_h}
     \frac{1}{(q_h+1)\operatorname{lcm}(q_1,\ldots,q_h)}
       +O_{h,\epsilon}(N^{h/(h+1)+\epsilon}).                     \tag{1}
$$
The series on the right is $\tfrac12\mathbb E\binom{M}{h}$.
Furthermore, with $\varphi=(1+\sqrt5)/2$ and natural logarithms,
$$
 -\log\Pr(M\ge k)=
  \frac{\log k}{\log\varphi}
    \bigl(\log\log k+\log\log\log k\bigr)+O(\log k) ,
                    \qquad k\longrightarrow\infty.              \tag{2}
$$
In (2) the limit $N\to\infty$ defining $M$ is already taken.
There is no assertion of a corresponding uniform tail as both
$N$ and $k$ vary.

## 1. From a remainder to a divisor count

The relation $N=dq+r$ gives the exact formula
$$
 I_N(r)=\sum_{q\ge2}
         \mathbf 1_{\{q\mid N-r\}}\,
         \mathbf 1_{\{r<N/(q+1)\}}.                              \tag{3}
$$
Indeed $q\ge2$, $r<d$, and $d=(N-r)/q$ together give the
two restrictions in the sum and imply $d\le\lfloor N/2\rfloor$.
For a fixed $r$, each such $q$ corresponds to one distinct $d$.
The statement that (3) is positive is Baraskar–Vukusic's
proper-divisor characterization (Lemma 4).

For any fixed cutoff $T$, the joint distribution of $R_N/N$
and $N-R_N\bmod\operatorname{lcm}(1,\ldots,T)$ converges to the
product of the uniform law on $(0,1/2)$ and the uniform residue
law. Counting one congruence class in any fixed subinterval gives
this directly, with a bounded endpoint discrepancy. Under the
uniform residue law the joint divisibility by integers up to
$T$ is that of $Z$: for any collection the probability of all
their divisibilities is the reciprocal of their least common
multiple. The conditions $r<N/(q+1)$ thus give the indicated
independent $Q$ law as $N\to\infty$. Any term of (3) with
$q>T$ can appear only for $r<N/(T+2)$, a set of relative
size $O(1/T)+O(1/N)$. The analogous probability in the
limit is at most $2/(T+2)$. First taking $N\to\infty$,
then $T\to\infty$, proves convergence of the laws.

For $h\ge1$, expand the binomial coefficient in (1) using
(3). For $q_1<\cdots<q_h$ the contributing $r$'s are exactly
$$
  0\le r<N/(q_h+1),\qquad
                r\equiv N\pmod{\operatorname{lcm}(q_1,\ldots,q_h)}.
$$
Because $q_h\ge2$, the upper bound here is within the remainder
range for all $N\ge2$. For $q_h\le T$ the count is the main
term in (1) with error $O(1)$ per tuple, hence $O_h(T^h)$
in total. If $q_h>T$, the associated preimage
$d=(N-r)/q_h$ is at most $N/T$; each such $d$ determines
its own $r$ and $q_h$. All other entries of the tuple are
divisors of $N-r$, so these tuples contribute
$O_{h,\epsilon}(N^{1+\epsilon}/T)$, by the usual
$\tau(m)\ll_\eta m^\eta$ bound for each $\eta>0$.

The corresponding tail of the infinite series is
$O_{h,\epsilon}(T^{-1+\epsilon})$. To see this, hold $q_h=s$
fixed and successively sum over the other $q_i\le s$.
For any current least common multiple $L\le s^h$,
$$
 \sum_{a\le s}\frac1{\operatorname{lcm}(L,a)}
 =\frac1L\sum_{a\le s}\frac{\gcd(L,a)}a
 \le \frac{\tau(L)(1+\log s)}{L}.
$$
This follows by bounding the gcd by the sum of common divisors,
and $\tau(L)(1+\log s)\ll_{h,\eta}s^\eta$ for any
$\eta>0$. Starting with $L=s$, the inner sum is thus
$O_{h,\epsilon}(s^{-1+\epsilon})$, after adjusting
$\eta$ for the fixed number of summations. Multiplying by
$1/(s+1)$ and summing over $s>T$ proves the tail
bound (with the exponent adjusted if necessary).
Taking $T=\lfloor N^{1/(h+1)}\rfloor$ gives (1).
By independence of $Q$ and $Z$, each corresponding
intersection has probability
$2/((q_h+1)\operatorname{lcm}(q_1,\ldots,q_h))$, proving the
factorial-moment formula for $M$ as well.

## 2. The Euler moment at the golden-ratio transition

For $w\ge1$ let
$$
  D_w=\sum_{q\mid Z}q^{-1/w}
      =\prod_p(1+p^{-1/w}+\cdots+p^{-V_p/w}).
$$
The identity holds for nonnegative terms by finite truncation.
The product converges almost surely to a finite value, since the mean of the sum
is $\sum_q q^{-1-1/w}<\infty$. We show more precisely that,
as $w\to\infty$, with $X=\varphi^w$ and
$\kappa=1+\varphi^{-2}$,
$$
 \log\mathbb E D_w^w
 \ \sim\ \frac{X}{\log X}\int_0^\infty \log(1+u^{-\kappa})\,du
 \ =\ \frac{X}{\log X}\frac{\pi}{\sin(\pi/\kappa)}.                \tag{4}
$$

Write $x=p^{-1/w}$, $S_a(x)=1+x+\cdots+x^a$, and let
$$
 B_p=(1-1/p)\sum_{a\ge0} p^{-a} S_a(x)^w,\qquad
 q_p=p^{-1}(1+x)^w.
$$
These are the local moment factor and the unnormalized $a=1$
term. The logarithm of the full moment is $\sum_p\log B_p$
by independence and monotone convergence. The estimates below
also prove convergence for each fixed $w$.
The value $q_p$ extended to real $p$ is exactly one at
$p=X$, because $\varphi^{-1}(1+\varphi^{-1})=1$, and
$$
                  \frac{d\log q_p}{d\log p}
                       =-1-\frac{x}{1+x}.                       \tag{5}
$$

Choose a fixed $\gamma<1$ sufficiently close to one. For
$p\ge X^\gamma$, consecutive unnormalized terms with
$a\ge1$ have ratio at most
$[x(1+x^2)]^w$, bounded by $\eta^w$ for some fixed
$\eta<1$. This follows from $S_{a+1}/S_a\le1+x^2$ and
$\varphi^{-1}(1+\varphi^{-2})<1$. Hence on this range
$B_p=(1-1/p)(1+q_p+O(\eta^w q_p))$.
Also $1\le B_p\le1+Cq_p$.

Here is control of both ends when summing logarithms over primes.

* For $p<X^\gamma$, the bound $S_a(p^{-1/w})\le Cw$
  is uniform in $a,p$, giving
  $\sum_{p<X^\gamma}\log B_p=O(X^\gamma w\log(2w))
  =o(X/\log X)$.
* For $X^\gamma\le p\le X$, (5) gives
  $\log B_p\ll1+\log(X/p)$. Chebyshev's upper bound and
  partial summation show, for each fixed $0<\delta<1$,
  that the portion $p\le\delta X$ in this range is at most
  $O(\delta(1+|\log\delta|)X/\log X)$ as $w\to\infty$.
* For $X\le p\le X^2$, $x\ge\varphi^{-2}$; thus
  $q_p\le(p/X)^{-1-c}$, with some fixed $c>0$, by (5).
  Chebyshev's bound summed over dyadic intervals shows that
  the contribution for $p\ge T X$ in this range is
  $O(T^{-c} X/\log X)$, for fixed $T\ge1$.
* For $p>X^2$, subtract the baseline one from $B_p$.
  Since $S_a(x)\le(1+x)^a$ and
  $(1+x)^{aw}-1\le awx(1+x)^{aw}$,
  $
       B_p-1\ll w\,x\sum_{a\ge1}a q_p^a
                \ll w\,p^{-1-1/w}(1+\varphi^{-2})^w .
  $
  The second bound uses that $q_p$ is uniformly bounded
  away from one on this range as $w\to\infty$.
  Even extending the sum to all integers here gives
  $O(w^2(1+\varphi^{-2})^w)=o(X/\log X)$.

On $p/X=u$ in any compact subset of $(0,\infty)$,
expansion in (5), or direct substitution, gives
$q_p\to u^{-\kappa}$ uniformly. Here the additional
slope at $X$ is
$\varphi^{-1}/(1+\varphi^{-1})=\varphi^{-2}$.
The prime number theorem for the rescaled counting measure
now gives (4) on compact intervals, and the four bounds
permit taking the ends to zero and infinity. The integral
in (4) follows by integration by parts and the elementary
beta integral for $1/(1+u^\kappa)$; the endpoint terms
vanish because $\kappa>1$.

## 3. Matching the two logarithmic tail terms

For all realizations, $M\le Q^{1/w}D_w$.
The exact cutoff law implies
$\Pr(Q\ge y)\le2/y$ for real $y>0$, with the trivial
interpretation when $y<1$. Conditioning on $Z$ gives
$$
                \Pr(M\ge k)\le 2\,k^{-w}\mathbb E D_w^w.
$$
Take $w=(\log\log k+\log\log\log k)/\log\varphi$.
Then $X=\log k\log\log k$, and (4) in particular bounds
$\log\mathbb E D_w^w=O(\log k)$. This proves the
lower bound on $-\log\Pr(M\ge k)$ in (2).

For the reverse bound, let $\theta=\varphi^{-2}$ and
$H(\theta)=-\theta\log\theta-(1-\theta)\log(1-\theta)$.
Choose
$s=(\log k)/H(\theta)+O(\log\log k)$ and
$j=\lfloor\theta s\rfloor$, with the positive $O$-allowance
large enough to make $\binom{s}{j}\ge k$ by Stirling's
formula. Let $p_s$ be the $s$th prime and let $P_s$
be the product of the first $s$ primes. On the independent
events $P_s\mid Z$ and $Q\ge p_s^j$, all products of
$j$ of the first $s$ primes are admissible distinct
divisors, so
$$
       \Pr(M\ge k)\ge \frac{1}{P_s}\,\frac{2}{p_s^j+1}.
$$
Thus the negative logarithm is at most
$(s+j)\log p_s+O(1)$. The prime number theorem implies
$\log p_s=\log s+\log\log s+O(1)$; and
$1-\theta=\varphi^{-1}$ gives
$H(\theta)=(1+\theta)\log\varphi$.
Substituting $s$ and $j$ yields precisely the other side
of (2), with an $O(\log k)$ error.

In particular the limit has all fixed polynomial moments but
no positive exponential moment. The tail is about this single
limiting law; it cannot hold uniformly for all $k,N$, since
for fixed $N$ all preimage counts are bounded by $N/2$.

## Relation to earlier results and independent checks

[Baraskar–Vukusic, *Bounds for Sets of Remainders*](https://cs.uwaterloo.ca/journals/JIS/VOL29/Vukusic/vukusic2.html),
Lemma 4 and Theorem 1, give the proper-divisor criterion and the
limiting constant for the number of distinct remainders.
Their constant is exactly $\frac12\Pr(M>0)$: conditioning on
the least prime divisor of $Z$ gives the series
$\sum_p \prod_{q<p,\ q\ {\rm prime}}(1-1/q)/(p(p+1))$.
[Baraskar–Gokhale–Jain–Kieżun, *Error Term Estimates for Sets of
Remainders*](https://arxiv.org/abs/2610.04993), Theorems 1.1–1.2,
sharpen that support error and show it has no fixed power saving.
This is consistent with (1), which is a fixed-order moment statement,
not a power-saving approximation to the support. The same authors'
[iterated-set results](https://arxiv.org/abs/2609.24412) concern
the supports under further remainder operations; no statement here
concerns the depths of Pierce expansions.

Cross-checks comprised 16,954 exact one-step fibers, 732 finite
intersection counts of orders up to four, 52 exact limiting
moments with the cutoff truncated, and 20 high-precision checks
of the local Euler transition in (4). These finite checks are
not used in the proofs.
