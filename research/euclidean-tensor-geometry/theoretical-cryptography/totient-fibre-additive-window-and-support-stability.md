# An additive bound and prime-support stability for extreme totient fibres

The first-order theorem for Erdős #694 is due to Liam Price and GPT-5.5 Pro, not claimed here. This note has been checked by its author. The additive constant below is not claimed optimal, and the sharpness of the support inequality is for unrestricted supports, not for equal-totient pairs.

## 1. Statements and antecedents

Write
\[
 R(X)=\max_{\phi(a)=\phi(b)\le X} b/a
\]
over positive integers \(a,b\), with Euler's function \(\phi\), and let \(\gamma\) be Euler's constant. [Erdős #694](https://www.erdosproblems.com/694), from [Erdős, Astérisque 61 (1979), p. 80](https://www.numdam.org/article/AST_1979__61__73_0.pdf#page=8), asked for this extreme ratio. [Price/GPT-5.5 Pro, Totient fibre extremes, Theorem 2.1](https://github.com/Shashi456/erdos-formalizations/blob/main/Erdos/P694/proof.tex) gives \(R(X)\sim e^\gamma\log\log X\). Their [Lean development, §2 lower construction](https://raw.githubusercontent.com/Shashi456/erdos-formalizations/main/Erdos/P694/Proof.lean) also spells out the equal-totient construction with a single prime \(\ell\), its supported quotient, and a common radical correction. We generalize that construction to a product of suitably chosen primes and control its height. In the notation above we prove
\[
 -e^\gamma\log(17/5)\ \le\
 \liminf_{X\to\infty}\{R(X)-e^\gamma\log\log X\}
 \ \le\
 \limsup_{X\to\infty}\{R(X)-e^\gamma\log\log X\}
 \ \le\ 0. \tag{1}
\]
For comparison, the single-prime construction directly using the smooth-modulus exponent \(12/5\), with the same elementary radical height bound recorded in their proof, gives the weaker lower constant \(-e^\gamma\log(19/5)\). These are two computations of the consequences of constructions, not a comprehensive claim about all earlier secondary bounds. The smooth-modulus input is [Chang, Short character sums for composite moduli, Corollary 11](https://arxiv.org/pdf/1201.0299). We use only classical Bombieri–Vinogradov, in the standard prime-counting form with main term \(\pi(x)/\phi(d)\), for example [Fouvry–Iwaniec, (1)](https://people.math.ethz.ch/~kowalski/fouvry-iwaniec-on-a-theorem.pdf), plus [Brun–Titchmarsh in the Montgomery–Vaughan form](https://doi.org/10.1112/S0025579300004708) and the prime number theorem. No distribution level above \(1/2\), almost-prime substitution, or GRH is used.

We also prove a stability theorem for individual equal-totient pairs. Set \(Y=\log X\), \(w(p)=-\log(1-1/p)\), and define
\[
 A_b(Y)=\sum_{\substack{p\le Y\\p\nmid b}}\log p,\quad
 B_b(Y)=\sum_{\substack{p>Y\\p\mid b}}\log p,\quad
 U_a(Y)=(\log Y)\sum_{p\mid a}w(p).
\]
Along any sequence \(X\to\infty\), \(\phi(a)=\phi(b)\le X\), suppose \(A_b(Y)/Y\to\alpha\), \(B_b(Y)/Y\to\beta\), and \(U_a(Y)\to u\in[0,\infty]\). Necessarily \(0\le\beta\le\alpha\le1\). Then
\[
 \liminf\{e^\gamma\log Y-b/a\}
 \ \ge\ e^\gamma\bigl[-\log((1-\alpha)(1+\beta))+u\bigr]. \tag{2}
\]
At \(\alpha=1\) or \(u=\infty\) the right-hand side is \(+\infty\). The two support terms are sharp jointly for \(b/\phi(b)\) over arbitrary squarefree \(b\le e^Y\) with the fixed limiting masses, not necessarily valid paired preimages. The antecedent for extremal prime support is Landau's classical bound for \(b/\phi(b)\), with exact primorial maximizer as in the Price note, and [Axler and Nicolas, Large values of \(n/\phi(n)\) and \(\sigma(n)/n\)](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/209/0/114968/large-values-of-n-varphi-n-and-sigma-n-n) for a directly related quantitative treatment. Here one fixes the missing and added prime log-masses instead of merely maximizing over all supports.

## 2. Generalized collision and its height

Let \(P\) be a squarefree positive integer, \(A=\phi(P)\), and let \(a_0\) be a positive integer satisfying \(A\mid\phi(a_0)\) and \((a_0,\phi(a_0))=1\). Put \(t=\phi(a_0)/A\). Let \(Q\) be the product of the distinct prime divisors of \(t\) which do not divide \(P\) (every such prime, including a small prime omitted from \(P\)). Define \(a=a_0 Q,\ b=P tQ\). Then \((a_0,Q)=1\), and \(P Q\) is squarefree with each prime divisor of \(t\) in its support. Hence
\[
 \phi(a)=\phi(a_0)\phi(Q)=\phi(P Q)t=\phi(b),\qquad
 \frac b a=\frac P A\,\frac{\phi(a_0)}{a_0},\qquad
 v:=\phi(a)\le\frac{\phi(a_0)^2}{A}. \tag{3}
\]
For the height, \(\phi(Q)\le Q\le t\), the same estimate already used for a single prime by Price and GPT-5.5 Pro. In their construction \(a_0\) is a prime with \(a_0\equiv1\bmod A\), hence satisfies the coprimality condition. Its cost with Chang is \(\log \phi(a_0)\le(12/5+o(1))\log A\) and so \(\log v\le(19/5+o(1))\log A\). The construction below achieves \(\log \phi(a_0)\le(11/5+O(\epsilon))y+o_\epsilon(y)\), where the intended \(\log A=(1+o(1))y\).

## 3. Split the modulus into a small-factor part and individual large-factor requests

Let \(y\to\infty\), choose fixed \(0<\epsilon<1/10\) and \(0<\delta<\epsilon\), and set \(P_0=\prod_{p\le y}p\), \(A_0=\prod_{p\le y}(p-1)\). Thus \(\log A_0=y+o(y)\) by the prime number theorem and Mertens. Let \(R_0=y^{1/2+\epsilon}\), and let \(S\) be the full \(R_0\)-smooth part of \(A_0\). We claim
\[
 \left(\tfrac12-\epsilon\right)y+o_\epsilon(y)
 \ \le\ \log S
 \ \le\ \left(\tfrac12+O(\epsilon)\right)y+o_\epsilon(y),
 \tag{4}
\]
with the \(O(\epsilon)\) constant absolute for \(0<\epsilon<1/10\).

In fact \(\log S=\sum_{r\le R_0,\ r\text{ prime}}\log r\sum_{j\ge1}\pi(y;r^j,1)\). For \(D=y^{1/2-\epsilon}\), the terms \(r^j\le D\) sum, by Bombieri–Vinogradov at endpoint \(y\), to
\[
 \pi(y)\sum_{r^j\le D}\frac{\log r}{\phi(r^j)}+o_\epsilon(y)
   =\left(\tfrac12-\epsilon\right)y+o_\epsilon(y).
\]
The BV remainder multiplied by at most \(\log y\) is \(o(y)\); the weighted sum is \(\log D+O(1)\) by the prime number theorem and the absolutely convergent \(j\ge2\) terms. For \(j\ge2\) and \(r^j>D\), the trivial upper bound \(\pi(y;r^j,1)\le y/r^j\) applies (each prime is \(1+kr^j\) with positive integer \(k\)). Thus their total contribution is \(o(y)\) by convergence of \(\sum_{r,j\ge2}\log r/r^j\). For \(j=1,\ D<r\le R_0\), Brun–Titchmarsh bounds the sum by
\[
 \frac{2y}{(1/2-\epsilon)\log y}\sum_{D<r\le R_0}\frac{\log r}{r-1}
 \ll \epsilon y + O(y/\log y).
\]
This proves (4).

Take a prime \(q_0\equiv1\bmod S\) by Chang's Corollary 11, so that
\[
 S+1\le q_0\le S^{12/5+o(1)}.
\]
The largest prime factor of \(S\) is \(\le R_0\le y\) and \(\log S\gg y\) by (4), so the required \(\log P^+(S)=o(\log S)\) holds. In particular \(q_0=\exp(\Theta_\epsilon(y))\). For a prime \(r>R_0\) dividing \(A_0\), its demand \(e_r=v_r(A_0)\) equals \(\pi(y;r,1)\le y/r\) because \(r^2>y\). We next supply \(e_r\) distinct primes congruent to \(1\bmod r\) for each large \(r\), except on an explicitly negligible set of large factors.

## 4. Assign primes by block and remove bad factors at negligible reciprocal cost

For integer \(i\ge0\) put \(T_i=2^i R_0\), and use disjoint blocks \([T_i,2T_i)\cap(R_0,y]\) of large primes \(r\). For a block with \(T=T_i\le y\) set \(Z=T^{2+\delta}\). Candidate primes are \(q\in[Z,2Z]\) with \(q\equiv1\bmod r\). The \(q\)-intervals for distinct blocks are disjoint because their lower endpoints have ratio \(2^{2+\delta}>4\). Uniformly at the two endpoints \(Z,2Z\), the modulus bound \(2T\) fits Bombieri–Vinogradov, since \(2T \ll Z^{1/2}/(\log Z)^C\) for each fixed \(C\) and \(T\to\infty\). The predicted count per \(r\in[T,2T)\) is \((\pi(2Z)-\pi(Z))/\phi(r)\gg Z/(T\log Z)\). Hence outside at most \(O_{\delta,M}(T/(\log T)^M)\) bad primes \(r\) for any fixed \(M\), the number of candidate primes is at least \(c Z/(T\log Z)\) with absolute \(c>0\) after enlarging the minimum \(y\). This follows by bounding the sum of absolute endpoint errors and dividing by a fixed multiple of \(Z/(T\log Z)\). Using half-open rather than closed endpoints changes no bound.

Delete candidate primes \(q\) dividing \(q_0-1\). There are \(O(y/\log T)\) such \(q\) in the block, as \(\log(q_0-1)=O(y)\). Each candidate \(q\) is associated with at most two primes \(r\) in the block: three distinct primes \(\ge T\) would give \(q-1\ge T^3>2Z\), since \(\delta<1/10\) and \(T\) is large. Thus outside another \(O(y/T^{1+\delta})\) bad primes \(r\), at least half the guaranteed candidates are left. The total bad count in block is at most
\[
 O_{\epsilon,\delta,M}\left(\frac{T}{(\log T)^M}+\frac{y}{T^{1+\delta}}\right). \tag{5}
\]
Every nonbad \(r\) has at least \(c' T^{1+\delta}/\log T\) candidates after deletion. This exceeds \(2 e_r\), uniformly, since \(e_r\le y/T\), \(T\ge y^{1/2+\epsilon}\), and \(T^{2+\delta}/(y\log T)\to\infty\).

For the block form a bipartite graph between \(e_r\) requests for each nonbad \(r\) and their remaining candidates. A subset of requests has \(u_r\le e_r\) requests from each of some \(r\)'s. The union of neighbors has size at least half the sum of the full neighborhood sizes over those distinct \(r\)'s, because any candidate belongs to at most two different \(r\)'s. This is at least the sum of their \(e_r\), hence at least the subset size. Hall's theorem gives an injective assignment. With disjoint ranges across blocks, every chosen \(q\) is distinct globally and avoids division of \(q_0-1\).

Omit from \(P_0\) exactly those primes \(p\le y\) for which \(p-1\) is divisible by at least one bad \(r>R_0\), leaving \(P\). Even if all integers \(p=1+kr\) were prime, the reciprocal cost for one \(r\) is at most \((1+\log y)/r\), by summing \(1/(kr)\) over the possible \(k\). By (5) the total over the dyadic blocks is
\[
 \sum_{p\mid P_0,\ p\nmid P}\frac1p
 \ll_{\epsilon,\delta,M}
  (\log y)\sum_{T_i\le y}
     \left((\log T_i)^{-M}+y/T_i^{2+\delta}\right)
 = o(1/\log y)
 \tag{6}
\]
as \(y\to\infty\) with \(\epsilon,\delta\) fixed and \(M>4\). Indeed the first sum before its prefactor is \(O((\log y)^{1-M})\) and the second is \(O(y/R_0^{2+\delta})\). The \(\log p\)-mass of omitted primes is \(o(y)\), since \(\log p\le y\log y/p\) for \(p\le y\). Consequently for \(A=\phi(P)\), we have \(A\mid A_0\), \(\log A=(1+o(1))y\), and
\[
 P/A=e^\gamma\log y+o(1).
 \tag{7}
\]
Here (6) gives \(\sum_{\rm omitted}-\log(1-1/p)=o(1/\log y)\). The strengthened Mertens estimate \(\prod_{p\le y}(1-1/p)^{-1}=e^\gamma\log y+o(1)\) follows by partial summation from the classical quantitative PNT \(\theta(y)=y+O(y e^{-c\sqrt{\log y}})\) and Mertens's identification of the limiting constant. Explicitly, apply partial summation to \(\sum 1/p\) using \(\theta\) and weight \(1/(t\log t)\); the error after the limiting constant is \(O(e^{-c'\sqrt{\log y}})\). The difference between \(1/p\) and \(-\log(1-1/p)\) has tail \(O(1/y)\). This proves the requisite additive \(o(1)\) for the product.

