# A positive sieve at the midpoint and a test on composites

Put $N=2T$ with **no parity restriction on $T$**, $L=\log T$, $J=[T/6,T/3]$ and
$$
 v_-=T-ah,\qquad v_+=T+ah,\qquad ah\in J .
$$
Use $\mathcal A$ at the target $T$ as in [Proposition 67](SevenShort.md), with $k\ge7$. All marking primes are odd and coprime to $T$. We use the bilinear square for integer targets only on the minus side, where $v_-<T$. The evenness assumption in the prime-pair application of KC is not needed for this square. See [KC v4](https://doi.org/10.5281/zenodo.24915629), Theorem 2.6 and Proposition 10.17. As before let $0<\gamma<(k-6)/4$ and $z=\exp(L^{1-C})$ with $C$ as in Proposition 67. Write
$$
 V_z=\prod_{\ell\le z}(1-1/\ell),\quad
 R_z(v)=1_{P^-(v)>z},\quad
 M_a=\frac{|J|}a\mathfrak S(N)\prod_{\ell\mid a}\frac{\ell}{\ell-2},\quad
 M_U=\sum_{a\in U}M_a .
$$
Products over $\ell$ are over primes. Use $\Lambda_*$ of [Proposition 68](TranslatedDiagonal.md). For $U\subseteq\mathcal A$ put
$$
 G_U=\sum_{a\in U,\ ah\in J}\Lambda_*(v_-)\Lambda_*(v_+).
$$
The same prime pair may be counted for several divisors of its distance from the midpoint. Positivity gives an actual Goldbach pair.

## 1. The test

Fix $0<\theta<1/4$ and a real $C^\infty$ function $f$ compactly supported on $\mathbb R$, with $f(0)=1$ and $f(t)=0$ for $t\ge\theta$. Define
$$
 J_f(v)=\sum_{d\mid v}\mu(d)f(\log d/L),\qquad
 G_f=\sum_{d,e}\frac{\mu(d)\mu(e)R_z(de)}{[d,e]}\,f(\log d/L)f(\log e/L),
$$
where brackets denote the least common multiple. Set
$$
 \alpha=\frac1{L V_z G_f},\qquad
 B(v)=\alpha L R_z(v)J_f(v)^2,\qquad
 C_*(v)=\frac{\log v}{L}B(v)1_{\{v\ {\rm composite}\}},\qquad
 H(v)=\left(\frac{\log v}{L}-\alpha\right)B(v).
$$
The input to $C_*$ beyond the short divisor sums is the existence of a proper divisor $1<d<v$. In particular it vanishes at primes. On both intervals $B(p)=\alpha L$ at primes. Consequently
$$
            D(v):=C_*(v)-H(v)=\alpha\big(B(v)-\Lambda_*(v)\big) . \tag{1}
$$
The sign is negative at every prime and nonnegative at every composite for $T$ sufficiently large. In what follows a subscript $-$ or $+$ on any of these functions denotes its matrix with rows $a$ and columns $1\le h\le T$, evaluated at $v_-$ or $v_+$ and set to zero outside $ah\in J$.

**Theorem 70 (diagonal, unconditional).** We have
$$
       \alpha\ \longrightarrow\ \alpha_f=
        \left(\int_0^\infty |f'(t)|^2\,dt\right)^{-1}\le\theta.
$$
The limit can be made arbitrarily close to $1/4$ from below. For $s=\sum_{a\in U}1/a$ and any fixed $A$,
$$
\begin{split}
 \langle B_-,B_+\rangle_U &= M_U+O_A(TL^{-A}),\\
 \langle C_{*,-},C_{*,+}\rangle_U
                &=(1-2\alpha)M_U+\alpha^2G_U+O(M_U/L+TL^{-A}),\\
 \langle D_-,C_{*,+}\rangle_U
                &=\alpha^2(G_U-M_U)+O(M_U/L+TL^{-A}).              \tag{2}
\end{split}
$$
Here $\langle\ ,\ \rangle_U$ sums entrywise products on the rows $U$. Equivalently, normalize the nonnegative weights $B(v_-)B(v_+)$ to a probability measure on the full set of marked rows. The two marginal probabilities of primality are each $\alpha+O(1/L)$, and the probability that both are prime is $\alpha^2G_{\mathcal A}/M_{\mathcal A}+O(1/L)$. If the latter is zero, the prime indicators have correlation coefficient $-\alpha_f/(1-\alpha_f)+o(1)$, arbitrarily close to $-1/3$ with a suitable fixed choice of $f$. This is a necessary condition on a failure. The marginal probabilities alone allow disjoint prime events.

**Proposition 71 (projections, conditional).** Assume the same zero hypothesis and analytic component bounds as in Proposition 67. With $d_1=2\gamma+1$, for every orthogonal projection $P$ on the $h$ space, of rank $r$,
$$
 \sum_{a\in U}|\langle D_{-,a},P C_{*,+,a}\rangle|
       \ll T L^{-\gamma}\sqrt r\max(s,L^{-2d_1})^{1/4}.             \tag{3}
$$
Thus at $k=7$, for fixed $0<\eta<1/2$, choosing $2\gamma>1/2-\eta$, one has uniformly over $r\le L^{1/2-\eta}$,
$$
 \frac{\langle D_-, (1-P)C_{*,+}\rangle_{\mathcal A}}{M_{\mathcal A}}
       =\alpha^2\left(\frac{G_{\mathcal A}}{M_{\mathcal A}}-1\right)+o(1).
                                                                    \tag{4}
$$
In this notation the projection acts on each row vector. In the absence of prime pairs the left side tends to $-\alpha_f^2$, which can be made as close as desired to $-1/16$. In (4) **the right test matrix is supported only on composites before projecting**. No prime count is needed to specify either matrix on the left. The requirement of finding a proper divisor to evaluate $C_*$ remains.

## 2. Normalization and a fourth moment

For each prime $\ell>z$ take independent Bernoulli variables $X_\ell$ of mean $1/\ell$ and extend multiplicatively on squarefree integers. Then $G_f$ is the second moment of
$$
     Z=\sum_d\mu(d)R_z(d)f(\log d/L) X_d .
$$
It is strictly positive since the event with all $X_\ell=0$ for $\ell\le T^\theta$ has positive probability. We give details of the two estimates
$$
             L V_z\,\mathbb E Z^2 \longrightarrow\int_0^\infty |f'|^2,
             \qquad V_z\,\mathbb E Z^4\ll_f 1/L .                 \tag{5}
$$

Write $f(t)=\int_\mathbb R g(u)e^{-(1+iu)t}\,du$, with $g$ rapidly decreasing by Fourier inversion. In the second moment, at $b_j=1+iu_j$, the kernel is
$$
       K=\prod_{\ell>z}\left(1-\ell^{-1-b_1/L}-\ell^{-1-b_2/L}
                                   +\ell^{-1-(b_1+b_2)/L}\right).
$$
For fixed $u_1,u_2$ this gives $LV_zK\to b_1 b_2/(b_1+b_2)$. In fact at primes above $z$ the replacement by the local factors of
$\zeta(1+(b_1+b_2)/L)/(\zeta(1+b_1/L)\zeta(1+b_2/L))$
has relative error $O(\sum_{\ell>z}\ell^{-2})$. Below $z$ the product of those local factors is $V_z(1+O_b(\log z/L))$. Use the pole at 1 and then the integral of $b_1 b_2 e^{-(b_1+b_2)t}$ over $t\ge0$.

For domination, the kernel for $m=2,4$ has factors
$$
       1+\frac{\prod_{j=1}^m(1-\ell^{-b_j/L})-1}{\ell}.
$$
Let $R=2+\max_j|u_j|$, $y=\exp(L/R)$. On $z<\ell\le y$ factor out $1-1/\ell$. The product of the remaining absolute values is bounded by
$\exp(O_m(\sum_{\ell\le y}(R\log\ell/L)^m/\ell))=O_m(1)$.
On $\max(z,y)<\ell\le T$ the absolute product is polynomial in $R$ by Mertens, and on $\ell>T$ use $\sum_{\ell>T}\ell^{-1-1/L}\ll1$ by partial summation. Therefore $LV_z$ times the whole kernel is bounded by a polynomial in $R$, including the case $y\le z$ when $L V_z\ll R$. All expansions for fixed $L$ are absolutely integrable, by the absolute Euler product bound with exponents of real part $1/L$. This proves (5). Cauchy on $[0,\theta]$ gives $\alpha_f\le\theta$. Smoothing a linear descent from 1 to 0 with endpoints just inside this interval attains the limit $\theta$, and $\theta$ may approach $1/4$.

## 3. Progression estimates for the positive weights

For brevity write $B_0$ for the **signed Type I** function called $B$ in part 2 of [TranslatedDiagonal.md](TranslatedDiagonal.md), using $T$ here in all cutoffs. On the support relevant to $B_0$ we may write each of $B,B_0$ as
$$
      R_z(v)\sum_{\substack{t\mid v,\ R_z(t)=1\\ t\le T^\kappa}} b_t(v),
          \qquad \kappa=\max(2\theta,1/5)<1/2 .                   \tag{6}
$$
For $B$ collect the terms with $[d,e]=t$. For both weights the coefficients have supremum plus total variation $\ll_f L\tau(t)^2$ on our intervals. Their principal densities satisfy, for every fixed $A$,
$$
                 V_z\sum_t b_t(v)/t=1+O_A(L^{-A}).                \tag{7}
$$
For $B$ this holds exactly by definition. For $B_0$ it is the two sums of rough Möbius coefficients in part 2 of the same note, with no progression condition. In the sums here the restriction to rough $t$ is understood.

We record the details of the uniform estimates used below.

* On a single row, $\sum_{h:ah\in J} B(T\pm ah)^2\ll_f TL/a$. The expansion of $J_f^4$ on rough integers has modulus at most $T^{4\theta}$, by grouping four divisors into their least common multiple. Sieve the primes up to $z$ by inclusion-exclusion through adjacent orders about $K\log L$ as in (5) of the preceding note, applied separately for each rough modulus before summing signed coefficients. For $\ell\mid a$ no exclusion is needed. The small-prime factor is $V_z\prod_{\ell\mid a}(1-1/\ell)^{-1}\ll V_z$. For the rough divisors each congruence on $v$ has one class on $h$. The principal term before multiplication by $(\alpha L)^2$ is thus $\ll(T/a)V_z\mathbb E Z^4$. The summed floor error is at most $T^{4\theta+o(1)}$ times a logarithmic power since the small divisors have size $T^{o(1)}$. The reciprocal sums of least common multiples of four squarefree divisors with bounded coefficients cost at most a fixed power of $L$, by their Euler product with local factor $1+15/\ell$ up to $T^{4\theta}$. Increasing $K$ makes the integrated sieve truncation error $O_A(TL^{-A})$. This proves the claim by (5). The same norm bound holds for $C_*$.
* For the two forms $v_-,v_+$ in a single row, their small-prime survival density is
$$
     V_z^2\,\mathfrak S(N)\prod_{\ell\mid a}\frac{\ell}{\ell-2}
                        (1+O(L/z)).
$$
For $\ell\mid a$ neither vanishes. For $\ell\nmid a$ one or two residues are forbidden according as $\ell\mid 2T$ or not. For rough $t,t'$ the two large congruences have joint density $1/(tt')$ if coprime. The error from treating this as the density in every case is negligible after summation. Indeed a nontrivial greatest common divisor $d$ on a compatible pair must divide $2T$, and the joint density is then $d/(tt')$. With coefficients as in (6), the error from the independent terms with a shared prime is at most a logarithmic power times $\sum_{\ell>z}1/\ell^2$. For the compatible terms with $d>1$ it is bounded by a logarithmic power times $\sum_{d\mid 2T,\ d>1,\ R_z(d)=1}\tau(d)^4/d\ll L/z$ up to an absolute factor. Here and below the last bound follows from the divisor Euler product, since there are $O(L)$ distinct primes. The truncation and floor errors work as above, now with $T^{2\kappa+o(1)}$ for the latter up to logarithms. Using (7) gives $\sum_h B(v_-)B(v_+)=M_a+O_A(TL^{-A})$ on this row.
* For the prime against $B$ we have on one row
$$
   \sum_{ah\in J}\Lambda_*(v_\mp) B(v_\pm)
                 = M_a+O_A(TL^{-A}).
$$
Indeed $v_\mp\equiv T\bmod a$. If $te\mid v_\pm$ with $t$ rough and $e$ a small-prime sieve divisor, the condition is impossible for $(te,a)>1$. Otherwise it gives one residue for $v_\mp$ modulo $ate$, a unit exactly when $(te,2T)=1$. In the nonunit case the prime is too large to divide that modulus. The modulus is below $T^{1/2-\epsilon_0}$ for some fixed $\epsilon_0>0$. Use Bombieri–Vinogradov with endpoint maximum and the same two truncations as before. To handle the divisor coefficients, bound each individual progression error by $\ll TL^2/(ate)$, use Cauchy with Bombieri–Vinogradov on one factor and $\sum_{m\le T}\tau(m)^4/m\ll L^{16}$ on the other. The modulus determines $te$ and then $t,e$. The main factor is
$$
 \frac{a}{\phi(a)}\prod_{\ell\le z,\ \ell\nmid 2aT}
                 (1-1/(\ell-1))
$$
times the sum of the rough coefficients with density $1_{(t,2T)=1}/\phi(t)$. This last density can be replaced by $1/t$ to arbitrary logarithmic accuracy as in the preceding note. Divide the displayed factor by $V_z$ and apply (7) to obtain $M_a$ after multiplying by $|J|/a$.

All statements allow a sum over the rows since there are only polynomially many in $L$, and accuracy can be increased first. Now use $C_*(v)=(\log v/L)B(v)-\alpha\Lambda_*(v)$ and (1). The factors $\log v/L=1+O(1/L)$ in the nonnegative mixed and sieve terms give the errors in (2). The probability assertions follow by the value of $B$ on primes and the same logarithm bounds. In particular the simultaneous prime count is $O(M_{\mathcal A})$ by nonnegativity and the lower bound on $B$ at primes.

## 4. Transfer of the square to the positive comparison

Let $E(v)=B(v)-B_0(v)$. The key fact is that for distinct $a,b\in\mathcal A$,
$$
 \sum_{\substack{ah\in J\\bh\in J}}E(T-ah)E(T-bh)
                   \ll_A T L^{-A}.                                \tag{8}
$$
This step is unconditional. At small primes the two forms may have many coincident roots. It is enough that the density for avoiding their union of roots is independent of the two rough moduli. Apply the same two Bonferroni truncations with at most two forbidden classes per prime. At the rough divisors the coefficients $a,b$ of $h$ are units. A common divisor of two compatible moduli now divides $(a-b)T\ne0$. The preceding common-divisor argument applies verbatim with this integer in place of $2T$, as its logarithm is $O(L)$. Thus up to $O_A(TL^{-A})$ the main integral has a bounded small-prime factor multiplying a product of two rough sums; each is $O_A(L^{-A})$ by subtracting the two identities (7). Partial summation for $B_0$ is valid by (6). The same floor estimate works since $2\kappa<1$. This proves (8). For $a=b$ the crude bound $O_f(TL^{18}/a)$ suffices. For $B$ use part 3, and for $B_0$ use $|B_0(v)|\le2L\tau(v)$ and expand $\tau(v)^2\le\tau_4(v)$, or use Cauchy and the fourth divisor moment on the full interval to get $O(TL^{10}/\sqrt a)$ instead. To justify the bound with $1/a$ directly, expand the two copies of (6) for $B_0$ only, dropping roughness and using the sharper coefficient bound $2L$ from $\sum_{j\mid t}\Lambda(j)=\log t$. The reciprocal sum of $1/[t,t']$ for $t,t'\le T^{1/5}$ is $O(L^3)$ by factoring out their greatest common divisor, and $O(T^{2/5})$ floor errors fit.

It follows that for $U\subseteq[Y,2Y]\cap\mathcal A$ and arbitrary $|u_a|\le1$ the squared norm of $\sum_{a\in U}u_a E_{-,a}$ is $O_f(TL^{18})$ by (8) and the diagonal bound. This fits inside the square of (6) of the preceding note since $Y\ge L^B/2$ with $B$ sufficiently large (here $B$ denotes the mark exponent). On the interval for $v_-$, $R_z(v)\Lambda(v)=B_0(v)+R(v)$ in the notation of that note. The discrepancy at prime powers has squared norm $O(T^{1/2}L^{O(1)})$ even after summing over all rows. Apply the proof of that square at target $T$ with the central cell $[2T/3,5T/6]$. Neither the character estimates nor the minor-arc square need a prime on the cofactor side. By (1) this gives
$$
 \left\|\sum_{a\in U}u_a D_{-,a}\right\|_2
   \ll\sqrt{TY}\,L^{-1/2-\gamma-\epsilon}
                             \max(s,L^{-2d_1})^{1/4}.
$$
The random-sign argument in part 4 of [Proposition 69](TranslatedDiagonal.md), with $\|C_{*,+,a}\|_2^2\ll TL/Y$ from part 3 above, proves (3) after summing the dyadic ranges. Use $\sum_{\mathcal A}1/a\sim(\log 2)^k$ and (2) to get (4).

For the full set of rows it would suffice to prove a strict excess of the first composite product in (2) over $(1-2\alpha)M_{\mathcal A}$ by more than the error. The reference fraction $1-2\alpha$ can approach $1/2$. No such excess or equivalent one-sided bound on the unprojected part of (4) has been proved.
