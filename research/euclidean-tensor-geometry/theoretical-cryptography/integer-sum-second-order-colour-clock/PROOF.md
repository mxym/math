# The second-order entropy boundary of the unseen-colour clock

At the coupon-collector scale a first-order threshold compares conditional entropy with ambiguity dimension. At leading equality we identify all the second-order tests: one conditional Gaussian **entropy** constant for each density-maximizing difference flat. The paper separates exact unseen-colour rearrangements from growing fibres and allows any ties among critical flats, whether or not the visible quotient span itself is critical.

## 1. Setting and statement

Use the Bernoulli row process and fixed composition from the [unseen-colour clock theorem](UPSTREAM.md). Thus \(S\subset\mathbb Z^d\) is finite, \(x\) is planted of \(n\)-type \(p_n\to p\), and \(p(a)>0\) for every \(a\in S\). A candidate has the same type, the same observations through row \(m\), and the same coordinatewise \(U\)-coset word as \(x\). It is equivalent to complement all rows when their Bernoulli mean exceeds \(1/2\); let \(\tau_n\le1/2\) be the resulting mean and \(R_n=n\tau_n\). Let \(\mathcal L\) be the finite family of spans of subsets of \(S-S\), and let \(U\ne0\) lie in \(\mathcal L\). Write \(\pi_V a\) for the \(V\)-coset of \(a\). Set
\[
  h_p(V)=H_p(X\mid\pi_V X),\quad
  c_*=\max_{\substack{0\ne V\subseteq U\\V\in\mathcal L}}\frac{2h_p(V)}{\dim V},
  \quad
  \mathcal A=\left\{0\ne V\subseteq U:V\in\mathcal L,\quad
                        \frac{2h_p(V)}{\dim V}=c_*\right\}.           \tag{1}
\]
Here \(X\) denotes a one-letter variable. Since \(p\) has full support and \(U\) is a nonzero difference span, \(c_*>0\). We use natural logarithms.

For a nonzero \(V\in\mathcal L\), put \(r_V=\dim V\). Generate the intrinsic lattice \(\Lambda_V\) by the within-\(V\)-class differences, choose a \(\mathbb Z\)-basis of \(\Lambda_V\), and in each \(V\)-class \(C\) choose one representative \(a_C\). Write \(s_a\in\mathbb Z^{r_V}\) for the coordinates of \(a-a_C\) in this basis. Define
\[
  \Sigma_{V,n}=\sum_C p_n(C)\operatorname{Cov}_{p_n(\cdot\mid C)}(s_X),
  \qquad e_{V,n}=\frac{r_V}{2}\log(2\pi e\,R_n)
                        +\frac12\log\det\Sigma_{V,n}.                 \tag{2}
\]
The class averages are positive definite for all large \(n\): a null direction would vanish on every within-class difference, which together generate \(V\). Their eigenvalues are uniformly bounded above and away from zero for each fixed choice of basis. The determinant is independent of the class representatives and of the integral lattice basis, not of an arbitrary real rescaling of ambient coordinates.

Assume the leading coupon equality
\[
 R_n\longrightarrow\infty,\qquad
 \frac{\log n\,\log R_n}{R_n}\longrightarrow c_*,
 \qquad
 m_n(t)=\left\lfloor\frac{\log n+t}{\tau_n}\right\rfloor ,
\]
and define
\[
  \Delta_{V,n}=e_{V,n}-\frac{n h_{p_n}(V)}{m_n(0)},\qquad
  D_n=\min_{V\in\mathcal A}\Delta_{V,n}.                              \tag{3}
\]

**Theorem.** For every fixed \(T>0\), write \(D_n^-=\max(0,-D_n)\). Then
\[
 \sup_{|t|\le T}
    \left|\frac{\log Z_U(m_n(t))}{m_n(0)}-D_n^-\right|
                     \ \longrightarrow_{\Pr}\ 0,                    \tag{4}
\]
where \(Z_U(m)\) is the \(U\)-fibre size. No convergence of \(D_n\) itself is required. In particular:

* If \(\liminf_n D_n>0\), then with probability tending to one, for every \(|t|\le T\) the entire \(U\)-fibre at \(m_n(t)\) consists exactly of rearrangements of unseen columns within their \(U\)-classes. All marked Poisson window and exact uniqueness hitting-time conclusions of the first-order clock therefore hold, with the same hypotheses for the hitting-time law.
* If \(\limsup_n D_n<0\), there exists \(a>0\) such that with probability tending to one, the log of the \(U\)-fibre size at every time \(|t|\le T\) is at least \(a\,m_n(0)\).

