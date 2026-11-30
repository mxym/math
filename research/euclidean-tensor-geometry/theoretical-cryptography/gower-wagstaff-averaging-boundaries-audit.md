# Averaging boundaries in Gower–Wagstaff's square-form analysis

This note audits the distinction between an ensemble average and a bound at a fixed integer \(N\) in Gower–Wagstaff, *Square Form Factorization* (2008), §4. It proves an unconditional averaged result for the congruence-counting statement of Assumption 4.8, identifies the sign-conditioning correction to Assumption 4.13 under explicit input measures, and checks the information missing from a fixed-cycle first-visit argument. It does not find or use any square forms for factoring, modify the algorithm, or give an unconditional running-time bound.

The source is explicit at the start of §4.2 that the complexity analysis is heuristic and omits inputs for which the principal cycle has no proper square form. Theorem 4.22 measures quadratic forms examined, not fixed-input binary Turing time. Its hypotheses include a squarefree input class and several distributional assumptions. Theorem 4.24 measures enqueues under an additional assumption, not worst-case work-tape bits. Bradford–Wagstaff Part II also labels its own complexity hypotheses heuristic; it is not a proof of these §4 assumptions.

## 1. Uniform congruence windows after averaging over fundamental discriminants

For \(c\ge2\), write \(q=4c\). Let \(\mathcal D_1\) be the positive odd fundamental discriminants (allowing the harmless value 1), and \(\mathcal D_j\) for \(j=2,3\) the positive even ones \(\Delta=4m\) with \(m\) squarefree and \(m\equiv j\pmod4\). The parameter \(j=1\) here denotes the odd branch only. Put
\[
 C_{\mathrm{odd}}=\prod_{p>2}(1-p^{-2}),\qquad
 C_c=C_{\mathrm{odd}}\prod_{\substack{p>2\\p^2\mid c}}\frac p{p+1}.
\]
For each real \(0\le b\le4c\), let \(I_b\subset(0,4c^2]\) be an interval, possibly empty, and let \(V(b)=|I_b|\). Assume \(\|V\|_\infty+\operatorname{Var}(V)\ll c^2\), where \(\operatorname{Var}\) denotes total variation of the real function on \([0,4c]\). For any fixed \(\epsilon>0\),
\[
 \sum_{\substack{b\in\mathbb Z\\0<b<4c}}
   \#\{\Delta\in I_b\cap\mathcal D_j:\ b^2\equiv\Delta\bmod4c\}
 =
 \begin{cases}
 \displaystyle \frac{C_c}{8c}\int_0^{4c}V(t)\,dt+O_\epsilon(c^{5/3+\epsilon}),&j=1,\\[4pt]
 \displaystyle \frac{C_c}{32c}\int_0^{4c}V(t)\,dt+O_\epsilon(c^{5/3+\epsilon}),&j=2,3,\quad4\nmid c,\\[4pt]
 0,&j=2,3,\quad4\mid c .
 \end{cases} \tag{1}
\]
The constant is uniform in \(c\) and the interval endpoints for a fixed total variation bound as above. An interval for \(b\) may be imposed by setting \(I_b=\varnothing\) outside it. The theorem does not condition on a fixed number of prime factors of \(\Delta\), on its splitting pattern at the divisors of \(c\), or on a principal-cycle restriction.

**Proof: counting and the large-square tail.** In the odd branch \(b\) must be odd and the congruence already implies \(\Delta\equiv1\bmod4\). Use the variable \(z=\Delta\), the effective progression modulus \(m_0=4c\), and the quadratic root coordinate \(y=b\). In an even branch necessarily \(b=2y\) and \(z=\Delta/4\). The two congruences are \(z\equiv y^2\bmod c\) and \(z\equiv j\bmod4\). If \(c\) is odd, the progression modulus is \(m_0=4c\) with any integer \(y\). If \(v_2(c)=1\), the modulus is \(m_0=2c\) and \(y\) has the parity of \(j\). If \(4\mid c\), there is no solution, because \(j=2,3\) are not squares modulo 4. In every compatible case \(4\nmid z\), so the squarefree indicator is
\(\sum_{t\ {\rm odd},\ t^2\mid z}\mu(t)\).

