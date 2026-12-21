# Selecting both factors in a reflected product

Let $N$ be even, $I=[N/3,2N/3]$, $W=w^2$, $B=\int W>0$, $L=\log N$, $S=\mathfrak S(N)$ and $M=SNB/L^2$. Fix $0<\delta<1/2$. In this note the first factor ranges over
$$
 \mathcal D=\{N^\delta\le a\le N^{1-\delta}:\ \mu^2(a)=1,\
                        P^-(a)>N^\delta,\ (a,N)=1\},
$$
and the second factor $q$ ranges over primes with $(q,aN)=1$ and $aq\in I$. In particular $q\ge N^\delta/3$. Use $r=N-aq$. Give the two factors **independently chosen** weights $|b_a|,|c_q|\le1$, allowed to depend on the target. Put
$$
 \begin{split}
 P(b,c)&=\frac1M\sum_{a,q} W(aq/N)b_a c_q
                    \frac{\log q}L\frac{\log r}L\,{\bf1}_{r\ {\rm prime}},\\
 D(b,c)&=\frac1M\sum_{a,q}W(aq/N)b_a c_q
                 \frac{\log q}L\mu^2(r) A(r),\\
 K_R(b,c)&=\frac L{NB}\sum_{a,q} W(aq/N)b_a c_q\frac{\log q}L
                    \prod_{\substack{\ell\le R\\\ell\nmid N}}
                  \frac{\ell-1}{\ell-2}{\bf1}_{\ell\nmid N-aq}.
 \end{split}                                                        \tag{1}
$$
Here $\ell$ in local products denotes a prime, and $A$ is the signed score at the actual square root from [Theorem 23](EvenPairTail.md). The integral scales in the definitions differ by $L/S$. In $K_R$ the condition on the reflected integer is just avoidance of a fixed finite set of primes. Take $R\ge3$ fixed before sending $N$ to infinity.

**Theorem 48.** Uniformly in the two selections,
$$
 \begin{split}
  \limsup_N\sup_{|b|,|c|\le1}|D(b,c)-2K_R(b,c)|
                       &\ll_{\delta,w} R^{-1},\\
  \limsup_N\sup_{0\le b,c\le1}\big(P(b,c)-4K_R(b,c)\big)
                       &\ll_{\delta,w} R^{-1}.
 \end{split}                                                        \tag{2}
$$
On any sequence satisfying the second alternative of [Theorem 30](ShiftRigidity.md), let $b^-_a=b_a{\bf1}_{\mu(a)=-1}$. Then
$$
       \limsup_N\sup_{|b|,|c|\le1}|P(b,c)-2K_R(b^-,c)|
                        \ll_{\delta,w} R^{-1}.                       \tag{3}
$$
In particular (3) concerns two arbitrary sets of actual prime factors of a semiprime when $b$ is supported on primes. The one-sided selection of [Theorem 41](AllPrimeMultipliers.md) cannot simply be applied twice. Indeed if $3\nmid N$, each nonzero residue class of $a$ forces exactly one possible class of $q$ modulo 3. The factor at 3 in (1) preserves this restriction.

## 1. Short conductors and the two divisor weights