Both statements are uniform over the ordering of a fixed planted type. At zero-offset subsequences (4) still gives an \(o_{\Pr}(m_n(0))\) log-size, but does not assert an exact clock or a finer-scale transition. The exact type \(p_n\), rather than just \(p\), must be used in (3) without a convergence-rate assumption.

For a uniformly balanced \(k\)-letter affinely independent alphabet with \(U\) equal to the full difference span and \(k\mid n\), only \(U\) is critical, \(\det\Sigma_{U,n}=k^{-k}\), and \(c_*=2\log k/(k-1)\). In particular, in the scale
\[
 R_n=\frac{\log n}{c_*}\left[
         \log\log n+\log\log\log n-\log c_*
         +\log(2\pi e)-\frac{k}{k-1}\log k+\xi+o(1)\right]             \tag{5}
\]
the offset is \(-(k-1)\xi/2+o(1)\). Section 7 gives tied examples and an obstruction to dropping the support assumption while keeping (2).

## 2. A relative local estimate

We record the needed uniform local estimate rather than assuming a normal approximation for conditional row outputs. Let \(F_1,\ldots,F_J\subset\mathbb Z^r\) be fixed finite supports whose differences collectively generate \(\mathbb Z^r\). Let \(S_R\) be a sum of independent categorical variables on these supports, with all probabilities on their specified support at least \(\varepsilon>0\), and with between \(\varepsilon R\) and \(C R\) terms on each support. Here \(R\to\infty\); \(J,r,\varepsilon,C\) are fixed, and singleton supports are allowed. If \(\mu=\mathbb E S_R\), \(\Gamma=\operatorname{Cov}(S_R)\), then uniformly for integer \(z\) with \(\|z-\mu\|\le C'R^{7/12}\),
\[
 \log\Pr(S_R=z)=
 -\frac r2\log(2\pi)-\frac12\log\det\Gamma
             -\frac12 (z-\mu)^\mathsf T\Gamma^{-1}(z-\mu)+o(1).         \tag{6}
\]

Here is a proof including the relative error. Let \(\psi(t)=\log\mathbb E e^{t\cdot S_R}\). On a fixed small ball about zero its Hessian is bounded above and below by constant multiples of \(R\,I\), and third derivatives are \(O(R)\), uniformly. The lower bound follows from the support differences and the positive proportions of all types, since the tilted probabilities on the fixed ball remain bounded below. Let \(\delta=z-\mu\). The strictly convex function \(\psi(t)-z\cdot t\) has an interior minimum on a ball of radius \(O(\|\delta\|/R)\) about 0 (when \(\delta=0\) take \(t=0\)): its radial derivative is positive on the boundary for a sufficiently large constant in this radius, by the Hessian lower bound. Its minimizer satisfies \(\nabla\psi(t)=z\). Taylor expansion gives
\[
 t=\Gamma^{-1}\delta+O((\|\delta\|/R)^2),\qquad
 \psi(t)-z\cdot t=-\tfrac12\delta^\mathsf T\Gamma^{-1}\delta
                  +O(\|\delta\|^3/R^2),
\]
and the tilted covariance is \(\Gamma+O(R\|t\|)\). The cubic error is \(O(R^{-1/4})\) on the stated moderate range. Under the exponential tilt, the mean is precisely the integer vector \(z\). On a ball of radius \(R^{-2/5}\) in Fourier space, the logarithm of the centered characteristic function is the quadratic with this tilted covariance plus \(O(R\|u\|^3)=o(1)\), uniformly. Outside that ball in \([-\pi,\pi]^r\) the modulus is bounded by \(e^{-cR\|u\|^2}\). In fact the squared modulus for one categorical variable is \(1-2\sum_{a<b}p_a p_b(1-\cos(u\cdot(s_a-s_b)))\); across the fixed classes the sum of such cosine gaps vanishes on the torus only at zero, because the differences generate \(\mathbb Z^r\). Near zero it is bounded below by \(c'\|u\|^2\), and compactness covers the rest of the cube. Thus Fourier inversion in the intrinsic lattice gives the Gaussian integral at the tilted mean, with relative \(1+o(1)\) and with no missing period or lattice multiplier. Undoing the tilt and replacing its covariance determinant by \(\det\Gamma\) gives (6).

For sampling without replacement within a fixed symbol group, we also use a direct ratio bound. If there are \(N\) items, with every allowed symbol having at least \(\varepsilon N\) occurrences, then for drawing \(K=O(R)\) items the multivariate hypergeometric mass differs from its multinomial counterpart of the same proportions by a relative factor \(\exp(O(R^2/N))\), uniformly over all allowed histograms, provided \(R^2/N=o(1)\). In the ratio, each numerator contributes a normalized falling factorial \((N_a)_{k_a}/N_a^{k_a}\) and the denominator \((N)_K/N^K\); summing \(\log(1-j/N_a)=O(j/N_a)\) proves the estimate. The same uniform ratio bound passes to sums of independent groups (a fixed number), and to linear images of all the histograms, by summing the point probabilities. This works even for rare individual image points, since the comparison is relative. In our coupon regime \(R_n\asymp\log n\log\log n\), so \(R_n^2/n\to0\).

## 3. Planted row counts and their quadratic average

Fix any nonzero \(V\subseteq U\) in \(\mathcal L\) and write \(r=r_V\), \(\Sigma_n=\Sigma_{V,n}\). In this section all classes and intrinsic coordinates are for \(V\). Fix a planted word of type \(p_n\), and at row \(i\) let \(K_{ia}\) be its number of selected occurrences of \(a\), \(K_{iC}=\sum_{a\in C}K_{ia}\), and \(K_i=\sum_a K_{ia}\). For fixed \(i\), the \(K_{ia}\) are independent \(\operatorname{Bin}(np_n(a),\tau_n)\). In intrinsic coordinates define
\[
 d_{ia}=K_{ia}-R_n p_n(a),\quad
 \mu_{0,i}=\sum_C K_{iC}\mu_{C,n},\quad
 w_i=\sum_a K_{ia}s_a-\mu_{0,i}
     =\sum_a d_{ia}(s_a-\mu_{C(a),n}),
\]
where \(\mu_{C,n}\) is the within-class mean. The first two equalities show that \(w_i\) is the observed row sum minus the mean given the coarse row-size vector under the independent conditional letter proportions. In particular, for the actual model,
\[
                 \mathbb E[w_iw_i^\mathsf T]
                    =R_n(1-\tau_n)\Sigma_n .
\]

Call a row good if all \(|d_{ia}|\le R_n^{7/12}\). With probability tending to one \(K_i\le2R_n\) for every row, by the elementary exponential binomial tail and \(R_n\asymp\log n\log\log n\). A standard bounded-summand exponential estimate yields
\(\Pr(i\text{ bad})\le C\exp(-c R_n^{1/6})\); the deviations here are \(R_n^{1/12}\) standard deviations, within \(o(R_n)\) of the mean. Equivalently apply the usual Chernoff bound separately to each colour. Thus the fraction of bad rows times \(R_n\) is \(o_{\Pr}(1)\), by Markov. The fourth moments of the centered count coordinates are \(O(R_n^2)\), by expanding fourth powers of independent centered Bernoulli summands, and therefore also \(\mathbb E\|w_i\|^4=O(R_n^2)\). Rows are independent; by Chebyshev and \(m_n(t)\to\infty\),
\[
   \frac1m\sum_{i\ {\rm good}}\frac{w_i^\mathsf T\Sigma_n^{-1}w_i}{R_n}
                     \ \longrightarrow\ r,\qquad
   \frac1m\sum_{i\ {\rm good}}\frac{\sum_a |d_{ia}|^2}{R_n}=O_{\Pr}(1).
                                                                         \tag{7}
\]
For the first assertion use the expectation \(r(1-\tau_n)\to r\) for all rows together, then discard the bad rows: on the event \(K_i\le2R_n\) their numerator divided by \(R_n\) is \(O(R_n)\). All statements are uniform in the planted ordering and can be imposed simultaneously for the finitely many \(V\).

For every \(t\) in a bounded interval,
\[
                 \frac{n}{m_n(t)}-\frac{n}{m_n(0)}
                         =O_T(\log R_n/\log n)=o(1);                  \tag{8}
\]
this follows directly from the floor definition and the coupled scales. Thus the sign conditions can be checked at \(t=0\) and used at either fixed end of a window.


## 4. A selective exposure lemma for rare differences

In the coupon scale \(R=R_n\asymp\log n\log\log n\) and \(m=m_n(t)\asymp n/\log R\) for fixed \(t\). Write \(\tau=\tau_n\), \(b_n=\lfloor n/(\log R)^2\rfloor\), \(s_n=|S-S|b_n\) and \(\delta_n=s_n/n\). Uniformly over all exceptional sets \(E\subseteq[n]\) of size at most \(s_n\) and weights \(v_j\) from any fixed finite collection of real vectors of fixed dimension, one has
\[
  \max_{E,(v_j)}
    \frac1m\sum_{i=1}^m
      \frac{\big\|\sum_{j\in E}(A_{ij}-\tau)v_j\big\|^2}{R}
                 =o_{\Pr}(1).                                      \tag{9}
\]
Indeed the number of choices is \(\exp[O(s_n\log(n/s_n))]=\exp(o(m))\), where the weight choices cost only \(\exp(O(s_n))\). Fix one choice. If \(u_i\) denotes the row norm in (9) divided by \(\sqrt R\), set \(\widetilde u_i=u_i\,1_{\{K_i\le2R\}}\), using \(K_i=\sum_j A_{ij}\). The centered bounded-summand Bernstein inequality, coordinate by coordinate, gives
\[
 \Pr(\widetilde u_i>u)
 \le C\exp\!\left(-\frac{c u^2}{\delta_n+u/\sqrt R}\right)\qquad(u>0),
\]
since the unnormalized coordinate variance is at most \(CR\delta_n\). On the truncation event, bounded weights give \(\widetilde u_i\le C_1\sqrt R\); off it \(\widetilde u_i=0\). Thus the bound tends to zero uniformly over choices for every fixed \(u>0\), and is also at most \(C_2e^{-c_2u^2}\) at every \(u>0\) after adjusting constants. Tail integration and dominated convergence give \(\mathbb E\exp(a\widetilde u_i^2)=1+o(1)\) uniformly for some fixed \(a>0\). Independence over rows and exponential Markov bound the probability of an empirical mean \(\ge\eta>0\) by \(\exp(-a\eta m+o(m))\). Union over all choices and use the high-probability event \(K_i\le2R\) for every row from Section 3. This proves (9). Only a bounded collection is needed; in applications it contains colour indicators and the finitely many projected alphabet differences.

The **selective exposure lemma** is as follows. Fix a nonzero \(V\subseteq U\) in \(\mathcal L\), let \(r=r_V\), and fix an exceptional set \(E\), \(|E|\le s_n\), and a candidate letter assignment on \(E\). Fix the planted word \(x\). Consider same-type completions \(y\) with \(\pi_V y_j=\pi_V x_j\) for \(j\notin E\). For a completion let \(N_a^x,N_b^y\) be its corresponding residual planted and candidate counts outside \(E\). These counts are determined by the exceptional assignment and the common full type. The common residual class count is \(N_C\); if the class counts do not match, there are no completions. All residual symbol counts are \(\gg n\) by full support. Denote the residual conditional laws within a class by \(p_C^x,p_C^y\), and their intrinsic means by \(\mu_C^x,\mu_C^y\); both differ from their full-type counterparts by \(O(\delta_n)\).

For \(j\in E\) write \(e_j=y_j-x_j\). On \(E^c\), let \(\nu_a\) be the empirical conditional law of \(y_j\) given \(x_j=a\). Use \(\epsilon_n=(\log R)^{-1/4}\) and assume the completion is **near**, meaning
\[
           \max_{a,\ b\in C(a)}|\nu_a(b)-p^y_{C(a)}(b)|\le\epsilon_n .
\]
Expose all planted row counts \((K_{ia})_{i,a}\) and all entries \(A_E=(A_{ij})_{i,j\in E}\). There are events \(G_{E,(e_j)}\) depending only on this exposed data and the fixed assignment, which hold simultaneously for all choices with probability \(1-o(1)\), such that on each local event, uniformly over all near completions,
\[
  \Pr(Ay=Ax\mid (K_{ia})_{i,a}, A_E)
                \le \exp[-m(e_{V,n}-o(1))].                         \tag{10}
\]
Here the \(o(1)\) can be deterministic and uniform on the stated events.

To prove the lemma, let \(\phi\) be a fixed real linear extension to the ambient space of the intrinsic coordinates on \(V\). Write \(K'_{ia}\) for the residual planted selected count, \(D_{ia}=K_{ia}-R p_n(a)\), \(D'_{ia}=K'_{ia}-\tau N_a^x\), and \(D^E_{ia}=D_{ia}-D'_{ia}\). Thus \(D^E_i\) is exactly the vector of centered counts on \(E\), and
\[
                 B^E_i=\sum_{j\in E}(A_{ij}-\tau)\phi(e_j)
\]
is its centered projected exceptional displacement. Use (9) twice to put the empirical mean of \((\|D^E_i\|^2+\|B^E_i\|^2)/R\) at most a single deterministic \(\eta_n\downarrow0\), simultaneously for all choices, with probability \(1-o(1)\). Choose \(G_{E,(e_j)}\) to require just this local bound and the conditions of Section 3 on the exposed full planted counts: \(K_i\le 2R\) for all rows, the full bad-row fraction \(o(1/R)\), and the good full rows' quadratic bounds (7). The \(o(1)\) conditions here can likewise be imposed with deterministic tolerances tending to zero. For the second expression of (7) one may enforce a fixed finite bound with probability \(1-o(1)\), by the same expectation and bounded fourth-moment row average. Consequently their simultaneous validity has probability \(1-o(1)\); the lemma conditions only on the planted counts and the entries in the particular \(E\), not on the simultaneous event.

Use rows good for the full counts and with \(\|D^E_i\|,\|B^E_i\|\le R^{7/12}\). The additional bad fraction is at most \(\eta_n R^{-1/6}\). Removing these rows costs \(o(m)\) in the \(\log R\) term, and \(o(m)\) in the sum of the full quadratic terms in (7): the latter terms on each full-count good row are \(O(R^{1/6})\). On retained rows every \(K'_{ia}=R p_n(a)+O(R\delta_n+R^{7/12})\) lies between fixed positive multiples of \(R\). Given the exposure, the remaining row entries within each planted colour are a uniformly sampled subset of size \(K'_{ia}\), independently across colours and rows. Their candidate intrinsic law is hypergeometric by group; Section 2 replaces all groups by independent \(\nu_a\)-categorical draws with relative factor \(\exp[O(R^2/n)]\). In each \(a\)-group all letters in \(C(a)\) have uniformly positive proportions by nearness and full support. The fixed supports' combined differences therefore generate the **original** \(\Lambda_V\); deleting these sites does not change the supports used in Fourier inversion, even if several individual classes are periodic. The common affine class shifts are known from the exposure and cancel. If \(\sum_{j\in E}A_{ij}e_j\notin\Lambda_V\) in any row, a collision is impossible, because all changes on \(E^c\) belong to \(\Lambda_V\). Otherwise the target outside \(E\) in intrinsic coordinates is the integer vector
\[
           z_i=\sum_{j\notin E}A_{ij}s_{x_j}
                            -\phi\left(\sum_{j\in E}A_{ij}e_j\right).
\]

Let \(\mu_i=\sum_a K'_{ia}\mu_{\nu_a}\) be the categorical mean, and define \(w'_i=\sum_a D'_{ia}(s_a-\mu^x_{C(a)})\). The residual conditional means satisfy two identities:
\[
 \sum_{a\in C}N_a^x\mu_{\nu_a}=N_C\mu_C^y,\qquad
 \sum_C N_C(\mu_C^x-\mu_C^y)=\phi\left(\sum_{j\in E}e_j\right).
\]
The first follows from the residual marginal counts. For the second, \(\sum_j(y_j-x_j)=0\) by equal types, and subtracting class representatives on \(E^c\) preserves the sum of the differences there. If \(K'_{iC}=\sum_{a\in C}K'_{ia}\), these identities give
\[
\begin{split}
 z_i-\mu_i={}&w'_i-B^E_i
        +\sum_C(K'_{iC}-\tau N_C)(\mu_C^x-\mu_C^y)\\
   &-\sum_C\sum_{a\in C}
      (K'_{ia}-K'_{iC}N_a^x/N_C)(\mu_{\nu_a}-\mu_C^y).
\end{split}                                                         \tag{11}
\]
In particular no term of order \(R\delta_n\) is left in this centered target simply because the exceptional assignment changes the residual type. The last two terms have norms \(O((\epsilon_n+\delta_n)\|D'_i\|)\), and \(\|w'_i-w_i\|=O(\|D^E_i\|+\delta_n\|D_i\|)\) for the full \(w_i\) of Section 3. By the local event and (7),
\[
   \frac1m\sum_{\rm retained}\frac{\|(z_i-\mu_i)-w_i\|^2}{R}=o(1).
\]
On each retained row \(\|z_i-\mu_i\|=O(R^{7/12})\) as well. The categorical covariance on that row is
\[
              \Gamma_i=R\,[\Sigma_{V,n}
                                   +O(\epsilon_n+\delta_n+R^{-5/12})]
\]
in operator norm: replace \(K'_{ia}/R\) by \(p_n(a)\) and \(\nu_a\) by \(p_n(\cdot\mid C(a))\) in the finite covariance sum. Apply (6), with the original intrinsic lattice, and the relative hypergeometric comparison to each retained row. Cauchy–Schwarz and (7) replace the summed quadratic term by \(\sum_{\rm retained}w_i^{\mathsf T}\Sigma_{V,n}^{-1}w_i/R=m(r+o(1))\); replacing the normalized covariance by \(\Sigma_{V,n}\) changes this sum by \(o(m)\). The discarded rows have collision probability at most one. Their number times \(\log R\) is \(o(m)\), so the sum of all row log probabilities is at most \(-m(e_{V,n}-o(1))\). This proves (10), including exceptional shifts for which collisions are impossible.

## 5. An upper row-scale estimate and the exact positive-side clock

Fix \(t\). Let \(\Delta^t_{V,n}=e_{V,n}-nh_{p_n}(V)/m_n(t)\), so \(\Delta^t_{V,n}=\Delta_{V,n}+o(1)\) by (8), uniformly over the finitely many \(V\). For a candidate \(y\) let \(V\) be the span of its differences \(y_j-x_j\) occurring at least \(b_n\) times. It lies in \(\mathcal L\) and is contained in \(U\). If \(V\ne0\) is not critical, the entropy count and repeated-binomial atom bound in §2 of the pinned clock theorem give no collisions from it with probability tending to one: \(h_p(V)-(c_*/2)r_V<0\), and \(m\log R/n\to c_*\). At rank zero, the stopping-support argument in §3 of that theorem excludes every collision except unseen rearrangements; its rank-zero estimates use only \(m\tau=\log n+O(1)\) and the coupled size of \(R\), not a strict entropy inequality.

Fix a critical \(V\). For every candidate of this frequent span the exceptional set \(E=\{j:y_j-x_j\notin V\}\) has size at most \(s_n\). There are at most \(\exp(o(m))\) choices of \(E\) and its letter assignment. At any such choice without a class-count mismatch the number of completions is at most the product of residual class multinomial counts, whose log is at most \(n h_{p_n}(V)+O(s_n)\). Indeed the entropy expression for their residual candidate composition is
\(\sum_C N_C H(p_C^y)\); full support and finite dimension make this expression Lipschitz as a function of the normalized count vector in a fixed neighbourhood of the limiting type, so deleting \(s_n\) sites changes it by \(O(s_n)\). Here \(s_n=o(m)\).

A completion not near in the sense of Section 4 costs a further \(c n\epsilon_n^2\) in entropy, with \(c>0\) uniform. For a fixed residual joint table the multinomial exponent is
\[
   \sum_a N_a^x H(\nu_a)
       =\sum_C N_C H(p_C^y)-\sum_a N_a^x D(\nu_a\Vert p_{C(a)}^y).
\]
Pinsker's inequality applies to the row with a discrepant letter, whose \(N_a^x\) is \(\gg n\). The number of joint tables is polynomial in \(n\). In one observation row the repeated-binomial argument bounds the collision atom by \(O((b_n\tau)^{-r_V/2})\): expose all but \(b_n\) occurrences of each of \(r_V\) linearly independent frequent differences. The value of the row event determines at most one tuple of independent binomial counts on those sets. Thus over all \(E\) and their far completions the expected number of collisions is bounded by
\[
 \exp\left(n h_{p_n}(V)-\frac{r_V m}{2}\log R
              -c n\epsilon_n^2 + O(m\log\log R)+o(m)\right).
\]
Here the first two terms are \(-m\Delta_{V,n}+O(m)\) by (8). The entropy loss \(n/\sqrt{\log R}\) dominates \(m\log\log R\), so this expectation is at most \(\exp[-m\Delta_{V,n}+o(m)]\). If \(\Delta_{V,n}\) is eventually positive with a gap, the expectation is \(o(1)\).

For near completions, localize the first moment to the event \(G_{E,(e_j)}\) of the selective exposure lemma. It is valid to condition on the stated exposure separately for each choice: the event that any near collision occurs and all local events hold is contained in the union, over choices, of the event that a collision with that choice occurs and its **own** local event holds. Thus (10) and the count of completions bound the expected number of such collisions counted only on their own local events by
\[
       \exp\left(n h_{p_n}(V)-m e_{V,n}+o(m)\right),
\]
with the cost of all exceptional choices already included in \(o(m)\). The complement of the simultaneous local events is \(o(1)\). This reasoning does not condition on an event depending on unexposed entries. Markov's inequality, then the finite sum over critical flats, bounds the total number of nonzero-frequent-span alternatives by \(\exp[m(D_n^-+\varepsilon)]\) with probability \(1-o(1)\), for each fixed \(\varepsilon>0\). The rank-zero contribution is bounded by \(|S|^{J}\), where \(J=O_{\Pr}(1)\) is the number of unseen columns, so it gives no additional row-scale exponent. If every critical offset is eventually positive with a common gap, the same expectation bound gives no nonzero-frequent-span alternative at all. The unseen rearrangements themselves are always permitted. In this positive case apply the fixed-time result at \(-T\); with high probability the initially unseen set is \(O_{\Pr}(1)\) and no added row between \(m_n(-T)\) and \(m_n(T)\) selects two of its columns. The pinned clock propagation and colour estimates therefore give the entire-window and hitting conclusions as claimed.

## 6. The lower side: a matching reference mass

Fix \(t\) and any critical \(V\). Restrict temporarily to the fibre with the finer coordinatewise \(V\)-coset word. All classes, intrinsic coordinates, \(r=r_V\), and \(\Sigma_n=\Sigma_{V,n}\) are now for \(V\); write \(e_n=e_{V,n}\). For a row with its selected positions and coarse labels known, use the reference law for selecting \(K_{iC}\) items uniformly without replacement from the fixed \(p_n\) composition in each class \(C\), independently across classes, and summing their intrinsic symbols. This law only uses the class row sizes and the known type. Under the random matrix for a fixed planted word, it is also the exact conditional row law of the planted output given those sizes. If \(Q_i\) denotes that probability mass function and \(z_i\) the planted output, the same hypergeometric-to-multinomial ratio bound, now with fixed within-class proportions, and (6) on good rows give
\[
 -\log Q_i(z_i)=
     \frac r2\log(2\pi R_n)+\tfrac12\log\det\Sigma_n
       +\frac{w_i^\mathsf T\Sigma_n^{-1}w_i}{2R_n}
       +O(R_n^{-5/12}\|d_i\|^2/R_n)+o(1).
\]
On bad rows with \(K_i\le2R_n\) the information is \(O(R_n)\): the multinomial reference gives any attained intrinsic sum at least the probability of one sequence of selected symbols, at least a constant to the power \(2R_n\), and the comparison is relative. Consequently
\[
                    -\sum_{i=1}^m\log Q_i(z_i)=m(e_n+o_{\Pr}(1))        \tag{12}
\]
by (7). Here the reference is a product for counting; the proof of (12) uses independent random rows with a fixed planted word, not a claim that the true conditional outputs across rows are independent given the realized matrix when the word is random.

Take a uniformly random planted word and condition on its coarse quotient word. The stratum size is \(T_n=\exp(nh_{p_n}(V)+O(\log n))\) by multinomial bounds. For each fixed \(\varepsilon>0\), a fixed realized matrix and stratum have at most \(\exp(m(e_n+\varepsilon))\) complete outputs with reference product information at most \(m(e_n+\varepsilon)\): their reference probabilities sum to at most one. Those reference-typical outputs whose fibres are smaller than \(\exp[m(-\Delta^t_{V,n}-2\varepsilon)]\) together contain at most
\[
      \exp[m(e_n+\varepsilon)]\exp[m(-\Delta^t_{V,n}-2\varepsilon)]
                        =\exp[n h_{p_n}(V)-m\varepsilon]
\]
words, a vanishing fraction of the stratum. Equation (12) shows the other outputs have negligible word probability after averaging the matrix. This gives a lower bound of \(-\Delta_{V,n}-o_{\Pr}(1)\) for the finer \(V\)-fibre's log size divided by \(m\), uniformly over fixed planted orderings by column permutation symmetry. It is a subset of the \(U\)-fibre, whose size is also at least one. Since the estimates are uniform over the finitely many \(V\), maximize these bounds to obtain \(D_n^- - o_{\Pr}(1)\). Combined with Section 5, this proves the row-scale claim at each fixed \(t\) with denominator \(m_n(t)\).

For fixed \(T\), \(m_n(\pm T)/m_n(0)=1+O_T(1/\log n)\) and \(D_n^-=O(\log R_n)\) by the scale assumptions. Thus the fixed-time bounds at the two endpoints hold with \(m_n(0)\) as denominator. The fibre is nonincreasing in \(m\), so these endpoints imply the supremum statement (4). In particular, if \(\limsup D_n<0\), the uniform lower exponent is bounded away from zero.

## 7. Examples and boundary of the theorem

For a uniform \(k\)-point affine simplex, the partition flat with blocks \(C\) has entropy \(\sum_C |C|\log|C|/k\) and rank \(\sum_C(|C|-1)\). The function \(s\log s/(s-1)\) is strictly increasing for \(s>1\) (its derivative has numerator \(s-1-\log s>0\)), so the full ambiguity strictly dominates every proper nonzero flat for the density in (1). In lattice coordinates the alphabet is \(0,e_1,\ldots,e_{k-1}\). The covariance has eigenvalues \(1/k\) with multiplicity \(k-2\) and \(1/k^2\) once, giving determinant \(k^{-k}\). In (5) one has \(\log R_n=\log\log n+\log\log\log n-\log c_*+o(1)\), and \(n/m_n(0)=R_n/\log n+o(1)\); substitution yields the offset claimed.

For a small non-simplex quotient example with both classes separately periodic, let \(S=\{(0,0),(4,0),(6,1),(12,1)\}\) with uniform law and \(U\) the horizontal line. The intrinsic horizontal lattice is \(2\mathbb Z\); after class translations the two intrinsic supports are \(\{0,2\}\) and \(\{0,3\}\), neither of which alone generates the intrinsic lattice of differences. The class-conditional covariance average is \(\Sigma=13/8\) and \(h_p(U)=\log 2\). The joint lattice of the two classes is necessary for using (6) without a spurious span factor.


**A tied proper flat can decide the outcome.** Take the uniform Cartesian alphabet \(S=\{0,1,2\}\times\{0,1,4\}\), \(9\mid n\), with \(U=\mathbb R^2\) and the exactly uniform type. The two axis flats and the full plane tie with \(c_*=2\log3\). An oblique one-dimensional class has at most three alphabet points and some class is a singleton (maximize a defining linear functional with both coefficients nonzero); hence its conditional entropy is strictly less than \(\log3\). The intrinsic variances of the two axis flats are \(2/3\) and \(26/9\), and the full covariance is diagonal with these entries. For \(b_n'=\frac12\log(2\pi eR_n)-n\log3/m_n(0)\), this gives
\[
  \Delta_{x,n}=b_n'+\tfrac12\log(2/3),\quad
  \Delta_{y,n}=b_n'+\tfrac12\log(26/9),\quad
  \Delta_{U,n}=\Delta_{x,n}+\Delta_{y,n},
\]
where the subscripts \(x,y\) denote the horizontal and vertical flat. One can tune \(b_n'\) to any fixed real limit by using
\(R_n=(\log n/c_*)[\log\log n+\log\log\log n-\log c_*+C]\) with a suitable constant \(C\). Choose \(b_n'\to-\tfrac12\log(2/3)-d\) with \(0<d<\frac14\log(13/3)\). Then the horizontal offset is negative but the full offset is positive. The lower theorem applies, showing that testing only the full plane would give the wrong answer.

**Vanishing masses can invalidate a fixed-alphabet covariance test.** For odd \(n\), take \(S=\{0,1,2\}\), \(U=\mathbb R\), with one \(1\) and \((n-1)/2\) of each \(0\) and \(2\). If one inserted this type into (2) using the full alphabet lattice \(\mathbb Z\), its variance tends to \(1\); on the limiting support \(\{0,2\}\) the intrinsic lattice is \(2\mathbb Z\) and variance in its basis is \(1/4\). The entropy difference between the three-letter type and a balanced binary type is \(O(\log n/n)\). Fixing the unique \(1\) at its planted position and removing that column gives the balanced binary model on \(n-1\) columns with the same \(\tau_n\). Its offsets and time windows differ from those of the binary normalization at \(n\) by \(o(1)\) in offset and by \(o(1)\) in the time coordinate, since \((n-1)\tau_n/R_n=1-1/n\) and \(\log n-\log(n-1)=o(1)\). Choose (5) with \(k=2\) and \(0<\xi<2\log2\). The binary offset is \(-\xi/2+o(1)<0\) and hence gives a growing subfibre even with the rare position fixed, whereas the full-alphabet formula would add \(\log2+o(1)\) and give a positive sign. Full support is not just a notational condition for this version of (2).

The result is an order-\(m\) distinction in the coupon window, not a claimed limiting transition on its zero-offset surface. It describes the abstract fibre and does not give a decoding procedure, optimized choice of rows, or an operational observation target.
