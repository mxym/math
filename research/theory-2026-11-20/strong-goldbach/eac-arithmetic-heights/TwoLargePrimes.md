# Prescribing one large divisor and finding a prime above the square root on the other side

Use $L=\log N$, $W=w^2$ the fixed nonzero symmetric central weight, and $M=\mathfrak S(N)N\int W/L^2$. Let $\gamma_E$ denote Euler's constant.

**Theorem 60.** Fix $1/2<\alpha$ and $1/2<u<v$ with
$$
                       8\alpha+5v<7,\qquad 9\alpha+2v<6 .             \tag{1}
$$
There exists $\theta>0$ depending only on the strict margins. For fixed sufficiently small $\eta>0$ put $s=\theta/\eta$. For a prescribed squarefree integer $N^\alpha\le d\le 2N^\alpha$ with $(d,N)=1$ use the sum
$$
 R_d=\sum_{\substack{da+qb=N,\ (da,N)=1\\
                N^u<q\le N^v,\ q\ {\rm prime}\\
                P^-(ab)>N^\eta,\ \mu^2(daqb)=1}} W(da/N)
$$
over positive integers $a,b$ and the indicated primes. At every sufficiently large even target, outside $O_{A,\eta}(N^\alpha L^{-A})$ exceptions for **any** fixed $A$,
$$
     R_d=\left(1+O(s^{-s/2})+o(1)\right)
                   \frac{e^{-2\gamma_E}}{\eta^2}\log(v/u)\,\frac M d
             \prod_{\substack{\ell\mid d,\ \ell\le N^\eta\\\ell\ {\rm prime}}}
                                    \frac{\ell-1}{\ell-2}.             \tag{2}
$$
The constant in the $O$ term can be taken independent of $\eta$. In particular (2) gives a positive lower bound for each fixed sufficiently small $\eta$. The last product is one on restricting $d$ to primes. One possible choice is $\alpha=.55$, $u=.501$, $v=.509$. Here **the prescribed divisor is larger than the prime we seek**.

For example take $1/2<l<h<7/13$. For every sufficiently large even $N$ the central unit pairs having squarefree product, all prime factors $>N^\eta$, and a prime factor in $(N^l,N^h]$ on **each** side, have total weight
$$
             \left(1+O(s^{-s/2})+o(1)\right)
             \frac{e^{-2\gamma_E}}{\eta^2}\log^2(h/l)\,M.             \tag{3}
$$
Here take $\theta$ uniform on the compact range of exponents, then $\eta$ sufficiently small. Each side has at most one prime above $\sqrt N$, so (3) counts pairs without multiplicity. In particular one can insist that both primes exceed $N^{.538}$.

Neither assertion requires parity saturation. These are prime **factors**. The remaining cofactors are large and may have several prime factors. The proof uses a version of the estimates behind [Theorem 58](AsymmetricMarks.md) that treats the prescribed divisor as the modulus even when it is the larger label.

## 1. A comparison with arbitrary short divisibility conditions

Choose $\theta>0$ sufficiently small that (1) holds with $\alpha,v$ replaced by $\alpha+2\theta,v+2\theta$ and these two numbers are below $.61$. We allow squarefree $ij\le N^\theta$ with $(ij,N)=1$. Define
$$
 R(d,i,j,q)=\sum_{\substack{di\mid n,\ jq\mid N-n\\ (n,N)=1}} W(n/N).
$$
If $(di,jq)>1$ or $(di\,jq,N)>1$, set the model $R^0=0$, otherwise use $R^0=\phi(N)\int W/(di\,jq)$. For every array $|\lambda_{d,i,j}|\le1$ we have
$$
 \sum_{d,i,j}\lambda_{d,i,j}
       \sum_{N^u<q\le N^v,\ q\ {\rm prime}}(R-R^0)(d,i,j,q)
                                     \ll N^{1-c}                      \tag{4}
$$
with some fixed $c>0$ and $d$ in the stated dyad. No roughness assumption on $d$ is needed. The proof gives a power saving on every dyadic prime interval, also with a sharp subinterval.

