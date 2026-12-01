# The small-ratio tail for initial divisor sums

**Research note, 1 December 2026.** This note concerns the lower tail, not existence of an exact limiting distribution for the least-input ratio.

Write the divisors of \(n\) in increasing order. For \(j\ge0\) less than the number of divisors of \(n\), let \(P_j(n)\) be the sum of all but the \(j\) largest divisors. For \(b\in\{0,1\}\), a positive value \(P_j(n)-b\) is a prefix in the convention including 1 (\(b=0\), Erdős Problem 1054) or excluding 1 (\(b=1\), the second question of Problem 468). For real \(t\ge1\), let \(E_b(t)\) be the set of positive integers \(N\) with some \(N=P_j(n)-b\) and \(n\le N/t\). Put \(S(n)=\sigma(n)/n\), and let \(A(u)\) be its limiting survival function. All densities in this note are normalized by the number of positive integers at most a cutoff, not by the number of represented integers.

**Theorem A (different output values).** For some absolute \(c>0\), as \(t\to\infty\),
\[
 c\,\frac{A(t+1)}{t}
 \ \le\ \underline d(E_b(t))
 \ \le\ \overline d(E_b(t))
 \ \le\ (1+O(t^{-2}))\,\frac{A(t+1)}{t}, \qquad b=0,1.        \tag{1}
\]
The lower bound uses only \(P_1(n)-b=s(n)-b\), where \(s(n)=\sigma(n)-n\). In particular, both densities are of order \(A(t+1)/t\), where
\[
 A(u)=\exp\{-e^{u e^{-\gamma}}(1+O(u^{-2}))\}.
\]
Neither equality of the two densities nor a sharp multiplicative constant is asserted.

**Theorem B (with multiplicities).** Let \(W_{b,\ge j}(t)\) be the \(X\to\infty\) limit of \(1/X\) times the number of pairs \((n,k)\) with \(k\ge j\), \(0<P_k(n)-b\le X\), and \(P_k(n)-b\ge tn\). For each fixed \(j\ge0\) this limit exists. Put \(H_j=\sum_{i=1}^j1/i\), with \(H_0=0\). Then, as \(t\to\infty\),
\[
          W_{b,\ge j}(t)=(1+O_j(t^{-2}))\frac{A(t+H_j)}{t}.
                                                               \tag{2}
\]
The same estimate holds when exactly \(j\) divisors are omitted. This is a count of witnesses, not of distinct output integers. In fact, the full-prefix outputs have density zero, despite their higher witness count. More quantitatively, in Theorem A, the sets of outputs with any qualifying witness and with a qualifying \(s(n)-b\) witness have an upper-density difference at most \((1+O(t^{-2}))A(t+3/2)/t\) in the sense of the upper density of their set difference.

