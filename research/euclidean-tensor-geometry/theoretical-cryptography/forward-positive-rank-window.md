# A square-root window separating ordinary and nonnegative forward rank

An entrywise positive probability matrix can have a low-rank approximation that is also entrywise positive while every mixture of product laws needs vastly more terms. For a binary convolution with correlation of order \(n^{-1/2}\), the separation is polynomial ordinary rank versus \(\exp(\Theta(\sqrt n))\) nonnegative rank, at the same fixed accuracy in total variation. An exact Gaussian profile gives the error ceiling below which the stretched-exponential lower bound applies. The same profile holds on every fixed finite abelian alphabet, with the variance of its local score setting the scale.

## 1. The forward law and the rank statement

Let \(U_n\) be uniform on \(\{-1,1\}^n\), and let \(P_n\) have density with respect to \(U_n\times U_n\)
\[
   L_n(x,y)=\prod_{i=1}^n(1+\rho_n x_i y_i),\qquad
   0<\rho_n<1,\quad \sqrt n\,\rho_n\longrightarrow c>0. \tag{1}
\]
This is a completely specified forward convolution: sample \(X\sim U_n\), take two independent arrays of independent signs with each sign of mean \(\sqrt{\rho_n}\), and put \(Y\) equal to \(X\) times both arrays coordinatewise. Equivalently, in binary notation use two independent noisy halves in the same additive output group. Along \(n=m^4,\rho_n=m^{-2}\), for instance, all the underlying scalar probabilities are rational \((1\pm m^{-1})/2\).

For a joint law \(Q\), its nonnegative rank is the least number of product probability laws whose convex combination is \(Q\). This is the usual matrix nonnegative rank: normalize each nonzero nonnegative rank-one factor and move the norms into its weight. Ordinary rank refers to its real probability matrix. An ordinary-rank approximation below is itself a probability law, even though its rank-one factors are not required to be nonnegative.

**Theorem.** Write \(\Delta(c)=2\Phi(c/2)-1\), where \(\Phi\) is the standard normal cdf.
1. The exact matrix in (1) has rank \(2^n\). For every fixed \(\epsilon>0\), it admits an entrywise strictly positive, symmetric positive-semidefinite probability matrix with uniform marginals, within TV error \(\epsilon\), of ordinary rank \(n^{O_{c,\epsilon}(1)}\).
2. For every sequence \(Q_n\) of joint laws with \(\log\operatorname{rank}_+(Q_n)=o(\sqrt n)\),
   \[
                   \liminf_n d_{\rm TV}(P_n,Q_n)\ \ge\ \Delta(c). \tag{2}
   \]
   This holds without requiring the \(Q_n\) marginals to be uniform. Uniform independence, of nonnegative rank one, satisfies \(d_{\rm TV}(P_n,U_n\times U_n)\to\Delta(c)\), so (2) is exact for the entire \(o(\sqrt n)\)-log-rank regime.
3. For each fixed \(0<\epsilon<\Delta(c)\), the least nonnegative rank of a probability law within TV distance \(\epsilon\) of \(P_n\) is \(\exp(\Theta_{c,\epsilon}(\sqrt n))\). For any fixed \(\epsilon>\Delta(c)\), it is eventually one.

These are representation statements for one completely declared family, not a hardness claim for computing a point of (1), which is a product. Nothing here recovers an unknown input or concerns a concrete cryptographic system.

## 2. Low ordinary rank with a positive approximating matrix

On the cube of \(z_i=x_i y_i\) let \(\chi_S(z)=\prod_{i\in S}z_i\). The ordinary spectrum of the density kernel in \(L^2(U_n)\) is \(\rho_n^{|S|}\) at every character, by expansion of (1); hence the rank is \(2^n\).

For \(0<\rho<1\) write
\[
 \sqrt{1+\rho z}=a+bz,\quad
 a=\frac{\sqrt{1+\rho}+\sqrt{1-\rho}}2,\quad
 b=\frac{\sqrt{1+\rho}-\sqrt{1-\rho}}2 .
\]
Then \(a^2+b^2=1\) and \(b^2=\beta=(1-\sqrt{1-\rho^2})/2\). Expand the positive amplitude \(\sqrt{L_n}=\prod_i(a+bz_i)\) in this orthonormal basis, and truncate to degrees at most \(d\), giving \(V_d(z)\). The squared tail norm is exactly
\[
      \|\sqrt{L_n}-V_d\|_2^2=\Pr[\operatorname{Bin}(n,\beta_n)>d]. \tag{3}
\]
Here \(n\beta_n\to c^2/4\). Given \(\epsilon\), choose a fixed \(d=d(c,\epsilon)\) making the tail in (3) smaller than \(\epsilon^2/4\) for all sufficiently large \(n\), using for example Markov's inequality or the usual binomial tail bound.

