# Maier oscillations for the ordinary \(k\)-almost primes

Write \(\Omega(n)\) for the number of prime factors of \(n\), **counted with multiplicity**. Fix an integer \(k\ge2\) and a real \(A>1\). Let
\[
 S_k(x,y)=\#\{x<n\le x+y:\Omega(n)=k\},\qquad
 d_k(X)=\frac{(\log\log X)^{k-1}}{(k-1)!\log X}.
\]
Let \(\omega\) denote the Buchstab function and \(\gamma_E\) Euler's constant. In particular \(E_2=\{n:\Omega(n)=2\}\) includes prime squares and imposes no restriction on the sizes of the two primes.

**Theorem.** For
\[
 F_{k,A}(x)=\frac{S_k(x,(\log x)^A)}{(\log x)^A d_k(x)}
\]
we have, along integer \(x\),
\[
 \limsup_{x\to\infty}F_{k,A}(x)\ \ge\ e^{\gamma_E}\sup_{u>A}\omega(u)>1,
 \qquad
 \liminf_{x\to\infty}F_{k,A}(x)\ \le\ e^{\gamma_E}\inf_{u>A}\omega(u)<1.
 \tag{1}
\]
Moreover, for every sufficiently large \(X\), there are at least \(X^{1-o(1)}\) starting integers \(x\in[X,2X]\) with \(F_{k,A}(x)>1+\delta_+\), and at least \(X^{1-o(1)}\) with \(F_{k,A}(x)<1-\delta_-\), with some fixed \(\delta_\pm>0\). Here a notation such as “at least \(X^{1-o(1)}\)” means that for every fixed \(\varepsilon>0\) the count is at least \(X^{1-\varepsilon}\) for sufficiently large \(X\); it does not assert a positive proportion of starts.

We prove a matrix average with exact Buchstab multiplier for every fixed \(u>A\). The extra point compared with a prime-only Maier matrix is that almost primes can occur in **nonunit columns**; their total contribution must be bounded without assuming that the sample integers are all rough.

## 1. The modulus and its uniform prime-progression estimates

Put \(L=\log X\). Take \(Y\) a positive integer with \(Y\sim L^A\), set \(z=Y^{1/u}\), and define
\[
 Q_0=\prod_{\ell\le z,\ \ell\ {\rm prime}}\ell.
\]
Thus \(z=L^{A/u}(1+o(1))=o(L)\) and \(\log Q_0\sim z\) by the prime number theorem. Use the Landau–Page theorem to select the at most one primitive real nonprincipal character of conductor \(f\le Q_0\) with a real zero \(\beta>1-c_0/\log(3Q_0)\), for a sufficiently small fixed \(c_0>0\). If this character exists and \(f\mid Q_0\), remove the largest prime divisor \(b\) of \(f\) and set \(Q=Q_0/b\); otherwise set \(Q=Q_0\). The character is then absent from every divisor \(d\mid Q\). Any other exceptional zero in a modulus \(d\mid Q\) has \(1-\beta_d\ge c_0/\log(3Q_0)\).

