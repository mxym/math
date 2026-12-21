# An upper bound on the four-prime statistic at its divergent scale

Use the definitions of [Theorem 45](FourPrimeVariance.md), in particular the sharp cutoff $q>N^\eta$, the restriction $a>1$, and the removal of $q=q'$. Write $W=w^2$, $B=\int W$, $M=M_w=SNB/L^2$, and $H_\eta=e^{-\gamma_E}/\eta$.

**Theorem 46.** Uniformly at even targets,
$$
 \limsup_{\eta\downarrow0}\limsup_{N\to\infty}\frac{Q_\eta(N)}{H_\eta}
   \ \le\ 2\log 3+4\log(3/2)+32(1-e^{-1/8}) <7.58 .                 \tag{1}
$$
The constant needed in the leading term of [criterion (3)](FourPrimeVariance.md) is 1, followed by an additive estimate. In particular (1) does not settle that criterion. A fixed-$a$ upper bound alone has a singularity as $\log q/L$ decreases to zero. We handle this part by keeping $p$ prime and using its actual progression modulo $q$.

## 1. Two marginal measures

Write $t_a=1-\log a/L$ and $t_q=\log q/L$. They differ by $O(1/L)$ on every represented row. Temporarily include $a=1$. Define on $[0,1]$
$$
       d\nu=\frac1{H_\eta}\sum_{a\in\mathcal A_\eta}a^{-1}\delta_{t_a},
 \qquad d\pi=\frac1{H_\eta}\sum_{a\in\mathcal A_\eta}(X_a/a)\delta_{t_a}.