**Prior work.** The November 6, 2026 manuscript of [Chae, Fraiture, Hou, Kovač, Kudeba, Shakov and Vidal](https://www.ehou.me/assets/erdos-1054-prefix-sums-of-divisors.pdf), linked on [Hou’s research page](https://www.ehou.me/) if the direct PDF does not open, Theorems 1.1 and 1.2, proves a uniform doubly-exponential upper bound in a power of \(t\) and a positive lower density for every fixed threshold, respectively, developing earlier observations of [Tao](https://www.erdosproblems.com/forum/thread/1054) and [Kovač](https://web.math.pmf.unizg.hr/~vjekovac/files/Erdos_problem_1054.pdf). Its Lemmas 2.1–2.4 use reciprocal cofactors and the zero-density range of \(\sigma\), and Proposition 7.1 obtains limiting mean representation counts. These statements are not new here. Our additional results are the hierarchy at the sharp shifted abundance thresholds and matching upper and lower *orders* for the distinct-output lower tail. The lower bound refines their §4.3–4.5 sieve and collision argument, itself based on [Luca and Pomerance](https://math.dartmouth.edu/~carlp/LucaPomeranceAA.pdf). The new selection uses the full abundance-tail mass of smooth parts, and the collision estimate is kept absolute by bounding the *rough part* of each intermediate aliquot sum.

## 1. The upper bound and the witness hierarchy

Use Davenport's atomless limiting law \(\mu\) of \(S(n)\) and [Weingartner, Theorem 1](https://arxiv.org/abs/1011.4262), in particular
\[
             A(u)=\mu([u,\infty))
                  =\exp\{-e^{u e^{-\gamma}}(1+O(u^{-2}))\}.
                                                               \tag{3}
\]
No density estimate uniform in \(X\) and \(t\) is inferred from (3).

If \(n/e\) is the final divisor of a prefix, the involution \(d\mapsto n/d\) gives its sum divided by \(n\) as
\[
     G_e(n)=\sum_{\substack{d\mid n\\ d\ge e}}\frac1d,
     \qquad e\mid n .
\]
The number of largest divisors omitted is the number of divisors below \(e\). Put \(V(n)=\sum_{d\mid n}d^{-1/2}\), so \(G_e(n)\le V(n)/\sqrt e\). A witness with output at least \(tn\) consequently has \(e\le V(n)^2/t^2\), for either value of \(b\). Every fixed positive integer moment of \(V\) has a bounded mean, uniformly in the cutoff. Indeed the mean of \(V^r\) is at most
\[
       \sum_{d_1,\ldots,d_r\ge1}
                  \frac{\prod_i d_i^{-1/2}}{\operatorname{lcm}(d_1,\ldots,d_r)}
           =\prod_p(1+O_r(p^{-3/2}))<\infty.
\]
For the local estimate, all exponent vectors other than zero contribute at most \(p^{-1}\) times \((1-p^{-1/2})^{-r}-1\). In particular Hölder's inequality gives the following bound. If a set of inputs \(B\) has upper density \(a\), the limsup normalized number of all its qualifying witnesses is at most
\[
        C_q t^{-3}a^{\,1-1/q} \qquad(q\ge2\ \text{a fixed integer}).        \tag{4}
\]
Indeed \(n\le X/t\), and the count per input is at most \(V(n)^2/t^2\); apply the mean bound for \(V^{2q}\).

For clarity, existence of the limit with the extra cutoff on the number omitted follows by the same fixed-cofactor argument as Chae et al., Proposition 7.1. For fixed \(e\), the residue class modulo \(\operatorname{lcm}(1,\ldots,e)\) determines whether \(e\mid n\), the number of divisors below \(e\), and the constant \(c_e=\sum_{d\mid n,d<e}1/d\). On each eligible class \(G_e(n)=S(n)-c_e\). A limiting finite measure for \(S(n)\) restricted to that class exists: truncate its divisor sum at a fixed bound, giving a periodic function, and use the uniform mean tail bound \(\sum_{d>D}d^{-2}\). The restricted limit is dominated by \(\mu\), hence atomless. Jointly with \(n/X\) there is product convergence with Lebesgue measure on \([0,1]\), by applying each fixed-class distribution limit also at every cutoff \(vX\), \(0<v\le1\). Thus the endpoint inequalities \(G_e(n)-b/n\ge t\) and \((n/X)G_e(n)-b/X\le1\) have a limit: the boundaries of their limiting inequalities have zero product measure. For the perturbation \(b/n\), one first discards \(n\le \varepsilon X\) for fixed \(e\) and then sends \(\varepsilon\downarrow0\). The total contribution from \(e>E\), divided by \(X\), is uniformly \(O(t^{-5}/E)\): it requires \(V(n)^2>t^2E\), so its count per input is at most \(V(n)^4/(t^4E)\). This proves the asserted limits for at least or exactly \(j\) drops.

Let \(L_j=\operatorname{lcm}(1,\ldots,j)\), with \(L_0=L_1=1\). On multiples of \(L_j\), the \(j\) largest divisors are \(n/1,\ldots,n/j\). The formula \(P_j(n)=n(S(n)-H_j)\) holds whenever this prefix is nonempty. Empty or single-1 outcomes cannot meet the threshold for large \(n\). The complement of \(L_j\mid n\) has a much smaller high-abundance tail: for each fixed \(p^a\mid L_j\) with \(a>0\), multiplication \(n\mapsto pn\) increases \(S(n)\) by a factor at least \(\rho_{p,a}>1\) whenever \(v_p(n)<a\). This follows from the finitely many strictly increasing ratios of successive finite geometric sums of \(p^{-1}\). The map is injective and takes the cutoff \(Z\) to at most \(pZ\); hence the upper density of \(\{S(n)\ge u,\ p^a\nmid n\}\) is at most \(pA(\rho_{p,a}u)\). A finite union over the prime power factors of \(L_j\) bounds the complement by \(O_j(A(\rho_j u))\) for some \(\rho_j>1\) if \(L_j>1\). When \(L_j=1\) the complement is empty.

Exactly \(j\) drops therefore have limiting density of pairs
\[
         I_j(t)=\int_{[t+H_j,\infty)}\frac{1}{v-H_j}\,d\mu(v)          \tag{5}
\]
up to an error \(O_j(A(\rho_j t)/t)\), omitting the error if \(L_j=1\). To see this, first count formal values \(n(S(n)-H_j)-b\) on all inputs. The product-distribution argument gives (5). On inputs where \(L_j\nmid n\), both the formal count and the actual \(j\)-drop count have at most one witness per input and require \(n\le X/t\) and \(S(n)\ge t\). The preceding complement density bound gives the stated error. The error is negligible relative to \(A(t+H_j)/t\) by (3). Also
\[
 I_j(t)\le A(t+H_j)/t,\qquad
 I_j(t)\ge
  \frac{A(t+H_j)-A(t+H_j+1/t)}{t+1/t}.
\]
Formula (3) shows that the ratio \(A(u+1/t)/A(u)\) is \(O_j(t^{-2})\) at \(u=t+H_j\): the positive change \(e^{e^{-\gamma}/t}-1\) in the outer exponent is of order \(1/t\), larger than the relative errors \(O_j(t^{-2})\). Hence \(I_j(t)=(1+O_j(t^{-2}))A(t+H_j)/t\).

On inputs divisible by \(L_{j+1}\), every witness dropping at least \(j+1\) forces \(S(n)\ge t+H_{j+1}\). Use (4) with \(q\) so large that \((1-1/q)e^{e^{-\gamma}/(j+1)}>1\). Then (3) makes the upper bound negligible relative to \(A(t+H_j)/t\), even after multiplication by any fixed power of \(t\). Off these multiples apply the same argument as for \(L_j\). This proves (2).

The range of \(\sigma\) has density zero, as in Chae et al., Lemma 2.4. Indeed for any fixed positive integer \(a\), the reciprocals of the primes \(p\equiv-1\bmod a\) have divergent sum. Any such prime exactly dividing \(n\) forces \(a\mid \sigma(n)\); the Chinese remainder theorem applied to increasingly many of these primes shows that the complementary set of inputs has density zero. Since \(\sigma(n)\le X+b\) implies \(n\le X+b\), the output count is at most \(X/a+o_a(X)\); let \(a\to\infty\). Neither the shift \(b=1\) nor restricting to large ratios increases the density. All other witnesses drop at least one divisor, so (2) at \(j=1\) proves the upper bound in (1). Outputs missed by single-drop witnesses must come from full prefixes or drops of at least two; applying (2) at \(j=2\) proves the stated upper bound for the difference.

## 2. Selecting all the useful smooth-part classes

It remains to prove the distinct-output lower bound. This refines the selection in Chae et al., §4, while retaining their three separated prime ranges and arithmetic collision argument. In this section \(t\) is sufficiently large and fixed as \(X\to\infty\). Write \(u=t+1\). Fix \(\varepsilon=\varepsilon_t\in(0,1/4)\) so that \(A(u+\varepsilon)\ge0.9A(u)\), possible by continuity. By (3), for sufficiently large \(t\), the interval \([u+\varepsilon,u+1]\) has \(\mu\)-mass at least \(0.8A(u)\).

Put \(y(v)=\log\log v/\log\log\log v\), \(Y=y(X^{1/120})\), and let \(\Delta(Y)=\prod_{p\le Y}(1-1/p)\). Let \(D_Y(n)\) be the largest divisor of \(n\) supported on primes at most \(Y\). For fixed \(Y\), the limiting probability of \(D_Y(n)=d\) is \(\Delta(Y)/d\) for \(Y\)-smooth \(d\). This follows by specifying finitely many prime valuations by the Chinese remainder theorem; the probabilities sum to 1. Under this probability law the distribution of \(S(d)\) converges to \(\mu\) as \(Y\to\infty\). In fact, \(S(n)-S(D_Y(n))\) is nonnegative with upper mean at most \(\sum_{r>Y}r^{-2}\), because it consists of reciprocal divisors having a prime factor above \(Y\). Taking the cutoff in \(n\) first, this bounds the probability of any fixed discrepancy, and gives convergence at every endpoint of the atomless law. Also the mean of \(\log d\) under the law is \(\sum_{p\le Y}(\log p)/(p-1)=O(\log Y)\) by Chebyshev's estimate. Markov now implies that a fixed exponent \(a=a(t)\), possibly very large, can be chosen such that the collection of \(Y\)-smooth \(d\le Y^a\) satisfying
\[
                 u+\varepsilon\le S(d)\le u+1
\]
has combined probability at least \(c_1 A(u)\) for all large \(X\), with \(c_1>0\) absolute. By Mertens' theorem, this is equivalent to
\[
               \sum_{d\ {\rm selected}}\frac1d\gg A(u)\log Y.            \tag{6}
\]

For each such \(d\), take \(k\) in \(X^{1/120}<k\le X^{1/60}\) with \(D_Y(k)=d\) and \(S(k/d)\le2\). Then choose primes
\[
 X^{1/15}<r\le X^{1/12},\qquad
 X^{7/20}<q\le X^{11/30},\qquad
 X/(2m)<p\le X/m,\quad \ell=rk,\quad m=q\ell,\quad n=pm.                \tag{7}
\]
The representation is unique since the ranges of large factors are disjoint and \(k\) is smaller than all these primes. In particular \(n\in(X/2,X]\), \(m\le X^{7/15}\), \(\ell\le X^{1/10}\), \(m>X^{17/40}\), \(q>m^{7/9}\), and all four integers \(k,\ell,m,n\) have smooth part \(d\), abundance at least \(S(d)\), and abundance at most \(3S(d)\) for sufficiently large \(X\). The last bound follows from \(S(k)\le2S(d)\) and the factors \(1+1/p,1+1/q,1+1/r\) tending uniformly to 1.

Before arithmetic exclusions, the number in each class \(d\) is \(\gg X/(d\log Y)\) with absolute constant. To verify this, count \(k=dv\) with \(v\) coprime to the primorial up to \(Y\). Complete periods give a harmonic sum
\[
 \sum_{\substack{X^{1/120}<k\le X^{1/60}\\ D_Y(k)=d}}\frac1k
     = \frac{\Delta(Y)}{120d}\log X + O\bigl(e^{O(Y)}X^{-1/120}\bigr).
\]
The error is uniformly negligible for \(d\le Y^a\), with \(a\) held fixed. Of these \(k\), those with \(S(v)>2\) have harmonic weight \(O(\log X/(dY))\), by majorizing their indicator by \(S(v)-1\) and expanding the divisor sum. Its nontrivial divisors exceed \(Y\), and summing \(1/v\) over multiples of each such divisor bounds the contribution by \(O((\log X)/d)\sum_{j>Y}j^{-2}\). The surviving harmonic sum is still \(\gg\log X/(d\log Y)\). Each \(p\)-interval in (7) contains \(\gg X/(m\log X)\) primes uniformly by the prime number theorem, and each of the two power windows for \(q,r\) has reciprocal-prime mass bounded below by an absolute positive constant. This proves the class bound. The corresponding upper bound, both for the total count and the harmonic sums over \(k\) or \(m\), also follows from complete periods and the upper prime estimates; the harmonic sums are \(\ll\log X/(d\log Y)\). All constants here are absolute once \(X\) is sufficiently large depending on \(a\).

We impose the density-one exclusions of Chae et al., Lemma 4.4 (from Luca–Pomerance), exactly as in their Lemma 4.6. For \(v=k,\ell,m,n\) require
\[
 \gcd(v,\sigma(v))=d,\quad D_Y(s(v))=d,\quad
 v_\pi(\sigma(v))>v_\pi(v)\ \ (\pi\le Y),\quad
 P^-(s(v)/d)>y(v).
                                                               \tag{8}
\]
For the intermediate \(m\), additionally require
\[
 \pi^2\nmid s(m)\quad(y(m)<\pi\le m^{10/27},\ \pi\ {\rm prime}),
 \qquad \sum_{\substack{\pi\mid\sigma(m)\\ \pi>(\log\log X)^2}}\frac1\pi\le1.
                                                               \tag{9}
\]
The first condition in (9) uses \(P^+(m)=q>m^{7/9}\). To align the smooth parts in (8), discard \(k\) with a prime factor in \((Y,y(X)]\); the reciprocal-prime sum over this interval is \(o(1)\) since its length is \(O(1/\log\log\log X)\) and \(Y\to\infty\). The usual density-zero exceptional sets remain negligible on the family (7): if \(\#(B\cap[1,Z])=o(Z)\), then \(\sum_{b\le Z,\ b\in B}1/b=o(\log Z)\). The upper bound for the \(p\) count, the bounded reciprocal-prime sums, and uniqueness of the separated representations of \(\ell\) and \(m\) show that excluding any intermediate \(k,\ell,m\) in \(B\) discards \(o(X)\) candidates even before restriction to the selected classes. An exception at \(n\) directly costs \(o(X)\). The discard for primes in \((Y,y(X)]\) has harmonic weight \(o(\log X)\) at \(k\) by summing over multiples of those primes, so it also costs \(o(X)\).

Finally, use [Pollack, Theorem 1.4](https://www.pollack-math.net/EGPSnote-IJM.pdf), as in Chae et al. Lemma 4.6, to impose \(S(s(m))\le S(m)+1\), again with \(o(X)\) loss. As \(d\) is the full \(Y\)-smooth part of \(s(m)\) and \(S(m)\le3S(d)\), multiplicativity gives the crucial absolute estimate
\[
                    S(s(m)/d)\le 4.                            \tag{10}
\]
Thus the large abundance of the small-prime part does not enter as a constant in the collision bound.

Discard the selected classes for which more than half their original candidates were lost. Their original total is \(o(X)\), so (by the initial absolute lower bound in each class) their reciprocal sum is \(o(\log Y)\). For fixed \(t\) the positive mass \(A(u)\) is constant in this comparison. Denote the remaining candidate sets by \({\cal C}_d\). They still satisfy (6) over the retained \(d\), and \(\#{\cal C}_d\gg X/(d\log Y)\) with absolute constant.

## 3. The absolute collision bound

Here is the dependence check for the adaptation of Chae et al., Proposition 4.8. In their notation the role of their intermediate \(n\) is played by \(m\) here. For a retained class let \(R_d(w)=\#\{n\in{\cal C}_d:s(n)=w\}\). We show
\[
                    \sum_w R_d(w)^2\ll \frac{X}{d\log Y}                \tag{11}
\]
with an absolute constant (the threshold on \(X\) may depend on \(t,a\)). The diagonal term is already bounded by the complete-period estimate for the \(d\) class. For an off-diagonal pair \(n=pm,\ n'=p'm'\), the equation is
\[
       p s(m)+\sigma(m)=p' s(m')+\sigma(m'), \qquad m\ne m'.
\]
The case \(m=m'\) forces \(p=p'\). Also \(\sigma(m)\ne\sigma(m')\): otherwise \(p s(m)=p's(m')\), and both primes exceed both \(s(m),s(m')\) since \(p,p'\gg X^{8/15}\) and \(s(m),s(m')=O_t(X^{7/15})\). This forces \(p=p'\), then \(s(m)=s(m')\) and \(m=m'\).

Write \(dh=\gcd(s(m),s(m'))\), \(A_1=s(m)/(dh)\), \(A_2=s(m')/(dh)\), \(A_3=|\sigma(m)-\sigma(m')|/(dh)\). These are positive integers and \(\gcd(A_1,A_2)=1\). Standard two-form upper-bound sieve, as in Luca–Pomerance (3.7) or Chae et al. (4.15)–(4.17), gives
\[
  \ll \frac{Xdh}{mm'(\log X)^2}\,
         \frac{A_1}{\phi(A_1)}
         \frac{A_2}{\phi(A_2)}
         \frac{A_3}{\phi(A_3)}                                     \tag{12}
\]
prime pairs for fixed \(m,m'\). The parameter runs in an interval of length at most \(T=Xdh/(m s(m'))\). The two affine forms have slopes \(A_2,A_1\), are primitive whenever there is a pair (their prime values exceed their slopes), and have nonzero determinant of absolute value \(A_3\). The fixed upper bound \(s(m')\ll_t m'\) and \(mm'\le X^{14/15}\) imply \(T\ge X^{1/30}\) once \(X\) is large depending on \(t\); the lower bound \(s(m')\ge m'\) gives \(T\le Xdh/(mm')\). These place absolute constants in (12).

Here \(A_1,A_2,h\) are divisors of one or both \(s(m)/d,s(m')/d\). For each such divisor \(v\), (10) gives
\[
 \frac{v}{\phi(v)}\le\zeta(2)S(v)\le4\zeta(2),\qquad
   \sum_{h\mid s(m')/d}\frac{\tau(h)}h\le S(s(m')/d)^2\le16.          \tag{13}
\]
The first inequality follows prime by prime; the divisor-sum inequality follows by counting ordered pairs of divisors whose product divides the given integer. These replace the ratio-dependent constants in the earlier proof.

The prime factors of \(A_3\) at most \((\log\log X)^2\) contribute \(O(\log Y)\) by Mertens; those exceeding \(\log X\) contribute \(O(1)\), since \(A_3\ll_t X^{7/15}\). Among the middle primes remove those dividing \(\sigma(m)\) or \(s(m')\). The removed Euler factors are \(O(1)\) by (9) and (13): the middle primes exceed \(Y\), so the latter factors lie in \(s(m')/d\). Denote the remaining product of prime powers by \(A_3^*\). Thus (12) is at most an absolute multiple of
\[
    \frac{X\log Y}{(\log X)^2}\frac{dh}{mm'}\frac{A_3^*}{\phi(A_3^*)}.
                                                               \tag{14}
\]
We record the two gcd ranges to check that no dependence on \(t,a\) is reintroduced.

If \(h>X^{10/33}\), \(q s(\ell)+\sigma(\ell)=s(m)\) implies that \(\sigma(\ell)\) and \(s(\ell)\) are units modulo \(h\): a common prime in the first case would divide \(\sigma(m)\) and \(s(m)\), hence \(d\), and the second case reduces to the first. The same holds for \(\ell'\). Also \(m\equiv m'\pmod h\) because \(h\) divides both \(s(m),s(m')\) and \(\sigma(m)-\sigma(m')\). Eliminating \(q,q'\) gives
\[
          s(\ell')\ell \sigma(\ell)-s(\ell)\ell'\sigma(\ell')
                         \equiv0\pmod h.
\]
Its absolute value is \(O_t(X^{3/10})<X^{10/33}\), so it vanishes. Hence \(\ell+\ell^2/s(\ell)=\ell'+(\ell')^2/s(\ell')\). From (8), \(\gcd(\ell^2,s(\ell))=d\) and likewise for \(\ell'\): valuations at primes in \(d\) agree between \(\ell\) and \(s(\ell)\), and all other common prime factors are absent. Equality modulo the integers gives equal reduced denominators \(s(\ell)/d=s(\ell')/d\), then the increasing quadratic gives \(\ell=\ell'\). The primes \(q\ne q'\) are in the same class modulo \(h\). For fixed \(q'\), taking \(q>q'\) gives \(\sum 1/q\ll(\log X)/h\). Sum over \(h\mid s(q'\ell)\) at cost \(\tau(s(q'\ell))=X^{o(1)}\), sum \(1/q'\) over its bounded reciprocal-prime window, and sum \(\ell^{-2}\ll X^{-1/15}\) over \(\ell\ge X^{1/15}\). Even using \(A_3^*/\phi(A_3^*)\ll\log\log X\), (14) totals \(dX^{14/15+o(1)}=o(X/(d\log Y))\), uniformly for \(d\le Y^a\) for fixed \(a\). Bounds involving \(t\) here are absorbed by the strict power inequalities, not by the main constant.

For \(h\le X^{10/33}\), (9) and \(m>X^{17/40}\) ensure \(h\) is squarefree: a prime squared in \(h\) would exceed \(m^{20/27}>X^{17/54}>X^{10/33}\). Fix \(m',h,k\). The requirements \(m\equiv \sigma(m)\equiv m'\pmod h\) determine \(qr\) and \(q+r\) modulo \(h\) since \(k,\sigma(k)\) are units by (8). Over each prime dividing \(h\) there are at most two ordered root pairs of the resulting quadratic; there are at most \(\tau(h)\) ordered residue pairs modulo \(h\).

In one such pair, set \(V^*(qr)=\sum_{\pi\mid A_3^*}1/\pi\). As in (4.19) of Chae et al., the Euler factor in (14) is at most \(C(1+V^*(qr)\log\log X/\log Y)\): for \(V^*\le1\) use \(-\log(1-\pi^{-1})\le 2/\pi\); otherwise Mertens bounds the product over the entire middle range. Uniformly for fixed \(r\) in its class, a middle prime \(\pi\mid A_3^*\) fixes one possible class of \(q\bmod\pi\) from \((q+1)\sigma(kr)\equiv\sigma(m')\pmod\pi\). The coefficient is a unit since \(\pi\nmid\sigma(m)\), and \(\pi\nmid h\) since \(\pi\nmid s(m')\). The modulus \(h\pi\le X^{10/33}\log X\) is separated by a fixed power from \(X^{7/20}\). The Brun–Titchmarsh inequality and partial summation bound the reciprocal \(q\) sum by \(O(1/(h\pi))\) using (13); a nonreduced class contains no qualifying prime. The unweighted analogue is \(O(1/h)\). Hence including \(V^*\) adds at most \(O(1/(h(\log\log X)^2))\) before multiplying by the reciprocal \(r\) sum. For \(h\le X^{1/20}\) one has \(r>X^{1/15}>h\), so a nonreduced \(r\)-class contributes zero: any common prime factor would be a proper divisor of \(r\). A reduced class has sum \(O(1/h)\) by Brun–Titchmarsh and (13). For \(h>X^{1/20}\) even counting integers gives \(O(X^{-1/15}+\log X/h)=O(\log X\,X^{-1/20})\). We conclude that the weighted \(1/(qr)\) sum in one residue pair is
\[
         O(h^{-2})\quad(h\le X^{1/20}),\qquad
         O((\log X)X^{-1/20}/h)\quad(X^{1/20}<h\le X^{10/33}),
\]
with absolute constants. The extra factor \(\log\log X/\log Y\) costs less than the \((\log\log X)^{-2}\) saving.

Substitute these bounds and \(\sum 1/k\ll\log X/(d\log Y)\) into (14), multiplying by the number \(\tau(h)\) of residue pairs. For \(h\le X^{1/20}\) the resulting fixed-\((m',h)\) contribution is \(O(X\tau(h)/(m'h\log X))\). Sum it with (13) and then \(\sum 1/m'\ll \log X/(d\log Y)\). For the medium range the contribution is \(O(X^{19/20}\tau(h)/m')\), with \(\sum_{h\mid s(m')/d}\tau(h)\le \tau(s(m'))^2=X^{o(1)}\); the result is negligible compared with \(X/(d\log Y)\). This establishes (11).

## 4. Distinct outputs and the final rescaling

Apply Cauchy–Schwarz in each retained class: \(\#{s({\cal C}_d)}\ge (\#{\cal C}_d)^2/\sum_w R_d(w)^2\gg X/(d\log Y)\). Images belonging to distinct \(d\) are disjoint because \(d=D_Y(s(n))\). Thus by (6) their union has size \(\gg X A(t+1)\) with absolute constant. Every associated \(n\) satisfies \(S(n)\ge t+1+\varepsilon\), so \(s(n)-b\ge tn\) for both \(b\) for all sufficiently large \(X\). Also \(s(n)-b\le 3(t+2)X\le 6tX\) for \(t\ge 2\). Translating the values by the same \(b\) preserves distinctness. Replacing \(X\) by \(Z/(6t)\) gives the positive absolute lower bound in (1) for every sufficiently large \(Z\) at each fixed \(t\).

Thus \(X\) (or \(Z\)) tends to infinity with \(t\) fixed before any further \(t\)-asymptotics. The proof does not give a finite-cutoff approximation uniformly in growing \(t\), does not address the large-ratio tail, and does not prove the existence of an exact density of \(E_b(t)\).

## Finite checks

As arithmetic checks separate from the limiting argument, we enumerated the divisors of every \(1\le n\le10{,}000\). Reflection and the omitted-count identity were checked on all \(93{,}668\) nonempty prefixes. The harmonic shift identity was checked for all \(27{,}866\) eligible \((n,j)\) with \(0\le j\le9\), \(L_j\mid n\), and \(j<\tau(n)\). The divisor inequality in (13) was checked for all \(93{,}668\) pairs of \(n\) and a divisor of \(n\), and smooth/rough multiplicativity was checked on \(31{,}535\) applicable triples using cutoffs \(2,3,5,7,11,13\). At the small illustrative cutoff \(X=10{,}000,\ t=2\), the counts for exactly \(0,1,2\) drops are \(1049,86,8\) when \(b=0\), and \(1046,84,6\) when \(b=1\); no larger drop qualifies at this cutoff. The finite data do not test the large-\(t\) asymptotics.

## References

- H. Davenport, *Über numeri abundantes*, Preuss. Akad. Wiss. Sitzungsber. (1933), 830–837, the continuous distribution of the abundance ratio; [Pollack, Proposition 1.6](https://www.pollack-math.net/EGPSnote-IJM.pdf), gives a precise statement.
- A. Weingartner, [The distribution functions of \(\sigma(n)/n\) and \(n/\phi(n)\), II](https://arxiv.org/abs/1011.4262), *J. Number Theory* **132** (2012), 2907–2921, Theorem 1.
- F. Luca and C. Pomerance, [The range of the sum-of-proper-divisors function](https://math.dartmouth.edu/~carlp/LucaPomeranceAA.pdf), *Acta Arith.* **168** (2015), 187–199, Lemmas 2.1, 2.2, 2.5 and §3.
- P. Pollack, [Some arithmetic properties of the sum of proper divisors and the sum of prime divisors](https://www.pollack-math.net/EGPSnote-IJM.pdf), *Illinois J. Math.* **58** (2014), 125–147, Theorem 1.4.
- H. Chae, J. Fraiture, E. Hou, V. Kovač, C. Kudeba, A. Shakov and D. Vidal, [On the first occurrence of an integer as a prefix sum of divisors](https://www.ehou.me/assets/erdos-1054-prefix-sums-of-divisors.pdf), November 6, 2026 manuscript, in particular Theorems 1.1–1.2, §4.3–4.5 and Proposition 7.1. The [October revision and verification record](https://github.com/PrincipiaMathOrg/math-solutions/tree/main/erdos1054/ep1054) are separately archived.
