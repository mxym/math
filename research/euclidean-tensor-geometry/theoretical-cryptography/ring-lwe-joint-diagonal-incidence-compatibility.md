# Compatibility of diagonal shaping and modular incidence exchange in one dyadic experiment

The same forward experiment can satisfy the [Gaussian order-reversal condition](ring-lwe-gaussian-incidence-order.md) and the [diagonal spherical shaping condition](ring-lwe-diagonal-spherical-shaping.md), with one public choice of widths made before any matrix is drawn. This gives an explicit negligible-error comparison for the combined *matrix-and-shifted-Gaussian* experiment, even for a fixed ramified or composite modulus. The usual completion map also retains its expected operator-norm order and, in a broad oversampling regime, its leading constant. Neither statement is a hardness reduction for an arbitrary modulus or a Ring-LWE algorithm.

## 1. The same law in both comparisons

Take \(R=\mathbb Z[Y]/(Y^d+1)\) with \(d\) a power of two, and \(S=R/qR\) for an integer \(q\ge2\). All Gaussian widths in the construction are coefficient widths in the convention \(e^{-\pi\|x\|^2/w^2}\). One multiplies them by \(\sqrt d\) to express them in the full canonical embedding. The induced operator norm of an \(R\)-module matrix is the same in either metric. Fix row dimensions \(n,r\), number of columns \(m\), and a width \(s\ge1\). Write \(D=rd\), \(N=md\), and \(L=(d/2)r^2\) for \(d\ge2\), \(L=r(r+1)/2\) for \(d=1\).

Choose \(X_1\in R^{r\times m}\) with iid centered coefficient Gaussians of width \(s\). Let \(\nu=\mathbb E Z^2\) for one of these coefficients, and let \(\nu_*\) be the rational public approximation of the shaping theorem. Choose \(\sigma\ge1\) and \(\varepsilon\in(0,1)\) in advance, and suppose the real coefficient map of \(X_1\) is onto integrally and its intrinsic kernel smooths at \(\sigma/\sqrt2\) and error \(\varepsilon\), except with probability \(p_{\rm lat}\). Assume \(m\ge C(L+\ell)\) for \(\ell\ge1\). For each \(X_1\) choose a deterministic feasible set of its shaping weights \(u_i\in[1/2,3/2]\) with \(\sum u_i=m\) if feasible, and otherwise use \(u_i=1\). Do not reject or redraw \(X_1\).

Draw \(V\in R^{m\times r}\) with fresh independent integer coefficients conditional on \(X_1\), using width \(\sigma\sqrt{u_i}\) in row \(i\). Define
\[
 X_2=X_1V+I_r,\quad H=(X_1\mid X_2)^{\mathsf T},\quad
 E=\begin{pmatrix}I_m+VX_1\\-X_1\end{pmatrix},\quad
 \tau^2=md\nu_*\sigma^2.
\]
Let \(A_0\) be uniform on \(S^{n\times m}\), independently of these draws. The generated experiment outputs \((A_0\bar E^{\mathsf T},H)\), where the bar denotes reduction mod \(q\). A separate reference experiment chooses \(A\) uniformly in \(S^{n\times(m+r)}\), then independently draws each column of \(H\) from the following *fixed* product-coefficient Gaussian, conditioned on its incidence under \(A\) being zero: the first \(m\) entries have coefficient width \(s\) and center zero; the last \(r\) entries have width \(\tau\) and centers given by the corresponding column of \(I_r\). Integer lifts of \(H\), not merely its reduction, are retained in both experiments.

Choose any \(0<\delta\le1\). Let \(\gamma\) be a common exponent from the order-reversal theorem for both \(s\) and \(\tau\). If
\[
                   \gamma(m+r)\ge n+r+\log_2(8d\log_2(q)/\delta),          \tag{1}
\]
then the two output laws have total variation distance at most
\[
                     \delta+p_{\rm lat}+e^{-c\ell}
                                     + r\varepsilon/(1-\varepsilon).    \tag{2}
\]
Capped bit-precision sampling may add an arbitrary specified \(2^{-P}\) to this bound. In particular, the widths for (1) are **the same** ones delivered by shaping; a separate comparison at wider hypothetical Gaussian widths is unnecessary.

