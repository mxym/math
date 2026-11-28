# Exact positive-rank frontier at weak dependence

The number of product laws needed to approximate a joint law can have a nontrivial square-root exponent. We determine the full total-variation profile at that exponent for arbitrary fixed finite alphabets and any fixed number of parties. The answer is the Euclidean distance of the target interaction to a convex body of entropy-normalized one-coordinate product interactions. In the two-party unbiased binary case the exponent has an exact constant. For higher-order parity or biased interaction, restricting the latent component laws to infinitesimal perturbations can lose the correct constant.

All distributions below are completely specified forward laws. The problem is representation by mixtures of product probability laws, not identification of an unknown input or the security of a protocol.

## 1. Model and result

Fix \(k\ge2\) finite alphabets \(\mathcal X_1,\ldots,\mathcal X_k\), each with a strictly positive reference law \(\pi_j\), and let \(\pi=\bigotimes_j\pi_j\). Write \(\langle f,g\rangle=\mathbb E_\pi fg\), with norm \(\|\cdot\|_2\). The interaction space is
\[
 \mathcal I=\{f:\mathbb E_\pi[f\mid X_j]=0\text{ for each }j\}.
\]
For a mean-zero function \(h\), write \(h_j(x_j)=\mathbb E_\pi[h\mid X_j=x_j]\) and \(h^\circ=h-\sum_jh_j\). In particular \(\mathbb E_\pi h^\circ=0\). Let \(P_n\) have independent coordinates of common density \(1+h/\sqrt n\) with respect to \(\pi\), for all sufficiently large \(n\). Its domain is regarded as \(\prod_j \mathcal X_j^n\). The nonnegative rank of a law on this domain is the least \(r\) such that it is a convex combination of \(r\) laws, each a product over the \(k\) parties; no coordinate-independence requirement is made inside the parties.

For one-coordinate probability laws \(u_j\) put
\[
 a_j=\frac{du_j}{d\pi_j}-1,\qquad
 d(u)=\sum_j D(u_j\|\pi_j),\qquad
 B(u)=\prod_j(1+a_j)-1-\sum_j a_j .
\]
This \(B(u)\in\mathcal I\) is the interaction part of the product component. Define the compact convex set
\[
 \mathcal K=\overline{\operatorname{conv}}
       \big(\{0\}\cup\{B(u)/d(u):d(u)>0\}\big)\subset \mathcal I.           \tag{1}
\]
All logarithms and relative entropies are natural. Compactness follows, for example, from the finite-alphabet bound \(\|a_j\|_\infty\le C\sqrt{D(u_j\|\pi_j)}\) (Pinsker with the fixed positive \(\pi_j\)), and expansion of \(B(u)\) into terms each having at least two distinct factors. The remaining factors in each such term are uniformly bounded, and \(2\sqrt{D(u_a\|\pi_a)D(u_b\|\pi_b)}\le d(u)\). Also \(\mathcal K\) contains a neighborhood of zero relative to \(\mathcal I\): in each nonzero direction \(f\in\mathcal I\) an atom from point-mass \(u_j\)'s at a maximizer of \(f\) gives a strictly positive inner product with \(f\). The denominators are bounded and the unit sphere is compact. If \(\mathcal I=\{0\}\) all assertions below have the natural degenerate meaning.

Put \(\Delta(x)=2\Phi(x/2)-1\) for \(x\ge0\). For positive integers \(r_n\) with \(\log r_n/\sqrt n\to b\in[0,\infty)\), the result is
\[
 \boxed{\displaystyle
 \lim_n\inf_{\operatorname{rank}_+(Q)\le r_n}
      d_{\rm TV}(P_n,Q)=
      \Delta\!\left(\operatorname{dist}_2(h^\circ,b\mathcal K)\right).}     \tag{2}
\]
If \(\log r_n/\sqrt n\to\infty\), the limit is zero. The restriction to an exact local density \(1+h/\sqrt n\) can be replaced by an error \(o(n^{-1/2})\) per entry of that density, uniform on the fixed alphabet, because the resulting \(n\)-fold product changes by \(o(1)\) in TV. Neither the approximating marginal laws nor the coordinate laws inside its product components are prescribed.

## 2. A pathwise entropy budget and a Gaussian tail bound

