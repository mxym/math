# Perfect-power tests on paired rows and a family that evades all of them

In the paired situation of [Theorem 14](FourRowBalance.md), let $v_p=hp+1$, $W=hN+1$, $Y_p=W/v_p=hR_p+1$. These are arithmetic tests on the proposed labels. No primality assumption on $R_p$ is needed to run them.

## 1. A certificate on each row

If $Y_p=z^d$ with $d\ge2$ and $z>h+1$, then
$$
                     1<\gcd(z-1,R_p)<R_p .                    \tag{1}
$$
Indeed $z-1$ divides $hR_p$ but is larger than $h$. Also $R_p=(z-1)(1+z+\cdots+z^{d-1})/h>z-1$. Thus each **distinct** detected row certifies another composite label. By [Theorem 6](PrimeTensor.md) their count is a lower bound for $S$ on formal systems. The same argument with $hp+1$ applies to small labels.

The test is unconditional. In particular if $Y_p>(h+1)^3$, a square or cube suffices. In the regime of Theorem 14 this size condition holds uniformly on genuine components for large $N$. Indeed $w(h)\le A$, $3A+\beta<1$ in its notation, and $Y_p\ge N/(2B)$. Thus no $Y_p$ there can be a square or cube. This consequence uses the rational $abc$ assumption of Theorem 14. For a formal model one may check the size inequality directly. For $h=2$, if every $Y_p$ is divisible by a prime other than 3 and is odd, **every** perfect power $Y_p$ meets (1), since its base is then at least 5.

## 2. A full family of false negatives

**Proposition 15 (unconditional arithmetic statement).** Fix $s\ge8$ and any finite trial-prime list $\mathcal Q$. There exist fixed pairwise coprime odd labels $P$ of size $s$, an integer $M\ge2$, and a vector $n^0$ with positive coordinates, with the following properties. For each vector $t\in\{1,\ldots,H\}^s$ put
$$
 n=n^0+Mt,\qquad W=\prod_{q\in P}q^{n_q},\quad N=(W-1)/2,\quad
 R_p=(W/(2p+1)-1)/2 .
$$
Every vector gives a strongly connected all-mixed formal system on $2s$ labels as in [CoprimeModels](CoprimeModels.md), with every $R_p$ composite, and no prime of $\mathcal Q$ dividing any label outside $P_0=\{3,5,7,11,13,19,23,47\}$. The limiting fraction of vectors on which **none** of the $Y_p$ is a perfect power is
$$
            \lim_{H\to\infty}\frac{\#\{t:\text{every }Y_p
                          \text{ avoids all proper powers}\}}{H^s}
             =\prod_{\ell\ {\rm prime},\,\ell\nmid M}
                   (1-s/\ell^s)>0 .                            \tag{2}
$$
In fact every prescribed subset of $P$ occurs with positive limiting frequency as the exact set of perfect-power hits. The fraction in (2) measures a particular progression of exponent vectors. It does not estimate prime frequency or density among even centers.

This extends the [one-parameter construction excluding perfect powers](../EACBalancedEscape.md) by allowing independently varying exponents, ensuring compositeness of **all** outside labels, and computing a joint frequency. The seed and the use of old outside labels as divisors come from [the earlier construction in this directory](CoprimeModels.md).

## 3. Fixing the divisors without fixing the exponents

Use $P$ from Section 1 of that construction. Put $F=\prod P$ and take an admissible seed $W_0=25F^{2m_0}$ from its Section 2, large enough that every quotient $W_0/v_p$ contains every label of $P$ with positive exponent and all $R_p^0=(W_0/v_p-1)/2$ exceed $\max P$. Write $a_p$ for the vector of exponents of $v_p=2p+1$ on the pairwise coprime labels $P$. Thus $n^0=2m_0\mathbf 1+2e_5$ is the vector of the seed, where $e_5$ is the unit coordinate at 5. Let $D=\prod_p R_p^0$.

Choose $M$ divisible by each of the following positive integers.