**Proof.** Let \(U=\operatorname{Unif}(S^{n\times(m+r)})\), \(\mu\) be the fixed ambient product law for \(H\) above, and \(\mu_{\rm gen}\) its generated law before adjoining the modular matrix. Equation (1) is exactly the order-reversal assumption with \(M=m+r\) and \(k=r\). It changes the reference distribution to the law drawing \(H\sim\mu\) followed by the common kernel \(A\sim U\mid A\bar H=0\), at TV loss at most \(\delta\). The incidence event is nonempty for every \(H\), so this kernel is defined on all integer matrices. The shaping theorem applies to the whole batch given \(X_1\), including the known integer shift \(I_r\), and gives \(\operatorname{TV}(\mu,\mu_{\rm gen})\le p_{\rm lat}+e^{-c\ell}+r\varepsilon/(1-\varepsilon)\). Changing the prior at this point costs only that TV distance by data processing; there is no multiplication by a rare-event inverse probability.

It remains to identify the common kernel on generated \(H\), exactly. Over \(R\), let
\[
 T=\begin{pmatrix}I_m&V\\0&I_r\end{pmatrix},\qquad
 W=T^{-1}\begin{pmatrix}I_m&0\\-X_1&I_r\end{pmatrix}.
\]
Then \(W\) is invertible over \(R\), its first \(m\) columns are \(E\), and \((X_1\mid X_2)W=(0\mid I_r)\). These identities hold over any commutative quotient, without a field, common-minor assumption or norm condition. The transpose \(H\) is split-injective, and \(A_0\bar E^{\mathsf T}\) is uniform on the annihilator of \(\bar H\) for every generated \(X_1,V\): complete \(\bar E^{\mathsf T}\) by the remaining rows of \(\bar W^{\mathsf T}\), an invertible matrix. Since the resulting law depends on \(X_1,V\) only through \(\bar H\), it stays the same kernel after forgetting \(V\) or conditioning only on \(H\). This proves (2). Approximate the original \(X_1\) and conditional scalar draws for \(V\) before the generated experiment, allocating their precision budgets additively; postprocessing cannot increase their TV, unlike conditioning an approximate prior in the reference experiment. \(\square\)

## 2. An explicit nonempty polynomial-size regime

The bounds are not merely separate sufficient conditions with an empty intersection. For example let \(\lambda\ge1\) be an accuracy parameter and \(W_0\) an integer at least \(d+r+n+\lambda+\lceil\log_2 q\rceil+2\). Along any sequence \(W_0\to\infty\), choose \(m=\lceil W_0^4\rceil\), allow any \(1\le s\le N^{C_0}\) with a fixed \(C_0\), and set \(b=\lceil\log_2(2N)\rceil\), \(\ell=\lambda+b\), \(\varepsilon=e^{-\ell}\), and \(\sigma^2=4(\ell+b+2)\). Use \(\delta=2^{-\lambda}\). For all sufficiently large \(W_0\), \(\tau\ge1\) since \(\nu_*\asymp s^2\), and the elementary common exponent \(\gamma=\log 2/(100\log q)\) (capped at \(1/100\)) is valid. Thus \(\gamma(m+r)\gtrsim W_0^3\), whereas the right side of (1) is \(O(W_0+\log W_0)\). The shaping column count also holds. In particular no lower or upper arithmetic relation between \(q\) and the two Gaussian widths has been imposed.