The lower bound is not obtained from an expected relative entropy bound on the approximating mixture. Its TV error need not control such an expectation. We first work with a single arbitrary law \(C=\bigotimes_j C_j\) on the sequences, and expose one coordinate of all parties at a time. Conditional on preceding coordinates, the next joint law is \(\bigotimes_j u_{ij}\) with \(u_{ij}\) depending on that party's own past. Use \(d_i=d(u_{i1},\ldots,u_{ik})\) for the predictable entropy cost, and \(\ell_n=\log(dC/d\pi^{\otimes n})\) for the realized log likelihood under \(C\). Thus \(\ell_n=\sum_i\ell_i\), where
\[
 \ell_i=\sum_j\log(du_{ij}/d\pi_j)(X_{ij}),\qquad
 \mathbb E[\ell_i\mid\mathcal F_{i-1}]=d_i.                              \tag{3}
\]
Zero density points are not sampled. Auxiliary independent randomness from preceding coordinates may be included in the past \(\mathcal F_{i-1}\).

There is a single constant \(C_0\) depending on the reference alphabets such that for \(0<t\le1/2\),
\[
 \mathbb E[e^{-t\ell_i}\mid\mathcal F_{i-1}]
             \le \exp[-t(1-C_0t)d_i].                                   \tag{4}
\]
For one party let \(z=du/d\pi_j\), bounded by \(1/\min\pi_j\). Taylor-expand \(\sum\pi_j z^{1-t}\) at \(t=0\), with its value fixed at zero for \(z=0\). Its first derivative is \(-D(u\|\pi_j)\), and its second derivative at \(0\le t\le1/2\) is at most \(C D(u\|\pi_j)\): pointwise \(z^{1-t}(\log z)^2\le C(z\log z-z+1)\), uniformly in that interval and \(0\le z\le1/\min\pi_j\). This follows by continuity, with the quotient bounded at 0 and 1. Sum against \(\pi_j\) and use conditional independence to multiply the party bounds. Inequality (4) follows using \(1+x\le e^x\). Therefore \(\exp(-t\sum_{i\le j}\ell_i+t(1-C_0t)\sum_{i\le j}d_i)\) is a nonnegative supermartingale of initial value one, with time index \(j\). In particular for any fixed \(b\ge0,\zeta>0\), and deterministic \(L_n/\sqrt n\to b\),
\[
  \Pr_C[\ell_n\le L_n,\ \sum_i d_i>(b+\zeta)\sqrt n]=o(1)                \tag{5}
\]
uniformly over \(C\). Indeed on this event the exponent with \(t=n^{-1/8}\) is at least \((\zeta/2)n^{3/8}\) for large \(n\).

Fix \(f\in\mathcal I\) nonzero. Write \(\sigma=\|f\|_2\) and \(s_{\mathcal K}(f)=\sup_{v\in\mathcal K}\langle f,v\rangle\ge0\). At each exposure step couple the actual conditional product coordinate \(X_i=(X_{i1},\ldots,X_{ik})\) to a reference coordinate \(Z_i\) of law \(\pi\) by a maximal coupling, using fresh randomness. The second marginal is always \(\pi\) conditional on the whole past, so the \(Z_i\)'s are iid. The actual \(X_i\)'s retain the joint law \(C\), since their conditional laws given all of the past are the original product conditional laws. The difference \(f(X_i)-f(Z_i)\) has conditional mean \(\langle f,B(u_i)\rangle\le s_{\mathcal K}(f)d_i\). Its centered conditional variance is at most \(4\|f\|_\infty^2 d_{\rm TV}(\bigotimes_j u_{ij},\pi)\le C_f\sqrt{d_i}\), by Pinsker. Stop the centered increments predictably by including the \(i\)-th increment only if \(\sum_{a\le i}d_a\le(b+\zeta)\sqrt n\). Their cumulative variance is at most \(C_f\sqrt{n(b+\zeta)\sqrt n}=O_f(n^{3/4})\), by Cauchy–Schwarz pathwise followed by expectation. On the event of that entropy budget the stopped sum is the original sum, so divided by \(\sqrt n\) it exceeds any positive constant with probability \(o(1)\) there, uniformly over \(C\).

Put \(T_f=n^{-1/2}\sum_i f(X_i)\). By (5), the stopped estimate, and the CLT for \(n^{-1/2}\sum_i f(Z_i)\), for fixed \(x\) we have
\[
 \limsup_n\ \sup_C \Pr_C[T_f>x,\ \ell_n\le L_n]
     \le 1-\Phi\!\left(\frac{x-b\,s_{\mathcal K}(f)}{\sigma}\right).      \tag{6}
\]
To obtain (6) first allow an arbitrary positive slack in the normalized martingale and an arbitrary \(\zeta>0\), then let them tend to zero. The comparison does not require the reference sum to be independent of the actual predictable entropy cost.

