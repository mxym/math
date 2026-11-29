# Additive energy sets the Gaussian cutoff for selected negacyclic coefficients

**Scope.** We compare two supplied continuous forward laws. The inputs are independent real Gaussian polynomials and the observed coefficients are a prescribed set, not an inferred object. The result concerns the joint distribution and not the inversion of a product, an integer-noise model, or a protocol.

For even \(d=2m\), let \(U,V\) be independent standard real Gaussian vectors of dimension \(d\), multiply them as polynomials in \(\mathbb R[x]/(x^d+1)\), and divide by \(\sqrt d\). For \(S\subset\{0,\ldots,d-1\}\), let \(P_{d,S}\) be the law of the selected coefficients and \(Q_S=N(0,I_{|S|})\). Put
\[
 E(S)=\#\{(i,j,h,l)\in S^4:i+j\equiv h+l\pmod d\},\qquad
 v_d=\frac{E(S)}{2d^2}.
\]
Ordered quadruples include repeats. As \(d\to\infty\) through even integers, if \(v_d\to v\in[0,\infty]\), then
\[
 \boxed{\quad d_{\rm TV}(P_{d,S},Q_S)\ \longrightarrow\
       2\Phi(\sqrt v/2)-1 .\quad}                                      \tag{1}
\]
The convention at \(v=\infty\) is 1. Here \(d_{\rm TV}\) is half the \(L^1\) distance of densities and \(\Phi\) is the standard normal cdf.

For the first \(k\sim b\,d^{2/3}\) coefficients this reobtains the [previous consecutive-block theorem](cyclotomic-gaussian-product-block.md), with \(v=b^3/3\). For a uniformly sampled size-\(k\) subset, independent of the polynomials, the critical size is instead \(d^{3/4}\): when \(k/d^{3/4}\to b\in[0,\infty]\), the conditional distance given the subset tends in probability to \(2\Phi(b^2/(2\sqrt2))-1\). A choice of shape, not just a number of retained coefficients, can therefore change the validity range of a Gaussian approximation. This theorem applies in particular to dyadic cyclotomic rings.

## 1. Conditional scatter and exact covariance arithmetic

Write \(k=|S|\), discarding the trivial \(k=0\) case. The \(m\) odd roots in the upper half plane have angles \(\theta_j=(2j+1)\pi/d\), \(0\le j<m\). Real and imaginary evaluations at them, divided by \(\sqrt m\), are an orthogonal real transform. This follows from full-root discrete Fourier orthogonality and pairing the conjugate roots. In this transform the product divided by \(\sqrt d\) is multiplication of two independent complex standard-real-coordinate pairs divided by \(\sqrt2\). Conditional on the first polynomial, the product has independent Gaussian pairs with covariances \(W_j I_2\), where \(W_j\) are independent mean-one exponentials. Restriction to \(S\) and inverse transform therefore gives
\[
 X\mid A\sim N(0,I_k+A),\qquad A=\sum_{j=0}^{m-1}\delta_j P_j,\qquad
 (P_j)_{ih}=m^{-1}\cos((i-h)\theta_j),
 \quad \delta_j=W_j-1.                                                  \tag{2}
\]
All matrices here are real, index sets for \(i,h\) are \(S\), and a \(P_j\) is the sum of the two Gram vectors of the restricted cosine-sine pair. Thus \(P_j\succeq0\), \(\sum_jP_j=I_k\), \(\operatorname{tr}P_j=w=k/m\), and \(P_j^2\preceq wP_j\).

