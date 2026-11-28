# The third-order threshold of the balanced binary unseen-colour clock

For balanced binary words and sparse Bernoulli sum rows, the second-order critical offset alone does not determine the fibre when it tends to zero. Its next correction is \(m/(4n)\) per row. We prove it from both sides: a correlated output ellipsoid gives the converse, and a column-score condition removes the extra apparent collision mass of correlated candidates. The exact unseen-column clock persists above this finer threshold.

## 1. Statement and scale

Let \(n\) be even, \(x\in\{0,1\}^n\) have exactly \(n/2\) ones, and let \(A\) be an infinite matrix of independent \(\operatorname{Bernoulli}(\tau_n)\) entries with \(0<\tau_n\le1/2\). At \(m\) rows let \(Z(m)\) be the number of words \(y\) of the same type with \(Ay=Ax\) on those rows. Assume, with natural logarithms,
\[
 R=n\tau_n\longrightarrow\infty,\qquad
 \frac{\log n\,\log R}{R}\longrightarrow2\log2,\qquad
 m_n(t)=\left\lfloor\frac{\log n+t}{\tau_n}\right\rfloor .
\]
Set
\[
 e=\tfrac12\log(2\pi e_{\rm Euler}R/4),\qquad
 \Delta_n=e-\frac{n\log2}{m_n(0)},\qquad
 \kappa_n=\frac{n}{m_n(0)}\Delta_n,\qquad
 b_n=\frac{m_n(0)^2}{n}.
\]
Here \(e_{\rm Euler}\) denotes the base of natural logarithms, distinct from the row entropy \(e\). The scale implies \(R\asymp\log n\log\log n\), \(m_n(t)\asymp n/\log R\), and \(b_n\to\infty\).

**Theorem.** For each fixed \(T>0\), uniformly over the ordering of the planted balanced type,
\[
        \sup_{|t|\le T}
             \left|\frac{\log Z(m_n(t))}{b_n}
                              -\left(\tfrac14-\kappa_n\right)_+\right|
                            \ \longrightarrow_{\Pr}\ 0 .             \tag{1}
\]
There is no convergence assumption on \(\kappa_n\). If \(\liminf_n\kappa_n>1/4\), with probability tending to one every fibre throughout this window consists exactly of rearrangements of the unseen columns, and the marked Poisson and uniqueness hitting-time conclusions below hold. If \(\limsup_n\kappa_n<1/4\), throughout this window the log-fibre is at least a positive multiple of \(b_n\) with high probability. At \(\kappa_n=1/4+o(1)\), (1) does not identify a finer limiting law or assert exact uniqueness.

For example, let \(R_n^*\) denote the large real solution of
\[
      \frac{(2\log2)R_n^*}{\log n}=\log(2\pi e_{\rm Euler}R_n^*/4).
\]
Writing \(R_n=R_n^*-\zeta\log n/\log R_n^*+o(\log n/\log R_n^*)\) for fixed real \(\zeta\), one gets
\(\kappa_n\to \zeta/2\) by differentiation. Thus the positive but vanishing offset can give a growing fibre. This example is not needed in the proof.

For fixed \(t\) abbreviate \(m=m_n(t)\), \(a=m/n\), \(b=m^2/n\), and \(\Delta(t)=e-n\log2/m\). Then \(a\asymp1/\log R\), \(m\tau_n=\log n+O(1)\). We first handle one time and then extend to the window.

## 2. Conditioning on planted row counts