* Include 2, every $\ell-1$ for the finite set of odd primes $\mathcal L$ in [Section 2](CoprimeModels.md), and the orders modulo $D$ of each $q\in P$. These orders exist since $\gcd(F,D)=1$.
* Include, for each label $q\in P$, the largest $g_q$ such that $q$ itself is an integral $g_q$th power. This is the gcd of its ordinary prime exponents.
* Include the gcd of the absolute coordinate differences of $a_p-a_{p'}$ for each pair $p\ne p'$, meaning the gcd of the entries $|(a_p)_q-(a_{p'})_q|$ over $q$. These gcds are positive because $v_p\ne v_{p'}$.

Then $W\equiv W_0\bmod D$. Since $W/W_0$ is a multiple of no prime dividing $D$ and is 1 modulo $D$, the identity $2R_p+1=(2R_p^0+1)W/W_0$ gives $R_p^0\mid R_p$. The old divisor is proper because $W>W_0$. Further, $W\equiv1\bmod4$ and $W\equiv25\bmod\ell$ for every $\ell\in\mathcal L$. As in the seed proof, every $R_p$ is odd and coprime to $F$. A common prime of two outside labels would belong to $\mathcal L$ and would divide two of the differences $25-v_p$, impossible by construction. The trial conditions persist. The rows are $N-p=v_pR_p$ and $N-R_p=pY_p$, with every $Y_p$ using every member of $P$. This gives the required closure, connectivity and unit conditions.

## 4. Which powers are detected

For every $p$, the gcd of all pairwise differences among the eight $P_0$ coordinates of $n^0-a_p$ is 1. For $p\in P_0$ this follows by checking $v_p=7,11,15,23,27,39,47,95$. For each added label $u$ we have $v_u=3F_{\rm old}^{2a}$, so the entries at 3 and 7 differ by 1. Thus for any prime $\ell\mid M$ at least one of those eight coordinates of $n-a_p$ is nonzero modulo $\ell$. These coordinates are exponents of actual primes. No $Y_p$ is an $\ell$th power for such $\ell$.

For a prime $\ell\nmid M$, the inclusion of the $g_q$ in $M$ and pairwise coprimality imply
$$
     Y_p\text{ is an }\ell\text{th power}
     \quad\Longleftrightarrow\quad n\equiv a_p\bmod\ell .
$$
The map $t\mapsto n$ is invertible modulo $\ell$, and the $s$ forbidden vectors are distinct by the pairwise gcd condition. Hence the factor $1-s/\ell^s$ in (2). For any finite selection of primes, the Chinese remainder theorem gives the product of their factors as the limiting fraction. Every proper power is a power of some prime order.

To pass to all primes, all entries of $n-a_p$ are positive and bounded by $C H$ for a fixed $C$. No prime $\ell>CH$ contributes. For $\ell\le CH$ each forbidden vector catches at most $(H/\ell+1)^s\le ((1+C)H/\ell)^s$ points. Thus the normalized contribution from $\ell>L$ is at most $s(1+C)^s\sum_{j>L}j^{-s}$, tending to zero uniformly in $H$. This proves (2), and the product is positive since $s<2^s$ and the sum of the removed fractions converges.

To prescribe a subset, allocate a different prime $\ell\nmid M$ to each desired hit and fix the corresponding residue. At those primes all other labels automatically avoid hits. At all remaining primes exclude the residue vectors of the labels meant to avoid hits. The same product and tail proof gives positive frequency for this restricted event. The limiting frequency of the exact subset exists by inclusion-exclusion over the finitely many labels.

On the subfamily (2), all $s$ outside labels still have known proper divisors, so the score satisfies $S\ge s$ under the local functional rules. Even ruling out every proper power of each $Y_p$ leaves this obstruction. [The checker](check_paired_powers.py) verifies the finite input and small examples. It does not evaluate the limiting frequency empirically.

## 5. An explicit progression with eight small primes

Take $P=P_0$, $n^0=58\mathbf1+2e_5$ and the eight **prime** divisors
$$
               2203,\ 53,\ 599,\ 83,\ 5171,\ 163,\ 9767,\ 1061
$$
of the corresponding seed labels in order. We can preserve just these divisors in place of the full seed labels. The seed also avoids every prime through 47 in its outside labels, covering every possible prime divisor of a difference of two small labels. To retain those exclusions it is enough to preserve $W$ modulo $17,29,31,37,41,43$ since the other odd primes through 47 belong to $P_0$. Use the least common multiple of $q-1$ over these six primes and the eight displayed divisors:
$$
                        M=27305321359254578640.
$$
The period is applied separately to each exponent. The seed values need not coincide with 25 modulo the six primes, since the required exclusions are checked directly at the seed. All $g_q$ and the pairwise vector gcds are 1. The least prime not dividing $M$ is 17. Hence the limiting fraction **caught** by any of the eight power tests in this progression is at most
$$
  \sum_{\ell\nmid M\ {\rm prime}}\frac8{\ell^8}
  \ \le\ 8\left(\frac1{17^8}+\int_{17}^{\infty}t^{-8}\,dt\right)
  =\frac{192}{48830302087}<4\cdot10^{-9}.
$$
All eight outside labels are composite throughout. This bound uses the tailored progression above. In particular it carries no implication about the reliability of the test on an unrestricted input distribution.