If a prime \(b\) was removed, \(b/\log z\to\infty\). Indeed, for any fixed \(C>0\), \(b\le C\log z\) would imply \(\log f\le\sum_{\ell\le C\log z}\log\ell=O_C(\log z)\), since \(f\mid Q_0\) is squarefree. Then \(f\le z^{C'}\) for fixed \(C'\), and Siegel's bound \(1-\beta\gg_\varepsilon f^{-\varepsilon}\), for a sufficiently small fixed exponent, rules out \(1-\beta<c_0/\log(3Q_0)\asymp z^{-1}\) for all sufficiently large \(X\). This conclusion may be ineffective. Deletion changes the rough count below \(Y\) by at most \(Y/b=o(Y/\log z)\). Consequently Buchstab's fixed-\(u\) asymptotic and Mertens's product theorem give
\[
 \Psi_Q(Y):=\#\{1\le j\le Y:(j,Q)=1\}
   =(\omega(u)+o(1))Y/\log z,\qquad
 Q/\varphi(Q)\sim e^{\gamma_E}\log z.
 \tag{2}
\]
Also \(Q=\exp((1+o(1))z)\), so \(Y\ll Q=X^{o(1)}\). The convention of allowing or excluding a prime exactly at the real cutoff \(z\) changes the count by at most \(Y/z\).

We use the following consequence of [Thorner–Zaman, Corollary 1.4](https://arxiv.org/html/2108.10878v2). For \(t\) between two positive constant multiples of \(X/m\), with \(1\le m\le(2X)^{(k-1)/k}\), and any \(d\mid Q\), the weighted prime sum \(\vartheta(t;d,c)\) in each unit class \(c\) is
\[
 \vartheta(t;d,c)=t/\varphi(d)+O_{k,A,u}\bigl(\epsilon_X t/\varphi(d)\bigr),
 \qquad \epsilon_X=\exp(-c_1 L^{\nu}),
 \tag{3}
\]
for some fixed \(c_1,\nu>0\). Indeed \(t\gg_k X^{1/k}\) and \(d\le Q=X^{o(1)}\) give \(t\ge d^{12}\). The two error terms of Corollary 1.4 have exponents of magnitude at least a constant times \(L^{1-A/u}\) and \(L^{3/5}/(\log L)^{1/5}\) respectively. A remaining local exceptional term \(t^{\beta_d}/\beta_d\) is \(O(t\exp(-c_2 L^{1-A/u}))\) by the choice of \(Q\); here such \(\beta_d\) is bounded away from zero by the local exceptional-zero criterion. This proves (3), with \(d=1\) following from the ordinary prime number theorem with its classical error term (or the one unit class mod \(2\)). The constants are uniform in \(d,c,m\). Partial summation over any interval \((a_m,b_m]\) with \(X/m\le a_m<b_m\le2X/m\) now gives
\[
 \#\{a_m<q\le b_m:q\text{ prime},\ q\equiv c\bmod d\}
 =\frac1{\varphi(d)}\int_{a_m}^{b_m}\frac{dt}{\log t}
    +O_{k,A,u}\left(\frac{\epsilon_X X}{mL\varphi(d)}\right).
 \tag{4}
\]
The error in (4) is absolute on the full \(X/m\) scale, not relative to the possibly tiny integration interval.

## 2. Unit columns of the matrix

Use the rows \((rQ,rQ+Y]\) for integers \(r\) with \(X\le rQ\le2X-Y\). There are \(R=X/Q+O(1)\) such rows. In a fixed column \(1\le j\le Y\), the entries differ from all the integers in \((X,2X]\) congruent to \(j\bmod Q\) by at most \(O(1)\) boundary entries. The total cost \(O(Y)\) is \(o(RYd_k(X))\).

Apart from at most \(O_k(X^{1-1/k})\) integers in \((X,2X]\), every \(E_k\) member has a unique largest prime occurring only once. In fact any member with largest prime repeated has \(q^2\mid n\) for a prime \(q\ge X^{1/k}\), and summing \(2X/q^2\) over all integers \(q\ge X^{1/k}\) yields that bound. Since the rows are disjoint and \(Q=X^{o(1)}\), their total contribution is \(o(RYd_k(X))\). We therefore count the other members by their unique representation \(n=mq\), where \(\Omega(m)=k-1\), \(q>P^+(m)\), and \(q\) is prime. In particular the admissible prime interval is
\[
 a_m=\max(X/m,P^+(m)),\qquad b_m=2X/m.
\]
In this note an \(m\) is called admissible when \(\Omega(m)=k-1\) and \(a_m<b_m\). Since \(P^+(m)\ge m^{1/(k-1)}\), admissible \(m\) satisfy \(m<(2X)^{(k-1)/k}\), as required in (4). For \(m\) admissible put \(J_m=\int_{a_m}^{b_m}dt/\log t\); uniformly \(J_m\ll_k X/(mL)\).

The elementary bounds from sums of prime reciprocals give
\[
 \sum_{m\ {\rm admissible}}1/m\ll_k(\log L)^{k-1},\qquad
 \sum_{\substack{m\ {\rm admissible}\\ (m,Q)>1}}1/m
       \ll_k (1+\log\log z)(\log L)^{k-2}.
 \tag{5}
\]
One can enlarge the sums to all ordered lists of \(k-1\) primes \(\le2X\). For the second sum at least one entry is a prime \(\le z\), giving the special factor \(O(1+\log\log z)\) instead of \(O(\log L)\). This proof includes repeated primes in \(m\).

For a unit column \(j\), necessarily \((m,Q)=1\), and for each such \(m\), \(q\equiv j m^{-1}\bmod Q\) is a unit class. By (4) its column total, with largest-prime repeats still excluded, is
\[
 \frac{1}{\varphi(Q)}\sum_{\substack{m\ {\rm admissible}\\(m,Q)=1}} J_m
     +O_{k,A,u}\left(\frac{\epsilon_X X (\log L)^{k-1}}{L\varphi(Q)}\right).
 \tag{6}
\]
The unrestricted sum of \(J_m\) is \((1+o(1))X d_k(X)\), by (4) at \(d=1\), (5), and [Landau's asymptotic for \(\Omega(n)=k\)](https://arxiv.org/abs/1401.2694) on \((X,2X]\); the count of largest-prime repeats is \(o(Xd_k(X))\). Removing the nonunit \(m\)'s changes this sum by
\(O_k(X(1+\log\log z)(\log L)^{k-2}/L)=o(Xd_k(X))\), again by (5). Thus (6) is \((1+o(1))X d_k(X)/\varphi(Q)\) uniformly in unit columns. By (2), the contribution of these columns to the average row count is
\[
 (e^{\gamma_E}\omega(u)+o(1))Yd_k(X).
 \tag{7}
\]

## 3. The nonunit columns are lower order

For admissible \(m\), set \(g=(m,Q)\). The largest prime \(q\) exceeds all primes dividing \(Q\), since \(q\ge X^{1/k}\). For \(g>1\), the congruence \(mq\equiv j\bmod Q\) requires \(g\mid j\) and \((j/g,Q/g)=1\); when these conditions hold, they specify one unit class of \(q\) modulo \(Q/g\), because \((m/g,Q/g)=1\). This uses squarefreeness of \(Q\), not squarefreeness of \(m\) or \(n\). Let
\[
 C(g)=\#\{1\le j\le Y:g\mid j,\ (j/g,Q/g)=1\}.
\]
By (4), the total contribution of these \(m\) to the row average is
\[
 \ll_{k,A,u}\frac{Q}{L}\sum_{\substack{m\ {\rm admissible}\\g>1}}
          \frac{C(g)}{m\varphi(Q/g)}
 \ll_{k,A,u}\frac{\log z}{L}\sum_{\substack{m\ {\rm admissible}\\g>1}}
          \frac{g C(g)}{m},
 \tag{8}
\]
using \(Q/\varphi(Q/g)\le gQ/\varphi(Q)\).

Put \(\eta=(u-1)/3>0\). If \(g\le z^{u-\eta}\), then \(Y/g\ge z^\eta\) and
\[
 C(g)\ll_{k,u} Y/(g\log z).
 \tag{9}
\]
For (9), count integers up to \(T=Y/g\) free of the primes \(\le z_1=z^{\min(\eta/4,1/2)}\) dividing \(Q/g\). At most \(k\) primes up to \(z_1\) are missing from these sieve conditions: at most \(k-1\) from \(g\), and at most one deleted in choosing \(Q\). The [dimension-one upper bound sieve](https://ford126.web.illinois.edu/sieve2023.pdf#page=18), e.g. Theorem 2.4 with density \(1/\ell\) at included primes, bounds this count by \(O_k(T/\log z_1+z_1)\); each divisibility remainder is at most \(1\), and the missing factors change the Mertens product by a bounded factor depending on \(k\). As \(z_1\le T^{1/4}\) and \(\log z_1\asymp_u\log z\), this yields (9). These small \(g>1\) contribute at most \(O_{k,A,u}(Y(1+\log\log z)(\log L)^{k-2}/L)=o(Yd_k(X))\) to (8).

If \(g>z^{u-\eta}\), the case \(k=2\) is impossible since \(g\le z\). For \(k\ge3\), choose a fixed \(\tau>0\) so small that \(1+(k-2)\tau<u-\eta\). There must be at least two different primes in \((z^\tau,z]\) dividing \(g\): otherwise its at most \(k-1\) distinct prime factors would give \(g\le z^{1+(k-2)\tau}\). Since
\(\sum_{z^\tau<\ell\le z}1/\ell=O_\tau(1)\), enlarging again to ordered prime lists yields
\[
 \sum_{\substack{m\ {\rm admissible}\\g>z^{u-\eta}}}1/m\ll_{k,u}(\log L)^{k-3}.
\]
Here the trivial \(C(g)\le Y/g\) suffices in (8), giving \(O_{k,A,u}(Y(\log z)(\log L)^{k-3}/L)=o(Yd_k(X))\). This argument handles also \(g>Y\), which simply gives no columns. Combining (7)–(9) with the boundary and repeated-largest-prime estimates proves the matrix identity
\[
 \frac1R\sum_r S_k(rQ,Y)
   =(e^{\gamma_E}\omega(u)+o(1))\,Yd_k(X).
 \tag{10}
\]

## 4. Extracting both signs in each large block

Taking the maximum row for any fixed \(u>A\) and \(Y=\lfloor L^A\rfloor\) proves the lower bound \(e^{\gamma_E}\omega(u)\) for the limsup in (1). Indeed \((\log(rQ))^A\ge Y\) and the normalizations compare as \(1+o(1)\) uniformly for \(rQ\in[X,2X]\). Taking the minimum row with \(Y=\lceil(\log(2X))^A\rceil\) proves the upper bound \(e^{\gamma_E}\omega(u)\) for the liminf, by the reverse containment of the test windows. Now take the supremum and infimum over fixed \(u>A\). The strict inequalities follow from the classical fact that \(\omega(u)-e^{-\gamma_E}\) changes sign for arbitrarily large \(u\), used already by Maier; see also [Cheer–Goldston](https://doi.org/10.1090/S0025-5718-1990-1023043-8).

Fix one \(u_+>A\) with \(e^{\gamma_E}\omega(u_+)>1\), and put a threshold strictly between \(1\) and this multiplier. The rich rows above that threshold times \(Yd_k(X)\) number \(\gg R d_k(X)\), because the total surplus over the threshold is bounded by their number times the trivial row bound \(Y\). With one \(u_->A\) of the opposite sign and a threshold strictly between \(e^{\gamma_E}\omega(u_-)\) and \(1\), the poor rows below it number \(\gg R\), by bounding the number of other rows by the sum of all row counts divided by the threshold. The \(o(1)\) normalizations allow fixed smaller margins \(\delta_\pm\) for the windows of exact length \((\log x)^A\). As \(R=X^{1-o(1)}\) and \(d_k(X)=X^{-o(1)}\), these are the asserted lower bounds on the number of starting points.

## 5. Prior work and scope

- [Maier, *Primes in short intervals*](https://doi.org/10.1307/mmj/1029003189) supplies the row/column method and the prime-only Buchstab oscillation. Here the new point needed for the ordinary \(E_k\) sequence is the summed estimate for nonunit columns, not a new Buchstab oscillation result. For \(E_2\) only (9) is needed; the large-\(g\) rule retains the full \(u>A\) range for fixed \(k\).
- [Granville–Soundararajan, *An uncertainty principle for arithmetic sequences*](https://annals.math.princeton.edu/2007/165-2/p06) give a general short-interval/arithmetic-progression discrepancy alternative and also consider the multiplicatively weighted sequence \(v^{\Omega(n)}\), fixed \(0<v<1\), in their arithmetic-progression examples. That is not a coefficientwise two-sided short-interval statement for \(1_{\Omega(n)=k}\) with the \(E_k\) normalization above.
- [Pandey–Woo](https://arxiv.org/abs/2304.14267) extend Maier's argument to finite-complexity linear patterns of primes in small boxes. Primality of the largest factor of \(n\) with its complementary factor varying is a different statistic. [Matomäki–Teräväinen](https://arxiv.org/abs/2207.05038), Theorem 1.1, give almost-everywhere lower bounds for products of two primes of a specified factor size at window length \((\log x)^{2.1}\). That is a complementary result about typical intervals, not relative oscillation in the full \(E_2\) count; the exceptional intervals proved here need not be typical.

The directly checked sources do not state (1) or the matrix identity (10) for the ordinary fixed-\(k\) sequence. No uniformity in growing \(k,A,u\), exact extremal constants, density-one distribution, or lower bound on how many intervals are empty is claimed.
