# Not every rational has an eventually periodic star-binary expansion

Research note, 1 December 2026. Author checked.

A star-binary expansion of \(x\) is an equality \(x=\sum_{n\ge1}n\epsilon_n2^{-n}\) with \(\epsilon_n\in\{0,1\}\), in the terminology of [Borwein–Loring (1990)](https://www.cecm.sfu.ca/~pborwein/PAPERS/P46.pdf). On printed p. 390 they noted that they could not rule out the possibility that all rationals have periodic star-binary expansions, and discussed a long sample of the greedy digits of \(1/3\). In fact **no rational in \((0,2)\) whose reduced denominator has a square-free odd part greater than one has any eventually periodic star-binary expansion**. In particular every star-binary expansion of \(1/3\) is aperiodic. Such expansions do exist: the two child remainder intervals overlap at every step, as proved in the companion note. This holds for every choice of digits, not just the greedy choice. Ordinary binary expansions are not affected.

A stronger result gives an exact finite list, for each specified odd reduced denominator, of the possible residue classes modulo \(\mathbb Z[1/2]\) which contain a rational admitting an eventually periodic star-binary expansion. For instance, among rationals with odd reduced denominator \(9\), the only possible classes are \(1/9+\mathbb Z[1/2]\) and \(-1/9+\mathbb Z[1/2]\), and both occur. Thus \(2/9\) has no eventually periodic star-binary expansion either, despite its non-square-free denominator.

This note does not determine the cardinality of any of these aperiodic fibers. In particular it does not answer whether some rational has continuum many representations, the separate question in [Erdős #261](https://www.erdosproblems.com/261). The measure and dimension statements in the [companion note](erdos261-star-binary-fibers-generic-perfect-zero-dimensional.md) are about different questions.

## 1. Valuation calculation

Let \(u_1,\ldots,u_d\) be one block of the eventually periodic tail, with least period \(d\). Extend this tail backwards in the same phase to make a purely periodic word from index 1, and let \(x_0\) be its star-binary value. The original value differs by \(x-x_0\in\mathbb Z[1/2]\), since only finitely many binary digits were changed. In particular \(x\) and \(x_0\) have the same negative valuations at all odd primes, and the same odd part of the reduced denominator.

If the periodic word is constant, \(x_0\) is \(0\) or \(2\), so \(x\) is a dyadic rational. Otherwise put
\[
 D=2^d-1,\quad E=\sum_{j=1}^d u_j2^{d-j},\quad
 F=\sum_{j=1}^d j\,u_j2^{d-j},\qquad
                  \frac{E}{D}=\frac{a}{q}\quad\text{in lowest terms}.
\]
Since the word is nonconstant, \(0<E<D\) and \(q>1\) is odd. The fraction \(a/q\) is the value of the standard repeating binary word. Its smallest ordinary binary period is \(\operatorname{ord}_q(2)\): an ordinary period \(d'\) implies \(q\mid 2^{d'}-1\); conversely this divisibility yields an ordinary binary word of period \(d'\), which must be the same expansion by uniqueness for a nondyadic rational. Thus \(d=\operatorname{ord}_q(2)\). Grouping the star-binary series into blocks and summing the geometric and differentiated geometric series gives
\[
 \begin{aligned}
 x_0&=\sum_{j=1}^d \sum_{k\ge0} (j+kd)u_j2^{-j-kd}\\
    &= \frac{F}{D}+\frac{dE}{D^2}.                          \tag{1}
 \end{aligned}
\]
If a different phase convention places the block immediately after a prefix of length \(M\), the corresponding scaled remainder is \((ME+F)/D+dE/D^2\); the argument below is unchanged. We use the purely periodic form to evaluate residue classes.

For each prime \(p\mid q\), put \(e_p=v_p(q)\) and \(t_p=\operatorname{ord}_p(2)\). If \(v_p(d)<e_p\), then
\[
 v_p(dE/D^2)=v_p(d)-e_p-v_p(D)<-v_p(D)
                       \ \le\ v_p(F/D).
\]
Consequently the second term cannot cancel with the first, and its negative valuation also cannot change upon adding a dyadic rational. The elementary odd-prime lifting-the-exponent identity for \(2^{t_p}\) and exponent \(d/t_p\) gives \(v_p(D)=v_p(2^{t_p}-1)+v_p(d)\), since \(p\nmid t_p\). Thus in this case
\[
 v_p(\operatorname{den} x)
      = e_p+\gamma_p,\qquad
 \gamma_p:=v_p(2^{\operatorname{ord}_p(2)}-1)\ge1.            \tag{2}
\]
Here \(\operatorname{den} x\) is the reduced positive denominator.

In particular, (2) holds for the largest prime \(p\) dividing \(q\). To see this, the order \(d\) is the least common multiple of the orders modulo the prime powers of \(q\); the order modulo \(r^f\) divides \(r^{f-1}(r-1)\). When \(r<p\) this number is not divisible by \(p\); when \(r=p\) its \(p\)-valuation is \(e_p-1\). Thus \(v_p(d)\le e_p-1\). It follows that \(p^2\mid \operatorname{den} x\), proving the square-free obstruction. The same calculation shows that an eventually periodic expansion of a dyadic rational, if there is one, must have a constant tail.

## 2. Finite classification of classes and the denominator \(9\)

For a rational \(x\), write \(b\) for the odd part of \(\operatorname{den} x\). If there is no odd prime \(p\) with \(p^2\mid b\), then a periodic tail must be constant, and only the dyadic class is possible, for \(b=1\). Otherwise let \(P\) be the largest prime \(p\) with \(p^2\mid b\). The largest prime of \(q\) is at most \(P\). For each odd prime \(p\le P\) define
\[
 C_p=\max_{\substack{p<r\le P\\r\ {\rm prime}}}v_p(r-1)
            \quad\text{(zero for an empty range)}.
\]
If \(e_p=v_p(q)>0\), the same order calculation now gives \(v_p(d)\le\max(e_p-1,C_p)\). If \(e_p>C_p\), condition (2) applies, so \(e_p=v_p(b)-\gamma_p\le v_p(b)-1\). If \(e_p\le C_p\), we already have a bound. In either case
\[
            q\ \mid\ \prod_{\substack{3\le p\le P\\p\ {\rm prime}}}
                         p^{\max\{C_p,v_p(b)-1,0\}}.        \tag{3}
\]
This bounds the denominator of the *ordinary binary value of the repeated word*, not the denominator of a finite prefix.

For the precise class statement, enumerate the divisors \(q>1\) of the product in (3) and all reduced \(a/q\in(0,1)\). For each pair repeat the ordinary binary word for \(a/q\) from the first position and compute \(x_0\) from (1). Keep those whose reduced denominator has odd part \(b\), recording their residue class modulo \(\mathbb Z[1/2]\). Each recorded class contains the explicitly given pure periodic value, and every eventually periodic expansion of a rational with that odd denominator yields a class on the list, by the backward extension argument. Thus the class list is exact. This is not a test that every member of a recorded class admits a periodic tail; changing finitely many digits permits only restricted dyadic changes, and the argument supplies no bound on the needed prefix length for a prescribed \(x\).

For \(b=9\), (3) forces \(q=3\), so only \(1/3\) and \(2/3\) can supply the ordinary binary word. The two purely periodic words \(01\) and \(10\) give \(x_0=8/9\) and \(10/9\), respectively, by (1). Their classes are precisely \(\pm1/9+\mathbb Z[1/2]\), and \(2/9\) belongs to neither. For example \(2/9-1/9=1/9\) and \(2/9+1/9=1/3\) are not dyadic.

A finite check of (2) at the largest prime and of (3) for every prime was also made on all \(16{,}220\) nonconstant binary words of least period at most \(13\), using exact rational values from (1). The proof does not use this enumeration.