Use the unit expansion, Poisson formula and frequency separation of [Theorem 32, section 3](BeyondProduct.md#3-nonzero-frequencies) with modulus $Q_0=di\asymp Q$, second label $r=jq\asymp D$, $Z=N/g$. The terms $g\mid N$ above $N^\xi$ cost $O(N^{1-\xi+o(1)})$ by the divisor bound on both labels in the physical sum and the harmonic bound in the model. Write $A_0=\log_N Q$, $B_0=\log_N D$, $\nu=\log_N H$ for a positive or absolute negative frequency dyad of length comparable to $H$. For a sufficiently small fixed $\varepsilon>0$, $\xi=\varepsilon/10^4$, and large $N$,
$$
 \begin{split}
       &A_0,B_0>1/2,\qquad
          8A_0+5B_0<7-\varepsilon,\quad 9A_0+2B_0<6-\varepsilon,\\
       &\nu\le A_0+B_0-1+5\xi .
 \end{split}                                                         \tag{5}
$$
The inequalities use the strict original lower bounds on the exponents. There is no small-modulus range in this proof. At fixed $Q_0$ the sum of $\lambda_{d,i,j}$ over $di=Q_0$ is a coefficient on $j$ of size at most $\tau(Q_0)$. The coprimality and product restrictions involving $i,j$ may be imposed before this step.

To keep track of the prime weight one can first use $\Lambda(q)$ and partial summation to remove $\log q$. Contributions from proper prime powers in the model cost $O(N^{1-u/2+o(1)})$ by reciprocal summation. On the physical side the number of $N-n$ divisible by some such prime power is $\ll N^{1-u/2+o(1)}$ by counting multiples. The label multiplicities are divisor bounded. For $\Lambda$ use the following version of the convolution decomposition, with $m_0=\mu{\bf1}_{[1,N^{.10}]}$, $\mathbf 1$ the constant function, and $\log$ the function $n\mapsto\log n$:
$$
       \Lambda(q)=\sum_{k=1}^{12}(-1)^{k-1}\binom{12}k
              (m_0^{*k}*\mathbf1^{*(k-1)}*\log)(q).
$$
This follows by convolving the identity (8) of Theorem 39 with $\log$, using $\mu*\log=\Lambda$. A long free factor with logarithmic coefficient is handled by partial summation. Cutoffs on $q$ and $jq$ split by truncated Perron at half-integer endpoints independently, at $N^{o(1)}$ cost. In a completion estimate keep the cutoffs as intervals on the long free variable at fixed other factors, so no large Perron frequency enters partial summation there.

## 2. Completion and reciprocal energy without ordering the labels

Take
$$
                z=2\nu+(A_0-B_0)_++\varepsilon/100 .
$$
Then
$$
    B_0>3z+.9\varepsilon,\qquad
    B_0> z+A_0/2+\nu+.4\varepsilon.                                 \tag{6}
$$
For $A_0\ge B_0$ the margins before allowing the frequency slack and $\varepsilon/100$ are $6-9A_0-2B_0$ and half that value. For $A_0<B_0$ they are $6-6A_0-5B_0$ and $3-3.5A_0-2B_0$. The former exceeds $\varepsilon$ by $A_0>1/2$ and (5), and the latter is at least $.2-.3A_0+.4\varepsilon$. Also $\nu<.1$ since $3A_0+5\nu<2-.99\varepsilon$. We may take $\varepsilon<.001$ and $\theta<.01$.

Include $j$ as a factor in the decomposition and use dyadic lengths. A single factor above $D/N^z$ up to fixed constants must be free by (6), since $B_0-z>2B_0/3>1/3$. The completion bound of [Theorem 39, section 3](ReciprocalEnergy.md#3-splitting-the-long-label-and-covering-all-exponents) then gives, relative to $D$ per modulus,
$$
                    \ll N^{o(1)}(H/Q+N^z Q^{1/2}H/D).
$$
Both terms save a power by (5) and (6). Otherwise (6) gives two groups of lengths $K\le J$ with $KJ\asymp D$ and exponents $x\le y$ each at least $z-o(1)$. Place the array coefficient in the group containing $j$. The averaged fourth-moment estimates of Theorem 39 apply with these modulus-dependent coefficients. Their proofs use no ordering between $Q,D$.

For $y\ge4\nu+\varepsilon/100$, use row (3) of (9) in that theorem. Its exponents are
$$
      4\nu-y,\quad 4\nu-A_0,\quad 2\nu+A_0-B_0-x,\quad 2\nu-2x.
$$
All are strictly negative with fixed margins by the choice of $z$, including the third when the prescribed label is larger. Otherwise take row (2). The first, second and fourth exponents save by $y\ge B_0/2+o(1)>3\nu+.4\varepsilon$, $A_0>4\nu+.09$ and $x\ge2\nu+\varepsilon/100-o(1)$. For the third use
$$
       3\nu+A_0-B_0-x
       \le 7\nu+A_0-2B_0+\varepsilon/100+o(1)
       \le 8A_0+5B_0-7+\varepsilon/100+35\xi+o(1)<-.9\varepsilon .
$$
Restoring $Z/(QD)$ and summing as in Theorem 39 proves (4). In particular the prime case required no use of a conjectural distribution estimate.

## 3. Sieving both remaining factors

Before imposing squarefreeness let the only restriction on $a,b$ be $P^-(ab)>N^\eta$. The sieve primes are $\ell\le N^\eta$ not dividing $N$, with density $2/\ell$ away from $d$. Indeed for a squarefree sieve divisor $k\mid ab$ distribute its primes between $i\mid a$ and $j\mid b$. This distribution is unique on unit pairs. Choose $\eta<\theta$. Since $q>N^u$ it cannot divide $i$, but a prime of $d$ cannot be assigned to $j$.

The following detail allows **all** squarefree $d$ in the theorem, even those with small prime factors. At $\ell\mid d$ use instead $g_d(\ell)=1/\ell$, and elsewhere $g_d(\ell)=2/\ell$. A prime dividing $d$ may still divide $a$, so the single allowed assignment is to $i$. Consequently the product for an arbitrary $d$ is
$$
 V_d=\prod_{\substack{\ell\le N^\eta\\\ell\nmid N}}(1-2/\ell)
      \prod_{\substack{\ell\le N^\eta\\\ell\mid d}}\frac{\ell-1}{\ell-2}. \tag{7}
$$
Here and below the indices $\ell$ are primes. This local factor is required when prescribing a composite divisor.

Use upper and lower beta sieves of dimension two at level $N^\theta$. The dimension bound follows from Mertens for $2/\ell$ off the prime 2, uniformly after any decrease in the densities. By the [fundamental lemma, Theorem 2.2](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/superscars-for-arithmetic-point-scatters-ii/3CCB969E058792C1803466AE0EF29136) with beta at least 9 and sufficiently large $s$, the two models have coefficients $V_d(1+O(s^{-s/2}))$ uniformly. Use (4) for each choice of sieve with the signs of the total discrepancies at individual $d$. This costs $O(N^{1-c})$ in summed absolute error. The model also has the factors
$$
                 \frac{\phi(N)}d\int W\ \sum_{N^u<q\le N^v,\ q\nmid dN}1/q .
$$
The reciprocal sum is $\log(v/u)+o(1)$ uniformly since at most a bounded number of these large primes divides $dN$. The unsieved product in the first part of (7), multiplied by $\phi(N)/N$, equals
$$
     (1+o(1))\frac{\mathfrak S(N)e^{-2\gamma_E}}{\eta^2 L^2}.
$$
This follows prime by prime from the singular series and Mertens, since there are at most $1/\eta$ omitted primes dividing $N$ above the threshold and the ordinary product tail at other primes converges absolutely.

Removing failures of squarefreeness now costs $O(N^{1-\eta+o(1)})$ in total. Indeed $d$ is squarefree, the two sides are coprime, and any repeated prime must exceed $N^\eta$. Count multiples of its square with divisor multiplicities. Conversion of the total power saving into the stated exception count follows by discarding the $d$ where the combined absolute errors exceed $M/(dL)$. Mertens on the prime choices $d$ and summation over $O(L)$ dyads now give (3). The estimates allow truncation of the first and last dyads since any subset of prescribed divisors is allowed in (4). $\square$