## 5. No cross-divisibility and exact collision

Let \(a_0=q_0\prod q\) over the assigned primes. All are distinct and exceed \(y\) for sufficiently large \(y\). By construction \(A\mid\phi(a_0)\): the \(r\le R_0\) portion of \(A\) divides \(S\mid q_0-1\); any large \(r\) remaining in \(A\) is nonbad and contributed one factor of \(r\) from each of at least \(v_r(A)\) assigned primes.

The coprimality \((a_0,\phi(a_0))=1\) needs a separate check. The selected \(q\)'s do not divide \(q_0-1\), and \(q_0\) is larger than every selected \(q\). Suppose a selected \(q\) divides another selected prime's predecessor \(q'-1\). Let \(r'\) be the assigned factor for \(q'\), in a block with lower endpoint \(T'\). It is distinct from \(q\) because \(r'\le y<q\), so \(q r'\mid q'-1\). This gives \(q\le 2(T')^{1+\delta}\le2y^{1+\delta}\). But every selected prime is at least
\[
 R_0^{2+\delta}=y^{1+2\epsilon+\delta/2+\epsilon\delta}>2y^{1+\delta}
\]
for large \(y\), as \(\delta<\epsilon\). This is a contradiction; division into one's own predecessor is impossible. Thus (3) applies. Note also that the number of selected primes is \(O(y/\log y)\), since \(\sum_{r>R_0}e_r\log r\le \log A_0\) and \(\log r\ge(1/2+\epsilon)\log y\). It follows that \(\phi(a_0)/a_0=1+o(1/\log y)\), as the sum of reciprocals of its primes is \(o(1/\log y)\).