The error from discarding \(t>T\), uniformly over the chosen region, is bounded in absolute value by \(\sum_{z\le4c^2}r(z)A(z)\), up to an absolute constant, where
\(A(z)=\sum_{t>T,\ t^2\mid z}1\) and \(r(z)\) counts all roots of \(y^2\equiv z\) modulo \(4c\) in the odd case, or modulo \(c\) in an even case. The \(y\) ranges here contain at most an absolute number of full periods. For any modulus \(m\), the second moment of its root counts over a full period is the number of pairs \(x,y\bmod m\) with \(x^2=y^2\bmod m\). At an odd prime power \(p^e\) the change \((x,y)\mapsto(x-y,x+y)\) is invertible. The number of pairs with product zero modulo \(p^e\) is
\[
 p^e+\sum_{i=0}^{e-1}(p-1)p^{e-i-1}p^i
 =p^e(1+e(1-1/p)).
\]
At the 2-power the same change has kernel of size at most 2, so the bound is at most twice that expression there. CRT yields a full-period bound \(2m\tau(m)\), where \(\tau\) is the divisor function. Consequently \(\sum_{z\le4c^2}r(z)^2\ll_\epsilon c^{2+\epsilon}\). Also \(A(z)\le\tau(z)\ll_\epsilon c^\epsilon\) (with the exponent adjusted), and \(\sum_z A(z)\ll c^2/T\) by summing \(\lfloor4c^2/t^2\rfloor\). Cauchy–Schwarz therefore bounds the omitted part by \(O_\epsilon(c^{2+\epsilon}/\sqrt T)\).

**Proof: main term and its arithmetic factor.** For \(t\le T\) with \(\mu(t)\ne0\), intersect the effective progression with \(z\equiv0\bmod t^2\). Compatibility at odd primes means \(p\mid y\) for every \(p\mid(t,c)\). The length term for compatible progressions is
\[
 \frac{|I_b|}{s\,m_0}\frac{\gcd(t^2,m_0)}{t^2},\qquad
 s=1\text{ in the odd branch},\quad s=4\text{ in either even branch}.
\]
Integer endpoint errors sum to \(O(cT)\). The length term can then be safely extended to all odd \(t\). In fact, writing \(d=(t,c)\), the number of compatible \(y\)'s is \(O(c/d)\) and \(\gcd(t^2,m_0)\le d^2\). The extension error is at most a constant times
\(c^2\sum_{t>T}(t,c)/t^2\). To bound the latter sum, expand \((t,c)=\sum_{a\mid(t,c)}\varphi(a)\); for \(a\le T\) the contribution is \(O(\varphi(a)/(aT))\), and for \(a>T\) it is \(O(\varphi(a)/a^2)\). Hence the extension error is \(O(c^2\tau(c)/T)\).

The infinite series is a product in the \(y\) variable: for \(p\nmid2c\) the factor is \(1-p^{-2}\); for \(p\parallel c,\ p>2\) the factor is \(1-{\bf1}_{p\mid y}/p\); for \(p^2\mid c,\ p>2\) it is \(1-{\bf1}_{p\mid y}\). Expand the finite product of the latter factors as a linear combination of divisibility indicators; the sum of absolute coefficient weights is at most \(2^{\omega(c)}\). For each odd divisor \(d\) of the product of these primes, imposing \(d\mid y\) on the allowed \(b\)-progression reduces its density by \(1/d\). A bounded variation Riemann sum on that progression differs from its density times \(\int V\) by \(O(c^2)\) before multiplication by \(1/(s m_0)\); this follows from the interval discrepancy at most 1 and summation by parts. Thus this step costs \(O(c\,2^{\omega(c)})\). The averaged factors for \(p\parallel c\) and \(p^2\mid c\) are respectively \(1-p^{-2}\) and \(1-p^{-1}\); the latter divided by \(1-p^{-2}\) is \(p/(p+1)\). The density of allowed \(b\)'s is \(1/2\) in the odd branch; it is \(1/2\) or \(1/4\) in the two compatible even regimes (respectively \(c\) odd or \(v_2(c)=1\)). Together with \(1/(s\,m_0)\), these are precisely the leading constants in (1). Taking \(T=\lfloor c^{2/3}\rfloor\) proves it.