## 3. Lower bound for mixtures and optimal choice of test

Take any \(Q=\sum_{\alpha\le r_n}w_\alpha C_\alpha\) of the allowed rank. Restrict the **test event**, not the product components, to
\[
 \mathcal D_Q=\{dQ/d\pi^{\otimes n}\le n^2\}.
\]
Under the reference its complement has probability at most \(n^{-2}\), and under \(P_n\) it has probability \(O(n^{-1})\), since the reference squared likelihood moment of \(P_n\) is
\((1+\|h\|_2^2/n)^n=O(1)\).
Discard components with \(w_\alpha<e^{-n^{1/4}}/r_n\) at a total mass cost at most \(e^{-n^{1/4}}\). On \(\mathcal D_Q\) every retained component's log likelihood is at most \(L_n=\log r_n+2\log n+n^{1/4}\), since \(w_\alpha\,dC_\alpha/d\pi^{\otimes n}\le dQ/d\pi^{\otimes n}\) pointwise. Thus (6) bounds the \(Q\)-probability of \(\mathcal D_Q\cap\{T_f>x\}\) by the right-hand side of (6) in the limit, uniformly in all such mixtures.

Under \(P_n\), \(T_f\) tends to \(N(\langle f,h^\circ\rangle,\sigma^2)\), by the bounded triangular-array CLT and orthogonality of \(f\) to the marginal terms. This limit is unaffected by the restriction to \(\mathcal D_Q\). If \(p\) is the nearest point of \(b\mathcal K\) to \(h^\circ\) and \(f=h^\circ-p\ne0\), convex projection gives \(\langle f,p\rangle=b\,s_{\mathcal K}(f)\). Hence the two tail means differ by \(\|f\|_2^2\). Take \(x\) midway between them to obtain the lower bound \(\Delta(\|f\|_2)\). For \(f=0\) the lower bound is zero.

## 4. Matching product mixtures by rare one-coordinate components

Fix a finite combination \(v=\sum_\alpha c_\alpha B(u_\alpha)/d(u_\alpha)\), with \(c_\alpha\ge0\), \(d(u_\alpha)>0\), and \(\sum_\alpha c_\alpha<b\); to treat \(b=0\) use just the default component below, without any random coding. Write \(\varepsilon=n^{-1/2}\), \(a_{\alpha j}=du_{\alpha j}/d\pi_j-1\), \(\lambda_\alpha=c_\alpha/d(u_\alpha)\), and \(\Lambda=\sum_\alpha\lambda_\alpha\). For one coordinate put weight \(\varepsilon\lambda_\alpha\) on the conditionally independent product law \(\bigotimes_j u_{\alpha j}\). Give the remaining mass \(1-\varepsilon\Lambda\) to the product with marginal densities
\[
 1+\frac{\varepsilon}{1-\varepsilon\Lambda}
              \left(h_j-\sum_\alpha\lambda_\alpha a_{\alpha j}\right).  \tag{7}
\]
These are probability densities for all large \(n\) because their shifts are bounded and mean zero. The resulting one-coordinate output law \(V_n\) has density
\[
        1+\varepsilon\bigl(\sum_j h_j+v\bigr)+O(\varepsilon^2)             \tag{8}
\]
uniformly on the fixed alphabet, by expanding the default product in (7). Sparse labels being used with probability \(O(\varepsilon)\), the leading interaction in (8) need not come from infinitesimal deviations of their conditional marginals.

Let \(W\) be the one-coordinate mixture label, and \(X\) its conditional product output of law \(V_n\) after averaging. The information log likelihood \(J=\log(dP_{X\mid W}/dV_n)(X)\) satisfies
\[
 \mathbb EJ=\sum_w P_W(w)D(P_{X\mid W=w}\|\pi)-D(V_n\|\pi)
       \le\varepsilon\sum_\alpha c_\alpha+O(\varepsilon^2),
 \qquad \mathbb E J^2=O(\varepsilon).                                   \tag{9}
\]
The first bound uses KL additivity for the conditionally product law and the \(O(\varepsilon^2)\) relative entropy of the default component. For the second, each fixed rare component's sampled log likelihood is bounded on its support, and the default component has log likelihood \(O(\varepsilon)\). Thus the sum of \(n\) iid copies of \(J\) falls below \(\log r_n-\tau_n\) with probability \(1-o(1)\), for \(\tau_n=n^{1/4}\), by the strict cost margin and Chebyshev.

