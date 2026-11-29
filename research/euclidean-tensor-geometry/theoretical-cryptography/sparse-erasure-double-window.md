# A double sparsity–Shannon window for module hashing of uniform erasure sources

For a uniformly random linear output map with sparse entries, the Shannon fluctuation can coexist with a statistical penalty from isolated output rows. The penalty need not be a constant when the public matrix itself contains surviving zero rows. With multiple components sharing one matrix support, rare simultaneous row defects can also retain correlations invisible to the Gaussian entropy-fluctuation limit.

## 1. Model and theorem

Fix prime powers \(q_1,\ldots,q_r\), \(r\ge1\), and the product ring \(C=\prod_j\mathbb F_{q_j}\), regarded as a module over itself. Write \(Q=\prod_j q_j\). For each length \(n\), the source is uniform on \(C^n\). At site \(i\), a random erasure pattern \(E_i\in\{0,1\}^r\) specifies which coordinates are not revealed; \(E_{i,j}=1\) means erased. The patterns are independent of the source and iid across sites, with an arbitrary joint law within a site, allowed to vary with \(n\). Let \(J_j=\{i:E_{i,j}=1\}\), \(M_j=|J_j|\), and let \(p_n=\min_j\Pr(E_{i,j}=1)\to p>0\). The side information consists of these patterns and all nonerased input values.

Independently draw a public \(k_n\times n\) matrix over \(C\). For each entry, independently across its positions, with probability \(1-\rho_n\) put zero in **all** \(r\) components, otherwise choose independently uniform nonzero values in the \(r\) fields. Thus the component matrices \(A_j\) share the same nonzero positions. Let \(D_n(A)\) be total variation from uniform output in \(C^{k_n}\) independent of the side information, at a fixed public matrix, with the distance averaged over the side information.

Assume \(k_n/n\to p\), \(\rho_n=(\log n+t_n)/(p_n n)\), \(t_n\to t\in\mathbb R\). For each nonempty \(S\subseteq\{1,\ldots,r\}\), put \(u_{S,n}=\Pr(\exists j\in S:E_{i,j}=1)\) and assume the extended limits
$$
 \delta_S=\lim_{n\to\infty}\big(u_{S,n}/p_n-1\big)\log n,\qquad
 \delta_0=\lim_{n\to\infty}(1/p_n-1)\log n
\tag{1}
$$
exist in \([0,\infty]\). With \(e^{-\infty}=0\) define
$$
 \lambda_S=p e^{-t-\delta_S},\quad \lambda_0=p e^{-t-\delta_0},\quad
 c_j=1-q_j^{-1},\quad
 \Lambda_{\rm ex}=\sum_{\emptyset\ne S}(-1)^{|S|+1}
                        \Big(\prod_{j\in S}c_j\Big)(\lambda_S-\lambda_0).
\tag{2}
$$
For the entropy window, assume there are deterministic \(g_n\to\infty\) and \(\pi\in[0,1]\) with
$$
 \Pr(\exists j:|M_j-k_n|\le g_n)\to0,\qquad
 \Pr(\forall j:M_j>k_n+g_n)\to\pi.
\tag{3}
$$
Examples of (3) with explicit Gaussian \(\pi\) are below. It excludes an unresolved bounded excess of free coordinates without making a nonzero-dispersion assumption on all components.

**Theorem.** Let \(Z_0(A)\) count the rows with no nonzero position in the original full matrix. Then
$$
    \mathbb E_A\big|D_n(A)-[\,1-\pi e^{-\Lambda_{\rm ex}}Q^{-Z_0(A)}\,]\big|
       \longrightarrow0,\qquad
    Z_0(A)\ \Longrightarrow\ {\rm Poisson}(\lambda_0).
\tag{4}
$$
In particular the mean distance converges to
\(1-\pi\exp[-\Lambda_{\rm ex}-\lambda_0(1-Q^{-1})]\). If \(\lambda_0=0\) the public-matrix distance concentrates at \(1-\pi e^{-\Lambda_{\rm ex}}\). If \(\lambda_0>0\) and \(\pi>0\) it has a nonconstant limiting distribution. The formula comes from the conditional distribution of the output, not a collision-moment estimate substituted for total variation.

## 2. A sparse row-rank estimate arbitrarily close to square