Let \(f(t)=0\) when \(d\nmid t\) and \(f(t)=(-1)^{t/d}\) otherwise. The average of \(\cos(t\theta_j)\) is \(f(t)\): odd \(t\) cancel in conjugate positions of the upper half plane, while even \(t\) use the geometric sum. Thus the covariance tensor \(\Sigma_{ij,hl}=\mathbb E A_{ij}A_{hl}\) is
\[
 \Sigma_{ij,hl}=d^{-1}\bigl(f(i+h-j-l)+f(i+l-j-h)\bigr).                 \tag{3}
\]
In the following elementary counts implicit constants are universal. For each ordered tuple in \(S^4\), the three partitions into two pairs give the three pair-sum conditions modulo \(d\). If two distinct conditions hold, two coordinates are either equal or antipodal (subtract the two congruences). After choosing one of these coordinates and one further coordinate, the other two are determined up to constant multiplicity; hence at most \(O(k^2)\) such tuples. Similarly each of the three conditions holds on at most \(O(k^2)\) tuples with a repeated coordinate: after imposing equality at two positions, either a second equality is forced or one coordinate is specified by two others (or a doubled coordinate has at most two possibilities modulo \(d\)).

Let \(\mathcal R\) be the unordered four-element subsets with exactly one pair-sum condition, and write \(N=|\mathcal R|\). Each gives eight ordered solutions to \(i+j\equiv h+l\); thus \(E(S)=8N+O(k^2)\). Let \(\sigma_R=f(i+j-h-l)\in\{1,-1\}\) on the unique partition for \(R\); it is independent of the order within and between its two pairs because \(f\) is even. The signed cross terms even admit an exact correction. Let \(a_S\) be the number of ordered antipodal pairs in \(S^2\), and put \(J=k^2-a_S^2\). The product \(f(i+h-j-l)f(i+l-j-h)\) is \(+1\) when \(i=j,h=l\), is \(-1\) when both pairs \((i,j),(h,l)\) are antipodal, and otherwise is zero. Indeed in the latter nonzero case one argument is zero and the other is \(\pm d\). Its sum is \(J\), and by permutation the same holds for the other cross terms. Hence
\[
 \|\Sigma\|_{\rm HS}^2=(2E(S)+2J)/d^2.                                 \tag{4}
\]
Also if \(B\) is an independent copy of \(A\),
\[
  \mathbb E\operatorname{tr}(ABAB)
   =\sum_{i,j,h,l}\Sigma_{ij,hl}\Sigma_{jh,li}
   =(E(S)+3J)/d^2.                                                     \tag{5}
\]
For (5), one \(f\) choice in each factor addresses the same partition \(i+h\equiv j+l\) and the other three products use distinct partitions. These signs affect the test statistic but not the leading overlap variances because \(0\le J\le k^2\).

## 2. Scatter estimates

Throughout §§2–4 assume \(v_d\) bounded. By Cauchy–Schwarz on the \(d\) modular pair sums, \(E(S)\ge k^4/d\), so \(k=O(d^{3/4})\) and \(w=O(d^{-1/4})\).