For clarity, the one-shot soft-covering bound used here follows directly by likelihood clipping. Draw \(r_n\) independent full label sequences and average the corresponding conditional output laws. Relative to \(V_n^{\otimes n}\), truncate each sampled conditional density at the event where it is at most \(r_ne^{-\tau_n}\), setting it to zero outside this event. Its lost mean integrated mass is \(p_{\rm bad}=\Pr[\sum_i J_i>\log r_n-\tau_n]\). The independent sample average of the truncated likelihoods has mean equal to the mean truncated likelihood and integrated variance at most \(e^{-\tau_n}\), since the unnormalized clipped squared likelihood is bounded by \(r_ne^{-\tau_n}\) times its first power. The triangle inequality and Cauchy–Schwarz therefore bound expected TV error of the untrimmed average by \(p_{\rm bad}+\tfrac12e^{-\tau_n/2}\). Some choice of \(r_n\) sequences has error \(o(1)\). Given each full label sequence, the party outputs are independent, so this is an allowed rank-\(r_n\) approximation of \(V_n^{\otimes n}\).

For two fixed bounded mean-zero local densities \(1+h/\sqrt n\) and \(1+g/\sqrt n\), their product laws have limiting TV \(\Delta(\|h-g\|_2)\). Indeed the log likelihood ratio under the second product law equals
\[
 n^{-1/2}\sum_i(h-g)(X_i)-\frac1{2n}\sum_i(h^2-g^2)(X_i)+o(1).
\]
It tends to \(N(-\|h-g\|_2^2/2,\|h-g\|_2^2)\) under the second law, and to the corresponding positive-mean normal under the first. The likelihood-ratio test at zero gives the formula; if \(h=g\) the conclusion is immediate. An \(O(1/n)\) per-coordinate perturbation of the probability density changes the product laws by \(o(1)\) in TV, since their single-coordinate KL is \(O(1/n^2)\) using the uniform positivity. This applies to (8). Consequently the constructed mixtures give error \(\Delta(\|h^\circ-v\|_2)+o(1)\). If \(b>0\), combinations of strict cost less than \(b\) are dense in \(b\mathcal K\) by (1) and scaling toward zero. If \(b=0\), the default product has the correct marginal perturbations and no leading interaction. This proves the upper bound of (2). For infinite budget, compare to a finite budget with \(h^\circ\) inside \(b\mathcal K\).

## 5. Local Wyner cost and explicit examples

Define \(C_{\rm W}(P)=\inf I(W;X)\) for conditional product decompositions of a single-coordinate law \(P\), with all \(k\) variables included in \(X\). For \(P_\varepsilon=\pi(1+\varepsilon h)\) the unrestricted local cost is
\[
 \lim_{\varepsilon\downarrow0}\frac{C_{\rm W}(P_\varepsilon)}{\varepsilon}
       = \inf\{b\ge0:h^\circ\in b\mathcal K\}.                            \tag{10}
\]
For any exact decomposition, its mean cost \(\mathbb E d(u_W)\) equals \(I(W;X)+D(P_\varepsilon\|\pi)\). The interaction projection of the mixture gives \(\varepsilon h^\circ\in(\mathbb E d(u_W))\mathcal K\), proving the lower bound since \(D(P_\varepsilon\|\pi)=O(\varepsilon^2)\). For the upper bound, approximate \(h^\circ\) by a finite combination of chosen cost and error at most \(\delta\) in maximum norm (the fixed alphabet allows equivalently the \(L^2\) norm). The rare/default mixture \(\widetilde P_\varepsilon\) in (7) is within \(O(\varepsilon\delta)+O_\delta(\varepsilon^2)\) entrywise, and its entries are bounded below. For \(w=O(\varepsilon\delta)+O_\delta(\varepsilon^2)\) sufficient to dominate the maximum relative entry error, the table \(P_\varepsilon-(1-w)\widetilde P_\varepsilon\) is nonnegative with sum \(w\); decompose it into point masses, which are product laws. The added average cost is \(O(w)\). First take \(\varepsilon\downarrow0\) then \(\delta\downarrow0\). Formula (10) is only the zero-error endpoint coefficient of (2), not a replacement for its fixed-error statement.