For the kernel premise one may use the [dyadic cubic kernel profile](dyadic-kernel-logarithmic-oversampling.md), converting its nominal coefficient standard deviation to \(s/\sqrt{2\pi}\). To use that result as written in this example, take \(s\ge\sqrt{2\pi}\), e.g. \(s=3\), which is still a fixed numerical width. Its conditions are \(m/((D+\ell)\log N)\to\infty\) and \((D+\ell)(\log N+\ell)/N\to0\). They hold here since \(D+\ell=O(W_0^2)\), \(\log N+\ell=O(W_0+\log W_0)\), and \(N\ge W_0^4\). The resulting bound is \(\pi\eta_\varepsilon^2=\log N+\ell+O(1)\), with \(p_{\rm lat}\le e^{-c\ell}\); it is more than covered by \(\sigma/\sqrt2\). Alternatively [Düzlü–Gargava–Tairi, Theorem 5.9](https://opencryptology.org/2026/2180/versions/20261112T135305Z.pdf) supplies a separate quantitative premise, with their larger explicit width substituted, in its stated regime including \(s=1\). No need to evaluate smoothing on the individual observed matrix. Since \(r\le N\), \(r e^{-\ell}\le e^{-\lambda}\). Hence (2) tends to zero exponentially in \(\lambda\), even for \(q=2\) or a binary-encoded composite modulus. This is an example of a polynomial dimension and bit-length choice, not a recommended parameter selection or an assertion of optimal dimension.

## 3. The retained map has the expected norm scale

The error comparison forgets \(V\); the relation defining \(E\) may still be retained in the generated experiment. Write \(\tau_{\rm can}=\sqrt d\,\tau\). Suppose additionally that \(m/(r+\ell)\to\infty\) with \(\ell\ge \log(2d)\), \(\ell\to\infty\), and that \(\sigma\to\infty\). Then in this generated experiment
\[
                  \frac{\|E\|_{\rm op}}{\tau_{\rm can}\sqrt m}
                    \ \longrightarrow\ \frac1{\sqrt{2\pi}}
                    \quad\text{in probability}.                         \tag{3}
\]
No new independent law for \(E,H\) is asserted. This is the operator norm of this particular completion map, not a lower bound for all ways of representing the same annihilator.

**Proof.** At each canonical place \(\zeta\), write \(X_\zeta=X_1(\zeta)\in\mathbb C^{r\times m}\), \(V_\zeta=V(\zeta)\in\mathbb C^{m\times r}\), with the real case included. The real and imaginary parts of a linear combination of any one row or column at a fixed place are subgaussian with scale \(O(s\sqrt d)\) for \(X_\zeta\) and \(O(\sigma\sqrt d)\) for \(V_\zeta\). This follows from the product input and \(|\zeta^j|=1\); no independence of different places is used. The squared magnitude of each such linear form is subexponential at the square of that scale. The mean quadratic form of one column of \(X_\zeta\) is \(d\nu I_r\), since the independent centered coefficients give \(\mathbb E|X_{ab}(\zeta)|^2=d\nu\). The analogous mean for row \(i\) of \(V_\zeta\), given \(X_1\), is \(d\nu_i I_r\), where \(\nu_i\) is the true scalar variance at width \(\sigma\sqrt{u_i}\).

At each place apply Bernstein to the sum of independent column or row quadratic forms in every fixed unit direction, then a constant-radius net on the real \(2r\)-dimensional unit sphere (dimension \(r\) for real places). The usual Hermitian operator-net bound transfers the estimate, and a union bound over at most \(d\) places gives, except with probability \(e^{-c\ell}\) after adjusting constants,
\[
 \left\|\frac{X_\zeta X_\zeta^*}{md\nu}-I\right\|
       =O\!\left(\sqrt{(r+\ell)/m}\right),\qquad
 \left\|\frac{V_\zeta^*V_\zeta}{d\sum_i\nu_i}-I\right\|
       =O\!\left(\sqrt{(r+\ell)/m}\right).
\]
For the second inequality this is a uniform conditional bound at each possible \(X_1\), including the fallback: the \(u_i\) lie in the same box and have the same sum. Poisson differentiation in one dimension gives
\(\nu_i=(\sigma^2u_i/(2\pi))(1+O(\sigma^2 e^{-\pi\sigma^2/2}))\) uniformly, so \(\sum_i\nu_i=(m\sigma^2/(2\pi))(1+o(1))\). Thus at each place the \(r\) nonzero singular values of \(V_\zeta X_\zeta\) are all \((1+o(1))\,md\sigma\sqrt{\nu/(2\pi)}\). One justification is that their squares are the eigenvalues of \((V_\zeta^*V_\zeta)^{1/2}X_\zeta X_\zeta^*(V_\zeta^*V_\zeta)^{1/2}\). The norm difference between \(E(\zeta)\) and \(\binom{V_\zeta X_\zeta}{0}\) is at most \(1+\|X_\zeta\|\), which is \(o(md\sigma\sqrt{\nu})\). Taking the maximum place norm, and using \(\nu_*/\nu\to1\), gives (3). \(\square\)

## 4. What composes and what does not

[AFLLW, Lemmas 7.1–7.2](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) already gives this direction of matrix-and-hint comparison under its published assumptions, and [DGT, Lemmas 6.4–6.5 and Thm. 6.8](https://opencryptology.org/2026/2180/versions/20261112T135305Z.pdf) already gives an exact completion-level annihilator law and an \(O(\tau_{\rm can}\sqrt m)\) operator bound for unrestricted shaping. Those identities are not claimed as new. Here the additional statements are that the two different improvements can be used on **one and the same draw**, admitting fixed ramified moduli for the statistical comparison, and that the stated leading norm constant follows for the bounded-diagonal construction. The known proof of the comparison is only a proof about these two prescribed forward experiments. It neither establishes source or target computational hardness at new parameters nor supplies the separate implications used by a complete reduction, such as the restrictions ensuring that a modular relation implies the appropriate relation over the number field. It does not give a decision oracle or remove any outer quantum step.

The exact checker enumerates small synthetic modular completions and verifies the annihilator fibers and characteristic-independent covariance normalization. It does not sample conditioned Gaussian inputs or supply any inference routine.