$$
In the successive limits of $N\to\infty$ and $\eta\downarrow0$ these have total masses tending to 1 by [Theorem 45, (10)](FourPrimeVariance.md#4-removing-the-centering-terms-and-diagonal). In this note convergence in successive limits means that the outer limit of the inner limsup of the absolute error is zero. We have
$$
       d\nu\ \longrightarrow\ dt,\qquad
       d\pi\big|_{(0,1/2)}\ \longrightarrow\ dt                       \tag{2}
$$
against continuous tests compactly supported in the indicated open intervals. There is no escaping $\pi$ mass at 0 or $1/2$.

To check the first assertion, count rough $a$ on every range of exponents bounded below by a fixed $c>0$. The fundamental lemma with level $N^{c/2}$ gives density
$(H_\eta/L)(1+O(e^{-c'/\eta})+o_\eta(1))$ in the prefix counts at all endpoints $\ge N^c$, with a negligible absolute error $O(N^{c/2})$. Removing nonunits and square multiples on rough integers costs a power for fixed $\eta$. Partial summation proves (2) for $\nu$ on compact subintervals of $(0,1)$, and the total mass gives the endpoints.

For the second assertion start with the sum over $n=N-p$ used in Theorem 45, with each eligible prime factor $q\mid n$ marked once and weighted by $\log q/L$. For $N^\eta<q\le N^b$ with fixed $b<1/2$, sieve $n$ up to $N^\eta$ using level $N^{(1/2-b)/2}$. The physical moduli $qd$ are strictly subroot. Prime Bombieri–Vinogradov applies with arbitrary log precision, since the marking multiplicity is at most a divisor function. As usual terms with $q\mid N$ are omitted. The prime factor $q$ is above the sifting limit, so the main factor for this mark is $1/(q-1)$ in addition to the ordinary sieve product. Repeated factors cost $o_\eta(M)$ by counting square multiples and the bounded number of marks. Thus the total $\pi$ mass of these marks is
$$
    \left(1+O(e^{-c_b/\eta})+o_\eta(1)\right)
         \sum_{\substack{N^\eta<q\le N^b\\q\nmid N}}
                      \frac{\log q}{L(q-1)}+o_\eta(1).
$$
This tends to $b$ in the stated order and works with any fixed interior test by subdivision. The marked description uses $t_q$ in place of $t_a$, harmless by the uniform $O(1/L)$ difference. It excludes an atom at 0 in the successive limits.

For each fixed $d>0$ we also have the individual inequality
$$
                    X_a\le 4/t_a+o_{\eta,d}(1)\qquad(t_a\ge d).       \tag{3}
$$
Indeed take $X=N/a$ and keep $q$ prime in the smooth interval at scale $X$. Sieve $N-aq$ by primes off $aN$ up to $D_1^{1/2}$, where $D_1=X^{1/2}/\log^C X$. For each eligible modulus $m$ the class is $N\bar a\bmod m$. Use ordinary prime Bombieri–Vinogradov with arbitrary log accuracy by choosing $C$ sufficiently large. The upper linear sieve at ratio 2 gives factor $(4+o(1))\mathfrak S(aN)/\log X$ since $F(2)=e^{\gamma_E}$. Here $\mathfrak S(aN)/S=1+o_\eta(1)$ because all factors of $a$ are large. The prime source mass is $(1+o(1))XB/\log X$, and $\log q\log(N-aq)/L^2=t_a+O(1/L)$. Dropping restrictions for this upper bound proves (3). It also excludes any atom of $\pi$ at $1/2$ or 1 by the first statement of (2). We use the same [linear sieve](https://doi.org/10.1090/coll/057) and [fundamental lemma](https://ford126.web.illinois.edu/sieve2023.pdf#page=38) as in Theorems 44–45.

## 2. The part with $t_q>1/3$

Split the off-diagonal sum by its first prime $q$. In this part we may include the diagonal and $a=1$ for an upper bound, obtaining $\int X_a\,d\pi$ over $t_a\ge1/3-O(1/L)$. On $[1/3,1/2]$ use (2)–(3) to obtain at most
$$
                          4\int_{1/3}^{1/2}dt/t=4\log(3/2)
$$
after normalization by $H_\eta$. On $[1/2,1]$ the limiting mass of $\pi$ is $1/2$ and its density is bounded above by $4/t$ by (2)–(3). The largest integral of $4/t$ against such a measure comes from filling the left end at that density until the mass is exhausted. Equivalently, for any $c\in[1/2,1]$ subtract $4/c$ from the integrand, discard the negative part and use (3) on the positive part. With $c=e^{1/8}/2$ the integral of $4/t$ on $[1/2,c]$ is $1/2$. The resulting bound is
$$
                     \int_{1/2}^{c}16\,dt/t^2=32(1-e^{-1/8}).       \tag{4}
$$
These comparisons may be performed with continuous upper and lower cutoffs at the endpoints by (2)–(3). They do not require convergence to a specific distribution on the upper half.

## 3. Small $q$ and a second prime at the same multiplier

Suppose $N^\eta<q\le N^{1/3}$ and $q'\ne q$, with $q'>N^\eta$, $(qq',N)=1$. Necessarily $q/2\le q'\le2q$. Use $p=N-aq$ as the source prime, in the class $N\bmod q$. Put $x=(N-p)/N$, $\xi=q'/q$, and
$$
                 K(\xi)=\int xW(x)W(\xi x)\,dx .
$$
Thus $K$ is smooth and supported in $[1/2,2]$, and $\int_0^\infty K(\xi)\,d\xi=B^2$. The factor $x$ is the one from $a=Nx/q$ in (1) of Theorem 45. We upper bound the weighted prime sum with weight $xW(x)W(\xi x)$, requiring $a$ free of primes through $z=N^\eta$ and $p'=N-aq'$ prime. The source main term before sieving is $(1+O(1/L))NK(\xi)/((q-1)L)$.

At a prime $\ell\le z$ not dividing $N$, the forbidden class from $\ell\mid a$ is $p\equiv N\bmod\ell$. The other possible forbidden class is $p\equiv N(1-q\overline{q'})\bmod\ell$. It is distinct and is a unit exactly when $\ell\nmid q-q'$. A prime of $N$ supplies no forbidden class. Thus the local survival density for $\ell\nmid N$ is
$$
           1-\frac{1+{\bf1}_{\ell\nmid q-q'}}{\ell-1}.
$$
If it is zero at $\ell=3$, there are no eligible prime rows for large $N$. For $\ell>z$ we sieve only $p'$, omitting primes of $Nqq'(q-q')$, which is allowed in an upper bound.

Let $D_q=N^{1/2-2\sqrt\eta}/q$, $Y_q=\sqrt{D_q}$. For sufficiently small fixed $\eta$, $Y_q>z$ throughout the range. Apply fundamental-lemma upper weights through $z$ at level $N^{\sqrt\eta}$ with dimension two, and upper linear weights on $(z,Y_q]$ at level $D_q$ with dimension one and ratio 2. The two divisor sums are nonnegative upper bounds. Their product is an upper bound and the model densities multiply because the banks are disjoint. The small primes have dimension at most two uniformly after disposing of the zero-density case. The omitted primes above $z$ change the product by $1+o_\eta(1)$ since $q\ne q'$ and $Nqq'|q-q'|$ is polynomially bounded. The linear weights have the standard upper dimension bound also when the primes through $z$ are absent.

The error terms are for reduced classes of $p$ to moduli
$$
             m=qd_1d_2\le N^{1/2-\sqrt\eta}.
$$
The Chinese remainder theorem produces at most $2^{\omega(m)}$ classes per tuple. For fixed $m$ the number of decompositions into $q,d_1,d_2$ is bounded by a divisor power. To restore the weights in $Q_\eta$, multiply by
$$
            \frac Nq\frac{\log q\log q'}{L^2}(1+O(1/L)).
$$
Indeed the two log factors for $p,p'$ are each $L+O(1)$ before the upper bound. There are $O(q)$ choices for $q'$, absorbing $1/q$. The test $xW(x)W(\xi x)$ has uniformly bounded variation. Partial summation and maximal prime Bombieri–Vinogradov therefore give a total error $O_{\eta,A}(N^2 L^{-A})$ for arbitrary fixed $A$ before division by $M^2$. For the divisor weights one can use Cauchy–Schwarz with the trivial discrepancy bound $O(NL/\phi(m))$ in one factor and arbitrary log savings in the other.

Write $V_N(y)=\prod_{\ell\le y,\,\ell\nmid N}(1-1/(\ell-1))$, with products indexed by primes. The survival product is, up to a relative $o_\eta(1)$,
$$
 V_N(z)V_N(Y_q)\mathcal J(q,q'),\qquad
 \mathcal J(q,q')=\prod_{\substack{\ell\le z\\\ell\nmid N}}
 \left(1-\frac1{(\ell-2)^2}
           +\frac{\ell-1}{(\ell-2)^2}{\bf1}_{\ell\mid q-q'}\right).     \tag{5}
$$
This follows by dividing each small-prime factor by $(1-1/(\ell-1))^2$. Mertens' formula gives $V_N(y)=(1+o_\eta(1)) S e^{-\gamma_E}/\log y$ at both arguments. Including the two upper-sieve factors gives the multiplier
$$
 \left(1+O(e^{-c/\sqrt\eta})+o_\eta(1)\right)
 \frac{S^2 H_\eta}{L^2}\frac{2}{1/2-2\sqrt\eta-t_q}\,\mathcal J(q,q')  \tag{6}
$$
on the source main term. Here $c>0$ is absolute.

## 4. Averaging the nonconstant local factors

For each eligible $q$,
$$
       \sum_{q'\ne q}\log q'\ K(q'/q)\mathcal J(q,q')
                     \le q(B^2+o_\eta(1)),                            \tag{7}
$$
with a uniform error. Enlarge the sum to all primes in $[q/2,2q]$ except $q$, using the nonnegative expression (5) also on the extra primes. At 3, if $3\nmid N$, the factor is $2{\bf1}_{q'\equiv q\bmod 3}$. For $\ell\ge5$ factor out $C_\ell=1-1/(\ell-2)^2$ and expand the remaining product. The resulting terms have coefficients
$$
 b_d=\prod_{\ell\mid d}(\ell-3)^{-1}\le d^{-1+o(1)}
$$
on squarefree $d\mid q-q'$ supported on the eligible primes $\ell\ge5$. For fixed $d$ the prime number theorem in progressions gives $qB^2/\phi(d)+o_d(q)$ in the sum without $b_d$ and the $C_\ell$ factors. The possible factor 2 cancels $1/\phi(3)$, and all required classes are reduced since $q>z$. This works uniformly for bounded $d$ as the eligible set varies.

For $R<d\le\sqrt q$ the Brun–Titchmarsh inequality bounds the tail by $O(q\sum_{d>R}b_d/\phi(d))$, uniformly tending to zero after division by $q$ as $R\to\infty$. For $d>\sqrt q$, sum first over $q'$ and use the divisor bound on the **nonzero** integer $q-q'$. The total is $O(q^{1/2+o(1)})$. Finally,
$$
              C_\ell\left(1+\frac1{(\ell-3)(\ell-1)}\right)=1
$$
for every eligible $\ell\ge5$. This proves (7).

Multiplying the source main term by (6), restoring the exterior weights, using (7) and dividing by $M^2 H_\eta$ bounds the small-$q$ contribution to (1) by
$$
 (1+O(e^{-c/\sqrt\eta})+o_\eta(1))
 \sum_{N^\eta<q\le N^{1/3}}\frac{\log q}{L(q-1)}
                       \frac{2}{1/2-2\sqrt\eta-t_q}+o_\eta(1).
$$
The prime number theorem gives in the successive limits at most
$\int_0^{1/3} 2\,dt/(1/2-t)=2\log3$. Adding Section 2 proves (1). $\square$
