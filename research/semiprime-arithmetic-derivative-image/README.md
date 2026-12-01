# Distinct arithmetic derivatives of semiprimes and their collision scale

Research note with a written proof and exact finite checks. This version has not received independent whole-proof review or external peer review.

For a semiprime $n=pq$, with primes $p\le q$ including equality, its arithmetic derivative is $p+q$. Define
$$
 r_X(s)=\#\{p\le q:\ p,q\text{ prime},\ pq\le X,\ p+q=s\},
 \qquad I(X)=\#\{s:r_X(s)>0\}.
$$
Each representation corresponds to a different semiprime. Let $B_1$ be the Meissel–Mertens constant for primes, defined by $\sum_{p\le x}p^{-1}-\log\log x\to B_1$. All logarithms below are natural.

**Theorem 1 (distinct values).** One has
$$
 I(X)=\frac X{\log X}
 \left(\log\log\log X+B_1+
       \frac{\log\log\log X}{\log\log X}
       +O\!\left(\frac1{\log\log X}\right)\right),                 \tag{1}
$$
and
$$
 \#\{s:r_X(s)\ge2\}\ll\frac X{\log X\,\log\log X}.                 \tag{2}
$$
Thus almost every distinct value, counted uniformly among the image, has exactly one representation. Among semiprime inputs, on the other hand, the fraction whose value has exactly one representation tends to zero, by (1) and Landau's semiprime asymptotic.

**Theorem 2 (ordered collision pairs).** Set
$$
 {\cal C}=\prod_{\ell\text{ prime}}\left(1+\frac1{(\ell-1)^3}\right).
$$
Then the number of ordered pairs of **different** representations of the same value satisfies
$$
 \sum_s r_X(s)\bigl(r_X(s)-1\bigr)
       \sim \frac{64{\cal C}}{3}\frac{X^{3/2}}{(\log X)^4}.        \tag{3}
$$
For unordered pairs the constant is half as large. For a uniformly drawn ordered collision pair, its common value divided by $\sqrt X$ converges in law to the density
$$
 \frac34 L(z)^2\,dz,\qquad
 L(z)=
 \begin{cases}
   z/2,&0\le z\le2,\\
   (z-\sqrt{z^2-4})/2,&z>2 .
 \end{cases}                                                    \tag{4}
$$
In particular, asymptotically half the collision pairs have common value at most $2\sqrt X$. In (2), collided values are counted once each; (3) instead weights each value by the number of ordered pairs it supports.

## 1. A weighted bound for pairs of translated primes

For each nonzero integer $h$ put
$$
 {\mathfrak S}(h)=\prod_{\ell\mid |h|}(1+1/\ell)
                 =\sum_{\substack{d\mid |h|\\d\ {\rm squarefree}}}\frac1d .
$$
The prime pair upper-bound sieve gives $O(V{\mathfrak S}(h)/(\log V)^2)$ integers $1\le q\le V$ with $q,q+h$ both prime, uniformly for positive even $h=O(V)$, more than enough for both applications below. This is the slope-one case of Li–Pan, p. 139, equation (3). For positive odd $h$ at most one pair exists, since one prime must be $2$. We only use upper bounds, not prime pair asymptotics.

For each prime $r$,
$$
 \sum_{\substack{p<r\\p\ {\rm prime}}}{\mathfrak S}(r-p)
 \ll \frac r{\log(2r)}.                                         \tag{5}
$$
Expand the divisor sum. For $d\le\sqrt r$, the modulus $d$ is coprime to $r$. Brun–Titchmarsh bounds the number of primes $p<r$ in the reduced class $r\bmod d$ by $O(r/(\phi(d)\log r))$, with $d=1$ covered by the prime-counting bound. Thus the weighted sum is bounded by convergence of $\sum_{d\ {\rm squarefree}}1/(d\phi(d))$. For $d>\sqrt r$, forget primality: the numbers $p=r-kd$, $k\ge1$, have at most $r/d$ possibilities. Their weighted contribution is $O(\sqrt r)$. This proves (5). In particular,
$$
 \sum_{\substack{p<r\le Z\\p,r\ {\rm prime}}}\mathfrak S(r-p)
   \ll Z^2/(\log(2Z))^2\quad(Z\ge2),                              \tag{6}
$$
by the prime-counting bound and the monotonicity for large $r$ of $r/\log(2r)$.

## 2. Counting the distinct values