At most \(e_r\) primes are assigned to each \(r>R_0\), each with \(\log q\le(2+\delta)\log r+\log 2\). By (4) and \(\log A_0=y+o(y)\),
\[
 \log\phi(a_0)\le\log a_0
 \le (12/5+o(1))\log S+(2+\delta)(\log A_0-\log S)+o(y)
 \le(11/5+O(\epsilon))y+o_{\epsilon,\delta}(y).
\]
All \(O(\epsilon)\) constants here are absolute when \(0<\delta<\epsilon<1/10\). Form \(a,b,v\) by (3). Equations (3) and (7) give \(b/a=e^\gamma\log y+o(1)\), and \(\log v\le(17/5+O(\epsilon))y+o_{\epsilon,\delta}(y)\). Given any small fixed \(\eta>0\), choose fixed \(\epsilon,\delta\) sufficiently small first, then \(y=\log X/(17/5+\eta)\) and take \(X\to\infty\). The slack in the denominator ensures \(v\le X\) eventually. Thus the lower limit in (1) is at least \(-e^\gamma\log(17/5+\eta)\), and \(\eta\downarrow0\) proves it. No assertion is made about the least possible constant \(17/5\).

## 6. Exchange bound for fixed support masses

For positive \(b\) with \(\phi(b)\le X\), first \(b\le2X^2\) by the standard inequality \(b\le2\phi(b)^2\) (verify prime powers then multiply). Landau's bound \(b/\phi(b)\ll\log\log(b+20)\), obtained by replacing the distinct prime support by the same number of first primes, then implies \(b\ll X\log\log X\). Thus
\[
 \sum_{p\mid b}\log p\le \log b\le Y+O(\log\log Y).
\]
As this sum is \(\theta(Y)-A_b(Y)+B_b(Y)\) and \(\theta(Y)=Y+o(Y)\), one has \(B_b(Y)\le A_b(Y)+o(Y)\) uniformly, proving \(0\le\beta\le\alpha\le1\) for limits.

