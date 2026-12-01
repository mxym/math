# Factorial Poisson laws and a mixed-Poisson law for powers of two

**Research note, 1 December 2026. Author-checked; not externally peer-reviewed.**

The prime-count distributions below are conditional on a precise uniform form of Hardy–Littlewood stated in §1. The singular-series limits, existence of the random mixture, and its nondegeneracy are unconditional statements about local congruences. We do not assert unconditional prime counts from those statements.

For a prime \(p\), compare the counts of prime values \(p\pm k!\) and \(p-2^k\), using only \(k\ge1\) with the indicated shift \(k!\) or \(2^k\) less than \(p\). The absence of a prime \(p-k!\) is the question in [Erdős Problem #1059](https://www.erdosproblems.com/1059). The [preprint of Yenni Guirous](https://aixiv.online/abs/2611.03527) computationally studies the three counts and predicts a Poisson law of mean \(e^\gamma\) for the factorial count. We give a conditional proof, with independence for disjoint index intervals and for the two signs, and exhibit a different local-residue law for the powers of two. We do not claim a numerical validation of the preprint's prediction for the power-of-two zero count.

* For factorial shifts, with exponent index divided by the number of available shifts, the limiting counts in any fixed selection of disjoint intervals are independent Poisson variables, separately for each sign and jointly across signs. The mean of the variable for an interval \(I\subseteq[0,1]\) is \(e^\gamma |I|\), where \(\gamma\) is Euler's constant.
* For powers of two, the limiting count has the mixed Poisson law obtained by first drawing a nonnegative random parameter \(\Lambda\), then drawing \(\mathrm{Pois}(\Lambda)\). The parameter is defined below. It has mean \(\lambda_0=2C_2/\log2\), where \(C_2=\prod_{q>2}(1-(q-1)^{-2})\). It is not constant, and the predicted zero frequency satisfies the strict comparison
\[
 \mathbb E e^{-\Lambda}
 \ \ge e^{-\lambda_0}\cosh(\lambda_0/3)>e^{-\lambda_0}.
 \tag{1}
\]
Thus replacing the mixture by a Poisson variable of the same mean changes even its zero frequency.

## 1. The prime-tuple assumption

For a fixed \(r\ge1\), uniformly for distinct nonzero integer shifts \(h_i\in[-X,X]\) of the kinds used below, assume
\[
 \#\{2X<p\le3X:p,\ p+h_1,\ldots,p+h_r\ {\rm all\ prime}\}
 =\frac{X}{(\log X)^{r+1}}\bigl(\mathfrak S(0,h_1,\ldots,h_r)+o_r(1)\bigr),
 \tag{2}
\]
with
\[
 \mathfrak S(H)=\prod_q\frac{1-|H\bmod q|/q}{(1-1/q)^{|H|}} .
\]
Only tuples formed from signed factorials or negative powers of two are needed; \(r\) is fixed in each limiting step. In particular, we use absolute uniformity of the \(o_r(1)\) in the parentheses, not merely individual fixed-shift asymptotics. The model is first proved on \(2X<p\le3X\). A finite collection of geometrically decreasing windows of this shape accounts for all but arbitrarily small relative prime mass below a cutoff, by the prime number theorem, so the same limit then holds among primes up to a cutoff.

Temporarily count only shifts of magnitude \(\le X\). Allowing the shifts in \((X,p)\) adds at most one factorial index or two power-of-two indices for large \(X\). For an even shift \(h\ne0\), count by its smaller prime member, which is at most \(3X\). The Schnirelmann upper sieve, as cited in the proof of Theorem 1.6 of [Radomskii's Romanoff theorem paper](https://www.mathnet.ru/php/archive.phtml?jrnid=im&option_lang=eng&paperid=9306&wshow=paper), gives the bound \(\ll (X/(\log X)^2)|h|/\varphi(|h|)\). Odd \(h\) contributes only the possibility of prime 2 as a shifted value. The totient ratio is \(O(\log(k+2))\) for \(h=\pm k!\) by Mertens and \(O(1)\) for \(h=-2^k\). Hence the extra indices have probability \(o(1)\) of contributing, after dividing by the number of primes in the window. The same argument handles the choice of strict or non-strict exponents at the artificial cutoff.

## 2. Factorial shifts

Let \(K=\max\{k:k!\le X\}\), so \(K\log K\sim\log X\) by Stirling. For every fixed \(\epsilon>0\), and distinct shifts from \(\{\pm k!:\epsilon K\le k\le K\}\), we have the uniform asymptotic
\[
 \mathfrak S(0,h_1,\ldots,h_r)
       =(1+o_{r,\epsilon}(1))(e^\gamma\log K)^r.
 \tag{3}
\]
For \(q\le\epsilon K\) all shifts are zero modulo \(q\), so the local factor is \((1-1/q)^{-r}\), with the asserted product by Mertens. For \(q>\epsilon K\), all local factors have logarithm \(O_r(q^{-2})\) unless two members of \(0,h_1,\ldots,h_r\) collide modulo \(q\); in a collision the logarithm is \(O_r(q^{-1})\). Each such prime divides the nonzero product \(D=\prod_i h_i\prod_{i<j}(h_i-h_j)\), with \(\log|D|=O_r(\log X)=O_r(K\log K)\). Split its prime divisors at \(K(\log K)^2\). Those in \((\epsilon K,K(\log K)^2]\) have reciprocal sum \(O_\epsilon(\log\log K/\log K)\) by Mertens, even if all are used. Above that split there are \(O_r(K)\) divisors that are prime, so their reciprocal sum is \(O_r((\log K)^{-2})\). This proves (3), including the case of opposite signs at the same \(k\).

For disjoint marked intervals in \([\epsilon,1]\) and either sign, expand an arbitrary mixed factorial moment of their counts by ordered distinct choices *within each sign/interval*. Offset coincidences cannot occur across different signs or different intervals of a single sign. The number of index choices is \((1+o(1))K^r\prod_i |I_i|^{r_i}\) when total order is \(r=\sum_i r_i\) and the intervals have positive lengths. Applying (2)–(3) and the prime number theorem gives limiting mixed factorial moment \(\prod_i(e^\gamma |I_i|)^{r_i}\), that of independent Poissons. Convergence follows by the method of moments: moments of one greater order bound the tails of all lower-order moments along any weakly convergent subsequence, and these Poisson marginal laws give a joint exponential moment by Hölder, hence determine the joint distribution. Zero-length intervals are harmless by the first moment. Finally the upper-bound sieve in §1, summed over \(k\le\epsilon K\), gives \(O(\epsilon)\) for the probability of a contribution from any such \(k\). Letting \(\epsilon\downarrow0\) allows all intervals in \([0,1]\). In the original count the number of available indices differs from \(K\) by \(O(1)\) throughout the window; shifting the endpoint of a fixed marked interval accordingly changes only \(O(1)\) indices, whose contribution probability is \(o(1)\).

## 3. The local-residue model for powers of two

For every odd prime \(q\), choose a random tag \(a_q\) uniformly in \((\mathbb Z/q\mathbb Z)^*\), independently for different primes. If \(q\le y\) ranges over these primes, put \(m_q=\operatorname{ord}_q(2)\) and \(M_y=\operatorname{lcm}_{2<q\le y}m_q\). Let \(A_y\) be the fraction of integer exponents modulo \(M_y\) satisfying
\[
 2^k\not\equiv a_q\pmod q\quad(2<q\le y),\qquad
 L_y=A_y\prod_{2<q\le y}(1-1/q)^{-1}.
\]
Equivalently the exponent \(k\) is uniform in the profinite integers, with every finite modulus having its uniform law. When a new tag \(a_q\) is revealed, each old surviving \(k\) survives with probability \(1-1/(q-1)\). Thus
\[
 \frac{L_y}{C_2(y)}\text{ is a nonnegative mean-one martingale},\qquad
 C_2(y)=\prod_{2<q\le y}\bigl(1-(q-1)^{-2}\bigr).
 \tag{4}
\]
We show it is bounded in every \(L^r\), with the uniform bound
\[
 \|L_y\|_r\ll r^2\quad(r=1,2,\ldots),
 \tag{5}
\]
to control eventual moment determinacy. Consequently \(L_y\) has a limit \(L_\infty\) almost surely and in every fixed \(L^r\), by (4), the \(L^{r+1}\) bound, and the positivity of \(C_2=\lim C_2(y)\). Define \(\Lambda=2L_\infty/\log2\). Its mean is \(\lambda_0\).

### 3.1 A weighted Romanoff estimate

For odd squarefree \(d\) put \(e(d)=\operatorname{ord}_d(2)\), with \(e(1)=1\). We use a weighted version of the classical [Romanoff convergence sum as discussed by Erdős](https://www.renyi.hu/~p_erdos/1971-14.pdf#page=2):
\[
 \sum_{\substack{d\ {\rm odd}\\ d\ {\rm squarefree}}}
       \frac{a^{\omega(d)}}{d\,e(d)}<\infty
        \quad\hbox{for each }a\ge1 .
 \tag{6}
\]
Moreover the sum restricted to \(d=1\) or all prime factors \(>Q\) is bounded by an absolute constant whenever \(Q\ge\exp(Ca)\) for some sufficiently large absolute \(C\).

Here is a proof with the uniform dependence. If \(e(d)\le T\), every prime of \(d\) divides \(B(T)=\prod_{1\le j\le T}(2^j-1)\), and \(\log B(T)\ll T^2\). Thus the sum of \(a^{\omega(d)}/d\) with \(e(d)\le T\) and factors \(>Q\) is at most \(\prod_{q\mid B(T),\ q>Q}(1+a/q)\). For \(V=\max(Q,T^3)\), the primes of \(B(T)\) above \(V\) contribute \(O(T^2/(V\log V))\) to the reciprocal sum, since their log product is \(O(T^2)\); the remaining reciprocal sum is at most \(\sum_{Q<q\le V}1/q\). If \(T\le Q^{1/3}\), the displayed product is \(O(1)\) when \(\log Q\ge Ca\). Otherwise, Mertens gives the product bound \(O((3\log T/\log Q)^a)\), with an absolute outer constant (its two extra logarithmic errors are \(O(a/\log Q)+O(a/(T\log T))=O(1)\)). Integrating these bounds against \(dT/T^2\) gives the stated uniform bound; in the upper part, put \(u=\log T-\tfrac13\log Q\) and use \((1+3u/\log Q)^a\le e^{u/2}\) if \(C\ge6\). For fixed \(a\) with no prime restriction, the same argument with fixed \(Q=2\) gives the bound \(O_a((1+\log T)^a)\), and integration proves (6).

### 3.2 The bound in \(r\)

For \(r\) independent uniform exponents \(k_i\) modulo \(M_y\), let \(d_q\) be the number of distinct values of \(2^{k_i}\bmod q\). Independently averaging over each tag gives the exact identity
\[
 \mathbb E L_y^r
 =\mathbb E_{\boldsymbol{k}}\prod_{2<q\le y} F_q(\boldsymbol{k}),\qquad
 F_q(\boldsymbol{k})=\frac{1-d_q/(q-1)}{(1-1/q)^r}.
 \tag{7}
\]
For \(q>2r+2\), comparison with \(d_q=r\) gives
\[
 |\log F_q|\le C r^2/q^2+\frac Cq
            \sum_{i<j}\mathbf1_{m_q\mid k_i-k_j},
 \tag{8}
\]
with absolute \(C\). Indeed the all-distinct factor differs from 1 in logarithm by \(O(r^2/q^2)\); changing \(d_q\) back to \(r\) changes the logarithm by at most \(2(r-d_q)/q\), up to an absolute constant, and \(r-d_q\) is bounded by the number of colliding pairs.

For \(r\ge2\) split at \(Q=\exp(C' r^2)\) with \(C'\) large. The product of the small factors in (7) is at most \((C''\log Q)^r\) by Mertens and the trivial upper bound for each numerator. Beyond \(Q\), (8) bounds the product by a constant times a product over the \(\binom r2\) pairs of factors
\[
 \prod_{\substack{Q<q\le y\\m_q\mid k_i-k_j}}(1+C'''/q).
\]
Hölder with exponent \(\binom r2\) for each pair reduces the expectation to the corresponding one-pair moment. At this power the individual factors are at most \(1+O(r^2)/q\), uniformly for \(q>Q\). Expanding their product gives the sum in (6) restricted to prime factors \(>Q\), because a uniform exponent difference modulo \(M_y\) is divisible by \(e(d)\mid M_y\) with probability \(1/e(d)\). The uniform bound in §3.1 applies. Taking the \(r\)-th root proves (5); \(r=1\) follows from (4).

For nondegeneracy, after the tag at 3 exactly one exponent parity survives. The tag at 5 eliminates half of that parity for two of its four possible values, and none for the other two. Hence
\[
 L_5/C_2(5)\in\{2/3,4/3\}
 \quad\hbox{with equal probabilities}.
\]
This is the conditional mean of \(L_\infty/C_2\) given the two tags by (4) and uniform integrability. Conditional Jensen for \(\exp(-\Lambda)\) then proves (1), and also shows that the mixing law is genuinely nonconstant.

## 4. Transferring the model under (2)

For fixed \(r\), let \(\boldsymbol{k}\) run over ordered distinct exponents in \([1,K]\). Then
\[
 \lim_{K\to\infty}
  \mathbb E_{\boldsymbol{k}}\mathfrak S(0,-2^{k_1},\ldots,-2^{k_r})
    =2^r\mathbb E L_\infty^r.
 \tag{9}
\]
The prime 2 contributes \(2^r\), because every offset is even. For each odd \(q\) the product has factor \(F_q\) in (7): the residues banned by the shifts include 0 and the \(d_q\) distinct nonzero powers of 2. For fixed \(Q\), \(\mathbb E_{\boldsymbol{k}}\prod_{2<q\le Q}F_q\to \mathbb E L_Q^r\) by distribution of integer exponents in their fixed common period. Removing repeated exponents from the sampling changes the probability of any event on this finite space by \(O_r(1/K)\).

We justify extending the odd-prime factor product beyond \(Q\) with \(K\) still variable. For \(q>Q>2r+2\) use (8). For any fixed \(b>0\) define
\[
 R_Q(j)=\prod_{\substack{q>Q\\q\mid2^j-1}}(1+b/q),\qquad j\ge1 .
\]
For every fixed \(v\ge1\), the supremum over \(K\) of
\(K^{-1}\sum_{1\le j\le K}(R_Q(j)^v-1)\) tends to zero as \(Q\to\infty\). Indeed \((1+b/q)^v\le1+a/q\) for a fixed \(a=a(b,v)\). Expand the product and use \(\#\{j\le K:e(d)\mid j\}/K\le1/e(d)\); the remaining sum is the tail of (6) over \(d>1\) with all prime factors \(>Q\). For a pair of distinct exponents drawn uniformly in \([1,K]\), the probability of any absolute difference \(j\) is at most \(2/(K-1)\). Thus the same convergence holds for each pair in the tuple, with at most a constant loss. Choose \(b\) large enough for (8). The product of the odd-prime tail factors differs from 1 in \(L^2\) by \(o_Q(1)\) uniformly in \(K\): its lower bound is \(\exp(-O_r(1/Q))\), and its upper bound is \(\exp(O_r(1/Q))\prod_{i<j}R_Q(|k_i-k_j|)\). For the latter product squared, Hölder and the one-pair estimate give expectation \(1+o_Q(1)\); the product is always \(\ge1\). The same pair expansion with \(Q\) replaced by a fixed sufficiently large cutoff, now using the full series (6), bounds the \(L^2\) norm of every truncated local product \(\prod_{2<q\le Q}F_q\) uniformly in \(K,Q\). Its finitely many tiny-prime factors are bounded, and may include zeros. Cauchy–Schwarz therefore shows that the mean singular series differs from the mean truncated singular series by \(o_Q(1)\) uniformly in \(K\). This proves (9) on sending \(K\) and then \(Q\) to infinity.

With \(K=\lfloor\log X/\log2\rfloor\), (2) and (9) give for the count \(N_X\) of prime values \(p-2^k\) with \(1\le k\le K\), for a uniform prime \(p\in(2X,3X]\),
\[
 \lim_{X\to\infty}\mathbb E(N_X)_r
    =\frac{2^r}{(\log2)^r}\mathbb E L_\infty^r=\mathbb E\Lambda^r,
\]
where \((n)_r=n(n-1)\cdots(n-r+1)\). These are the factorial moments of the proposed mixed Poisson law.

For clarity, (5) is enough to identify the law from its moments; no unrestricted moment-determinacy assumption is needed. If \(P_\lambda\) has Poisson law of mean \(\lambda\), then \((\mathbb E P_\lambda^r)^{1/r}\ll r+\lambda\), by \(x^r\le(r/(et))^r e^{tx}\), the Poisson exponential moment, and \(t=\min(1,r/\lambda)\) (take \(t=1\) when \(\lambda=0\)). Averaging over \(\Lambda\) bounds the mixed Poisson ordinary moments \(m_r\) by \((C r^2)^r\). This bound is shared by every law with the same ordinary moments. For any such nonnegative variable, its square root with a uniform independent random sign has zero odd moments and its \(2r\)-th moment is \(m_r\); the bound implies a finite exponential moment of its absolute value for some positive parameter by the exponential series and \(r!\ge(r/e)^r\). So those symmetric-square-root laws are determined by their moments, and the original nonnegative laws coincide. On the arithmetic side, bounded moments of one higher order ensure uniform integrability, and the first moment ensures tightness. Thus all subsequential limits have the claimed mixed law. Finally the cutoffs and window reduction from §1 prove the stated conditional conclusions.

## 5. Scope and finite checks

The method-of-moments transfer is in the tradition of [Gallagher's conditional theorem on primes in short intervals](https://doi.org/10.1112/S0025579300016442) and later work such as [Kowalski's singular-series averages](https://people.math.ethz.ch/~kowalski/singular-series-distribution.pdf). The order-sum idea in §3.1 is classical Romanoff; the growing-\(a\) cutoff there, together with the explicit tag martingale and the conditional distinction between the factorial and power-of-two laws, are the points used here. The numerical preprint of Guirous is cited for its publicly stated abstract and prediction; its PDF was not available in the source snapshot used here. [Johan Land has a separate unconditional infinitude claim](https://johanland.com/) for #1059; our conditional density conclusion is not used to assess that claim. This note does not prove the full prime-tuple hypothesis or the unconditional density for the factorial count.

As a finite check of (7), for the odd primes \(3,5,7,11\) we compared the exact distribution across all 480 tag vectors and the exact first three Euler-product moments across exponent tuples modulo 60. Both ways gave \(693/1024,\ 3160157/5898240,\ 201331053/419430400\), respectively. The eight choices at 3 and 5 separately gave four examples of each conditional value \(2/3,4/3\). These calculations check the model's normalization, not the conditional passage to prime counts.