**Consequence for Assumption 4.8.** For any fixed \(1<a<b<4\), take \(I=(a c^2,b c^2)\). In a subinterval \(J\) of either half of \((0,4c)\), with length comparable to \(c\), the sum over fundamental \(\Delta\in I\) of the number of roots in \(J\) is asymptotic to \(|J|/(2c)\) times the corresponding sum for the entire half. This holds for the unconditioned fundamental ensemble, for the odd branch separately, and for either nonempty even branch when \(4\nmid c\). Indeed (1) gives identical branch coefficients and \(C_c\ge C_{\rm odd}2^{-\omega(c)}=c^{-o(1)}\). It also proves the **moving**-interval analogue used in Lemma 4.9, under the same unconditioned averaging: take \(J_\Delta=(2c-\sqrt\Delta,\sqrt\Delta)\), and reverse order by setting \(I_t=I\cap(\max(t,2c-t)^2,\infty)\) for \(0<t<2c\), empty outside that half. Its length function has variation \(O(c^2)\). Fubini gives \(\int |I_t|dt=\int_I 2(\sqrt v-c)\,dv\); partial summation of the full-half counts gives exactly the same main term for the sum of the full-half count times \((\sqrt\Delta-c)/c\). This is not a proof after conditioning on the local splitting and prime-count conditions of that lemma's use in the paper. Nor does the power-saving absolute estimate imply arbitrarily short-interval relative equidistribution.

## 2. Genus signs depend on the input conditioning

Let \(r\ge2\) be the fixed number of distinct **odd** prime factors. Use the variable \(\nu\) defined just before Assumption 4.13: it is 1 if all the generic characters take value \(+1\) at \(-1\), and \(1/2\) otherwise. From the explicit character list in §2 of the source, the odd-prime character at \(p\) gives the sign \((-1/p)\). For odd \(N\equiv1\bmod4\) the favorable case is all \(p\equiv1\bmod4\), but an odd number of \(3\bmod4\) primes is already forbidden by the input congruence. If \(N=2m\) with \(m\) odd, the extra generic character is \((2/\cdot)\) when \(m\equiv1\bmod4\) and \((-2/\cdot)\) when \(m\equiv3\bmod4\). The favorable case is again exactly that all odd primes are \(1\bmod4\).

More precisely, take the uniform measure on squarefree integers \(N\le X\) with the indicated \(r\), and condition separately on \(N\equiv1\bmod4\) and \(N\equiv2\bmod4\). Set \(L=\log\log X\) and let \(C(4,1)\) be Meng's constant, approximately \(-0.334981\). Then
\[
 \begin{split}
 \mathbb E[\nu\mid N\equiv1\bmod4]
    &=\tfrac12+2^{-r}\bigl(1+(r-1)C(4,1)/L+O_r(L^{-2})\bigr),\\
 \mathbb E[\nu\mid N\equiv2\bmod4]
    &=\tfrac12+2^{-r-1}\bigl(1+(r-1)C(4,1)/L+O_r(L^{-2})\bigr).
 \end{split} \tag{2}
\]
For proof, use Meng's fixed-\(r\) Theorem 2 with modulus 4. The unconditioned probability of \(t\) odd primes in the \(3\bmod4\) class is
\[
 2^{-r}\binom rt\left(1+\frac{(r-1)(r-2t)C(4,1)}{rL}+O_r(L^{-2})\right).
\]
Summing over even \(t\), the \(1/L\) term vanishes by
\(\sum_{t\ {\rm even}}\binom rt t=r2^{r-2}\) for \(r\ge2\). The favorable probability is the \(t=0\) term divided by this even-\(t\) denominator in the odd case; in the even case use that term with \(m\le X/2\) and no extra parity conditioning on \(m\). Substitution of \(X/2\) in the double logarithm does not affect the stated error. The leading probabilities also hold in the other natural ensemble of choosing the distinct odd primes from a common interval \([Y,2Y]\) and imposing these congruences, by the prime number theorem for the two fixed classes modulo 4. This last ensemble need not have the same secondary term.

For these input measures the excess over \(1/2\) in (2) is twice the one from the independence prediction of Assumption 4.13: the source's number \(\kappa\) of generic characters is \(r\) in the odd case and \(r+1\) in the even case. This is a statement about specified unweighted input measures, **not** about the measure restricted to successful inputs or weighted by class numbers. For example, if the natural favorable probability tends to \(\rho>0\), a subsequent weighted selection could instead produce the predicted \(\rho/2\), but only if the mean selection weight within the favorable class, divided by that in its complement, tends to \((1-\rho)/(2-\rho)\). This is the exact condition from Bayes' formula, not something the one-point character list supplies. The correction alone gives no changed time constant.