Consider the real linear map \(T:a\mapsto\sum_j a_jP_j\) into the Frobenius matrix space. For every real matrix \(M\), Cauchy–Schwarz inside the trace gives
\[
 \sum_j|\langle P_j,M\rangle_F|^2
 \le \sum_j(\operatorname{tr}P_j)\operatorname{tr}(P_j M^\mathsf TM)
 = w\|M\|_F^2 .                                                       \tag{6}
\]
Consequently \(\|T\|^2\le w\) and the covariance operator \(\Sigma=TT^*\) has operator norm at most \(w\). Also \(\mathbb EA^2=\sum_jP_j^2\preceq wI_k\). We use the following estimates for fixed \(p>0\) and \(e=6,10\):
\[
 \mathbb E\|A\|_{\rm op}^p=O_p((w\log d)^{p/2}),\quad
 \mathbb E\|A\|_F^2\le kw,\quad
 \mathbb E\|A\|_F^4=O((kw)^2),\quad
 \mathbb E\operatorname{tr}A^e=O_e(kw^{e/2}).                          \tag{7}
\]
For the first estimate, the bound \(\mathbb E|\delta_j|^h\le h! C^h\), \(h\ge2\), and \(P_j^h\preceq w^{h-2}P_j^2\) give, for both signs of \(\delta_j P_j\), the hypotheses of [Tropp's subexponential matrix Bernstein inequality, Thm. 6.2](https://arxiv.org/abs/1004.4389) with variance \(O(w)\) and scale \(O(w)\). The two-sided tail is \(2k\exp[-c\min(t^2/w,t/w)]\). Integrating at and above a large multiple of \(\sqrt{w\log d}\) proves the estimate, and gives a high-probability bound \(\|A\|_{\rm op}\le\eta=C_0\sqrt{w\log d}=o(1)\). For the Frobenius fourth moment use the elementary quadratic-form variance bound \(\operatorname{Var}(\delta^\mathsf T H\delta)\le C\|H\|_{\rm HS}^2\), for real symmetric \(H\), from independent centered variables of variance one and bounded fourth moment. With \(H=T^*T\), its trace is at most \(kw\) and its operator norm at most \(w\). Finally, the centered-Hermitian [matrix Rosenthal inequality of Mackey et al., Cor. 7.4, Eq. (7.4)](https://arxiv.org/abs/1201.6002) bounds the \(e\)-th Schatten moment by a fixed multiple of
\(\operatorname{tr}[(\sum P_j^2)^{e/2}]+\sum_j\mathbb E|\delta_j|^e\operatorname{tr}P_j^e\).
Here \(e=4p\) with \(p\ge1.5\); the terms are at most \(kw^{e/2}\) and \(C_e kw^{e-1}\).

The shifted exponential also has the scalar Poincaré inequality \(\operatorname{Var}h(\delta_j)\le4\mathbb E|h'(\delta_j)|^2\). In unshifted coordinates bound the variance by \(\mathbb E|h(W)-h(0)|^2\), then write the difference as an integral and apply Cauchy–Schwarz with \(e^{-t/2}\) as the weight for \(|h'(t)|^2\); the final integral of \(2e^{-x/2}\) for \(x\ge t\) gives the factor 4. The inequality tensorizes by conditional variance over independent variables. Write \(T_\ell=\operatorname{tr}[(AB)^\ell]\). For \(\ell=2,3\) differentiate in one coefficient of \(A\), giving respectively \(2\operatorname{tr}(P_j BAB)\) and \(3\operatorname{tr}(P_j BABAB)\); differentiation in \(B\) is symmetric. By (6)–(7), independence, and Cauchy–Schwarz for the joint Frobenius/operator moments in \(A\),
\[
 \operatorname{Var}T_2=O(kw^4\log^2d)=o(1),\qquad
 \operatorname{Var}T_3=O(kw^6\log^4d)=o(1).
\]
Indeed \(\|BAB\|_F\le\|A\|_F\|B\|_{\rm op}^2\) and
\(\|BABAB\|_F\le\|A\|_F\|A\|_{\rm op}\|B\|_{\rm op}^3\).
Only triples with the same index survive when taking the expectation of the three \(A\)'s (and separately of the three \(B\)'s) in \(T_3\). For psd \(P_i,P_j\),
\[
 0\le\operatorname{tr}[(P_iP_j)^3]
    \le w^4\operatorname{tr}(P_iP_j).
\]
This follows by using \(P_i^{1/2}P_jP_i^{1/2}\), whose eigenvalues lie in \([0,w^2]\). As the sum of the last traces is \(k\), \(\mathbb ET_3=O(kw^4)=o(1)\). In particular \(T_3\to0\) in probability. The same derivative argument yields \(\operatorname{Var}(\operatorname{tr}A^6)\le Cw\mathbb E\operatorname{tr}A^{10}=O(kw^6)=o(1)\). The expectation is \(O(kw^3)=O(1)\).

Define
\[
 S_1(A)=\|T^*A\|^2,\qquad S_2(A)=\mathbb E_B T_2
                      =\sum_j\operatorname{tr}(AP_jAP_j).
\]
Both are nonnegative. The quadratic-form variance rule with \((T^*T)^2\) gives \(\mathbb ES_1=\|\Sigma\|_{\rm HS}^2\) and \(\operatorname{Var}S_1\le C w^2\|\Sigma\|_{\rm HS}^2=o(1)\). Also \(\operatorname{Var}S_2\le \operatorname{Var}T_2=o(1)\) and its mean is (5). Cut to a good event \(\mathcal G(A)\) imposing all of
\[
 \|A\|_{\rm op}\le\eta,\quad \|A\|_F^2\le(1+kw)\log d,\quad
 \operatorname{tr}A^6\le M,\quad S_1(A),S_2(A)\le M,\quad
 \max_j\delta_j\le K\log d.                                             \tag{8}
\]
For a fixed \(K>10\) and a sufficiently large fixed \(M\) (depending only on the upper bound for \(v_d\)), this has probability \(1-o(1)\). For the Frobenius cutoff use Markov; for the last use the exponential tail.