Define the density \(\widetilde L=V_d^2/\|V_d\|_2^2\). This is nonnegative and has expectation one under independent uniform \(X,Y\). Its marginals are uniform since for any fixed \(x\), \(xY\) is uniform, and similarly for \(y\). The squared amplitude has degree at most \(2d\) because \(\chi_S\chi_T=\chi_{S\triangle T}\). Its Fourier coefficients are nonnegative, since those of \(V_d\) are nonnegative and their convolution gives the coefficients after squaring. Therefore this density matrix is symmetric PSD and its rank is at most \(\sum_{j=0}^{2d}\binom nj\).

Let \(F\) be the Hellinger affinity between the two laws, with expectation taken under \(U_n\times U_n\). Then
\[
 F=\mathbb E\,[\sqrt{L_n}|V_d|/\|V_d\|_2]
    \ \ge\ \mathbb E\,[\sqrt{L_n}V_d/\|V_d\|_2]=\|V_d\|_2 .
\]
Cauchy–Schwarz applied to the product of the difference and sum of square roots bounds TV by \(\sqrt{1-F^2}\), at most the square root of (3). Mix the approximating law with any small positive fraction, at most \(\epsilon/2\), of uniform independence to make every entry strictly positive. The rank bound is unchanged because the constant Walsh mode is already included. Finitely many small \(n\) can use the exact matrix. This proves statement 1.

## 3. Fourier test for pairs of high-min-entropy sources

Let \(X,Y\) be independent cube variables with densities \(f,g\) relative to \(U_n\), both bounded above by \(e^L\). Set \(T_n=n^{-1/2}\sum_i X_iY_i\). For any fixed real \(u\) and large enough \(n\) that \(\cos(u/\sqrt n)>0\), put \(\theta=|\tan(u/\sqrt n)|\le1\). Fourier expansion yields
\[
 \mathbb E e^{iuT_n}
 =(\cos(u/\sqrt n))^n
     \sum_{S} \big(i\tan(u/\sqrt n)\big)^{|S|}\widehat f(S)\widehat g(S).\tag{4}
\]
The term \(S=\varnothing\) is one. Let \(\mathcal T_t\) be the cube noise operator \(\widehat{\mathcal T_t f}(S)=t^{|S|}\widehat f(S)\). The Bonami–Beckner inequality gives
\[
 \sum_S\theta^{|S|}|\widehat f(S)|^2
          =\|\mathcal T_{\sqrt\theta} f\|_2^2
          \le\|f\|_{1+\theta}^2
          \le e^{2\theta L/(1+\theta)}, \tag{5}
\]
since \(f\ge0,\mathbb E f=1\) and \(f\le e^L\). The same holds for \(g\). Cauchy–Schwarz on the nonempty Fourier sets, using \(\widehat f(\varnothing)=\widehat g(\varnothing)=1\), bounds their contribution in (4) in absolute value by \(e^{2\theta L/(1+\theta)}-1\).

Thus when \(L=o(\sqrt n)\), the characteristic function converges to \(e^{-u^2/2}\), and \(T_n\) tends to \(N(0,1)\). This applies uniformly over pairs of densities satisfying the same bound \(e^{L_n}\) with \(L_n=o(\sqrt n)\): otherwise choose one violating sequence, apply (4)–(5), and use convergence against the relevant continuity-set indicator. In particular one may use the upper-tail probability at a fixed threshold uniformly. There is no assumption of independence among the coordinates inside either source.

## 4. Lower bound with unrestricted approximating marginals

Let \(Q_n=\sum_{j=1}^{r_n} w_j P_j^X\otimes P_j^Y\) be any sequence of mixtures with \(\log r_n=o(\sqrt n)\). Put \(K_n=n+1\), and restrict the law to the Cartesian set
\[
 \mathcal D_n=\{x:Q_{n,X}(x)\le K_n U_n(x)\}
             \times\{y:Q_{n,Y}(y)\le K_n U_n(y)\}. \tag{6}
\]
Because the marginals of \(P_n\) are uniform, Markov's inequality for the two marginal densities of \(Q_n\), under \(U_n\), gives \(P_n(\mathcal D_n^c)\le2/K_n\). No small error assumption on \(Q_n\) is used here.

