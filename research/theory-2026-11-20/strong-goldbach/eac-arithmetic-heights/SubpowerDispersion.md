# A two-sided progression estimate using dispersion in the modulus

Use $x\to\infty$, $L=\log x$, $T=\log L$ and $Y=x/H$. Write $S=\log Y$. We give a two-sided version of the method in [Proposition 95](LogQuotientLower.md). The cost is a longer minimum quotient. On the subpower ranges below we only use bilinear estimates at **fixed positive length exponents**. In particular the additional completion arguments of [Proposition 75](ShortCofactors.md) are unnecessary here.

**Proposition 96.** Fix $A,C>0$, $0<\eta<1$ and $0<\theta<1/2$. Suppose
$$
                     T^{2+\eta}\le S\le L^{1-\eta}.
$$
There exists a fixed constant $K_0$ such that for all but $O(H L^{-A})$ integers $H<h\le 2H$ coprime to $b$, simultaneously for every interval $I\subset[x/3,2x/3]$ of length $\ge x L^{-C}$,
$$
 \sum_{\substack{p\in I,\ p\ {\rm prime}\\p\equiv b\bmod h}}\log p
     = \frac{|I|}{\phi(h)}
         \left(1+O\left(\frac{T^2(\log S)^{K_0}}{\min(S,L^\theta)}\right)\right).
                                                                    \tag{1}
$$
The cases and preprint inputs are as follows.