Put $Z=\lfloor(\log X)(\log\log X)\rfloor$. The number of representations with smaller prime $p\le Z$ is
$$
 \begin{aligned}
 N_Z(X)&=\sum_{p\le Z}\bigl(\pi(X/p)-\pi(p-1)\bigr)\\
 &=\frac X{\log X}
   \left(\sum_{p\le Z}\frac1p+
     O\!\left(\frac{\log Z+\log\log(3Z)}{\log X}\right)\right)
     +O(Z^2).
 \end{aligned}                                                 \tag{7}
$$
Here $Z<\sqrt X$ for large $X$. The prime number theorem in the form $\pi(y)=y/\log y+O(y/\log^2 y)$ applies uniformly to $y=X/p$. Expanding $1/\log(X/p)$ about $1/\log X$ costs the indicated error by $\sum_{p\le Z}(\log p)/p\ll\log Z$. Partial summation of the same prime number theorem estimate gives $\sum_{p\le Z}p^{-1}=\log\log Z+B_1+O(1/\log Z)$. The errors in (7) are smaller than $X/(\log X\,\log\log X)$.

With smaller prime fixed, every value occurs at most once. If two smaller primes $p<r\le Z$ give the same value, the larger prime of the second representation is $q\le X/r$ and $q+r-p$ is also prime. By the pair bound, there are at most
$$
 O\!\left(\frac{X}{r(\log X)^2}\mathfrak S(r-p)\right)
$$
such coincidences for these $p,r$, including the odd-gap case. By (5), the total is
$$
 \frac{X}{(\log X)^2}\sum_{\substack{r\le Z\\r\text{ prime}}}
       \frac{O(1)}{\log(2r)}
 \ll\frac{XZ}{(\log X)^2(\log(2Z))^2}
 \ll\frac{X}{\log X\,\log\log X}.                               \tag{8}
$$
For the middle inequality split at $\sqrt Z$ and use the prime-counting upper bound. Pair counts bound overcounting because a value of multiplicity $k$ contributes $k-1\le\binom k2$ extra copies.

Every representation with smaller prime $p>Z$ has value at most $\sqrt X+X/Z$, since $p\le\sqrt X$ and $q\le X/p$. They can add at most $O(X/(\log X\,\log\log X))$ distinct values, and can create collisions at no more than that many distinct values. Equations (7)–(8) prove (2) and
$$
 I(X)=\frac X{\log X}
          \left(\log\log Z+B_1+O(1/\log\log X)\right).
$$
Since $\log Z=\log\log X+\log\log\log X+o(1)$, expanding $\log\log Z$ gives (1). The correction $\log\log\log X/\log\log X$ is larger in order than the displayed error.

## 3. A different scale for collision pairs

Let $Y=\sqrt X$ and use integer variables $(s,a,b)$, where $a,b$ are the smaller primes of the two representations and $s$ is the common value. The four prime forms are
$$
                    a,\quad s-a,\quad b,\quad s-b.               \tag{9}
$$
The domain has $0<a,b\le s/2$, $a(s-a)\le X$, and $b(s-b)\le X$. The diagonal $a=b$ must be removed in (3); in any box with $s\le RY$ for fixed $R$ it contributes just $O_R(Y^2)$ unweighted. Equal primes within a representation are allowed and occur on the boundaries $a=s/2$ or $b=s/2$.

The system (9) has Green–Tao complexity at most one: for a form involving $a$, group the two forms involving $b$ together and put the other $a$-form alone, and conversely. Neither group spans the target form. The unconditional complexity-one case of the Main Theorem of Green–Tao counts the joint von Mangoldt weights in any fixed scaled box. The local factor for each prime $\ell$ is
$$
 \beta_\ell
 =\frac{(\ell-1)^2+(\ell-1)(\ell-2)^2}{\ell^3}(1-1/\ell)^{-4}
 =1+\frac1{(\ell-1)^3}.                                         \tag{10}
$$
Indeed, for $s=0\bmod\ell$ the smaller-prime coordinates can be any two nonzero residues, whereas for each nonzero $s$ neither coordinate can be $0$ or $s$. This also holds at $\ell=2$. The local deviations are absolutely summable and the product is positive.

