# The parity of short quotients of prime complements

Write $L=\log N$, $P=\exp(L^\alpha)$, $K=N/Q$. Assume the inputs specified in [Proposition 75](ShortCofactors.md), in particular the fixed zero-free half-plane for Dirichlet $L$-functions and the analytic estimates of [K](https://doi.org/10.5281/zenodo.24915629) and [R](https://doi.org/10.5281/zenodo.24891561) used there. We study the distribution on the **quotient** $\kappa=(N-p)/q$ with all prime powers of $q$ removed only to their specified multiplicity. In particular $q$ need not be squarefree and $\kappa$ may have a common factor with $q$.

For comparison [Wren Aquila, Theorem A and Corollary 1](https://hexagonmath.org/2612.00985v2) give estimates for the sign on $N-p$, including a subset bound with small auxiliary progressions for squarefree moduli through $N^{1-\delta}$, and an odd proportion on rough squarefree complements. Here the shortest quotient ranges have subpower length. We allow a roughness restriction in each progression. We do not include an auxiliary progression or assert a uniform power saving on every subset of moduli.

**Proposition 79.** Fix $0<\alpha<1$, $0\le\nu<\alpha/2$, $0<\epsilon<\alpha/2-\nu$ and $A,B>0$. Put $Y=\exp(L^\nu)$ if $\nu>0$ and $Y=1$ if $\nu=0$. Write $\lambda(n)=(-1)^{\Omega(n)}$ with multiplicity. For every sufficiently large even $N$ and
$$
                    1/2\le Q\le N/P
$$
all but $O(Q L^{-A})$ of the $q\in(Q,2Q]$ coprime to $N$ satisfy the following estimates simultaneously on every interval $I\subset[0,N]$ of length at least $N/L^B$. Write
$$
 T_q(F)=\sum_{\substack{p\in I,\ p\ {\rm prime}\\p=N-q\kappa,\ \kappa\ge1\\
                              P^-(\kappa)>Y}}\log p\, F(\kappa),\qquad
 V_q=\prod_{\substack{\ell\le Y\\\ell\mid q}}(1-1/\ell)
     \prod_{\substack{\ell\le Y\\\ell\nmid qN}}(1-1/(\ell-1))
$$
with prime products and $P^-(1)=\infty$. Then
$$
\begin{aligned}
 T_q(1)&=\frac{|I|}{\phi(q)}(V_q+O(L^{-\alpha/2+\epsilon})),\\
 T_q(F)&\ll \frac{|I|}{\phi(q)} L^{-\alpha/2+\epsilon}
         \qquad (F(\kappa)=\lambda(\kappa),\ \mu(\kappa),\ \mu(q\kappa)).
\end{aligned}                                                       \tag{1}
$$
In particular the proportion with odd $\Omega(\kappa)$ is $1/2+O(L^{\nu-\alpha/2+\epsilon})$, with or without restricting to squarefree $\kappa$, also in the unweighted count. If $\nu>0$ and $q$ is squarefree, the analogous assertion holds for odd $\Omega(N-p)$ on the subset with $N-p$ squarefree.

## 1. Mark placement and the unsigned count

Put $\theta=\alpha/2-\epsilon/2$, $z=\exp(L^{3\alpha/4})$. In the bands of Proposition 75, part 3, start at
$$
       b=\max(B_0\log L,\log Y),\qquad J=\lfloor\log_2(L^\theta/b)\rfloor .
$$
The lower mark logarithms are $2^{j-1}b$, $1\le j\le J$, with primes dividing $N$ omitted. Call a quotient typical when it hits at least $3k$ bands, and write $u_q$ for the probability of failure in the independent model of R, (2.3)–(2.4). All marks exceed $Y$. Uniformly in $q$,
$$
 V_q\gg L^{-\nu},\qquad V_q\le L^{-\nu+o(1)},\qquad
           u_q\ll L^{-\theta+\nu+o(1)}.                            \tag{2}
$$
For the first two estimates compare with the Mertens product. The factor at 2 is harmless since $N$ is even. The product of $1-1/(\ell-1)^2$ over odd primes is positive, and $\prod_{\ell\mid N}(1-1/\ell)^{-1}\ll\log L$. For the last estimate use $2^{-J}(2J)^{3k}$ as in Proposition 75.

Work first on the trimmed range $[NL^{-C},N-NL^{-C}]$ with $C>B+6$ fixed. For any prescribed $D$, with $k,B_0$ chosen sufficiently large, the sum over $q$ of the absolute errors in the **typical** unsigned formula with main term $|I|V_q(1-u_q)/\phi(q)$ is $O(NL^{-D})$. Indeed the proof of (6) of Proposition 75 uses only $K\ge P$ in this step. In the Type II expansion, after writing $\kappa=a j$ with all marked primes of $a$ above $Y$, insert $1_{P^-(j)>Y}$ in the cofactor coefficient. In the Type I sieve of R, Lemma 3.3 add the excluded class $0$ for $\kappa$ at primes up to $Y$. The prime variable $v=N-q\kappa$ is already required to have no factor up to $z$. For $\ell\mid N$ the added class is already excluded. For $\ell\mid q$ there was no exclusion and for $\ell\nmid qN$ the old exclusion was a distinct class. The relative product is exactly $V_q$ and no mark is affected. The dimension is still at most two. The evaluation of the Vaughan coefficients is unchanged.

## 2. Cancellation on the typical part

For each sign in (1) we claim the typical sum is $O(NL^{-D})$ in the same absolute sum over $q$. In the rough Vaughan identity on $v$ take both cutoffs of size $P^\delta$ at a power of two, with $0<\delta<(1-\beta_2)/10$, $\beta_2\in(1/2,1)$ as in K, Lemma B.2. The transfer in Proposition 75, parts 1–2 applies verbatim with the lower length $P^{\delta/2}$ in (5) and $P^{\delta/3}$ in (2). In fact all comparisons against $\log m_*/\log L$ and $\log M_1$ there used a strict gap in the exponents of $L$. Fixed positive multiples of $L^\alpha$ suffice.

For Type II take arbitrary phases $\xi_q$ and extract the $k$ marked primes by the first-hit rule of Proposition 75. Write $y=(N-v)/a$. For $F=\lambda,\mu$ the new coefficient is
$$
  (-1)^k\sum_{\substack{qj=y\\q\sim Q,\ (q,N)=1}}
                \xi_q\,g_{\rm pattern}(j) 1_{P^-(j)>Y} F(j).
$$
For $\mu(q\kappa)$ replace $F(j)$ by $\mu(qj)$. The formula holds away from a square of a mark dividing $N-v$, including squares split between $q$ and $\kappa$. The square error and the cost of truncating the coefficient bounded by $\tau(y)$ are covered by the same divisor moments as in Proposition 75. Applying its (5) proves the claim on this part.

For Type I there is a short-length issue with the principal character of modulus $Nq$. We explain how to avoid it. The rough divisor $h\mid v$ has $h\ll P^{2\delta}$, $(h,Nq)=1$, with coefficients bounded by $O(L\tau(h))$, and a possible logarithm $\log(v/h)$ removed by partial summation. For $\mu(q\kappa)$ take out $\mu(q)$ and impose $(\kappa,q)=1$ on the remaining $\mu(\kappa)$. The unit condition $(v,N)=1$ is $(\kappa,N)=1$. Keep only the exclusions on $\kappa$ from these unit conditions at primes up to $z$. For each $q$ the cost in number of input pairs before weights is $O(K L/z)$ since each removed prime divides $\kappa$. Summed over $q$, the weighted cost saves every fixed power of $L$ by Cauchy and fixed divisor moments on $v$ and $N-v$. Keep the restriction $(h,Nq)=1$.

Expand typicality by R, (3.5). Combine all forbidden divisors of $\kappa$ up to $z$ into one prime set for each term, including the roughness through $Y$. The roughness on $v$ need only exclude primes $\ell\le z$ with $\ell\nmid N$ because the others are already handled on $\kappa$. Use the Bonferroni truncation of [Proposition 76, part 2](TwoExceptionalFactors.md#type-i) on the two exclusions with $m=\lceil C_1\log L\rceil$ for sufficiently large $C_1$. This remains valid with the sets depending on $q$. The discarded elementary symmetric sum on $\kappa$ is majorized by the one on $N-v$ using all primes through $z$, and each $v$ occurs for at most $\tau(N-v)$ choices of $q$. The companion majorant is on $v$. Hence the same factorial estimate and divisor moments suffice.

For a retained pair $u\mid\kappa$, $b'\mid v$ we have $u,b'\le z^m=P^{o(1)}$, and $t=[h,b']$ satisfies $(t,N)=1$. With $\kappa=u j$, the congruence is impossible unless $(qu,t)=1$, in which case $j$ is in a single unit class modulo $t$. Factor out $\lambda(u)$ for Liouville. For Möbius factor out $\mu(u)$ and attach the principal character of modulus $u$ to the character on $j$. The character expansion of a unit class has total absolute coefficient one. All resulting moduli $r$ are at most $P^{2\delta+o(1)}$. By K, Lemma B.2, the sums on any interval in $1\le j\le K$ are
$$
                 \ll_{\eta}4^{\omega(r)}K^{\beta_2}(rK)^\eta .
$$
For $\lambda$ this follows by summing $\lambda(j)=\sum_{s^2\mid j}\mu(j/s^2)$ and using $2\beta_2>1$. We have $4^{\omega(r)}=P^{o(1)}$. Summing over $u,b',h$ and including the coefficients, the bound per $q$ for the retained terms is
$$
          \ll P^{2\delta(1+\eta)+o(1)} K^{\beta_2+\eta}
               \ll KP^{-c}
$$
for some $c>0$ and sufficiently small fixed $\eta>0$. The higher powers cost $O(N^{1/2+o(1)})$ in total, as each source occurs at most $\tau(N-v)$ times. This proves the typical signed estimate.

## 3. The missing bands

For $Q\ge\sqrt N$ repeat the moment bound (8)–(10) of Proposition 75. In (8) count only the exceptional integers with least prime factor above $Y$. The Mertens factor $\ll L^{-\nu}$ multiplies $2^{-J}(2J)^{3k}$ from the missed bands. Thus the resulting bound on length $V$ is still $V L^{-\theta+o(1)}$. Nothing else in the moment argument changes, and the absolute values of the signs are at most one.

If $Q<\sqrt N$, then $K>\sqrt N$. For $|I|=\rho N\ge N/(2L^B)$, sieve the interval in $\kappa$ of length $\rho N/q$ directly. At primes through $N^{c_0}$, for small fixed $c_0>0$, exclude the root of $N-q\kappa$ when $\ell\nmid q$. At primes through $Y$ and in the missed bands also exclude zero, allowing coincidences. This is an upper sieve of dimension at most two, with level $N^{1/4}$, total remainder $\ll N^{1/4}L^{O(1)}$ per choice of permitted bands, and the source prime in the trimmed range is above all sieving primes. The product from the first exclusion is $\ll L^{-1}q/\phi(q)$. The new factors are $V_q$ and the missed-band product of part 1. Summing over the permitted sets of fewer than $3k$ bands and inserting the weight $\log p$ gives
$$
                         \ll |I| L^{-\theta+o(1)}/\phi(q)
$$
for every such $q$. This argument includes $q=1$.

Apply the grid and Markov argument of Proposition 75, part 5, increasing $D$ and the moment order in terms of $A,B,C,\epsilon$. This proves (1) by (2). Trimming and rounding cost $O((KL^{-C}+1)L)$ even for the signed sums.

## 4. Squarefreeness and the proportions

For $\nu>0$, the number of possible $\kappa$ divisible by a square of a prime above $Y$ or sharing such a prime with $q$ is $O(K(1+L)/Y)$ before any primality condition. For $\nu=0$, use
$$
   1_{\kappa\ {\rm squarefree}}=\sum_{d^2\mid\kappa}\mu(d)
$$
in the unsigned formula. Terms with $d>L^{C_2}$ cost $O(KL^{1-C_2})$ for $C_2>B+5$. In the trimmed range $d$ sharing a prime with $N$ forces the source prime to be $\le d$ and does not contribute. For each smaller $d$ coprime to $N$ apply (1) without roughness to the dyad of $qd^2$. This is legitimate with $P$ replaced by $P^{1/2}$ in the length hypothesis, since all steps above allow a fixed positive factor in $\log P$. Use exceptional exponent $A+3C_2+3$ and take a union over $d$. After trimming at the end the resulting unsigned squarefree density in units of $|I|/\phi(q)$ is
$$
 \prod_{\ell\nmid N}\left(1-\frac{\phi(q)}{\phi(q\ell^2)}\right)
                            +O(L^{-\alpha/2+\epsilon}).
$$
Indeed the ratio for $d^2$ is multiplicative in $d$, bounded by $1/(d\phi(d))$, and its tail is $O(L^{-C_2+o(1)})$. The product is bounded below by a positive absolute constant. Thus (1) gives the claimed squarefree proportion using $\mu$, and gives the unrestricted one using $\lambda$. In passing to counts the trimmed logarithms are $L+O_C(\log L)$, and the omitted ends have $O(KL^{-C}+1)$ terms. This proves the assertions. $\square$

The parity split does not separate the event $\Omega(\kappa)=1$ from the other odd values. In particular, at $q=1$ the allowed error on the signed sum exceeds the expected mass of prime complements.