## 3. The true mixture second moment

Let \(\widetilde P\) be the law of \(X\) conditioned on \(\mathcal G(A)\). It is \(o(1)\) in TV from \(P_{d,S}\). Integration of two Gaussian densities of covariances \(I+A,I+B\) against \(Q_S^{-1}\) yields
\[
 \mathbb E_{Q_S}(d\widetilde P/dQ_S)^2=
 \mathbb E[D(A,B)\mid\mathcal G(A),\mathcal G(B)],\quad
 D(A,B)=\det(I-AB)^{-1/2}.                                              \tag{9}
\]
Indeed \((I+A)[(I+A)^{-1}+(I+B)^{-1}-I](I+B)=I-AB\), and the middle precision is positive definite on (8) for large \(d\). In particular no untrimmed \(L^2\) claim is needed.

The trace expansion for the logarithm gives on (8)
\[
 \log D=\tfrac12 T_1+\tfrac14 T_2+\tfrac16 T_3+O_M(\eta^2).
                                                                         \tag{10}
\]
For \(j\ge3\), Schatten Hölder and the operator norm bound give
\(\left|\operatorname{tr}[(AB)^j]\right|\le
(\operatorname{tr}A^6\operatorname{tr}B^6)^{1/2}\eta^{2(j-3)}\).
This deterministic bound makes the part of (10) after its second term bounded and permits the tail \(j\ge4\) to be discarded. Merely bounding \(\|AB\|_F^2\) would lose a power at \(k\asymp d^{3/4}\).