In row \(i\) let \(K_{i+},K_{i-}\) be the counts of selected planted ones and zeros, \(K_i\) their sum, and \(w_i=(K_{i+}-K_{i-})/2\). Conditional on the full table \(\mathcal K=(K_{i+},K_{i-})_i\), the two planted groups are sampled uniformly at their respective sizes and rows remain independent. An ordinary row has
\(\max_\pm|K_{i\pm}-R/2|\le R^{7/12}\). There are \(\mathcal K\)-events of probability \(1-o(1)\) on which, with deterministic errors,
\[
 \begin{gathered}
  K_i\le2R\ \text{for all }i,\qquad
  \frac{\#\{\text{not ordinary}\}}{m}\log R=o(a),\\
  \frac1m\sum_{i\ {\rm ordinary}}\frac{4w_i^2}{R}=1+o(a).
 \end{gathered}                                                        \tag{2}
\]
Chernoff bounds give \(K_i\le2R\) simultaneously since \(R/\log n\to\infty\), and each nonordinary row has probability \(O(e^{-cR^{1/6}})\). For the quadratic average, the expectation over all rows is \(1-\tau_n\); standardized fourth moments are bounded by the elementary fourth-moment expansion of the centered Bernoulli sum. The empirical average has error \(O_{\Pr}(m^{-1/2})=o_{\Pr}(a)\); the discarded part is negligible by Cauchy–Schwarz and the row tail. Fix \(\mathcal K\) satisfying (2) below.

For a balanced \(y\), let \(\rho\) be its correlation with \(x\), i.e. \(n\rho/4=(x-\mathbf1/2)\cdot(y-\mathbf1/2)\). The four joint colour counts are \(n(1+\rho)/4\) in the two agreeing cells and \(n(1-\rho)/4\) in the other two. Write
\[
   I(\rho)=\log2-h_2((1+\rho)/2)\ge\rho^2/2,
   \qquad g(\rho)=\frac{\rho}{1+\rho}-\tfrac12\log(1-\rho^2),
\]
where \(h_2(u)=-u\log u-(1-u)\log(1-u)\). The count of candidates with given correlation is at most \(\exp[n(\log2-I(\rho))]\). Indeed it equals \(\binom{n/2}{n(1-\rho)/4}^2\) when the counts are integral. The inequality for \(I\) follows from integrating \(I''(\rho)=1/(1-\rho^2)\ge1\) about zero.

Set \(\epsilon_n=(\log R)^{-1/4}\). Uniformly for \(|\rho|\le\epsilon_n\), the conditional collision probability obeys
\[
         \log \Pr(Ay=Ax\mid\mathcal K)
                      \le -m e+m g(\rho)+o(b).                       \tag{3}
\]
On an ordinary row replace the two hypergeometric colour samples by independent binomial samples with probabilities \((1+\rho)/2,(1-\rho)/2\). The pointwise relative error is \(\exp[O(R^2/n)]\) by the ratio of normalized falling factorials; it passes to the image point by summation. The resulting candidate sum has mean \(K_i/2+\rho w_i\), variance \(K_i(1-\rho^2)/4\), and target \(K_i/2+w_i\). The exponentially tilted lattice local estimate of the [second-order proof](UPSTREAM.md), §2, gives the Gaussian log mass with **uniform** error \(O(R^{-1/5})\) on this range. Indeed target deviation is \(O(R^{7/12})\), the saddlepoint Taylor remainder is \(O(R^{-1/4})\), the central Fourier error on radius \(R^{-2/5}\) is \(O(R^{-1/5})\), and outside that radius the integral is exponentially small relative to the Gaussian main term. The success probabilities stay uniformly away from zero and one. Replacing \(K_i\) by \(R\) in the log prefactor costs \(O(R^{-5/12})\), and in the quadratic term costs \(O(R^{-5/12}w_i^2/R)\). Both are \(o(b)\) when summed. Inserting (2) into the Gaussian quadratic term gives (3). Nonordinary rows have probability at most one; their number times \(\log R\) is \(o(b)\). We will also use the lower bound \(\exp[-O(R^{1/6}+\log R)]\) for the collision atom on each ordinary row, which follows from the same relative estimate.

The entropy cost and (3) alone leave an apparent excess \(b/2\), since
\[
       \max_{|\rho|\le\epsilon_n}
                         (m g(\rho)-n I(\rho))\le b/2+o(b)            \tag{4}
\]
by \(g(\rho)\le \rho+C\rho^2\) and completing the square. The next section removes \(b/4\) of this excess by imposing an event that is typical for the actual planted matrix.

## 3. A column-score certificate of typicality

Write \(B_i=A_i-(K_i/n)\mathbf1\) for the centered row, viewed as a vector indexed by the columns. Set \(L_n=(\log R)^{1/4}\), and retain only ordinary rows with \(|w_i|\le \sqrt R\,L_n\) to make score weights. Put
\[
 W=\left(\sum_{\rm retained}w_i^2\right)^{1/2},
 \quad \theta_i=\begin{cases}w_i/W&\text{retained},\\0&\text{otherwise},\end{cases}
 \quad S_i=\sum_{j\le i}\theta_j^2 .
\]
Strengthen the high-probability count event of (2) to require \(W^2=(1+o(1))mR/4\). The clipping loses \(o_{\Pr}(mR)\) by the bounded fourth moments and \(L_n\to\infty\). Then \(\sum_i\theta_i^2=1\) and \(\max_i|\theta_i|=O(L_n/\sqrt m)\), and all weights are fixed by \(\mathcal K\). The ordinary rows used in (3) are not required to be retained by this extra clipping.

For each prefix put \(v_i=\sum_{j\le i}\theta_j B_j\), with \(v_0=0\). Consider the following planted event \(\mathcal E\):
\[
\begin{array}{ll}
 \text{(i)}&\text{each column has at most }C\log n\text{ selected entries;}\\
 \text{(ii)}&\|v_i\|^2\le R(S_i+\eta_n)\quad(0\le i\le m);\\
 \text{(iii)}&\|v_m\|^2\le D_x+4 W^2/n+\eta_n R a,
\end{array}                                                         \tag{5}
\]
where \(D_x=\sum_i\theta_i^2(K_i-(K_{i+}^2+K_{i-}^2)/(n/2))\), and \(\eta_n\downarrow0\) can be chosen deterministic. Take a sufficiently large constant \(C\). A column's degree has binomial mean \(\log n+O(1)\); Chernoff and the union bound give (i) with high probability.

For (ii)–(iii), conditional on \(\mathcal K\), decompose \(B_i=\mu_i^x+r_i^x\) into its group-constant part for the two planted groups and its orthogonal residual. The residuals are independent between rows, have conditional mean zero, and each has fixed squared norm
\(K_i-(K_{i+}^2+K_{i-}^2)/(n/2)\). Its covariance has operator norm \(O(R/n)\): a uniform \(k\)-subset of a group of size \(N\asymp n\) has diagonal covariance \((k/N)(1-k/N)\) and off-diagonal covariance minus this divided by \(N-1\), and the independent group contributions are orthogonal. The squared score norm thus equals its deterministic diagonal part plus its group-constant squared norm and the cross-row martingale
\[
     2\sum_{j\le i}\theta_j
                  \left\langle r_j^x,\sum_{k<j}\theta_k r_k^x\right\rangle .
\]
The terminal variance is \(O(R^2/n)\): distinct unordered row pairs give orthogonal terms by independence and mean zero, and a pair's squared inner product is at most \(O(R/n)O(R)\) in expectation. Weights satisfy \(\sum_i\theta_i^2=1\). Doob's inequality gives the same squared bound for the maximum up to a constant, and \(R/\sqrt n=o(Ra)\). At any prefix the deterministic diagonal part is at most \(R(1+O(R^{-5/12}))S_i\), since the nonzero-weight rows have ordinary counts. The squared group-constant part is
\[
             \frac4n\left(\sum_{j\le i}\theta_j w_j\right)^2
                     \le 4 W^2/n=O(Ra),
\]
using the common sign and \(W=\sum_j\theta_j w_j\). At the endpoint the equality holds and the diagonal part is \(D_x\). These estimates give (ii) and (iii) with \(\eta_n\) tending to zero slowly enough, including \(\eta_n\gg a+R^{-5/12}\) for (ii). Therefore \(\mathcal E\) and the strengthened (2) hold jointly with probability \(1-o(1)\) for the planted matrix.

### 3.1. The score under a fixed near-product collision

Fix \(|\rho|\le\epsilon_n\) and a candidate \(y\) with that correlation. If the conditional collision probability is zero there is nothing to count. Otherwise condition on \(\mathcal K\) and collision, and denote by \(K_{ig}\) the four selected counts in each joint \((x,y)\)-cell \(g\), of size \(N_g\). In each ordinary score row, before the collision conditioning, \(K_{ig}\) is hypergeometric with mean \(K_{i\pm}N_g/(n/2)\) and differs in mean from \(\tau_n N_g\) by \(O(R^{7/12})\). A sampling-without-replacement Chernoff bound yields
\(\Pr(|K_{ig}-\tau_n N_g|>R^{3/4})\le C e^{-cR^{1/2}}\). Dividing by the ordinary-row lower bound on collision from Section 2 preserves this form with changed constants. Conditional on \(\mathcal K\) and collision the choices in different rows remain independent, because the conditioning is rowwise. Thus, except with probability \(\exp[-\omega(b)]\), at most \(m/\log R\) of the nonzero-weight rows have any of these four deviations. To see this, union over a subset of \(\lceil m/\log R\rceil\) rows and multiply their exponential bounds; the binomial choice cost per such row is \(O(\log\log R)\), whereas \(R^{1/2}\to\infty\). Call such a fixed table of joint counts admissible. The total \(\theta_i^2\) weight of its exceptional rows is \(O((\log R)^{-1/2})\). On its other nonzero-weight rows,
\[
      K_{ig}/N_g\le (1+O(R^{-1/4}))\tau_n\quad\text{for all }g ,
\]
and for every row \(K_{ig}/N_g\le C_1\tau_n\), since \(N_g=(1+o(1))n/4\) and \(K_i\le2R\).

Now additionally condition on one admissible table. Within every cell \(g\) the selected positions are a uniformly chosen subset of the prescribed size, independent across cells and rows. Write \(B_i=\mu_i+r_i\), where \(\mu_i\) is constant in each cell and \(r_i\) is its orthogonal, cell-centered residual. The terminal score has squared norm
\[
       \|v_m\|^2=D_{xy}
          +\left\|\sum_i\theta_i\mu_i\right\|^2+ M_m ,
 \quad D_{xy}=\sum_i\theta_i^2\left(K_i-\sum_g K_{ig}^2/N_g\right),
 \quad M_i=2\sum_{j\le i}\theta_j\langle r_j,q_{j-1}\rangle,
 \quad q_{i-1}=\sum_{k<i}\theta_k r_k .
\]
The two diagonal terms satisfy \(|D_{xy}-D_x|=O(R^2/n)=o(Ra)\). Write \(x_c=x-\mathbf1/2\) and \(y_c=y-\mathbf1/2\). Both are cell-constant. By collision, the inner products of \(\sum_i\theta_i\mu_i\) with each of them are \(W\), and \(\|x_c+y_c\|^2=n(1+\rho)/2\). Hence the squared mean term is at least \(8W^2/(n(1+\rho))\). Comparing with (5)(iii), using \(\rho=o(1)\) and \(4W^2/n=(1+o(1))Ra\), shows that
\[
                        \mathcal E\ \Longrightarrow\
                         M_m\le -(1-o(1))Ra .                         \tag{6}
\]
All errors are uniform over the admissible tables, original count tables retained above, and near-product candidates.

### 3.2. A stopped martingale with its leading variance

We bound the probability of (6) **jointly** with \(\mathcal E\), under the fixed admissible table. Stop using increments once a prefix violates (5)(ii) or the corresponding partial column degree cap (i). The condition for taking step \(i\) is measurable with respect to the past, and on \(\mathcal E\) the stopped martingale equals \(M_m\). On a prefix that has not stopped, the residual score is an orthogonal projection of \(v_{i-1}\), so
\(\|q_{i-1}\|^2\le R(S_{i-1}+\eta_n)\). Also
\[
      \max_j |(q_{i-1})_j|
          \le O\big((\log n)\max_k|\theta_k|
                         +\tau_n\sum_k|\theta_k|\big)
          =O\big(L_n\log n/\sqrt m\big).
\]
This follows by writing the element as a sum of selected entries minus each cell's fixed mean, bounded by \(C_1\tau_n\). With \(s=m/(2R)>0\), every exponent \(2s\theta_i(q_{i-1})_j\) is uniformly \(o(1)\), since its absolute bound is \(O(L_n^2\log n/R)=o(1)\).

For one cell the exponential moment of its sampled sum is at most that of the same number of independent draws with replacement. One way to see this is to set the positive weights to the exponentials of the cell coefficients and bound the normalized elementary symmetric polynomial by the corresponding power of their arithmetic mean. This also supplies the hypergeometric Chernoff comparison used above for indicator coefficients. In the current application the coefficient vector \(q_{i-1}\) is exactly mean zero within each cell. Taylor expansion at the uniformly small exponents gives the conditional log moment bound for \(-s\) times the next increment
\[
     (1+o(1))\,2s^2\theta_i^2\sum_g
                  (K_{ig}/N_g)\|q_{i-1,g}\|^2 .
\]
The same upper bound with a deterministic substitute is valid if already stopped, since the increment then vanishes. Thus the total predictable bound is at most
\[
 (1+o(1))\,2s^2\frac{R^2}{n}
                 \sum_i \theta_i^2\, \alpha_i(S_{i-1}+\eta_n)
        \ \le\ (1+o(1))s^2\frac{R^2}{n},
\]
where \(\alpha_i=1+O(R^{-1/4})\) on the nonexceptional score rows and a bounded constant elsewhere. Here \(\sum_i\theta_i^2 S_{i-1}=(1-\sum_i\theta_i^4)/2\le1/2\), and the exceptional weighted fraction is \(o(1)\). Iterating the conditional exponential moment inequalities is legitimate for the stopped increments, since each deterministic bound depends only on the exposed table and the chosen deterministic caps. Exponential Markov and (6) therefore give, conditional on that table,
\[
     \Pr(\mathcal E)\le
       \exp\left[-(1-o(1))sRa+(1+o(1))s^2R^2/n\right]
                     =\exp[-b/4+o(b)].
\]
Integrating over the joint counts and adding the \(\exp[-\omega(b)]\) exceptional probability proves the uniform correction
\[
              \Pr(\mathcal E\mid \mathcal K,Ay=Ax)
                                  \le \exp[-b/4+o(b)] .             \tag{7}
\]
In particular this proof does not replace the conditionally sampled matrix by independent entries. The only replacement is a one-row exponential-moment domination that is not charged a separate row conditioning probability.

## 4. Counting competitors using the score

For \(|\rho|\le\epsilon_n\), multiply (3) and (7) conditionally on \(\mathcal K\). Sum over correlations and all balanced words of each correlation, keeping only matrices that satisfy \(\mathcal E\) and (2). By (4), the expected number of their colliding competitors, so restricted, is at most
\[
              \exp[-m\Delta(t)+b/4+o(b)].                            \tag{8}
\]
There are at most \(n+1\) correlation values and \(\log n=o(b)\). The estimates are uniform on the retained count event, and the probability that the planted matrix fails that event or \(\mathcal E\) is \(o(1)\). In particular this use of (7) is a truncated first moment, not an assumption that \(\mathcal E\) is typical under a collision.

For the other nontrivial competitors, use the frequent-difference separation of the [first-order clock](UPSTREAM.md) with cutoff \(\lfloor n/(\log R)^2\rfloor\). If at least one nonzero difference occurs at least this many times, its repeated independent Bernoulli selection count has maximum atom \(O((R/(\log R)^2)^{-1/2})\), after exposing the other entries of the row. Its collision probability over \(m\) rows is therefore at most \(\exp[-(m/2)\log R+O(m\log\log R)]\). For \(|\rho|>\epsilon_n\), the joint type entropy count has loss at least \(n\epsilon_n^2/2\) from \(n\log2\). As \(n\epsilon_n^2\) dominates \(m\log\log R\), the expected number of these frequent competitors is \(\exp[-m\Delta(t)-\omega(b)]\). Any remaining competitor changes at most twice the cutoff positions. The rank-zero stopping-support proof of the first-order clock then says, with probability \(1-o(1)\), that it changes only unseen columns. This uses \(m\tau_n=\log n+O(1)\) and the scale of \(R\), not the sign of the entropy offset. There are \(O_{\Pr}(1)\) unseen columns, and their rearrangements cause no \(b\)-scale growth. These arguments handle \(\rho\) arbitrarily near either endpoint, including the complement.

By Markov applied to the preceding truncated counts, for each fixed \(\varepsilon>0\) the log-fibre divided by \(b\) is at most
\((1/4-\Delta(t)/a)_++\varepsilon\) with probability \(1-o(1)\). If \(\Delta(t)/a\) stays above \(1/4\) with a positive gap, (8) and the far bound instead exclude **all** nonzero frequent competitors with probability tending to one. The exact unseen rearrangements themselves are always present.

## 5. A covariance ellipsoid converse

Let \(P_1=I-\mathbf1\mathbf1^{\mathsf T}/n\) on column vectors, and let \(B=A P_1\) for the first \(m\) rows. For a uniformly random balanced word \(X\), conditional on \(A\), the centered output \(z=A(X-\mathbf1/2)\) has covariance
\(\frac{n}{4(n-1)}BB^{\mathsf T}\). This follows because the diagonal variance of each \(X_j\) is \(1/4\) and the off-diagonal covariances are \(-1/(4(n-1))\). Use the regularization
\[
                 \Sigma_\epsilon=\frac{n}{4(n-1)}
                              (BB^{\mathsf T}+\varepsilon_R R I),
            \qquad \varepsilon_R=(\log R)^{-3}.
\]
We first show that, with high probability in \(A\),
\[
 \frac12\log\det\Sigma_\epsilon
                    \le \frac m2\log(R/4)-b/4+o(b).                 \tag{9}
\]

### 5.1. The log determinant by four elementary moments

Let \(C\) be \(A\) centered entrywise by \(\tau_n\), and \(G=CC^{\mathsf T}/R\). Since \(B=C P_1\), \(BB^{\mathsf T}\preceq CC^{\mathsf T}\). Put \(\sigma^2=\tau_n(1-\tau_n)\). We use
\[
     \operatorname{tr}(G-I)=o_{\Pr}(b),\quad
     \operatorname{tr}((G-I)^2)=(1+o_{\Pr}(1))b,\quad
     \operatorname{tr}((G-I)^4)=o_{\Pr}(b).                          \tag{10}
\]
For the first, the trace has mean \(m(1-\tau_n)\) and variance \(O(m/R)\), by independence and the fourth moment \(O(\tau_n)\) of a centered entry. The diagonal contribution to the second has expectation \(O(m/R+m\tau_n^2)=o(b)\). If \(i\ne j\), \(\mathbb EG_{ij}^2=n\sigma^4/R^2=(1-\tau_n)^2/n\). Distinct row pairs are independent when disjoint. A repeated pair has variance at most its fourth moment \(O(n^{-2}+1/(nR^2))\), by the scalar fourth-moment expansion. Two pairs sharing one row have covariance \(O(1/(n^2R))\): conditional on that common row, their conditional second moments both equal \(\sigma^2\|C_i\|^2/R^2\), and \(\operatorname{Var}\|C_i\|^2=O(R)\). Consequently the variance of the off-diagonal sum is
\[
            O\big(m^2/n^2+m^2/(n R^2)+m^3/(n^2R)\big)=o(b^2),
\]
which proves the second assertion.

For the fourth trace, write \(G-(1-\tau_n)I=\sum_{j=1}^n Y_j\), with
\(Y_j=(c_jc_j^{\mathsf T}-\sigma^2I)/R\) for the independent columns \(c_j\) of \(C\). The matrices have mean zero. In the trace expansion a column occurring only once has zero expectation. The terms with two repeated columns are bounded above by a constant times
\(n^2\operatorname{tr}((\mathbb E Y_j^2)^2)\); for an alternating term use
\(|\operatorname{tr}(Y_iY_jY_iY_j)|\le\operatorname{tr}(Y_i^2Y_j^2)\) by the Frobenius Cauchy–Schwarz inequality, then independence. The other terms contribute \(n\mathbb E\operatorname{tr}Y_j^4\). The expectation of \(Y_j^2\) is a scalar matrix with diagonal
\(O((\tau_n+m\tau_n^2)/R^2)\): off-diagonals vanish by independent centered coordinates, and on the diagonal the relevant moments are \(\mathbb E c_{1j}^4\) and \(\sigma^4\). Thus the two-column bound is \(O(m/R^2+m^3/n^2)\). For the one-column bound, the rank-one structure gives
\[
  \operatorname{tr}Y_j^4
        \le O\big((\|c_j\|^8+m\sigma^8)/R^4\big).
\]
The number of selected entries in the column is binomial of mean \(m\tau_n\asymp\log n\), and \(\|c_j\|^2\) is bounded by that number plus \(m\tau_n^2\). Its fourth moment is \(O((m\tau_n)^4+m\tau_n)\) by the binomial factorial moments, since the mean tends to infinity. The resulting one-column contribution is
\(O(m^4/n^3+m/R^3+m/n^3)\). All these fourth-trace bounds are \(o(b)\). Markov, and shifting the scalar mean by \(\tau_n\) with \(m\tau_n^4=o(b)\), prove the last assertion of (10).

After shifting \(G-I\) by \(\varepsilon_R I\), all three orders in (10) still hold: \(m\varepsilon_R=o(b)\), and the higher centered traces are stable under this scalar shift by the Frobenius bound and \((u+v)^4\le8(u^4+v^4)\). For \(u>-1\) use
\[
            \log(1+u)\le u-u^2/2+(u_+)^3/3 .
\]
The sum of absolute third powers for the eigenvalues of \(G+\varepsilon_R I-I\) is at most the square root of the product of its second and fourth traces, hence is \(o_{\Pr}(b)\). Because \(G+\varepsilon_R I\) is positive definite, applying the inequality gives \(\log\det(G+\varepsilon_R I)\le-b/2+o_{\Pr}(b)\). Determinant monotonicity under the positive-definite matrix order, and \(m\log(n/(n-1))=o(b)\), imply (9). In particular no minimum-singular-value theorem for a sparse matrix is needed here.

### 5.2. Counting lattice outputs

Conditional on \(A\), \(z^{\mathsf T}\Sigma_\epsilon^{-1}z
=\frac{n-1}{n}\,s^{\mathsf T}Q s\), where \(s=2X-\mathbf1\) is a uniformly random balanced sign vector and \(Q=B^{\mathsf T}(BB^{\mathsf T}+\varepsilon_R R I)^{-1}B\). This matrix is positive semidefinite, bounded by the identity, annihilates \(\mathbf1\), and has rank at most \(m\). The conditional mean of the quadratic form is at most \(m\). Its variance is \(O(m)\) uniformly in \(A\): for distinct indices \(\mathbb E s_i s_j=-1/(n-1)\), and for four distinct indices \(\mathbb E s_i s_j s_k s_l=3/((n-1)(n-3))\), from the balanced signs sampling law. The diagonal terms are deterministic. For the products of two off-diagonal entries in the variance expand by index overlaps: a repeated pair contributes at most \(O(\sum_{ij}Q_{ij}^2)\); a shared index contributes \(O(n^{-1}\sum_i(\sum_j|Q_{ij}|)^2)\); disjoint pairs contribute \(O(n^{-2}(\sum_{ij}|Q_{ij}|)^2)\). By Cauchy–Schwarz all are \(O(\operatorname{tr}(Q^2))=O(m)\). Since \(\sqrt m=o(b)\), Chebyshev gives \(z^{\mathsf T}\Sigma_\epsilon^{-1}z\le m+o(b)\) with probability \(1-o(1)\) using a deterministic tolerance. The moment identities also follow by expanding the falling factorial moment or the coefficient of degree two and four in \((1+u)^{n/2}(1-u)^{n/2}\), divided by the respective binomial coefficients.

For each good \(A\), count integer outputs \(AX\in\mathbb Z^m\) in this ellipsoid around \(A\mathbf1/2\). The disjoint unit cubes centered at these outputs are contained in the same ellipsoid with radius enlarged by at most \(\frac{\sqrt m}{2\sqrt{\lambda_{\min}(\Sigma_\epsilon)}}\), by the norm triangle inequality. The minimum eigenvalue is at least a constant times \(\varepsilon_R R\). The enlargement multiplies the radius by \(1+O((\varepsilon_R R)^{-1/2})\), incurring an \(O(m/\sqrt{\varepsilon_R R})=o(b)\) log-volume term. Changing radius squared from \(m\) to \(m+o(b)\) also costs \(o(b)\) in log volume. Finally
\(\log\operatorname{vol}(\sqrt m\,\mathbb B^m)=\frac m2\log(2\pi e_{\rm Euler})+O(\log m)\) by Stirling. Combined with (9), the number of good outputs is at most
\[
                          \exp[m e-b/4+o(b)] .                      \tag{11}
\]
For a fixed good matrix, those outputs with fibres smaller than
\(\exp[-m\Delta(t)+b/4-\varepsilon b]\) account for at most
\(\exp[n\log2-\varepsilon b+o(b)]\) balanced words. This is a vanishing fraction of \(\binom{n}{n/2}=\exp[n\log2+O(\log n)]\). Average over \(A\) and use the high-probability covariance ellipsoid for uniform \(X\). By column permutation symmetry the same bound in probability holds for each fixed planted balanced word. Since every fibre has at least one word, this proves the lower bound of \((1/4-\Delta(t)/a)_+-\varepsilon\) for its log size divided by \(b\).

## 6. Entire windows and scope

The two bounds give the row profile at each fixed \(t\). Uniformly for \(t\) in any bounded window,
\[
       \frac{m_n(t)}{m_n(0)}=1+O_T(1/\log n),\qquad
       \frac{\Delta(t)}{m_n(t)/n}-\kappa_n
                                  =O_T((\log R)^2/\log n)=o(1).
\]
These follow from the floor formula and \(|\Delta_n|=O(\log R)\). The factor \((1/4-\kappa_n)_+\) is \(O((\log R)^2)\), so replacing the denominator \(m_n(t)^2/n\) by \(b_n\) does not change the two fixed-endpoint conclusions. Fibre monotonicity in the number of rows gives (1). If \(\liminf\kappa_n>1/4\), the exact description holds at \(-T\). The unseen set there is \(O_{\Pr}(1)\), and with high probability no subsequent row in the window hits two of those columns. The first-order clock's propagation therefore gives the exact simultaneous description: each new row with one hit on those columns fixes its hit coordinate. At any fixed \(t\) the two unseen colour counts tend independently to \(\operatorname{Poisson}(e^{-t}/2)\). On a compact window this is the marked death process obtained from the initial independent Poisson counts by independent, mean-one exponential lifetimes: for each unseen column the discrete waiting time is geometric with parameter \(\tau_n\), independent of other columns. The fibre along the window is given by \(\binom{N_0+N_1}{N_0}\), where \(N_0,N_1\) are the two unseen colour counts. The colour hitting time, the first step with one count zero, is tight on the rescaled time axis and has limiting CDF \(2\exp(-e^{-t}/2)-\exp(-e^{-t})\). Since the fibre cannot be unique earlier, equality throughout each fixed window implies that the fibre hitting time equals the colour hitting time with probability tending to one by first taking \(n\to\infty\) and then expanding the window. Below \(1/4\) with a gap, (1) gives the claimed growing fibre.

The constant here comes from cross-row covariance, not the next univariate local-limit correction. The \(-m^2/(4n)\) volume term matches the martingale cost of preserving the typical score under a second candidate. The theorem assumes an exactly balanced binary type and the Bernoulli coupon regime; it does not claim the same correction for general alphabets or a limiting law on the new boundary. It is a probabilistic fibre theorem, not a decoding procedure or a prescription for an operational target.
