# A signed reduction supported on two exceptional factors

Use $L=\log N$, $I=[N/3,2N/3]$, and define
$$
 G=\sum_{\substack{p\in I,\ p,N-p\ {\rm prime}}}\log p\log(N-p),
 \qquad S=2\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
                   \prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2}
$$
for even $N$. Products indexed by $\ell$ are over primes. Put
$$
 \Delta_d=\sum_{\substack{p\in I,\ p\equiv N\bmod d\\p\ {\rm prime}}}
                  \log p\log\frac{N-p}{d}
              -\frac1{\phi(d)}\int_I\log\frac{N-t}{d}\,dt .
$$

**Proposition 76.** Assume the zero-free half-plane and the fixed positive length exponent estimates used in [K, Corollary 2.8 and Appendix B](https://doi.org/10.5281/zenodo.24915629). In this proposition we do not require the transfer to shorter bilinear variables in Proposition 75. Fix
$$
                0<a<\theta<1/2,\qquad 0<\epsilon<\theta-a .
$$
Use the bands and exceptional set $\mathcal E$ of [Proposition 75, part 3](ShortCofactors.md#3-the-typical-quotients) with this $\theta$, sufficiently large fixed $k,B_0$. An integer in $\mathcal E$ hits fewer than $3k$ of the bands. Let $D_0=N^{1/2}\exp(-\sqrt L)$ and $D_1=N\exp(-L^a)$. Define
$$
 \begin{split}
 R_1&=\sum_{\substack{D_0<d\le D_1\\d\in\mathcal E,\ (d,N)=1}}
                                            \mu(d)\Delta_d,\\
 R_2&=\sum_{\substack{D_0<d\le D_1,\ \kappa\ge2\\
             d,\kappa\in\mathcal E,\ (d\kappa,N)=1\\
             p=N-d\kappa\in I,\ p\ {\rm prime}}}
                              \mu(d)\log\kappa\log p .
 \end{split}
$$
Then, uniformly for large $N$,
$$
             G=S|I|+R_i+O(N L^{a-\theta+\epsilon})\quad(i=1,2).
                                                                    \tag{1}
$$
For every $Q\ge D_0/2$ the fraction of exceptional moduli in $(Q,2Q]$ is $O(L^{-\theta+o(1)})$. In the double sum the **other factor** is also exceptional. Both sums involve only composite complements $N-p$ in their actual prime terms, since for $d\le D_1$ and $p\in I$ the quotient is at least $\exp(L^a)/3$. No sum over other targets is required.

In particular, a lower bound $R_i\ge-(1-\delta)S|I|$ with any fixed $\delta>0$ would suffice for all sufficiently large targets. The allowance here is for a **signed** sum and the moduli required in $R_1$ may be restricted in advance. The dyadic error in Proposition 75 is insufficient to prove that bound. We establish (1) directly, without taking the proposed Goldbach reduction discussed in K, Remark 12.6, as a hypothesis.

## 1. Starting on the prime source

Write $\Lambda_*(v)=1_{v\ {\rm prime}}\log v$. We can impose $(v,N)=1$ on central primes at negligible cost, including in the divisor expansion, since $O(L)$ prime divisors are involved and $\tau(n)\ll N^{o(1)}$ on this range. The contribution of higher powers in replacing $\Lambda_*(N-p)$ by $\Lambda(N-p)$ is $O(\sqrt N L^3)$. Use the exact identity
$$
                \Lambda(n)=\sum_{d\kappa=n}\mu(d)\log\kappa .
$$
The part $d\le D_0$ gives $S|I|+O_A(NL^{-A})$ for any fixed $A$ by maximal prime Bombieri–Vinogradov, partial summation and the calculation below. For $(d,N)=1$ the derivative in $t$ of the weight is $-1/(N-t)$ on $I$ and its size is $O(L)$. For the evaluation of the main term the series
$$
       \sum_{(d,N)=1}\frac{\mu(d)}{\phi(d)d^s}
          =\prod_{\ell\nmid N}(1-\ell^{-s}/(\ell-1))
$$
has value zero and derivative $S$ at zero, by factoring off $1/\zeta(1+s)$. Both evaluations can be truncated at $D_0$ with arbitrary log savings.

Here are details that also apply on a **restricted** interval of large moduli. For any set $\mathcal P$ of marks, impose $(d,\prod_{\ell\in\mathcal P}\ell)=1$. For the coefficients $b(d)=1_{(d,N)=1}\mu(d)d/\phi(d)$ with this extra restriction, factor their Dirichlet series as
$$
                  \frac1{L(s,\chi_{0,N})}\sum_j u(j)j^{-s}.
$$
Here $\chi_{0,N}$ is the principal character modulo $N$. At $\sigma=1-1/(2L^\theta)$ the sum $\sum |u(j)|j^{-\sigma}$ is $\ll L^{O(1)}$. Indeed at a mark in the excluded set the factor is $(1-\ell^{-s})^{-1}$, whose product in absolute coefficient norm is polynomial in $L$ by Mertens since $\ell\le\exp(L^\theta)$. At the remaining primes off $N$ the absolute excess is at most $\ell^{-\sigma}/((\ell-1)(1-\ell^{-\sigma}))$. For $X\ge D_0/2$ split $j$ at $\sqrt X$ in the coefficient convolution. At small $j$ use K, Lemma B.2 on $\mu\chi_{0,N}$ to save a fixed power of $X$ since $N\le X^3$. At large $j$ the trivial bound costs $O(XL^{O(1)}\exp(-\log X/(4L^\theta)))$. Partial summation gives the required tail estimates including one logarithm. By inclusion-exclusion as in R, (3.5), where [R denotes the moduli paper](https://doi.org/10.5281/zenodo.24891561), $1_{\mathcal E}$ is a linear combination of at most $(2J)^{3k}$ such avoidance conditions with coefficients $\pm1$, counting repeats. Thus
$$
 \sum_{\substack{d\in\mathcal E,\ (d,N)=1\\D'<d\le D''}}
       \frac{\mu(d)}{\phi(d)}\log\frac{N-t}d\ll_A L^{-A}
       \quad(D_0\le D'<D''\le N,\ t\in I).                         \tag{2}
$$

## 2. Removing one typical factor on either side

Fix a desired saving $A$, say $A=5$. The following estimate is uniform in $D_0\le D'<D''\le N$. Put $v=N-d\kappa$. Then
$$
 \sum_{\substack{D'<d\le D'',\ \kappa\ge1\\
                   v\in I,\ (v,N)=1}}
     \Lambda_*(v)\mu(d)\log\kappa\ F(d,\kappa)\ll_A NL^{-A}         \tag{3}
$$
for either of the two masks
$$
 F=1_{d\notin\mathcal E},\qquad
 F=1_{d\in\mathcal E}1_{\kappa\notin\mathcal E}.
$$
Parameters of the bands are taken sufficiently large in terms of the saving. The upper endpoint of the mark logarithms is $L^\theta$ in both masks, regardless of the length of the quotient. For a small quotient there need not be any typical integers.

Choose $\theta<\zeta<1$, $z=\exp(L^\zeta)$ and take Vaughan cutoffs $U=V=N^\eta$ with $\eta>0$ fixed sufficiently small in terms of the $\beta_2<1$ of K, Lemma B.2. Use the rough Vaughan identity R, (3.1) on $v$, with $R_z(v)=1_{P^-(v)>z}$. Higher powers cost $O(N^{1/2+o(1)})$. The next two steps prove (3).

### Type I

These sums have divisor $h\mid v$ with $h\le N^{2\eta}$, coefficients bounded by $L\tau(h)$, the cutoff $R_z(v)$ and possibly $\log(v/h)$. The latter is removed by partial summation with a cost $O(L)$. On the support $(v,N)=1$ we can impose $(d\kappa,N)=1$. Expand the condition on $d$ in $F$ by the same avoidance formula as in (2), leaving the entire dependence on $\kappa$ in a bounded coefficient times $\log\kappa$.

For each avoidance condition truncate inclusion-exclusion after $m=\lceil C\log L\rceil$ primes, with $C$ sufficiently large in terms of $A$, and do the same for $R_z(v)$. The discarded terms in each test are bounded in absolute value by the order $m+1$ elementary symmetric sum of the prime divisibility indicators. Summed over the input up to $N$, this costs at most
$$
                 N\frac{(\sum_{\ell\le z}1/\ell)^{m+1}}{(m+1)!}
$$
and saves any needed fixed power of $L$ by choosing $C$. These estimates apply after multiplying by the other coefficients. For the test on $d$ sum first over $d\kappa=n$, bounding the sum of the discarded majorants over $d\mid n$ by $\tau(n)$ times the order $m+1$ sum on $n$. For $v$ the input is $N-n$. Apply Cauchy and the fixed divisor moments on $n,v$, since the majorants and retained sums are bounded by their respective divisor functions. This also covers all the avoidance conditions together.

A retained term now imposes $u\mid d,\ b\mid v$, with $u,b\le z^m=N^{o(1)}$. For each $\kappa$, $t=[h,b]$ coprime to $N$ and $(u\kappa,N)=1$, write $d=uj$. If $(u\kappa,t)>1$ there are no solutions. Otherwise $j$ lies in one unit class modulo $t$, and the coefficient in $j$ is $\mu(j)1_{(j,uN)=1}$ times a constant, by the squarefreeness of $u$. Expand the class in Dirichlet characters modulo $t$ and attach the principal character modulo $uN$. The sum on any required interval of $j\le N/(u\kappa)$ is
$$
                    \ll (N/(u\kappa))^{\beta_2}N^{o(1)+\epsilon'}
$$
by K, Lemma B.2, for any $\epsilon'>0$, after choosing its internal exponent sufficiently small. The character normalization cancels the number of characters. Summing over $\kappa\le N/D_0$, over $h$, and over the $N^{o(1)}$ choices of $u,b$ costs at most
$$
                N^{(1+\beta_2)/2+2\eta+\epsilon'+o(1)} .
$$
Taking $2\eta+\epsilon'<(1-\beta_2)/2$ gives the claim for these terms.

### Type II

The prime-side variables are $v=mn$ with $m,n>N^\eta$, $\nu(m)=\mu(m)R_z(m)$, and coefficient on $n$ bounded by $L$ and supported on rough integers. Both variables are restricted to units modulo $N$. We use the conclusion of K, Corollary 2.8 for the interval $mn\in I$ or any subinterval of it, in the form of (5) of [Proposition 75](ShortCofactors.md) on fixed power lengths only. The extreme dyad endpoints may be taken $\ge N^{\eta/2}$. The parameters in K can be chosen with $\theta_2=\theta$, $\theta+\iota<\varrho<1-\theta$. The $\nu$ in the estimate uses the same $\zeta$.

Split the typical coordinate into patterns of $3k$ hit bands with every third active as in Proposition 75. Denote by $g_J$ the cofactor function of R, Lemma 2.3 for a pattern $J$ and by $\mathcal A_J$ the products of one prime from each active band. Ignoring squares of marks for the moment, the two expansions of the coefficient on $w=N-v$ are respectively
$$
\begin{split}
 &\sum_J\sum_{\substack{a'\mid w\\a'\in\mathcal A_J}}(-1)^k
    \sum_{j\kappa=w/a'}\mu(j)g_J(j)\log\kappa\
                                   1_{D'<w/\kappa\le D''},\\
 &\sum_J\sum_{\substack{a'\mid w\\a'\in\mathcal A_J}}
     \sum_{dj=w/a'}\mu(d)1_{\mathcal E}(d)1_{D'<d\le D''}
                            g_J(j)(\log w-\log d).
\end{split}                                                     \tag{4}
$$
In the first line $d=a'j$ and in the second $\kappa=a'j$. The first sign follows from $\mu(a'j)=(-1)^k\mu(j)$ on the square-free-at-the-marks support. For the omission of the square condition there are $O(NL^{-B_0+1})$ possible $w$ divisible by the square of a mark. The absolute weights of both the old and expanded sums are bounded by fixed powers of $\tau(w),\tau(v),L$ independent of $k$ for large $N$, since there are at most $L$ patterns. Taking $B_0$ large handles this error by Cauchy.

In the second line $\log w$ costs $O(L)$ by partial summation in $v$. In the first line separate the two sharp cuts as follows. Replace each step at $\log D$ by a smooth step of transition width $L^{-H}$ in $\log w-\log\kappa$, with $H$ a sufficiently large fixed number. Each boundary contains at most $O(NL^{-H}+N/D_0)$ possible rows $w$, by summing $N/d$ over $d$ in the boundary strip (intersect with $[1,N]$). The same divisor moment argument absorbs the change. The smoothed interval supported in $[-2L,2L]$ has a Mellin representation in $w^{it}\kappa^{-it}$ with polynomial-in-$L$ weighted norm $\int (1+|t|)|\widehat f(t)|\,dt$, by three integrations by parts. The $w$ factor costs $O(1+|t|)$ in partial summation in $v$.

What remains in each case is a coefficient depending on $w/a'$ alone, bounded by $O(L\tau(w/a'))$. Truncating at $L^{C'}$ with $C'$ sufficiently large after $H$ costs any required log saving, by the same divisor moments on $w$ and $v$. Normalize the truncated coefficient to be bounded by 1 and use the bilinear estimate with a saving chosen larger than all fixed losses, including $O(L^2)$ dyadic pairs. The choice of $k,B_0$ is made last. This proves (3). In particular simply taking the absolute value of the modulus signs before this argument would lose the first line of (4).

## 3. A short-quotient tail without a distribution hypothesis

We give the remaining estimate explicitly. For $d>D_1$ we have $\kappa<\exp(L^a)$. For each such $\kappa$ coprime to $N$,
$$
 \sum_{\substack{d\in\mathcal E\\p=N-d\kappa\in I,\ p\ {\rm prime}}}
                 \log p\ll (N/\kappa)L^{-\theta+o(1)} .             \tag{5}
$$
For each set of fewer than $3k$ bands permitted to be hit, sieve $d$ in an interval of length $\asymp N/\kappa$. For primality exclude the root of $N-\kappa d$ at primes $\ell\nmid\kappa$ up to $N^c$ for a sufficiently small absolute $c$. For each forbidden mark also exclude the zero class on $d$. The classes are distinct since marks miss $N$. An upper sieve of dimension at most two at level $N^{1/3}$ costs $O(N^{1/3}L^{O(1)})$ in interval remainders. Its local product is bounded by
$$
        \ll \frac{\kappa}{\phi(\kappa)L}
                  \prod_{\ell\ {\rm forbidden}}(1-1/\ell).
$$
Sum over the allowed bands and use $\kappa/\phi(\kappa)\ll\log L$. This proves (5) by (7) of Proposition 75.

The harmonic mass of the exceptional quotients up to $\exp(L^a)$ is $L^{o(1)}$. Indeed this upper limit lies **inside** the union of the marking ranges in size, since $a<\theta$ and the last band ends at least at $\exp(L^\theta/2)$. The primes through $L^{B_0}$ contribute a factor $O(\log L)$ to the harmonic Euler product, primes of $N$ contribute at most another $O(\log L)$, and each permitted band costs a bounded factor. The number of choices is polynomial in $\log L$. Consequently (5), with $\log\kappa\le L^a$, bounds the tail over $d,\kappa\in\mathcal E$ in absolute value by $NL^{a-\theta+o(1)}$.

Applying (3) on the full large-divisor range and deleting that short tail proves (1) for $R_2$. Applying just the second mask of (3) on $(D_0,D_1]$ and using (2) proves (1) for $R_1$. The asserted density of exceptional moduli follows from (8) of Proposition 75 by the ordinary upper sieve. $\square$

The remaining sum contains no prime-pair summands, including at the upper cutoff. The existence of a large main term from the first half of the divisor sum does not force the second half to be small. In particular the sign of $\mu(d)$ on the exceptional moduli remains essential.