We detail the expansion for both claims. In $D$ replace $A$ with $A_T(r)=\sum_{d\mid r}\mu(d)(1-\log d/T)_+$, $T=L/2-\sqrt L$. The absolute error is $o(1)$ by [Theorem 41, section 3](AllPrimeMultipliers.md#3-uniform-passage-to-the-central-cutoff-and-the-parity-estimate), uniformly in the bounded weights. Expand the squarefree condition on $r$ with $v^2\mid r$ up to $v\le L^J$ for a sufficiently large fixed $J$. The tail is negligible by the same divisor-moment argument as in that proof. This gives coefficients
$$
            \beta_m=\sum_{\substack{v\le L^J,d\\[v^2,d]=m}}
                      \mu(v)\mu(d)(1-\log d/T)_+ .                   \tag{4}
$$
For the upper bound on $P$, use a smooth real $g$ with $g(0)=1$ and support for nonnegative arguments in $[0,\theta]$, $\theta<1/4$. Majorize $(\log r/L){\bf1}_{r\ {\rm prime}}$ by $S_g(r)^2$ as in [Theorem 47](FiniteFourPrime.md). This time put
$$
        \beta_m=\sum_{[d,e]=m}\mu(d)\mu(e)g(T_d)g(T_e),\qquad
                             T_d=\log d/L.                           \tag{5}
$$
In both cases $m\le D_0=N^{1/2}\exp(-\sqrt L/2)$, $|\beta_m|\ll_g \tau(m)^{O(1)}$ and only $(m,N)=1$ matters on the given source. Diagonal rows $q\mid a$ can be temporarily included: there are $O_\delta(N^{1-\delta})$ of them before fixed divisor powers since $q\ge N^\delta/3$ and $q^2\mid aq$.

For $m\mid r$ use multiplicative characters in the class $aq\equiv N\bmod m$, including the principal character, assigning conductor 1 to it. For any fixed $A$ all primitive conductors $f>L^H$ for sufficiently large fixed $H$ contribute $O_A(NL^{-A})$ in the unnormalized sum. This is precisely the large-conductor part of [Theorem 41, section 1](AllPrimeMultipliers.md#1-convolution-in-full-scale-progressions): both dyadic lengths are $\gg N^\delta$ up to absolute factors, and no Siegel–Walfisz estimate on either selected sequence is used in that part.

For clarity on the divisor weight, the large-sieve bound there first controls the sum **without** $|\beta_m|$, absolutely over the moduli and the primitive characters after separation. For fixed $m$, the full progression count is $O_\delta(N/m)$ by bounded multiplicity. Each removed conductor $f\mid m$, $f\le L^H$, costs $O_w(NL/\phi(m))$. Indeed on dyads $X,Y$ of the two variables separate $W$ by Fourier inversion in $\log(aq/N)$. By character orthogonality the sum of squares over characters modulo $f$ of either twisted dyadic sum is $O(X^2)$ or $O(Y^2)$, since $f<\min(X,Y)$ and all coefficients including the masks at primes of $m$ are bounded. Apply Cauchy and sum $O(L)$ dyad pairs. This gives a divisor-power bound times $NL^2/m$ independent of $H$ for the signed large-conductor contribution at $m$. Cauchy and the fixed divisor moments now absorb $|\beta_m|$ with only a fixed log loss.

For conductors $f\le L^H$ one can drop the imprimitive exclusions $(aq,m)=1$ after writing the primitive character. For fixed $a,q$ the excluded $m$ have a prime divisor $\ell\mid aq$ of size $\ge N^\delta/3$. The weighted sum of $1/\phi(m)$ on these moduli, including all small-conductor multiplicities, is $O(N^{-\delta}L^{O_H(1)})$ by the divisor moments. Thus the normalized expression for either expansion equals
$$
  \sum_{\substack{f\le L^H\\(f,N)=1}} u_f
         \sum_{\chi\bmod f}^{*} \overline{\chi(N)}\,B_\chi+o(1),
\quad
 u_f=\frac L S\sum_{\substack{f\mid m\\(m,N)=1}}\frac{\beta_m}{\phi(m)},\qquad
 B_\chi=\frac L{NB}\sum_{a,q} W(aq/N)b_a c_q\frac{\log q}L\chi(aq).   \tag{6}
$$
One may restore the original diagonal exclusion at this point by the same power saving. The asterisk restricts to primitive characters.

## 2. Computing the coefficients

Put $k_f=\mu(f)/\prod_{\ell\mid f}(\ell-2)$ for $(f,N)=1$. Uniformly for $f\le L^H$,
$$
         u_f=C k_f+o_{H}(1),\qquad
 C=\begin{cases}
       2 &\text{in (4)},\\
       \int_0^1 g'(u)^2\,du &\text{in (5)}.
    \end{cases}                                                      \tag{7}
$$
The implicit errors also depend on the fixed test.

For (4), fix $v$ coprime to $N$ and split $d=d_0 d_1$ with $d_0\mid\operatorname{rad}(v)$ and $(d_1,vN)=1$. The condition $f\mid[v^2,d]$ imposes on the part of $f$ supported on $v$ just that it divide $v^2$. Its remaining part $f_1$ must be squarefree and divide $d_1$. With $d_1=f_1 e$ the harmonic sum in $e$, restricted by $(e,vNf_1)=1$, gives
$$
         \frac{\mathfrak S(vNf_1)}T+O_A(L^{-A})
$$
by [Theorem 23, equation (13)](EvenPairTail.md#6-the-fixed-cutoff-with-unit-and-squarefree-restrictions) with log shift $\log(d_0 f_1)\ll_{H,J}\log L$. It is multiplied by $\mu(v)\mu(d_0)\mu(f_1)/(\phi(v^2)\phi(f_1))$. The leading term cancels for $v>1$ by summing over $d_0$. At $v=1$ the coefficient becomes $(L/T)k_f$ after normalization. The arbitrarily small log errors absorb all polylogarithmic multiplicities.

For (5) nonsquarefree $f$ give zero. For squarefree $f$ use
$\mathbf1_{f\mid m}=\sum_{j\mid f}\mu(j)\mathbf1_{(j,m)=1}$. For each $j$ the harmonic calculation (9) of Theorem 47 with excluded primes those of $Nj$ gives
$$
       \sum_{(m,Nj)=1}\frac{\beta_m}{\phi(m)}
           =\frac{\mathfrak S(Nj)}L\int_0^1 g'^2
                      +O_{H,g}(L^{-2}(\log L)^{O(1)}).
$$
That calculation concerns a divisor sum only, so the scale $L$ stays fixed while $N$ in the coprimality condition is multiplied by $j\le L^H$. Its estimates are uniform for excluded integers of this size. Now $\sum_{j\mid f}\mu(j)\mathfrak S(Nj)=S k_f$ by multiplication at the primes of $f$, and $\tau(f)=L^{o(1)}$ proves (7).

## 3. A uniform bound for the whole character sum

The key estimate is
$$
             \sum_{f\le L^H}\ \sum_{\chi\bmod f}^*|B_\chi|
                               \ll_{\delta,w}1.                     \tag{8}
$$
Here the lower threshold on $N$ may depend on $H$. On each dyad $[X,2X)$ of the first variable and for arbitrary complex coefficients $|\alpha_a|\le1$ on $\mathcal D$ we have
$$
       \sum_{f\le L^H}\sum_\chi^*
               \left|\sum_{a\asymp X}\alpha_a\chi(a)\right|^2
                                    \ll_\delta (X/L)^2.             \tag{9}
$$
The same holds for the dyads of primes $q$. To verify this for both supports, enlarge either to the integers in the dyad free of primes up to $N^{\delta/20}$. The extra $1/3$ in the minimum size is harmless. For any complex numbers $z_\chi$ majorize the sum of $|\sum z_\chi\chi(a)|^2$ over this enlarged set by inserting ordinary nonnegative upper sieve divisor sums at level $N^{\delta/3}$ and limit $N^{\delta/20}$. Use weights bounded by one on squarefree divisors. The diagonal entries of the resulting Gram matrix are $O_\delta(X/L)$ since the inserted weight is nonnegative and its unrestricted sum has that upper bound by the linear sieve for integers, including the floor errors.

For two different primitive characters their quotient is nonprincipal on the common units, of period at most $L^{2H}$. On each set of multiples of a sifting divisor it either vanishes or has zero mean per period. Thus every off-diagonal entry is $O(N^{\delta/3}L^{2H})$. There are $O(L^{2H})$ characters, so even the total absolute off-diagonal row sum is $o(X/L)$. This proves the dual norm bound. By duality and the upper bound $O_\delta(X/L)$ for the number of surviving integers we obtain (9).

Use Fourier inversion for the weight on each pair of dyads as before. For a given Fourier parameter, apply Cauchy to the character sum using (9) on the two factors. This gives $O_\delta(XY/L^2)$ before normalization, with $XY\asymp N$. There are $O(L)$ dyad pairs and the Fourier weight has finite absolute integral. The excluded $q\mid a$ rows cost $o(1)$ even summed over $O(L^{2H})$ characters. This proves (8).

## 4. Reassembling the local factors

For $N$ sufficiently large relative to fixed $R$ all $aq$ in (1) are units at the primes $\ell\le R$. For $\ell\nmid N$ we have
$$
  \frac{\ell-1}{\ell-2}\mathbf1_{\ell\nmid N-aq}
       =1-\frac1{\ell-2}\sum_{\substack{\chi\bmod\ell\\\chi\ne\chi_0}}
                                   \overline{\chi(N)}\chi(aq).
$$
The product in (1) therefore corresponds exactly to the characters in (6) with squarefree conductor supported on the indicated primes, with coefficients $k_f$. All these conductors are eventually below $L^H$. Every omitted nonzero coefficient has a prime factor of its conductor larger than $R$, hence $|k_f|\le1/(R-2)$ since the other factors have modulus at most 1. By (8) their total cost is $O_{\delta,w}(1/R)$, and the uniform errors in (7) contribute $o(1)$. This in fact gives (2) with $1/R$ in place of $R^{-1+\epsilon}$. For the upper bound first fix $g$ and then approximate $(1-4t)_+$ as in Theorem 47. The limiting upper multiplier is 4, with the tail bound proportional to $\int g'^2$. Also $K_R(b,c)$ is uniformly bounded in the successive limits by (8) and its finite expansion.

For (3), on $\mu(a)=-1$ the rank of $aq$ is even. The absolute error of replacing $P$ by $D$ on this part tends to zero under saturation by [Theorem 41, section 3](AllPrimeMultipliers.md#3-uniform-passage-to-the-central-cutoff-and-the-parity-estimate). On $\mu(a)=1$ the prime term belongs to the same-parity count and is negligible under saturation. These estimates apply before cancellation with either selected weight. This proves (3), also with $1/R$. $\square$

The method leaves unrestricted signs in the difference between the prime statistic and its comparison outside the saturation hypothesis. In particular domination by four times the local model gives no positive lower bound for an individual selected rectangle.