Write \(G(Y)=\prod_{p\le Y}(1-1/p)^{-1}\), \(s(t)=-\log(1-1/t)/\log t\) for \(t>1\); \(s(t)\) is decreasing since its numerator is positive decreasing and denominator positive increasing. The exact equal-totient identity is
\[
 D:=\log G(Y)-\log(b/a)
  =\sum_{p\mid a}w(p)+\sum_{p\le Y,p\nmid b}w(p)
           -\sum_{p>Y,p\mid b}w(p). \tag{8}
\]
Because for missing \(p\le Y\), \(w(p)\ge s(Y)\log p\), whereas for added \(p>Y\), \(w(p)\le s(Y)\log p\), we have \(D\ge -o(1/\log Y)\) uniformly using \(s(Y)\sim1/(Y\log Y)\) and \(A_b-B_b\ge-o(Y)\). Since \(G(Y)=e^\gamma\log Y+o(1)\), this already proves the upper limit in (1).

For the stronger conclusion let \(0\le\alpha<1\) and set \(t_-=(1-\alpha)Y\). For any missing set below \(Y\), its \(w\)-weight is at least the weight of the complete prime interval \((t_-,Y]\) plus
\[
 s(t_-)\bigl(A_b-(\theta(Y)-\theta(t_-))\bigr).
\]
To see this compare the set and the interval: newly included missing primes are at most \(t_-\), and excluded primes from the comparison interval are above \(t_-\); divide weights by their \(\log p\) costs and apply monotonicity in opposite directions. The bracket is \(o(Y)\) along the sequence, so multiplying its product by \(\log Y\) gives \(o(1)\). For added primes, with \(t_+=(1+\beta)Y\), their \(w\)-weight is at most the weight of the whole interval \((Y,t_+]\) plus \(s(t_+)(B_b-(\theta(t_+)-\theta(Y)))\), by the reverse argument. It too has correction \(o(1/\log Y)\). The case \(\alpha=0\) or \(\beta=0\) is allowed with the corresponding empty comparison interval. For every fixed \(\lambda>0\),
\[
 (\log Y)\{\log G(\lambda Y)-\log G(Y)\}\to\log\lambda
\]
by the strengthened Mertens estimate in §4. Therefore (8) yields
\[
 \liminf(\log Y)D\ge u-\log(1-\alpha)-\log(1+\beta).
\]
If \(\alpha=1\), compare on the missing side with any fixed \(t_-=(1-\alpha')Y\), \(\alpha'<1\); its logarithmic mass is eventually less than \(A_b\), so the correction is nonnegative. The added scaled weight stays bounded by \((\log Y)s(Y)B_b=O(1)\); let \(\alpha'\uparrow1\) to get \(+\infty\). If \(u=\infty\) use the uniform bound from the beginning of this section applied to the two support sums alone. Finally, whenever \(\liminf(\log Y)D\ge k\ge0\), for each real \(k'<k\) eventually \(b/a\le G(Y)e^{-k'/\log Y}\), giving additive deficit at least \(e^\gamma k'+o(1)\). Let \(k'\uparrow k\), including \(k=\infty\); the case \(k=0\) also follows from the uniform \(-o(1/\log Y)\). This proves (2).

## 7. Sharpness in the unconstrained model and consequences for genuine pairs

Take \(0\le\beta\le\alpha<1\). For a squarefree \(b\) choose support all primes up to \((1-\alpha)Y\), together with all primes in \((Y,(1+\beta)Y]\). Such sets have the required limiting missing and added log-masses by PNT. If \(\beta<\alpha\), their cost is strictly below \(Y\) for large \(Y\). In the boundary case \(\beta=\alpha\), shrink the first cutoff by \(o(Y)\) enough that \(\log b\le Y\); this is possible since \(\theta(t)=t+o(Y)\) uniformly on any fixed compact multiplicative interval in \(t/Y>0\). For example use a cutoff deficit \(Y\) times the square root of a uniform relative PNT error plus \(Y^{-1}\), increased by a fixed factor if needed. The final first cutoff still equals \((1-\alpha+o(1))Y\). The \(w\)-sums for these supports are the interval comparators, asymptotically giving exactly \(e^\gamma[-\log((1-\alpha)(1+\beta))]\) for \(e^\gamma\log Y-b/\phi(b)\). There is no claim that this support realizes an actual equal-totient extremizer.

For actual pairs one implication of (2) is that an additive deficit at most \(C+o(1)\), for fixed \(C\ge0\), forces every limiting \(\alpha\) to obey
\(\alpha^2\le1-\exp(-C/e^\gamma)\), since \(\beta\le\alpha\), and forces every limiting \(u\le C/e^\gamma\). The inequality is sharper when both \(\alpha,\beta\) are known.

In particular \(b/a=e^\gamma\log Y+o(1)\) along genuine pairs if and only if
\[
 (\log Y)\sum_{p\le Y,p\nmid b}w(p)\to0,\qquad
 (\log Y)\sum_{p\mid a}w(p)\to0. \tag{9}
\]
For necessity extract subsequences of \(\alpha,\beta\) on the compact possible ranges and \(u\) in \([0,\infty]\). The deficit being \(o(1)\) and (2) force \(\alpha=\beta=u=0\) on every convergent subsequence (since \((1-\alpha)(1+\beta)\le1-\alpha^2\)). Thus the added scaled weight is \(o(1)\) by \(s(Y)B_b\), while \((\log Y)D\to0\) follows from the additive deficit and the additive Mertens estimate. Now (8) gives the scaled missing weight as \(o(1)\). Conversely the first condition of (9) implies \(A_b=o(Y)\) using \(s(Y)A_b\) as a lower bound on missing weight. Then \(B_b=o(Y)\) and the added scaled weight is \(o(1)\); (8) and both conditions yield the additive ratio. Under (9) one also obtains \(\log(\phi(b))/Y\to1\) and \(\log(b/\operatorname{rad} b)=o(Y)\), from \(\log\operatorname{rad} b=\theta(Y)-A_b+B_b=Y+o(Y)\) and the upper bound on \(\log b\). These are necessary conditions, not proof that such pairs exist.

Scope and verification: the large-factor assignment uses true distinct primes \(q\), not prime powers or merely prime-factor products in a progression. Losing candidates dividing \(q_0-1\) is charged across all \(r\) in the block, at two per \(q\), not required uniformly for an individual \(r\). Removed original primes are measured in reciprocal weight (necessary at the additive scale), not just their cardinality. The correction in (3) must include any small prime omitted from \(P\). Prime-support stability uses sharpness only outside the fibre constraint.

A small exact example of the omitted-prime correction is \(P=15,\ A=8,\ a_0=17\), so \(t=2,\ Q=2\) and the collision is \((34,60)\) with common totient 16. A genuine multiple-prime example is \(a_0=17\cdot19\) for the same \(P\), yielding \((646,1080)\) with common totient 288. As an independent finite check, the identities in (3) were verified against direct prime-power totients for 7,332 cases with \(P\) a subset-product of the first eight primes and \(a_0\) a prime or product of two distinct primes each in \((19,120]\), including 7,112 two-prime cases. The two exchange inequalities were also checked numerically on 7,864,320 comparisons: all \(2^{15}\) support subsets and two cutoffs among the first 15 primes, using the missing-side comparison when the second cutoff is at most the first and the added-side comparison when it is at least the first. These checks are not the analytic proof.