We use the following iid rank bound. For a fixed field of order \(q\), let \(B\) have \(k\) rows and \(m\) columns, where \(a n\le k\le m\le n\) for fixed \(a>0\), and \(m-k\ge g_n\to\infty\). Let each entry independently be zero with probability \(1-\rho\), otherwise uniform among the \(q-1\) nonzero field elements. Assume
\(m\rho\ge\log n-C\) and \(\rho\le C\log n/n\) for a fixed \(C\). Then, uniformly over these data,
$$
 \Pr\{\operatorname{rank}(B)\ne k-Z(B)\}=o(1),
\tag{5}
$$
where \(Z(B)\) counts the zero rows. This does not address a bounded gap \(m-k\).

For a given left relation candidate of support size \(s\) with its \(s\) coefficients nonzero, one column gives zero dot product with probability
$$
 v_s=\frac{1+(q-1)\gamma^s}{q},\qquad
 \gamma=1-\frac{q}{q-1}\rho.
\tag{6}
$$
Indeed each scaled entry has the same law, an additive character of nonzero frequency has mean \(\gamma\), and the trivial frequency gives one. Columns are independent. A nonzero row participating in a relation requires that not all the \(s\) rows are zero. The probability of a relation other than one comprising only zero rows is therefore bounded by
$$
 \sum_{s=1}^k {k\choose s}(q-1)^s
       \left[v_s^m-(1-\rho)^{ms}\right].
\tag{7}
$$
When this event fails, exactly the zero rows generate the whole space of left relations, giving (5).

Here are uniform bounds for (7), with \(L=\log n\). For \(s\rho\le u_0\) for a sufficiently small absolute \(u_0>0\), one has
$$
 0\le v_s-(1-\rho)^s\le\tbinom{s}{2}\rho^2,\qquad
 \log v_s\le-s\rho+C_1(s\rho)^2 .
\tag{8}
$$
A nonzero selection can cancel only if at least two entries are nonzero, giving the first estimate; the second follows from \((1-\rho)^s\le e^{-s\rho}\) and \(\log(1+y)\le y\). For fixed \(s\), use the difference-of-powers bound in (8): \(v_s^m-(1-\rho)^{ms}\le m{ s\choose 2}\rho^2 v_s^{m-1}=O_s(n^{-s-1}L^2)\). For \(s\le n/L^3\), dropping the subtraction gives a summand at most \(C_2^s/s!\), since \(m s^2\rho^2=O(s/L)\) and \(m\rho\ge L-C\). The sum in this region tends to zero by first truncating at a fixed \(s\) and then sending the truncation to infinity.

For \(n/L^3<s\le b_1 n/L\) with \(b_1>0\) small enough, (8) gives \(m\log v_s\le -\tfrac12 sL\), whereas \(\log[{k\choose s}(q-1)^s]\le s\log(C_3 n/s)=O(s\log L)\). The sum tends to zero. For \(b_1 n/L<s\le b_2 n\) with fixed sufficiently small \(b_2>0\), the lower bound \(\rho\ge (L-C)/n\) gives \(v_s\le c_0<1\) by (6). The total number of such candidates is at most \(\exp(n\,o_{b_2\downarrow0}(1))\) by the binomial entropy bound; choose \(b_2\) so this is dominated by \(c_0^m\) using \(m\ge an\).