The restriction \(\widehat Q_n\) of \(Q_n\) to \(\mathcal D_n\) is a subprobability mixture of at most \(r_n\) product laws (restrict each tensor factor separately and renormalize it when its mass is positive). Its two marginal measures are each dominated by \(K_n U_n\). In particular any normalized product component with subprobability weight \(w'_j>0\) has each marginal density at most \(K_n/w'_j\). Discard components with \(w'_j<e^{-n^{1/4}}/r_n\) at a total cost at most \(e^{-n^{1/4}}\). For all remaining components the log density bound is
\[
              L_n'\le\log K_n+\log r_n+n^{1/4}=o(\sqrt n).
\]
By Section 3 the upper tail of \(T_n\) in each such product component at threshold \(c/2\) is \(1-\Phi(c/2)+o(1)\) uniformly. Their weights have total at most one. The event
\[
                 \mathcal D_n\cap\{T_n>c/2\}
\]
therefore has \(Q_n\)-probability at most \(1-\Phi(c/2)+o(1)\), even if \(\widehat Q_n\) has very little mass. Under \(P_n\), the independent products \(X_iY_i\) have means \(\rho_n\), hence \(T_n\Rightarrow N(c,1)\) by the bounded triangular-array CLT. The displayed event has \(P_n\)-probability \(\Phi(c/2)+o(1)\), because discarding \(\mathcal D_n^c\) costs only \(o(1)\) under \(P_n\). Subtracting gives (2). It is important here to restrict the **test event**, not to charge the mass removed from \(Q_n\) as an error in \(Q_n\).

For the matching upper error with rank one, use that the likelihood ratio of \(P_n\) against uniform independence is increasing in \(T_n\):
\[
        \log L_n=\tfrac n2\log(1-\rho_n^2)
                          +\sqrt n\,T_n\,\operatorname{atanh}(\rho_n).
\]
The event where \(L_n>1\) attains TV; its threshold in \(T_n\) tends to \(c/2\). Under uniform independence \(T_n\Rightarrow N(0,1)\), and under \(P_n\) it tends to \(N(c,1)\); these cdfs are continuous, so the TV limit is \(\Delta(c)\). This proves statement 2.

For any fixed \(\epsilon<\Delta(c)\), if the least rank within error \(\epsilon\) were not \(\exp(\Omega(\sqrt n))\), choose a subsequence along which its \(\log r_n/\sqrt n\) tends to zero. The argument above applies on that subsequence unchanged and contradicts the prescribed error.

## 5. Matching order for the positive rank

Let \(W\sim U_n\). Conditionally on \(W\), make \(X,Y\) independent by sending each of its coordinates through two independent sign flips with mean \(\sqrt{\rho_n}\). Marginalizing \(W\) gives \(P_n\) exactly. Use just \(M\) independent samples of \(W\) and average their conditional product laws to obtain a random nonnegative-rank-at-most-\(M\) candidate. The one-coordinate second moment satisfies
\[
 \sum_{x,y=\pm1}\frac{\mathbb E_W P_{XY\mid W}(x,y)^2}{P_{XY}(x,y)}
        =1+\frac{2\rho_n}{1+\rho_n}=:\kappa_n. \tag{7}
\]
Indeed \(P_{XY\mid w}(x,y)=(1+\sqrt{\rho_n}\,wx)(1+\sqrt{\rho_n}\,wy)/4\). Squaring and averaging over \(w\) gives \(((1+\rho_n)^2+4\rho_n xy)/16\). Divide by \((1+\rho_n xy)/4\) and sum the two cases \(xy=\pm1\). Independence across coordinates and samples now gives expected \(\chi^2\) divergence \((\kappa_n^n-1)/M\) of the mixture relative to \(P_n\). By TV \(\le\frac12\sqrt{\chi^2}\) and Jensen, choosing \(M\ge\kappa_n^n/(4\epsilon^2)\) ensures that some mixture is within \(\epsilon\). Since \(\log\kappa_n^n=O(\sqrt n)\), this closes the order of growth. It does not identify the constant multiplying \(\sqrt n\) in the logarithm of the least rank.

## 6. Reusable cut calculation for a forward linear law

The complete cut spectrum can be obtained in a larger finite abelian model. It gives a way to distinguish the formal size of a shared sector from its statistically relevant modes.

Let \(V_L,V_R\) be subspaces of a finite vector space, \(W=V_L\cap V_R\), and choose complements \(V_L=U\oplus W,\ V_R=V\oplus W\). Let independent supplied forward summands on the two sides have densities \(f_L,f_R\) relative to the respective uniforms. Normalize the kernel of their sum as a matrix on uniform \(V_L\times V_R\):
\[
 {\cal K}((u,w),(v,w'))=\mathbb E_{a\in W} f_L(u,w+a)f_R(v,w'-a). \tag{8}
\]
It is exactly the density of the sum at \(u+v+w+w'\) with respect to uniform on \(V_L+V_R\), lifted to the product domain. In particular its nonnegative rank is at most \(|W|\).

Define the partial Fourier coefficient functions \(g_L(u,\chi)=\mathbb E_{z\in W} f_L(u,z)\overline{\chi(z)}\) and similarly \(g_R(v,\chi)\). Fourier expansion of (8) gives the separated terms
\[
           [g_L(u,\chi)\chi(w)] [g_R(v,\chi)\chi(w')].
\]
The left terms are mutually orthogonal in uniform \(L^2(V_L)\), and the right terms in uniform \(L^2(V_R)\), by orthogonality on the shared variable. Thus the nonzero singular values (for the uniformly normalized spaces) are precisely
\[
              \|g_L(\cdot,\chi)\|_{L^2(U)}
                 \ \|g_R(\cdot,\chi)\|_{L^2(V)}. \tag{9}
\]
The conjugation convention for a complex right singular vector changes no singular value. Each squared norm is the sum of squared full Fourier values over all extensions of \(\chi\) to that side, by Parseval. For known independent coordinate inputs these full Fourier values are the products of the one-coordinate characteristic values. Nonzero all-coordinate Fourier values on both sides imply exact rank and nonnegative rank \(|W|\). The cube family above takes \(U=V=0\), so its exact full shared state count says nothing about whether *approximate* compression can keep all factors nonnegative.

## 7. The profile is universal for a fixed finite abelian alphabet

Let \(G\) be a fixed finite abelian group with uniform probability \(U\), let \(h:G\to\mathbb R\) be fixed, nonzero and \(U\)-mean zero, and let \(\sigma^2=\mathbb E_U h^2\). Replace (1) by the declared density on \(G^n\times G^n\)
\[
                 \prod_{i=1}^n (1+\rho_n h(x_i+y_i)). \tag{10}
\]
It is positive for sufficiently large \(n\), has uniform marginals, and can be generated by an independent sum-coordinate law of density \(1+\rho_n h\). In statements 1–3, the ordinary-rank upper holds with a strictly positive probability matrix of uniform marginals, without the PSD assertion, and the TV profile becomes \(\Delta(c\sigma)\). The exact rank is \((1+|\{\chi\ne1:\widehat h(\chi)\ne0\}|)^n\).

For the ordinary-rank bound, use the square-root amplitude in (10), expand in product characters, and truncate to at most \(d\) nontrivial coordinate factors in a frequency. On one coordinate the total squared nonconstant Fourier mass is
\[
       \operatorname{Var}_U(\sqrt{1+\rho_n h})=O(\rho_n^2)
\]
and the total mass is one. The product expansion again gives a binomial degree tail with bounded mean. The truncation is real by conjugation symmetry. Squaring and normalizing gives the same affinity guarantee, a nonnegative law of uniform marginals, and at most
\(\sum_{j\le2d}\binom nj (|G|-1)^j\) ordinary rank. Add a small amount of uniform independence for strict positivity. If the plus convention for \(x+y\) is used, inversion of one coordinate block identifies the kernel with an ordinary convolution operator, so its rank follows from the nonzero character multipliers of that operator.

For the high-min-entropy step use \(T_n=n^{-1/2}\sum_i h(X_i+Y_i)\), and expand \(z\mapsto e^{iu h(z)/\sqrt n}\) in the characters of \(G\). Its constant coefficient has \(n\)-th power tending to \(e^{-u^2\sigma^2/2}\). Each nonconstant coefficient divided by the constant coefficient is bounded in magnitude by \(C_{u,h}/\sqrt n\), using \(|e^{ix}-1|\le|x|\). Thus the remainder is controlled by the same weighted Fourier sum as (4), with \(\theta=C_{u,h}/\sqrt n\).

Here the product-space estimate needed in place of (5) is
\(\|\mathcal T_{\sqrt\theta} f\|_2\le\|f\|_{1+2|G|\theta}\) for \(2|G|\theta\le1\). On one site normalize a nonnegative \(f\) to have mean one, so \(0\le f\le |G|\). For \(0\le\eta\le1\) the inequalities
\[
 \|f\|_{1+\eta}^2\ge\mathbb E f^{1+\eta}
   \ge1+\eta\mathbb E(f\log f)
   \ge1+\eta\,\operatorname{Var}(f)/(2|G|)
\]
follow from convexity in the exponent and
\(s\log s-s+1\ge(s-1)^2/(2|G|)\) on this interval, the latter by its second derivative. The noise operator on one site keeps the constant and multiplies every mean-zero coordinate by \(\sqrt\theta\), so its squared norm is \(1+\theta\operatorname{Var}(f)\). This proves the estimate with \(\eta=2|G|\theta\), and it tensorizes by applying the one-site inequality in succession and switching the \(L^p\) and \(L^2\) norms by Minkowski for \(p\le2\). As before, a density bounded by \(e^{o(\sqrt n)}\) has this \(L^{1+\eta}\) norm tending to one. Hence the characteristic function converges to that of \(N(0,\sigma^2)\) uniformly over the two independent source components. The same Cartesian marginal restriction now proves the lower limit using threshold \(c\sigma^2/2\); the target score converges to \(N(c\sigma^2,\sigma^2)\).

The independent upper limit of TV is exact: under either law,
\[
 \log\prod_i(1+\rho_n h(x_i+y_i))
     =\sqrt n\,\rho_n T_n-\frac{\rho_n^2}{2}\sum_i h(x_i+y_i)^2+o(1),
\]
with a deterministic uniform Taylor remainder \(O(n\rho_n^3)\). The squared-score empirical mean tends to \(\sigma^2\) under both laws, so the sign of the log likelihood is decided by a continuity threshold tending to \(c\sigma^2/2\).

Finally the nonnegative-rank upper uses a single uniform shared latent coordinate \(W\). Conditionally on \(W=w\), take \(X,Y\) independently with densities \(1+\sqrt\rho\, a(x-w)\) and \(1+\sqrt\rho\, h(y+w)\), where \(a(z)=|G|1_{\{z=0\}}-1\). These are positive and normalized for sufficiently small \(\rho\). Their latent average is \(1+\rho h(x+y)\): the two linear terms vanish and the normalized convolution of \(a\) with \(h\) is \(h\). A conditional joint density differs pointwise from its average by \(O_{G,h}(\sqrt\rho)\), and the average is bounded below by a positive constant. Its one-coordinate \(\chi^2\) divergence relative to the average is thus \(O_{G,h}(\rho)\). Take independent shared coordinates across sites and the same finite-mixture second-moment argument as in Section 5, getting \(\exp(O_{G,h,c,\epsilon}(\sqrt n))\) terms. This closes the claimed profile for every fixed \(G,h\). No growing-alphabet or growing-score statement is made.

## Source boundary

- Bonami, [Étude des coefficients de Fourier des fonctions de \(L^p(G)\)](https://aif.centre-mersenne.org/articles/10.5802/aif.357/), and Beckner, [Inequalities in Fourier analysis](https://annals.math.princeton.edu/1975/102-1/p11), are the cube hypercontractive prior in (5).
- Wyner, [The common information of two dependent random variables](https://doi.org/10.1109/TIT.1975.1055346), is the latent-product simulation framework. Braun, Jain, Lee and Pokutta, [Information-theoretic approximations of the nonnegative rank](https://eccc.weizmann.ac.il/report/2013/158/), give the amortized nonnegative-rank connection under tensor powers and \(L_1\) perturbation; Yu and Tan, [Wyner's Common Information under Rényi Divergence Measures](https://arxiv.org/abs/1709.02168), give a TV strong converse for fixed source laws. Those fixed-law statements are not used to interchange limits in the moving law \(\rho_n\to0\). The argument in Sections 3–5 gives the distinct \(\sqrt n\) scale and the exact error limit at log-rank \(o(\sqrt n)\).
- Kashyap, [On Minimal Tree Realizations of Linear Codes](https://arxiv.org/abs/0711.1383), and [Matroid Pathwidth and Code Trellis Complexity](https://arxiv.org/abs/0705.1384), give the noiseless shared state space and exact width precedent. Equation (9) identifies the actual Fourier-weighted singular values of the noisy forward kernel; no novelty is claimed for exact noiseless state dimension.
- The positive approximant uses classical Walsh truncation and the elementary square-root affinity comparison. Its novelty here is the comparison with the moving-scale nonnegative lower bound, not a claim to a new general transform.

**Replay:** `verify-forward-positive-rank-window.py` checks bounded synthetic cubes, exact rational second moments and cut spectra, and numerical critical-window limits. It is not a proof of the asymptotic lower bound or an implementation targeting any system.