**Unbiased binary pairs.** Let \(k=2\), both references fair signs, and \(h(x,y)=cxy\). A conditionally product interaction equals \(ab\,xy\) for marginal biases \(a,b\). Its cost \(D(a)+D(b)\) is at least \((a^2+b^2)/2\ge|ab|\), where
\(D(a)=((1+a)\log(1+a)+(1-a)\log(1-a))/2\).
Equal small biases of equal or opposite signs approach either endpoint of the atom interval, so (2) equals \(\Delta((|c|-b)_+)\). In particular for \(0<\eta<\Delta(|c|)\), the least allowed rank at TV error \(\eta\) satisfies
\[
 \log r_{\rm opt}(n,\eta)
       =\bigl(|c|-2\Phi^{-1}((1+\eta)/2)+o(1)\bigr)\sqrt n .
\]
This follows by choosing costs just above and below the displayed positive coefficient, which gives a strict error margin on each side.

**Unbiased \(k\)-party parity.** For \(h(x)=c\prod_j x_j\), write
\[
 \kappa_k=\sup_{0<a\le1}\frac{a^k}{kD(a)} .
\]
The support of \(\mathcal K\) in the pure parity direction is \(\kappa_k\), because for arbitrary biases \(a_j\) the efficiency is bounded by
\(\frac1k\prod_j |a_j|/D(a_j)^{1/k}\le\kappa_k\) by arithmetic/geometric means, with equality obtained along equal-magnitude biases or their limiting sequence. Averaging the equal-magnitude atoms over signs of product \(+1\) cancels every proper nonempty monomial and leaves just the pure parity atom. Product sign \(-1\) gives its negative. Hence the nearest point to \(h\) in \(b\mathcal K\) lies on the parity line and (2) is \(\Delta((|c|-b\kappa_k)_+)\). For \(k=2\), \(\kappa_2=1\). For \(k\ge3\) the maximum is attained at the unique point \(a_k\in(0,1)\) solving \(a_k\operatorname{atanh}(a_k)/D(a_k)=k\). Indeed \(D(a)=\sum_{l\ge1}a^{2l}/[(2l-1)(2l)]\). The derivative \(d\log D(a)/d\log a\) is the weighted mean of \(2l\), strictly increasing in \(\log a\) with derivative the variance, and ranges from 2 to infinity. This shows a genuinely finite bias is optimal for the highest-order interaction, rather than a limit of infinitesimal conditional perturbations.

**A bipartite strict gain from rare components.** For two uniform ternary parties put \(a=(2,-1,-1)\), and \(h(x,y)=a(x)a(y)/2\), a unit rank-one interaction. Taking both conditional marginal densities equal to \(1+a/4\) gives \(B(u)=h/8\) and total cost \(d(u)=\log(9/8)<1/8\). Thus the unrestricted endpoint in (10) is at most \(8\log(9/8)<1\), strictly below the nuclear-norm coefficient \(1\) for uniformly infinitesimal conditional marginals in this example. No assumption of a square, uniform, or group-structured alphabet is needed for (1)–(2).

## 6. Precedents and reproducibility

[Wyner's common information](https://doi.org/10.1109/TIT.1975.1055346), and its [multipartite extension](https://arxiv.org/abs/1301.2237), establish the fixed-source information/representation model. [Braun, Jain, Lee and Pokutta](https://eccc.weizmann.ac.il/report/2013/158/) relate fixed-matrix amortized nonnegative rank to common information. [Cuff](https://arxiv.org/abs/1208.4415) uses soft covering for synthesis, and [Yu and Tan, Theorems 2–3](https://arxiv.org/abs/1709.02168) give fixed-target total-variation strong converse bounds. These are not the triangular sequence with rate and dependence vanishing together in (2). [Huang, Xu, Zheng and Wornell, Definition 5 and Theorem 7](https://sia.mit.edu/wp-content/uploads/2020/11/2020-huang-xu-zheng-wornell-isit.pdf) obtain a nuclear-norm local coefficient for their restricted common information: the conditional marginals in the optimization must be uniformly close to the base marginals. The rare components in Section 4 instead have fixed conditional marginals and vanishing weights; no contradiction with that restricted result is asserted. The [earlier square-root rank window](https://github.com/mxym/math/blob/a9c89476ebb8f52f6bca17a10f6165f9c49925db/research/euclidean-tensor-geometry/theoretical-cryptography/forward-positive-rank-window.md) gave the order for fixed errors and the \(b=0\) profile on finite abelian alphabets, not the exact tradeoff for \(b>0\). The present coupling argument applies to arbitrary coordinate dependence within each approximating factor.

The checker uses exact finite probabilities to test interaction projection, rare/default compensation, path densities, and parity averaging. It is not a numerical estimate of the limiting profile. Fixed finite alphabets, a fixed number of parties, and the \(n^{-1/2}\) iid local model are essential to the statement as given; growing alphabets, arbitrary non-iid sources, efficiency of finding minimum decompositions, and cryptographic applications are outside the scope.