Finally for \(s>b_2 n\), write \(s_0=k(q-1)/q\). If \(|s-s_0|>n/L^2\), the number of candidates is at most \(q^k\exp(-c n/L^4)\) in total, by the Chernoff bound for the weight of a uniform vector in \(\mathbb F_q^k\). Uniformly here \(v_s^m\le q^{-m}\exp(O(n^{1-c'}))\) for some \(c'>0\), since \(\rho s\ge b_2(L-C)\). That error is \(o(n/L^4)\) in the exponent, and \(k\le m\). On the central band \(|s-s_0|\le n/L^2\), \(\gamma^s\le\exp(-\rho k+O(1/L))\). If \(g=m-k\le n/L^2\), then \(\rho k\ge L-C-O(1/L)\) and \(m\gamma^s=O(1)\). If \(g>n/L^2\), then \(\rho k\ge a(L-C)\), so \(m\gamma^s=O(n^{1-a})=o(g)\). In either case the sum of the central candidates is at most \(q^{k-m}\exp(o(g)+O(1))\to0\). This completes the proof for every diverging \(g_n\), including a subpolynomial excess near square.

## 3. Exact total variation and the expected mask factor

Fix \(A\), the erasure patterns, and the revealed values. The unobserved input entries are still independent uniform field elements. Consequently the output for factor \(j\) is uniform on an affine translate of the image of the submatrix with columns \(J_j\), independently across \(j\). Uniform measure on a subset of size \(N\) in an ambient space of size \(K\) has total variation \(1-N/K\) from uniform on that space. Thus
$$
 1-D_n(A)=\mathbb E_J\prod_j q_j^{\operatorname{rank}(A_{j,J_j})-k_n}.
\tag{9}
$$
The revealed values do not affect this quantity. On the event some \(M_j<k_n-g_n\), the product is at most \(2^{-g_n}\) by the dimension bound. The remaining central band is negligible by (3). Let \(\mathcal G\) be the event all \(M_j>k_n+g_n\). On this event and the event \(|M_j-n\Pr(E_{i,j}=1)|\le n^{2/3}\) for each \(j\), the parameters of (5) hold with a common constant: \(M_j\rho_n\ge \log n+t_n-o(1)\), \(k_n\ge an\) eventually, and the gap diverges. The concentration event has probability \(1-o(1)\) by Hoeffding. Conditional on the masks, each factor submatrix individually has the iid law in (5). No independence across factors is necessary to apply the union bound.

Let \(Z_j(A,J_j)\) count rows vanishing on \(J_j\) in factor \(j\), equivalently rows whose common support has empty intersection with \(J_j\). Equations (5) and (9) imply
$$
 1-D_n(A)=\mathbb E_J\!\left[\mathbf1_{\mathcal G}
                                   \prod_j q_j^{-Z_j(A,J_j)}\right]
                  +o_{L^1(A)}(1).
\tag{10}
$$
All differences in deriving this expression are bounded by one and have vanishing mean over the indicated failures; between-matrix uniformity is not assumed. Since a raw zero row is counted for all \(j\), write \(Z_j=Z_0+\widetilde Z_j\). It suffices to show
$$
 W(A)=\mathbb E_J[\mathbf1_{\mathcal G}\prod_j q_j^{-\widetilde Z_j(A,J_j)}]
      \ \longrightarrow\ \pi e^{-\Lambda_{\rm ex}}
                            \quad\text{in }L^2(A).
\tag{11}
$$

For one row, let \(I_j\) mean that it vanishes on \(J_j\) but is not a raw zero row. Conditioned on the masks, for any nonempty \(S\),
$$
 \Pr_A(I_j=1\ \forall j\in S\mid J)
 = (1-\rho_n)^{|\bigcup_{j\in S}J_j|}-(1-\rho_n)^n.
\tag{12}
$$
Hence the one-row expectation of \(\prod_j q_j^{-I_j}=\prod_j(1-c_j I_j)\) is one plus the inclusion–exclusion expansion over the probabilities in (12). For every \(S\), simultaneously with probability \(1-o(1)\) over the masks,
\(\big||\bigcup_{j\in S}J_j|-nu_{S,n}\big|\le n^{2/3}\). The error in the corresponding logarithm of the first power in (12) is \(O(\rho_n n^{2/3})=o(1)\). Also \(n\rho_n^2=o(1)\). Therefore, uniformly on these typical masks,
$$
 k_n(1-\rho_n)^{|\bigcup_{j\in S}J_j|}\to\lambda_S,\qquad
 k_n(1-\rho_n)^n\to\lambda_0.
\tag{13}
$$
In evaluating (13), if the limit in (1) is finite then \(u_{S,n}/p_n\to1\); if infinite the power vanishes after multiplying by \(k_n\). The analogous statements hold for the raw row. Raising the one-row expectation to the \(k_n\)-th power, by independence of rows, gives \(e^{-\Lambda_{\rm ex}}+o(1)\) uniformly on the typical masks. This also shows \(\Lambda_{\rm ex}\ge0\), since the one-row expectation is at most one. Multiplying by \(\mathbf1_{\mathcal G}\) and averaging proves \(\mathbb E_A W\to\pi e^{-\Lambda_{\rm ex}}\).

## 4. Two masks remove only the extra defects

For \(\mathbb E_A W^2\) use two independent copies of the complete mask vector, \(J,J'\), and the **same** matrix. For nonempty sets \(S,T\) of factors, the analog of (12) for a row extra-zero in factors \(S\) of the first mask and factors \(T\) of the second mask is
$$
 (1-\rho_n)^{|\bigcup_{j\in S}J_j\,\cup\,\bigcup_{j\in T}J'_j|}
                                                    -(1-\rho_n)^n .
\tag{14}
$$
By independence at each site between mask copies, the union's membership probability is \(u^\times=u_{S,n}+u_{T,n}-u_{S,n}u_{T,n}\). Its empirical cardinality differs from \(nu^\times\) by at most \(n^{2/3}\), with probability tending to one simultaneously over all pairs. We claim \(k_n\) times (14) tends to zero uniformly on these typical copies:
* If \(\delta_0=\infty\), then \(u^\times\ge 2p_n-p_n^2\), so \((u^\times/p_n-1)\log n\ge(1-p_n)\log n\to\infty\). Both powers, multiplied by \(k_n\), tend to zero.
* If \(\delta_0<\infty\), then \(p_n\to1\), and \(1-u^\times\le(1-p_n)^2=O((\log n)^{-2})\). The population union differs from the entire \(n\)-set by a number whose product with \(\rho_n\) is \(o(1)\), also after the allowed empirical error. The two powers in (14) have ratio \(1+o(1)\) and both weighted limits equal \(\lambda_0\).

Expanding the product of \(2r\) factors \(1-c_j I_j\), all terms mixing the two masks therefore contribute \(o(1/k_n)\) per row. The unmixed terms each have exponent \(-\Lambda_{\rm ex}\) as before. Independence of rows gives \(\exp(-2\Lambda_{\rm ex})+o(1)\) for this conditional product moment. The two good-mask indicators have joint mean tending to \(\pi^2\) by independence of the complete mask vectors, even with arbitrary dependence within each site. This proves (11). The exact subtraction of the raw rows is essential when \(\lambda_0>0\).

The raw count has the binomial law \(\mathrm{Bin}(k_n,(1-\rho_n)^n)\), converging to \(\mathrm{Poisson}(\lambda_0)\) by (13). Equations (10)–(11) and the bound \(Q^{-Z_0}\le1\) give (4), including its mean and its nonconstant-limit claim.

## 5. Cutoffs and what the two parameters measure

**Fixed erasure law.** Suppose the vector law is fixed and \(p_n=p\in(0,1)\). Put \(k_n=pn+b\sqrt n+o(\sqrt n)\). Write \(I_*=\{j:\Pr(E_{i,j}=1)=p\}\) and let \((G_j)_{j\in I_*}\) be centered Gaussian with covariance that of the one-site active erasure indicators. The ordinary vector central limit theorem gives (3) with any \(g_n\to\infty\) satisfying \(g_n=o(\sqrt n)\), and \(\pi=\Pr\{G_j>b\ \forall j\in I_*\}\). Inactive coordinates have a linear positive surplus. Gaussian covariance may be singular but every active marginal has positive variance. Here \(\lambda_0=0\); an intersection intensity \(\lambda_S\) is nonzero only when \(u_S=p\), equivalently the erasure indicators in that group are identical almost surely and active.

**Correlations surviving only in the sparse part.** For two fields and fixed \(p\in(0,1)\), suppose each erasure marginal equals \(p\) and each of the two one-coordinate disagreement events has probability \(\eta/\log n\) for a fixed \(\eta\ge0\). This is a valid law for all sufficiently large \(n\). At scale \(\sqrt n\), the centered difference of erasure counts has variance tending to zero after normalization, so the two limiting Gaussian coordinates are identical. Thus the Gaussian factor always uses \(\pi=\Pr\{N(0,p(1-p))>b\}\), just as for identical masks. But \(u_{\{1,2\},n}=p+\eta/\log n\), so with \(\lambda=p e^{-t}\),
$$
    \Lambda_{\rm ex}=\lambda(c_1+c_2-c_1c_2e^{-\eta/p}).
\tag{16}
$$
The sparse part keeps a continuous memory of the \(1/\log n\) disagreement rate even though the entropy Gaussian does not. For \(\eta=0\) it is the exponent of one pooled defect count with factor \((q_1q_2)^{-1}\), not that of independent row defects.

**Nearly complete erasure.** For one factor, let \(p_n\to1\), \(np_n(1-p_n)\to\infty\), and \((1-p_n)\log n\to\xi\in[0,\infty]\). If \(k_n=p_n n+b\sqrt{np_n(1-p_n)}+o(\sqrt{np_n(1-p_n)})\), the triangular-array Bernoulli CLT gives \(\pi=\Phi(-b)\). Use \(g_n=o(\sqrt{np_n(1-p_n)})\) diverging. Then (4) is the approximation
$$
  D_n(A)=1-\Phi(-b)\exp[-(1-q^{-1})e^{-t}(1-e^{-\xi})]\,
                       q^{-Z_0(A)}+o_{L^1(A)}(1),
\qquad Z_0(A)\Longrightarrow\operatorname{Pois}(e^{-t-\xi}).
\tag{17}
$$
At \(\xi=\infty\) the row defects leave a deterministic penalty after averaging over masks for a typical fixed matrix. At \(\xi=0\) the mask creates no surviving extra factor but the raw zero-row randomness remains. These are distinct limits even when the normalized Shannon window is the same.

**Above and below the logarithmic window.** Retain \(k_n/n\to p>0\) and (3) with the same masks, and now allow arbitrary \(\rho_n\) with \(0\le\rho_n\le\min_j(1-1/q_j)\). If \(p_nn\rho_n-\log n\to-\infty\), then \(D_n(A)\to1\) in \(L^1\): at a factor attaining \(p_n\) the mean number of zero rows after restriction tends to infinity on typical masks, so the binomial generating moment \(\mathbb E_A q_j^{-Z_j}\) vanishes. Equation (9) bounds the success mass by this moment, since that factor's rank is at most \(k_n-Z_j\). Here \(\rho_n=O(\log n/n)\), making the mask-count error \(o(1)\) in the exponent.

If \(p_nn\rho_n-\log n\to+\infty\), then \(D_n(A)\to1-\pi\) in \(L^1\). To see full row rank on the good masks, first compare relation probabilities to those at the smaller reference density \((\log n+T)/(p_nn)\), for arbitrary fixed \(T>0\). Formula (6) is decreasing in \(\rho\) on the specified range, so one may use (7) *without* subtraction at this reference density as a bound on the probability of any nonzero left relation. The large-support ranges in the proof of (5) vanish as before. For each fixed \(s\), the resulting summand has uniform limsup at most \(((q-1)e^{-T})^s/s!\) because \(m\rho\ge\log n+T-o(1)\) and \(k_n/n\le1+o(1)\). For fixed \(T\), the small-support sum admits the same factorial domination. Its limsup, summed over \(s\ge1\), is at most \(\exp((q-1)e^{-T})-1\), tending to zero as \(T\to\infty\). This works simultaneously over the finitely many factors; the dimension bound below the entropy threshold and its negligible boundary finish the claim.

## 6. Comparison and limitations

* [Blömer–Karp–Welzl](https://people.inf.ethz.ch/emo/PublFiles/RankSparseRandMatr_RSA10_97.pdf) gives sparse finite-field rank estimates at the logarithmic scale, including the same iid nonzero-entry law and character computation. [Cooper](https://onlinelibrary.wiley.com/doi/abs/10.1002/1098-2418%28200010/12%2917%3A3/4%3C197%3A%3AAID-RSA2%3E3.0.CO%3B2-K) studies sparse rank distributions, including near-square regimes. [Masol–Popereshnyak, Theorems 1–2](https://tsp.imath.kiev.ua/files/20/2006_12_1-2_11.pdf) give explicit Poisson rank-deficiency control over \(\mathbb F_2\) with a larger nearly linear row/column gap, even for position-dependent entry probabilities. Their zero-row accounting also subtracts relations made only of zero rows. Section 2 includes a self-contained estimate for the diverging-gap iid setting used here, not a replacement for sharp bounded-gap rank laws.
* [Coja-Oghlan et al.](https://arxiv.org/abs/2112.14090) study full rank for prescribed sparse row/column-degree laws. The contribution here is the erasure-source **conditional public-matrix** total-variation profile, including dependent factor masks with common matrix support and the common-raw-row/random versus extra-row/concentrated transition. A one-matrix rank distribution by itself does not give (11); the two-mask calculation distinguishes these two kinds of defect.
* The Gaussian factor is the usual iid count fluctuation (compare [Hayashi's intrinsic-randomness dispersion](https://arxiv.org/abs/cs/0503089)); the second factor owes to the stipulated sparse independent-entry ensemble. This is a forward law of a uniform source with classical revelation of selected coordinates, not a claim for arbitrary BSC/noisy-side-information sources, growing fields, bounded count gaps, or implementation parameters.

Replay `python3 verify_sparse_erasure_double_window.py` for exact small finite-field identities and finite support/conditioning checks. These complement the proof; they do not establish the asymptotics alone.