The weighted theorem extends to our bounded non-convex domain by interior and exterior finite box approximations: the polynomial boundaries have zero three-dimensional volume and the weights are nonnegative. First restrict $s\le RY$ and all four forms to be at least $\eta Y$ for fixed $\eta>0$. All four logarithms are $\log Y+O_{R,\eta}(1)$. Tuples with a proper prime power in any form have total weight $o_R(Y^3)$: there are $O_R(\sqrt Y\log Y)$ possible proper powers for that form and $O_R(Y^2)$ other coordinate choices, each with total weight at most $O_R((\log Y)^4)$. The prime count in the truncated region is therefore its scaled volume times $\mathcal C Y^3/(\log Y)^4$, up to $o_{R,\eta}(Y^3/(\log Y)^4)$. To remove the lower cutoff, tuples with any form at most $Y^{1/2}$ number at most $O_R(Y^{5/2})$ trivially. For the other prime tuples with a form below $\eta Y$, their unweighted count is bounded by $16/(\log Y)^4$ times the von Mangoldt weighted count over the thin strip, whose scaled volume is $O_R(\eta)$. Send $Y\to\infty$ first and then $\eta\downarrow0$. The same argument applies when $s/Y$ lies in any fixed subinterval of $[0,R]$.

In normalized coordinates $(z,u,v)=(s/Y,a/Y,b/Y)$, at fixed $z$ each smaller coordinate ranges independently over an interval of length $L(z)$ from (4). For $z\le2$ the product condition holds on $0\le u\le z/2$; for $z>2$ the interval ends at the smaller root of $u(z-u)=1$. Thus the archimedean mass per unit $z$ is $L(z)^2$, and
$$
 \int_0^2 L(z)^2\,dz=\frac23,\qquad
 \int_2^\infty L(z)^2\,dz
 =\int_0^1 t^2(t^{-2}-1)\,dt=\frac23,                            \tag{11}
$$
where the second identity uses $z=t+1/t$.

To control all sums rather than a bounded range, fix $R>2$ and use dyadic ranges $S<s\le2S$ above $RY$. Each smaller prime in a collision is at most $W=2X/S$ because its larger partner is at least $s/2$. We only count different smaller primes. For fixed $a\ne b$, the larger primes $s-a,s-b$ obey the pair upper bound at size $2S$, giving $O(S\mathfrak S(a-b)/(\log S)^2)$ options. Summing by (6), the range contributes
$$
 \ll\frac{S W^2}{(\log S)^2(\log(2W))^2},
$$
whenever it is nonempty. For $RY\le S\le X^{3/4}$, both logarithms are comparable to $\log X$ for fixed $R$ and large $X$; summing yields $O(X^{3/2}/(R(\log X)^4))$. For $S>X^{3/4}$, the trivial integer count $O(SW^2)=O(X^2/S)$ per range sums to $O(X^{5/4})$. This bounds the tail uniformly and lets $R\to\infty$. Equations (10)–(11) give total mass $(4/3){\cal C}Y^3/(\log Y)^4$ to leading order, which equals the expression in (3). The fixed-interval counts and the tail bound give (4).

## Prior work and finite checks

- E. J. Barbeau, [*Remarks on an arithmetic derivative*](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/remarks-on-an-arithmetic-derivative/1FD7F09AD3972692FC97BB23A21D0BD8), *Canad. Math. Bull.* **4** (1961), gives the derivative and Leibniz identity underlying $D(pq)=p+q$. [OEIS A102084](https://oeis.org/A102084) studies the maximum product for a given even prime sum, not these counts under a common finite product bound. No pointwise binary Goldbach formula is assumed here.
- H. L. Montgomery and R. C. Vaughan, [*The large sieve*](https://doi.org/10.1112/S0025579300004708), *Mathematika* **20** (1973), Theorem 2, is the Brun–Titchmarsh input. The prime-pair upper bound is in H. Li and H. Pan, [*The Romanoff theorem revisited*](https://www.impan.pl/shop/en/publication/transaction/download/product/82975), *Acta Arith.* **135** (2008), p. 139, equation (3). The weighted prime-form asymptotic is B. Green and T. Tao, [*Linear equations in primes*](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p08-p.pdf), *Ann. of Math.* **171** (2010), Main Theorem, p. 1763, at complexity one, a case also accessible to the classical circle method. The specific product truncation, the distinct-value cutoff, and the limiting collision scale are the subjects of this note.
- Finite enumeration at $X=500,4{,}000,25{,}000,100{,}000,500{,}000,2{,}000{,}000$ checked the image and pair bookkeeping. At the largest cutoff there were $407{,}284$ semiprime inputs, $208{,}972$ distinct values, $45{,}189$ values with multiplicity at least two, and $4{,}234{,}956$ ordered collision pairs. An independent loop over pairs of smaller primes reproduced the exact collision counts for the first four cutoffs. Direct local enumeration checked (10) on $132{,}803$ residue triples at the first twelve primes. These finite checks do not establish any asymptotic estimate.