Suppose \(v_d\to v<\infty\). Conditional on \(A\), \(T_1=\sum_j\delta'_j\operatorname{tr}(AP_j)\) has variance \(S_1(A)\to4v\). By (8) the maximal coefficient is at most \(w\eta\) with high probability; the centered exponential characteristic function expanded to order two has summed error bounded by \(O_t(w\eta S_1(A))\) at any fixed real argument \(t\). This proves \(T_1\Rightarrow N(0,4v)\), including a constant zero limit if \(v=0\). Formula (5) and the variance bound give \(T_2\to 2v\) in probability, and \(T_3\to0\) as above. The limits persist when conditioning on both good events. To pass to expectations of \(D\) in (9) we now prove uniform integrability.

Fix \(A\) good. For each fixed \(l\), \(\mathbb E_B e^{l T_1}\le e^{C_l M}\) from the exact scalar exponential moment and (8); thus it suffices, by Cauchy–Schwarz and (10), to bound each fixed exponential moment of \(|T_2|\) with the \(B\) cutoff. With \(B=T\delta'\), set \(M_A=T^*(H\mapsto AHA)T\), a real symmetric matrix, so \(T_2=(\delta')^\mathsf T M_A\delta'\) and \(\operatorname{tr}M_A=S_2(A)\). We have
\[
 \|M_A\|_{\rm op}\le w\eta^2,\qquad
 \|M_A\|_{\rm HS}^2
       \le w\sum_j\|AP_jA\|_F^2
       \le w^2\eta^2\|A\|_F^2.                                         \tag{11}
\]
For the last inequality use \(\|AP_jA\|_F^2\le\|A\|_{\rm op}^2\|AP_j\|_F^2\) and \(\sum_jP_j^2\preceq wI\). Restrict only the independent scalar cutoffs in \(B\), absorbing their probability at most one, and write the resulting independent truncated variables as \(\zeta_j+\mu_d\), with \(\mathbb E\zeta_j=0\), \(|\zeta_j|\le O(\log d)\), common variance bounded by an absolute constant and \(|\mu_d|=O(d^{-K}\log d)\). Because \(\|\zeta\|_2=O(\sqrt d\log d)\), the difference between \(T_2\) and \(\zeta^\mathsf TM_A\zeta\) is uniformly \(o(1)\) by (11). The expectation of the latter quadratic form is \(O(M)\). The [Rudelson–Vershynin Hanson–Wright inequality, Thm. 1.1](https://arxiv.org/abs/1306.2872) gives the two scales
\[
       O((\log d)^2\|M_A\|_{\rm HS}),\qquad
       O((\log d)^2\|M_A\|_{\rm op})
\]
in its centered two-sided tail, both \(o(1)\) uniformly over good \(A\). Indeed from (8)–(11) the squared first scale is \(O(w^3(1+kw)\log^6d)=o(1)\), and the second \(O(w^2\log^3d)=o(1)\). Integrating this tail shows that the expectation of the fixed exponential of the absolute centered variable is bounded (and tends to one); equivalently bound the tail exponential of a minimum by a sum of its Gaussian and exponential versions. This proves the required bound for \(T_2\). We obtain a bounded moment of \(D\) of any fixed order on the trimmed product, using \(\Pr(\mathcal G)\to1\). Therefore
\[
     \mathbb E_{Q_S}(d\widetilde P/dQ_S)^2\ \longrightarrow\
        \mathbb E e^{G/2+v/2}=e^v,\qquad G\sim N(0,4v).                \tag{12}
\]
This already gives (1) if \(v=0\).

## 4. A signed fourth chaos accounts for the full limit

Suppose \(0<v<\infty\); then \(N/d^2\to v/4\). Form the statistic
\[
 F(x)=\sum_{R\in\mathcal R}\sigma_R\prod_{i\in R}x_i
\]
with symmetric fourth-order kernel \(H\), whose entry is \(\sigma_R/4!\) for any ordering of the four indices of \(R\) and zero otherwise. Under \(Q_S\), it is fourth Gaussian chaos, with variance \(N=4!\|H\|_F^2\). For a flattening into \(r\) and \(4-r\) slots, \(1\le r\le3\), the absolute row and column sums are \(O(k^{3-r})\) and \(O(k^{r-1})\): fixing all but one index of a putative rectangle determines the last up to the three pair partitions, including wraparound. The squared operator norm of each flattening is at most \(O(k^2)\). Its contraction after normalization by \(\sqrt N\) has squared norm \(O(k^2/N)=o(1)\), by multiplying the squared operator norm and squared Frobenius norm of the unnormalized flattening and dividing by \(N^2\). The [Nualart–Peccati fixed-chaos theorem](https://arxiv.org/abs/math/0503598) gives \(F/\sqrt N\Rightarrow N(0,1)\).

Under the mixture take \(X=(I+A)^{1/2}g\), with \(g\sim Q_S\) independent. Conditional Wick expansion gives degrees 4, 2 and 0. The fourth kernel differs from \(H\) by \(O(\eta)\|H\|_F\) on the good event, by telescoping its four square-root factors. The degree-two kernel contracts \(H\) with \(A\) (the contraction with \(I\) is zero by distinct indices), times the factor 6 and two uniformly bounded square-root factors. Using (6) for the covariance as an operator yields
\(\mathbb E\|H\mathbin{\lrcorner} A\|_F^2\le w\|H\|_F^2\); hence after normalization the random degree-two term has vanishing variance on the good event. Here contraction fixes two tensor indices and sums against a pair of entries of the matrix. The constant term is \(3\langle A,H_{2,2} A\rangle_F\), using the two-by-two flattening \(H_{2,2}\) as an operator on matrices. Its variance is bounded by \(C\|T^*H_{2,2}T\|_F^2\le Cw^2\|H\|_F^2=o(N)\) by the quadratic variance rule. For its expectation, summing the three covariances in (3) for the Wick pairings of each distinct \(R\) gives \(2\sigma_R/d\): the unique pair partition appears twice and the others vanish. Thus the constant term's mean is \(2N/d\). Altogether
\[
                 F(X)/\sqrt N\ \Rightarrow\ N(\sqrt v,1).               \tag{13}
\]
The same holds under \(\widetilde P\).

To upgrade the scalar shift to an exact TV limit let \(Z=F/\sqrt N\), \(L=d\widetilde P/dQ_S\), and \(g_D(z)=\min(D,e^{\sqrt v z-v/2})\) for a fixed \(D>0\). The null and shifted limits and (12) give
\[
 \lim\mathbb E_{Q_S}(L-g_D(Z))^2
  =e^v+\mathbb E_0 g_D^2-2\mathbb E_{\sqrt v}g_D
  =\mathbb E_0(e^{\sqrt v Z_0-v/2}-g_D(Z_0))^2
\]
where \(\mathbb E_a\) is expectation for a scalar \(N(a,1)\) and \(Z_0\sim N(0,1)\). Sending \(D\to\infty\) and using Cauchy–Schwarz and bounded continuous testing now gives the variation distance of the two limiting scalar normals, \(2\Phi(\sqrt v/2)-1\). This also holds for the untrimmed law, proving (1) for finite \(v\).

If \(v_d\to\infty\), choose any large fixed \(v_0\) and construct a subset of \(S\) by adding one coordinate at a time until \(E/(2d^2)\ge v_0\). Before the threshold the size is \(O_{v_0}(d^{3/4})\) by the energy lower bound. Adding one coordinate changes energy by \(O((k+1)^2)=o(d^2)\), because fixing one slot determines the last once the middle two have been chosen. Thus the subset has energy parameter tending to \(v_0\). Projecting to it and using data processing gives the finite limit as a lower bound on the original variation distance. Send \(v_0\) to infinity.

## 5. Randomly spread coordinates, previous case, and replay

For a uniform \(k\)-subset and \(k\sim b\,d^{3/4}\) with \(0<b<\infty\), the distinct-tuple energy has mean
\((d^3+O(d^2))(k)_4/(d)_4\sim k^4/d\).
Write \((n)_j=n(n-1)\cdots(n-j+1)\). For disjoint tuples their inclusion indicators are negatively correlated under fixed-size sampling. For \(t\in\{1,2,3\}\) common indices, there are \(O(d^{6-t})\) ordered pairs of tuples and probability at most \((k/d)^{8-t}\) for each pair. Count by choosing the first tuple, then all but one of the remaining positions of the second. Four common indices give \(O(d^3)(k/d)^4\). These contributions are \(o((k^4/d)^2)\) in this window. At most \(O(k^2)=o(d^2)\) ordered repeated-index solutions were omitted. Thus \(E(S)/d^2\to b^4\) in probability. The conditional limit follows from (1) (or by extracting almost surely convergent subsequences). When \(b=0\) use the same mean and the repeated-index bound; when \(b=\infty\) compare to a random subset of size \(\lfloor b_0 d^{3/4}\rfloor\) of \(S\) for fixed \(b_0\) and then increase \(b_0\).

For consecutive \(S\) of size \(k=o(d)\), there is no wrap for large \(d\), and the integer triangular pair counts yield \(E(S)=(2k^3+k)/3\). This explains the previous \(d^{2/3}\) formula and its constant. The new content is a single sharp profile for **every** coordinate pattern, including substantial wrap, and the larger random-subset window; the old consecutive theorem is not a separate new result. The overlap determinant and fourth-chaos strategy were already used in this repository’s contiguous treatment. The [Li–Woodruff Gaussian matrix product comparison](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.APPROX/RANDOM.2021.35) concerns independent rectangular matrices rather than the shared cyclic structure controlling arbitrary coefficient patterns here. No independence of selected coordinates was assumed.

The adjacent standard-library checker replays the signed covariance and Wick coefficients, exact tuple leading terms, energy counts, and the two disjoint/overlap sampling probabilities on generated finite examples. These checks do not replace the asymptotic mixture proof.