## 3. A fixed-cycle measure does not follow from the square density

In Assumption 4.17 the mean of \(D=X/X_{\mathrm{sq}}\) is replaced by a ratio of means. For any specified input distribution with \(X_{\mathrm{sq}}>0\), the exact difference \(\mathbb E X/\mathbb E X_{\mathrm{sq}}-\mathbb E D\) is \(\operatorname{Cov}(X_{\mathrm{sq}},D)/\mathbb E X_{\mathrm{sq}}\). Thus the asymptotic substitution is precisely a small relative covariance condition.

There is a separate first-visit issue in the use of the proper fraction in Proposition 4.20 and Corollary 4.21. In an abstract cyclic list of \(M\) candidates with \(m\) marked ones, \(1\le m\le M\), let \(h_i\) count the number of candidate edges between consecutive marked ones (so \(\sum h_i=M\)). The mean strict return time from a uniformly chosen **marked** candidate is \(M/m\). But when the start is uniform over **all** candidates, the strict forward first-visit time \(H\) counts \(1,\ldots,h_i\) once each in block \(i\), so
\[
 \Pr(H>t)=M^{-1}\sum_i(h_i-t)_+,\qquad
 \mathbb E H=(2M)^{-1}\sum_i h_i(h_i+1) \qquad(t\in\mathbb Z_{\ge0}).
\]
These are finite-cycle identities, not asymptotics. For a uniformly chosen nonmarked start, use \(h_i-1\) in place of \(h_i\) in the tail numerator and \(M-m\) in the denominator. With \(M=2m\), balanced blocks \(h_i=2\) give the all-candidate mean \(3/2\), but blocks \((m+1,1,\ldots,1)\) give \((m+5)/4\), with the same reciprocal fraction \(2\). If abstract candidate edges also carry distances \(d_{i,j}\), then the all-candidate mean distance to the next marked item is exactly \(M^{-1}\sum_i\sum_{j=1}^{h_i} j d_{i,j}\). Thus even knowledge of the unweighted first-visit mean and the ordinary mean distance between candidates does not multiply without controlling the correlation between \(d_{i,j}\) and \(j\). This contains the familiar Kac return-time distinction; it does not claim that synthetic cycles are realized by quadratic forms. In particular the actual fixed distinguished start in the source is neither of the stipulated uniform starts.

## 4. Checks and references

Fixed exact counts checked 127,966 congruence-root pairs across 9,944 bounded progression fibers; the exact CRT average of the arithmetic factor was checked in 198 toy full-period cases, and the root second-moment formula or inequality at 499 small moduli. Enumeration also verified the parity factors for \(2\le r\le10\). These checks do not sample factorizations or test running time.

* [Gower–Wagstaff, *Square Form Factorization*, Math. Comp. 77 (2008), 551–588](https://doi.org/10.1090/S0025-5718-07-02010-8); [author-hosted text](https://homes.cerias.purdue.edu/~ssw/squfof.pdf). The points audited are the character list, §4.2, Assumptions 4.8, 4.13, 4.17, 4.19 and 4.23, and the ensuing §4 conclusions.
* [Meng, *Large bias for integers with prime factors in arithmetic progressions*](https://arxiv.org/pdf/1607.01882), Theorem 2 and equations (1.4)–(1.5). The almost-prime asymptotic used in (2) is prior; the application to the different source's sign conditioning is the point.
* [Kac, *On the notion of recurrence in discrete stochastic processes*](https://doi.org/10.1090/S0002-9904-1947-08927-8). The abstract return-time identity is classical.
* [Andersen–Duke, *Modular invariants for real quadratic fields and Kloosterman sums*](https://msp.org/ant/2020/14-6/ant-v14-n6-p06-s.pdf), Theorem 2.2, for the different direction of averaging moduli with fixed discriminant data. This note uses an elementary squarefree-tail argument in the opposite direction, not a new pointwise Weyl estimate.
* [Bradford–Wagstaff, *Square Form Factorization, II*](https://homes.cerias.purdue.edu/~ssw/squfof2.pdf), §8.2, a different heuristic complexity calculation.

The unconditional statement here is the averaged count (1), the precisely defined input sign law (2), and the stated elementary finite-cycle identities. In particular it leaves the arithmetic principal-cycle assumptions, time model, and fixed-input complexity conclusions separate.