* For any **fixed nonzero** integer $b$, use [Karalis–Cleveland at a fixed shift, version 4, Corollary 2.4](https://doi.org/10.5281/zenodo.24925514) (F). There is no zero hypothesis.
* For $b=x=N$ a large even integer, use [Karalis–Cleveland at a Goldbach target, version 4, Corollary 2.8](https://doi.org/10.5281/zenodo.24915629) (K) with its fixed Dirichlet zero-free half-plane hypothesis.

The implied constants and $K_0$ may depend on the fixed parameters, including the fixed shift or zero-free half-plane when applicable. The error tends to zero throughout the stated range. For instance at $S=T^{2+\eta}$ the relative error is $O(T^{-\eta+o(1)})$, and at $S=L^\alpha$ for fixed $0<\alpha<1$ one can take $O_\epsilon(L^{-\min(\alpha,1/2)+\epsilon})$ for any $\epsilon>0$. For the latter assertion choose $\eta<1-\alpha$ and $\theta$ sufficiently close to $1/2$. The reflected result in Proposition 75 gave the exponent $\alpha/2-\epsilon$, for longer position intervals in the sense of allowing positions across the entire target. Here we work in the central third. The size bound on the exceptional set for each $H$ is essential if restricting the moduli, for example to primes.

## 1. Removing the typical part to arbitrary log accuracy

Set $s=1$ for the fixed class and $s=-1$ at a Goldbach target, and $v_m=b+s h m$ as before. All $m$ of interest lie in $[1,Y]$. Let $D>A+10C+100$, put $w=L^{100D}$ and set
$$
       R_0=\min(S/100,L^\theta/4),\quad
       J=\left\lfloor\log_2\frac{R_0}{b_0T}\right\rfloor,\qquad
       \lambda_i=2^{i-1}b_0T\quad(1\le i\le J).
$$
Here $b_0>200D$ is a sufficiently large fixed constant. Use band primes $\ell\nmid b$ with $\lambda_i<\log\ell\le 2\lambda_i$. An integer is typical if it has a prime divisor in at least $3k$ bands, with $k$ fixed sufficiently large depending on $D,\eta,\theta$ before $b_0$ is chosen. Write $U(m)$ for the indicator of being typical.

For each fixed interval $I$ of the statement we have, with $F_w$ as in Proposition 95,
$$
 \sum_{h\sim H,\ (h,b)=1}
 \left|\sum_{m:\,v_m\in I} U(m)\big(\Lambda_*(v_m)-F_w(v_m)\big)\right|
                                  \ll x L^{-D}.                      \tag{2}
$$
Here $h\sim H$ denotes $H<h\le 2H$. We specify the changes to Sections 2 and 3 of that proof. Choose $\theta_2=\theta$ and $\max(\theta,1-\eta)<\zeta<1$ for F and K, with $\iota,\varrho$ satisfying $\theta+\iota<\varrho<1-\theta$. Now $z=\exp(L^\zeta)>Y$ and the two Vaughan lengths are still $x^{.1}$. The nonunit $m$ and source power errors are as there with $Y=x^{o(1)}$. In particular $\sum_{\ell\mid b,\,\ell>w}\#\{m\le Y:\ell\mid m\}\ll Y L/w$.

For typical $m$ prescribe its first $3k$ occupied bands and select the first, fourth and so on through the $(3k-2)$nd. Their $\lambda_i$ are separated by factors of at least 8. Expand the typical indicator using one prime from each selected band, of product $a$. Except for repeated band primes, the conditions on the nonselected bands through the last prescribed one can be read on $m/a$. In a selected band the number of choices is $1+\omega_i(m/a)$. Thus use its reciprocal for that band and multiply by the indicator for the nonselected conditions on $m/a$. This is the bounded cofactor weight of [Karalis–Cleveland on one residue class, Lemma 2.3](https://doi.org/10.5281/zenodo.24891561). On an input with a repeated prime, summing the reciprocal weights over choices still gives at most 1 per pattern, since $1+\omega_i(m/a)\ge\omega_i(m)$. There are at most $J^{3k}=L^{o(1)}$ patterns. The number of $m\le Y$ with a repeated mark is $O(Y L^{-b_0})$.

After dualizing, use the coefficient $c(t)$ of Section 2 of Proposition 95 with the bounded cofactor weight just described, $h\mid t$ and $m/a=t/h$. It is bounded by $\tau(t)$. No freezing of $h$ is required because the interval for $v_m$ is fixed. The same truncation and fixed-exponent bilinear bounds prove the Type II part of (2). In (5) of that proof the hyperbola error $O(x^{3/4} L^2)$ still suffices since $H=x^{1-o(1)}$. The argument for (6)–(7) there applies to every $m\ne n\le Y$, with $h$ cut to the intersection of the two permitted intervals. The main terms cancel on the intersection, and the errors are absolute $O(HL^{-10D})$ since the CRT rounding is uniform on subintervals. We used $|m-n|<z$, $\log |bmn(m-n)|=O(L)$ and $\log x/\log z=L^{1-\zeta}$, all with the required margins. The diagonal now costs $O(L^6/Y)$ in the normalized second moment. This proves (2).

## 2. Exceptional quotients with the local density retained

Use a slightly larger range $|I|=\lambda x\ge x L^{-C-2}$, and set
$$
            \rho=\frac{T}{R_0}(\log S)^{3k}.
$$
Let $\mathcal E$ consist of integers in $[1,Y]$ which are not typical. Uniformly in intervals of length $V$ between $\lambda Y$ and $4Y$,
$$
 \#\{m\in\mathcal E\text{ in the interval}:\ (m,b)=1\}
                        \ll V\rho\,\phi(|b|)/|b|.                   \tag{3}
$$
For this count prescribe at most $3k-1$ bands which may be occupied, imposing no restrictions in those bands. Sieve out all the primes in the other bands, as well as prime divisors of $b$ through $w$. The two sets of sieving primes are disjoint. The upper sieve of dimension one at level $V^{1/2}$ costs a bounded factor on the product of the survival densities and $O(V^{1/2}L)$ for rounding. Indeed $\log V=S-O_C(T)$ or larger, and all sieving primes are at most $\exp(R_0)\le Y^{1/100}$. By Mertens the cost of avoiding all bands is $O(2^{-J})=O(T/R_0)$, since omitting prime divisors of $b$ in the bands loses a factor $1+O(L^{1-b_0})$. Each untested band costs a bounded factor. The choices number $O_k(J^{3k})\ll(\log S)^{3k}$. The product for the primes of $b$ through $w$ is $\ll\phi(|b|)/|b|$. This proves (3). Without the coprimality condition one has the same bound with that last factor removed.

Consequently, for any given $h$ the exceptional contribution to the model $F_w$ is $O(\lambda Y\rho T)$ by $F_w\ll\log w\ll T$. Also, if $(h,b)=1$, for every fixed $F$ the full model has
$$
          \sum_{v_m\in I}F_w(v_m)
              = |I|/\phi(h)+O_F(\lambda Y T^{-F}).                  \tag{4}
$$
Use the fundamental lemma as in (8) of Proposition 95 with level $(\lambda Y/2)^{1/2}$. The log level divided by $\log w$ is $\gg_{C,D} S/T\ge cT^{1+\eta}$, sufficient even after multiplying by $h/\phi(h)\ll T$. The factor at primes of $h$ above $w$ is $1+O(L/w)$.

## 3. A sieve moment with growing order

To estimate actual primes from $\mathcal E$, divide $h\sim H$ into $O(1/\lambda)$ intervals $\mathcal H'$ of length $\le\lambda H$. All eligible $m$ on each lie in a common interval of length at most $3\lambda Y$ by the variation of $(v-b)/(s h)$ in $v,h$. Let $\mathcal B$ be its exceptional integers coprime to $b$. By (3) their number is at most
$$
                     M_0=C_1\lambda Y \rho\,\phi(|b|)/|b|
$$
for a fixed $C_1$. Integers not coprime to $b$ with $v_m$ prime require $v_m\mid b$. For each $h$, even their crude cost $O(L^2)$ is negligible compared with $\lambda Y L^{-F}$ for every fixed $F$.

Take $r=\lceil c_1 T\rceil$ where $c_1$ is an arbitrarily large fixed constant. Let $Z(h)$ count the $m\in\mathcal B$ with $v_m\in I$ prime. For any $r$ distinct $m_i\in\mathcal B$ put
$$
                 D_1=\prod_i m_i\prod_{i<j}|m_i-m_j|.
$$
At primes $\ell>2r$ not dividing $bD_1$ the $r$ linear forms exclude $r$ distinct residues of $h$. Use just these primes up to $Z_0=H^{1/(1000r)}$. All the counted primes exceed $Z_0$. We claim the number of such simultaneous occurrences in $\mathcal H'$ is at most
$$
            C_2'\lambda H\left(\frac{C_3 r\log S}{L}
                                     \frac{|b|}{\phi(|b|)}\right)^r. \tag{5}
$$

For explicit dependence on $r$, use the Selberg upper square at level $H^{.1}$ as in [Proposition 93, Section 2](PredecessorInteractions.md#2-the-unchanged-row). Tilt the denominator sum by $d^{1/\log Z_0}$. The fraction lost is at most
$$
  \exp\left(-100r+
         r\sum_{\ell\le Z_0}(\ell^{1/\log Z_0}-1)/\ell\right)<1/2
$$
for large $H$ by partial summation of the prime harmonic sum. Only primes with $r/\ell<1/2$ are used, so the sieve coefficients are bounded by $2^{\omega(d)}$. The rounding multiplicities are at most $r^{\omega([d,e])}$. These factors are $H^{o(1)}$ uniformly up to the square of the level, since $\omega(n)\ll\log H/\log\log H$ there and $\log r=O(\log T)$. The total rounding error $H^{.2+o(1)}$ is absorbed by (5), whose right hand side is $H^{1-o(1)}$ or larger.

For the main product use $1-r/\ell\le (1-1/\ell)^r$. Restoring the missing small primes and the divisors of $D_1$ costs inside the $r$th power at most
$$
       \prod_{\ell\mid (2r)!\,D_1}(1-1/\ell)^{-1}
                       \ll 1+\log(r^2 S)\ll \log S.
$$
Indeed the log of the integer in the product is $O(r^2 S)$, so split the primes at a constant times $r^2S$ and use Mertens below the split. Restoring the omitted primes of $b$ costs at most $|b|/\phi(|b|)$ inside the power. Mertens at $Z_0$ contributes $O(r/L)$ there. This proves (5). The factor involving $b$ is cancelled by (3), which is important when $b$ itself is the target.

Sum over the ordered tuples of distinct entries. Writing $(z)_r=z(z-1)\cdots(z-r+1)$ gives
$$
             \sum_{h\in\mathcal H'}(Z(h))_r
             \ll \lambda H\left(\frac{C_4\lambda Y\rho r\log S}{L}\right)^r .
$$
When $Z(h)\ge2r$, $(Z(h))_r\ge(Z(h)/2)^r$. Since $\lambda Y\rho r\log S/L\gg 2r$, a threshold of $2e C_4\lambda Y\rho r\log S/L$ gives $O(\lambda H e^{-r})$ exceptions. Sum over the pieces and use $\log p\le L$. Apart from $O(H e^{-r})$ integers $h$ the entire prime contribution of exceptional $m$ is
$$
                    O(\lambda Y\rho\, T\log S).                     \tag{6}
$$

## 4. Uniformity in the interval

Use a grid on $[x/3,2x/3]$ with spacing at most $xL^{-C-4}$ and $O(L^{C+4})$ points including both endpoints. On grid intervals of length at least $xL^{-C}/2$, (2) and Markov's inequality give error $O(\lambda Y L^{-2})$ except on $O(HL^{-D+C+3})$ moduli per interval. Use (4) and (6) and take $c_1>A+2C+20$. The union over all pairs of grid points then costs $O(HL^{-A})$. Inner and outer grid intervals sandwich each desired prime sum by positivity. The rounding of the main term is relatively $O(L^{-4})$. Since $|I|/\phi(h)\ge\lambda Y/2$, the relative cost in (6) is $O(\rho T\log S)$, giving (1) with $K_0=3k+1$. This proves the proposition.

At a Goldbach target the prime modulus $h$ itself could be a summand only at the single quotient $m=1$. In the central third the current range has $m\asymp Y\to\infty$. Even the longest moduli here stay a factor $\exp(T^{2+\eta})$ or more below $x$. The result does not estimate the discrepancy at the single quotient.

## 5. Removing the zero hypothesis away from a sparse divisor list

The **reflected** conclusions here and in [Proposition 95](LogQuotientLower.md) also have the following version. We use the preprint inputs in [K, Lemma 16.5 and Theorem 16.8(ii)](https://zenodo.org/records/24915629/files/A-bilinear-estimate-at-a-Goldbach-target.pdf#page=141). For fixed data there is a constant $C_*$ such that for every fixed $W\ge1$ and sufficiently large $X$ there is a set of at most $(\log X)^{C_*}$ integers, each greater than $(\log X)^W$. For all even $N\in[X,2X]$ divisible by none of them, the estimates hold without a zero hypothesis. In particular $C_*$ does not depend on $W$. The list for a given set of parameters does not depend on $h$, the interval or the quotient scale within the admissible range.

Here are the parameter checks. In place of equal cutoffs take the two Vaughan cutoffs of K, Lemma 16.9,
$$
                      U=x^{.06},\qquad V=x^{.4}.
$$
In (4) of Proposition 93 this puts $j\le V$ in the second short sum, $n>V$ and $j>V$ in the bilinear term. Its first and second dyadic lengths exceed $x^{1/20}$ and $x^{.39}$, respectively, on a fine enough initial partition. Take $\delta=1/20$, central margin $1/6$, coefficient exponent 1 and $\zeta_\beta=\zeta$ in K, Proposition 10.1. For (3) of Proposition 95 take $E>2D_1+20$ and $k$ large enough for (10.3) of K. The harmonically normalized sums in K, Corollary 10.2 have the required bound, since the number of multiplier scales is $O(L)$ and the norm of the scaled cofactor coefficient is at most 1.

With $A_0,A_1,B_0$ of K, Proposition 10.1, use mark exponent at least $\max(B_0,250(k+A_1))$ and take $G_0\ge2E+4+34$, $\Upsilon=W+A_0+1$ in K, Theorem 16.8(ii). These choices can be made before selecting the logarithmic band endpoints. That result gives precisely Corollary 10.2 on the regular targets. Lemma 16.5 there supplies the divisor list with $C_*=198\cdot12(A_1+5)/\delta^2+A_0+2$. For both conclusions together one may take a union and increase $C_*$.

In the dispersion proof the rough divisor sizes increase to $UV=x^{.46}$. The rounding cost for two forms is now $x^{.92+o(1)}$, still negligible compared with $H=x^{1-o(1)}$. The harmonic estimates and uniform cancellation in the short Möbius sum only require $\log U/\log z\gg L^{1-\zeta}$. Thus the remaining proof goes through. A possible exceptional target cannot be ignored for an assertion about **all** sufficiently large even integers.
