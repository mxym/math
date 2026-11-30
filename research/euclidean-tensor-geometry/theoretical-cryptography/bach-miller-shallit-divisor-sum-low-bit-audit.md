# Exact divisor-sum values versus their low bits

[Bach–Miller–Shallit (1986), Theorems 1–2 and §4](https://www.cs.cmu.edu/~glmiller/Publications/Papers/BMS86.pdf) compare integer prime factorization with a **full exact** sum of divisors. The reverse result takes $N$ and the single exact value $\sigma_1(N)$; it is randomized polynomial time, not a deterministic routine starting from $N$ alone. This is a result about full prime factorization, not only about a prime/composite decision or a first proper divisor. The argument below audits the encoding in their generalized Theorem 6, then compares the exact integer interface with a family of low-bit outputs. It does not design or use a factor recovery procedure.

## 1. The explicit-output quantifier in Theorem 6

For $k\ge1$, put $\sigma_k(N)=\sum_{d\mid N}d^k$ and $b=\lfloor\log_2 N\rfloor+1$. Since $N^k\le\sigma_k(N)\le N^{k+1}$, the explicit binary output length is $\Theta(kb)$, uniformly for $N\ge2$ and positive $k$. In §5 the paper's polynomial comparison uses $k=(\log N)^{O(1)}$; fixed $k\ne0$ in particular has the required size. The statement is **not** a polynomial-time forward evaluation of explicit $\sigma_k(N)$ for arbitrary binary $k$ in the short input length $b+\operatorname{bitlength}(k)$, even if the factors are handed to the evaluator. The length alone rules out that interpretation, already for the fixed toy $N=3$.

The negative-index identity in the source is the exact rational identity $\sigma_{-k}(N)=\sigma_k(N)/N^k$. It does not make arbitrary binary $k$ short-output: for a prime $N$ the denominator is still precisely $N^k$ in lowest terms. Conversely, neither of these length observations is a hardness result for modular representations, arithmetic circuits, or a reverse problem whose supplied exact auxiliary value is itself long. The output specification matters.

## 2. A joint critical window for low bits

For integer $X\ge3$, let $U_X$ be uniform on the integers $[X,2X)$ and put $\ell=\log\log X$ (natural logs). For integers $n\ge1$ define $V_{\mathrm e}(n)=v_2(\sigma_k(n))$ using any positive even $k$, and $V_{\mathrm o}(n)=v_2(\sigma_k(n))$ using any positive odd $k$. The definitions are independent of the representative $k$. Then
$$
  \frac{1}{\sqrt\ell}
      \begin{pmatrix}
         V_{\mathrm e}(U_X)-\ell\\[1mm]
         V_{\mathrm o}(U_X)-2\ell
      \end{pmatrix}
        \xrightarrow{\rm law}
  (G_1,G_2)\sim\mathcal N\!\left(
                0,\begin{pmatrix}1&2\\2&6\end{pmatrix}\right),
 \tag{1}
$$
with the centered first and second moments also converging.

For example, the probability that **all** positive-index sums have zero output modulo $2^a$, for $a=\lfloor\ell+x\sqrt\ell\rfloor$, tends to $1-\Phi(x)$. Indeed it is the event $V_{\mathrm e}\ge a$, since $V_{\mathrm e}\le V_{\mathrm o}$. For odd indices alone and $a=\lfloor2\ell+y\sqrt\ell\rfloor$ the limit is $1-\Phi(y/\sqrt6)$. If the even and odd indices are read at these separate precisions, the joint zero event has limit
$$
                       \Pr(G_1\ge x,\ G_2\ge y),
 \tag{2}
$$
not the product of the two marginal limits. At $x=y=0$ it is $1/4+\arctan(\sqrt2)/(2\pi)$: take $G_1,Z$ independent standard normals and $G_2=2G_1+\sqrt2 Z$, then use the angle of the resulting sector in the rotationally symmetric $(G_1,Z)$-plane.

In particular the entire vector of any finite collection of positive-index low-bit values, even with its indices growing, is identically zero with probability tending to one at every fixed common bit count. This comparison can be made even with the original input retained: for any such deterministic finite list, the total variation between $(U_X,\text{low-bit vector})$ and $(U_X,0)$ equals the probability that the vector is not zero. The assertion applies to the specified uniform input law, not to all integers or to a restricted factorization promise. It is not a lower bound for an algorithm already given $n$.

### Local identities and prior scope

Write $e_p=v_p(n)$ and $h(p)=v_2(p+1)$ for odd primes $p$. The exact formulas are
$$
 \begin{split}
 V_{\mathrm e}(n)&=\sum_{p\ {\rm odd}}v_2(e_p+1),\\
 V_{\mathrm o}(n)&=V_{\mathrm e}(n)+
             \sum_{\substack{p\ {\rm odd}\\e_p\ {\rm odd}}}(h(p)-1).
 \end{split}                                                     \tag{3}
$$
These are known: see [Cheng–Zhang, arXiv:2603.11979, Corollaries 2.5–2.6 and Theorem 2.7](https://arxiv.org/pdf/2603.11979) and, for $k=1$, [Amdeberhan–Moll–Sharma–Villamizar, Theorem 3.2](https://doi.org/10.1016/j.jnt.2020.11.014). Briefly, the $p=2$ geometric sum is odd. At odd $p$, set $A=p^k$. For $e_p+1$ odd the sum is odd; for $e_p+1$ even its valuation is $v_2(A+1)+v_2(e_p+1)-1$ by the difference-of-powers valuation. Finally $v_2(p^k+1)=1$ for even $k$, and is $h(p)$ for odd $k$. Multiplicativity proves (3). Thus for just one bit there is already the familiar exact rule: the residue is one iff the odd part of $n$ is a square.

[Pollack, Lemmas 2 and 4](https://www.pollack-math.net/socodd.pdf), adapting [Luca–Pomerance, Corollary 1](https://math.dartmouth.edu/~carlp/Lehmer0.5.pdf) from the totient, supplies prior one-variable low-tail bounds for $v_2(\sigma_1)$. The calculation here concerns the two correlated central windows for divisor-power sums, not those one-variable lower-tail estimates. The fixed-prime moment argument below is of Erdős–Kac type; neither the local valuation formulas nor the general method is claimed new.

### Prime weights with uniform dyadic modulus

For $r=0,1,\ldots$ fixed the prime moment estimates needed below are
$$
 \sum_{\substack{p\le z\\p\ {\rm odd}}}\frac{h(p)^r}{p}
            =m_r\log\log z+C_r+o(1),\qquad
 m_0=1,\ m_1=2,\ m_2=6 .                                        \tag{4}
$$
To verify the uniformity behind this formula, for $q=2^j$, $j\ge1$, use
$$
  \sum_{\substack{p\le z\\p\equiv-1\bmod q}}\frac1p
          =\frac{\log\log z}{\varphi(q)}
                +O\!\left(\frac{\log(2q)}q\right),\qquad z\ge3 , \tag{5}
$$
with an absolute error constant. This is a special case and elementary continuation of the uniform [Norton lemma, as stated in Murty–Murty, Lemma 2.1](https://hrj.episciences.org/8343/pdf): the least eligible prime is $\ge q-1$, and if $q>z$ the only possible prime in the sum is $q-1$. For completeness, below $q^2$ bound the sum over all numbers $aq-1\ge2$ by $O(\log(2q)/q)$. Between $q^2$ and $e^q$, [Montgomery–Vaughan’s Brun–Titchmarsh bound](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) gives $\pi(t;q,-1)\ll t/(q\log t)$, so partial summation contributes another $O(\log(2q)/q)$. In this range $\log\log t\le\log q$. Beyond $e^q$, apply the unconditional [Siegel–Walfisz theorem](https://arxiv.org/abs/2108.10878v2) with $q\le\log t$. Partial summation contributes the stated main term from $e^q$ to $z$, and integrating its classical error over this range costs $O((1+\sqrt q)e^{-c\sqrt q})$, also $O(\log(2q)/q)$. For fixed $q$ the residual has a limit by absolute integrability of the tail error.

Now $h(p)\ge j$ is exactly $p\equiv-1\bmod 2^j$. For $r\ge1$, summing (5) with the weight $j^r-(j-1)^r$ has a summable error envelope. Dominated convergence gives (4), with
$$
                  m_r=\sum_{j\ge1}
                      (j^r-(j-1)^r)\,2^{1-j}.
$$
In particular the first two numerical coefficients are $2$ and $6$. For $r=0$ just use the odd prime progression at $q=2$. This calculation uses actual prime counts only in this averaged theorem; it makes no assertion about the prime divisors of selected individual inputs.

### Transfer from independent prime indicators

For a positive integer $d$, the exact divisibility probability on $[X,2X)$ differs from $1/d$ by at most $1/X$. It is zero for $d>2X-1$, and in all cases is at most $3/d$. These two bounds have different uses.

First replace the exact pair in (3) by the strongly additive pair
$$
        \sum_{\substack{p\le2X\\p\ {\rm odd}}}(1,h(p))\,
                     \mathbf 1_{\{p\mid U_X\}} .
$$
The error in each coordinate has bounded second moment, uniformly in $X$. At a prime it vanishes unless $p^2\mid U_X$. In absolute value it is bounded by a constant times
$$
     D_p=(1+h(p))\mathbf1_{\{p^2\mid U_X\}}
              +\sum_{s\ge3}\mathbf1_{\{p^s\mid U_X\}},
$$
since $v_2(e_p+1)\le e_p$. Using $3/d$ for each intersection,
$$
 \mathbb E D_p^2\ll (1+h(p))^2/p^2,\qquad
 \mathbb E D_pD_q\ll
      \frac{1+h(p)}{p^2}\frac{1+h(q)}{q^2}\quad(p\ne q).
$$
For the diagonal the indicator product uses the maximum of two powers; for the off-diagonal it uses their product. Both sums converge since $h(p)\ll\log p$.

Let $Y=X^{1/\ell^2}$. Discard the primes $p>Y$. From (4), the reciprocal sums of $1,h(p),h(p)^2$ over $Y<p\le2X$ are all $O(1+\log\ell)$. Applying $3/d$ to the square of the discarded sum bounds its second moment by $O((1+\log\ell)^2)$: the diagonals use the second reciprocal moment and the off-diagonals the square of the first. Both earlier errors are therefore $o(\sqrt\ell)$ in $L^2$.

For $p\le Y$, replace the divisibility indicators by independent Bernoulli variables $B_p$ of mean $1/p$. For any fixed linear combination of the coordinates write its prime weights as $w_p=A+B h(p)$. In the centered sum, each fixed $j$-th moment differs from its independent-model counterpart by
$$
                  O_{A,B,j}\!\left(Y^j(\log X)^j/X\right)=o(1),
$$
even before normalizing. Indeed, for every selected $j$-tuple of primes, expand the centered indicator product into at most $2^j$ divisibility events. Repetitions reduce to the set of distinct primes in each event, whose probability has discrepancy at most $1/X$ by the floor formula. The products of weights cost at most $O_{A,B,j}((\log X)^j)$. All tuple counts and constants are for fixed $j$.

In the independent model, a centered Bernoulli variable of mean $1/p$ has each fixed cumulant of order $j\ge2$ bounded by $O_j(1/p)$. Thus (4) shows that the cumulants of order $j\ge3$ of the normalized sum tend to zero. The variance of the normalized linear combination tends to $A^2+4AB+6B^2$; contributions from $1/p^2$ in the variance sum are bounded. The mean vector from the uncentered independent sums is $(\ell,2\ell)+O(1+\log\ell)$ by (4). Therefore all fixed normalized moments of the truncated linear combinations converge to those of the specified centered normal. The normal law is moment-determinate. Applying the linear-combination criterion gives joint convergence; the previous $L^2$ remainders transfer it and the first two moments to the exact pair. This proves (1). Continuity of the Gaussian marginal and joint probabilities justifies the integer cutoffs in (2).

## Checks and scope

Fixed synthetic arithmetic checked 7,680 explicit divisor-power sums and 11,520 simultaneous low-bit conditions using declared small prime-power products, together with 84 dyadic residue moment identities and 640 exact CRT floor-probability controls on toy intervals. No external integer or real system was used. The note preserves the exact-output premise of the original reduction; it gives no replacement for that premise and no conclusion about the cost of ordinary factorization.
