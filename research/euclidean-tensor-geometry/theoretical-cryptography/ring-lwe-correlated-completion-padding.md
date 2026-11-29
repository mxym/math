# Both padding lattices for a correlated dyadic completion

A known rectangular Gaussian image can be padded to a fixed sphere with a two-lattice certificate. Checking that certificate on an independently sampled wide matrix does not check it on the actual correlated completion. Here both lattices are controlled on one draw of the previously specified bounded-diagonal completion, including its original first block. The key estimate is a uniform torus phase bound even though the widths of the second block depend on the whole first block. The output width can be fixed before the completion is sampled; the comparison keeps the completion label. No general Ring-LWE algorithm or full hardness proof is asserted.

## 1. Stipulated forward law and results

Let \(R=\mathbb Z[Y]/(Y^d+1)\), with \(d\) a power of two, including \(d=1\). Work in integer coefficient Euclidean charts, and henceforth use \(X,V\) also for the real coefficient matrices of the ring maps \(X:R^m\to R^r,\ V:R^r\to R^m\). **All matrix transposes below are Euclidean coefficient transposes**, not ring transposes without conjugation. Write \(D=rd,\ N=md,\ M_0=2D+\ell\), and set
\[
 A=\begin{pmatrix}X\\V^{\mathsf T}\end{pmatrix},\qquad
 T=\begin{pmatrix}I_N+VX\\-X\end{pmatrix},\qquad
 W=\operatorname{row}(A),\quad
 L=W\cap\mathbb Z^N,\quad K=W^\perp\cap\mathbb Z^N .
\]
Let \(G_a\) be the centered integer law proportional to \(e^{-k^2/(2a^2)}\); \(a\) is a nominal standard deviation, not necessarily its exact standard deviation. Draw the coefficients of \(X\) independently from \(G_a\). Given the entire \(X\), choose any measurable weights \(u_i=u_i(X)\in[1/2,3/2]\); then draw the coefficients of row \(i\) of \(V\) independently from \(G_{b\sqrt{u_i}}\), with conditional independence also across rows. The parameter \(b\) is fixed in advance, and \(a\ge1,\ b\ge\sqrt2\). In particular the weights may be chosen by the [diagonal shaping prescription](ring-lwe-diagonal-spherical-shaping.md) including its fallback. The identity \(\sum_i u_i=m\) is needed only for the fixed *near-edge* width below, not for the lattice conclusions. Assume \(N\to\infty,\ \ell\ge\log(2N),\ \max(a,b)\le N^{C_0}\) for fixed \(C_0\), and
\[
                    \frac{m}{M_0\log N}\longrightarrow\infty .            \tag{1}
\]

There is an event of probability at least \(1-e^{-c\ell}\) on which all the following assertions hold.

* \(A\mathbb Z^N=\mathbb Z^{2D}\). Thus \(L=A^{\mathsf T}\mathbb Z^{2D}\), not merely a possibly nonsaturated row lattice. In particular for all \(u>0\),
\[
      \sum_{z\in L}e^{-\pi u\|z\|^2}
          \le\left(\sum_{j\in\mathbb Z}e^{-c\pi u N\min(a^2,b^2) j^2}\right)^{2D}. \tag{2}
\]
* The projected kernel dual has the cubic profile. For each fixed \(B>0\) and deterministic upper endpoints \(H_N\ge\log N-B\) satisfying \(H_N M_0/N\to0\),
\[
 \sup_{\log N-B\le h\le H_N}
 \left|\frac{\sum_{z\in K^*\setminus\{0\}}e^{-h\|z\|^2}}
                   {\exp(2Ne^{-h})-1}-1\right|=o(1),\qquad
 \min_{0\ne z\in K^*}\|z\|^2\ \ge\ 1-O(M_0/N).                         \tag{3}
\]
  The minimum assertion also gives the useful bound for *all* \(h\ge\log N\),
\[
      \sum_{z\in K^*\setminus\{0\}}e^{-h\|z\|^2}
                     \le C e^{-(h-\log N)/2}.                            \tag{4}
\]
  All duals are intrinsic to the indicated spans. \(L\) in (2) and \(K^*\) in (3) are on the **same** completion draw.

For the padding application, write \(D_{\mathbb Z^j,w}\) for the coefficient Gaussian \(e^{-\pi\|x\|^2/w^2}\), with width \(w\), and analogously for a width-square form. Let \(\xi\sim D_{\mathbb Z^N,w}\) independently of the entire completion. Fix a number of draws \(J\ge1\), \(0<\epsilon\le1/2\), and desired bit accuracy \(P\ge1\). Set \(D_o=N+D\), \(H\ge C_1(P+\log(16D_o/\epsilon))\), \(\pi w^2\ge C_2\log(16N/\epsilon)\), and
\[
     \delta_0=\frac{H}{\pi c_1 w^2 N\min(a^2,b^2)}<1/2                      \tag{5}
\]
with a sufficiently small universal \(c_1>0\) and sufficiently large absolute \(C_1,C_2\). Take a deterministic, certified high-probability upper threshold \(U\ge2\) for \(\|T\|^2\), specified below, and publish the target width \(t^2=w^2U/(1-\delta_0)\) before drawing \(X,V\). Where \(Q=t^2I_{D_o}-w^2 TT^{\mathsf T}\) has minimum eigenvalue at least \(H/\pi\), add an independent, given \(X,V\), centered Gaussian padding on \(\mathbb Z^{D_o}\) of width square \(Q\). Use any fixed fallback elsewhere (it need not be recognizable as a typical matrix). Then, with the original \((X,V)\) retained, the law of \(J\) such padded outputs using independent input Gaussians \(\xi\) and independent paddings conditionally on \(X,V\) is within
\[
                        e^{-c\ell}+J\epsilon/(1-\epsilon)+2^{-P}          \tag{6}
\]
in total variation of the joint law with \(J\) fresh independent \(D_{\mathbb Z^{D_o},t}\) outputs independent of \((X,V)\). The \(2^{-P}\) pays for approximating the **padding** in classical polynomial bit time on rational input, with \(\log(2J)\) additional accuracy bits per draw; for ideal padding it is omitted. If \(J\) is encoded in binary, this time is polynomial per output, not the total time polynomial in \(\log J\). In the finite precision claim use \(H\ge C_1(P+\log(16JD_o/\epsilon))\) in (5) for the batch. Logical independence here requires fresh independent input noises, not just the correct marginal law of each noise.

A coarse deterministic \(U=C N^2a^2b^2\) works. When \(\sum_i u_i=m\), put \(\nu_a=\operatorname{Var}(G_a)\), \(B_0=N^2\nu_a b^2\), and
\[
 h_*=\sqrt{(r+\ell)/m}+b^2e^{-\pi^2 b^2}
                      +(Nab)^{-1}+(Nb^2)^{-1}.                            \tag{7}
\]
Then one may take \(U=B_0(1+C h_*)\) (or a certified rational upper rounding of equal order). In particular if \(b\to\infty,\ H=O(\log(N/\epsilon))\), and \(w^2\asymp\log(N/\epsilon)\), the **fixed-width** squared relative excess over \(w^2\|T\|^2\) is \(O(h_*+\delta_0)=o(1)\) on the same event, with \(\delta_0=O(1/(N\min(a^2,b^2)))\). This is not an \(O(1/N)\) claim for the *fixed* width when the norm fluctuation term is larger; only the extra certificate slack beyond the deterministic upper threshold is that small.

## 2. Conditional phase control for the stacked integer matrix

The base column \(i\) has form \(z_i=(x_i,v_i)\), with \(x_i\) the \(D\)-vector from column \(i\) of \(X\). The vector \(v_i\) consists of the conjugate ring coefficients from row \(i\) of \(V\), because multiplication by \(Y\) is an orthogonal signed cyclic shift with inverse multiplication by \(Y^{-1}\). Conjugation of the coefficient list is a fixed signed permutation. The \(d\) scalar columns associated with \(i\) are \(U_j z_i,\ 0\le j<d\), where \(U_j\) applies that same multiplication to both \(D\)-blocks. Thus after conditioning on \(X\), all \(v_i\) are independent, have independent centered coefficients, and the individual width is \(b\sqrt{u_i}\). This argument does not assume independence between \(X\) and the joint law of \(V\).

Write \(S=\operatorname{diag}(aI_D,bI_D)\), \(F=S^{-1}A\), and let \(\alpha=(p,q)\in[-1/2,1/2]^{2D}\) be a torus coordinate, with \(\rho=\|S\alpha\|\). The desired simultaneous estimates are
\[
\begin{split}
 cNI &\preceq FF^{\mathsf T}\preceq CNI,\qquad
                   \max_j\|F_j\|^2\le CM_0,\\
 \|F_E^{\mathsf T}x\|^2
       &\le C\{d M_0+k\log(eN/k)\}\|x\|^2 \quad(|E|=k\ge1),\\
 \operatorname{dist}(A^{\mathsf T}\alpha,\mathbb Z^N)^2
       &\ge cN\min(\rho^2,1).                                           \tag{8}
\end{split}
\]
Probabilities in this section are over the same prescribed draw, with no matrix redraw or conditional selection by a noise sample.

**Gram, submatrices, and leverage.** An integer \(G_s\) is centered and \(s\)-subgaussian by completing the square and applying the centered maximum of a shifted Gaussian sum; \(\operatorname{Var}G_s\asymp s^2\) uniformly for \(s\ge1\) by restricting positive mass to \(s\le|k|\le2s\). The normalized columns \(x_i/a\) meet the scalar-direction hypotheses used in [(4)–(5) of the cubic profile proof](dyadic-kernel-logarithmic-oversampling.md). The identical net-and-Bernstein argument works for \(v_i/b\) **conditionally**: normalized linear forms are uniformly subgaussian, their variances are uniformly bounded below along unit vectors, and their square moment generating functions are uniformly bounded near zero. Therefore each of the two separate base-column Grams has spectrum between \(c m\) and \(C m\). For every subset of \(k\) base columns each block has squared restricted operator norm at most \(C(M_0+k\log(e m/k))\), simultaneously. Here a fixed-direction positive-square exponential bound is unioned over a constant net and over at most \((em/k)^k\) subsets at size \(k\). The one-column bound is \(CM_0\) since \(\ell\ge\log(2N)\).

This alone does not give a stacked lower Gram bound. Conditional on a first block meeting its upper Gram bound, for any unit \(p',q'\) the conditional sum
\[
 \sum_i \langle p',x_i/a\rangle\langle q',v_i/b\rangle
\]
is centered subgaussian with parameter \(C(\sum_i\langle p',x_i/a\rangle^2)^{1/2}\le C'\sqrt m\). Two constant-radius nets and a sufficiently small fixed threshold \(c' m\) bound the cross Gram operator norm by \(c'm\), at conditional failure \(e^{-c''m+O(D)}\). Transfer from the product net by the bilinear operator norm. Choosing \(c'\) smaller than half the diagonal Gram lower constant proves the full base Gram lower bound; the upper follows without the cross estimate. A stacked restricted square is at most twice the two separate restricted squares, so all restrictions hold regardless of the cross Gram. Sum the base quadratic inequalities over the \(d\) rotations, noting \(U_j S=S U_j\). For a scalar-column subset, break it up by rotation and use \(\sum_j k_j\log(em/k_j)\le k\log(eN/k)\) by concavity. This gives the first two lines of (8) at failure at most \(e^{-c\ell}\), after decreasing \(c\).

**Small reduced phases.** For fixed \(\rho\le\rho_0\) with a small absolute \(\rho_0>0\), the total unwrapped squared energy in \(A^{\mathsf T}\alpha=F^{\mathsf T}S\alpha\) is between \(cN\rho^2\) and \(CN\rho^2\). At most \(4CN\rho^2\) coordinates have absolute value larger than \(1/2\). If this set has size \(k\ge1\), its share of squared energy is at most \(C\{d M_0+k\log(eN/k)\}\rho^2\). Since \(M_0/m=o(1)\) and \(x\log(e/x)\to0\) at zero, take \(\rho_0\) small enough that for all sufficiently large indices this is at most \(cN\rho^2/2\). If the set is empty nothing is lost. On all the remaining coordinates distance to the nearest integer equals absolute magnitude. This yields the third line of (8) for \(\rho\le\rho_0\), without a separate or adaptive small-ball estimate.

**Large reduced phases.** First work with the \(m\) base columns. For \(s\ge1,\ |t|\le1/2\), the scalar characteristic function of \(G_s\) is positive and at most \(e^{-c s^2t^2}\) by the one-dimensional Poisson bound in the cubic profile proof, Eq. (7). Fix a sufficiently small absolute \(\eta\in(0,\rho_0/2)\). If \(b\|q\|\ge\eta\), then conditional on **any** \(X\), at any fixed \(p,q\) in the cube, the absolute mean of \(e^{2\pi i(\langle p,x_i\rangle+\langle q,v_i\rangle)}\) is at most \(e^{-c\eta^2}\), uniformly in \(i\). The deterministic first phase has modulus one. Hence the conditional mean of the squared distance to \(\mathbb Z\) is at least \((1-e^{-c\eta^2})/(2\pi^2)\). Apply Hoeffding to the independent conditional bounded terms at each point of a deterministic net inside the region \(b\|q\|\ge\eta\) in the cube. In the metric \(\|S(\alpha-\alpha')\|\), a sufficiently fine fixed-radius net costs \(\exp(O_\eta(D\log(C\max(a,b)\sqrt{2D})))\) points by volume. The empirical squared distance is \(C\)-Lipschitz in this metric on the upper base Gram event, using Cauchy–Schwarz and the global Lipschitz property of squared distance to \(\mathbb Z\). A sufficiently fine radius depending on \(\eta\) transfers the constant lower bound. This proves it uniformly at conditional failure \(e^{-c_\eta m+O_\eta(D\log N)}\), plus the Gram failures already counted.

If instead \(b\|q\|<\eta\) and \(\rho\ge\rho_0\), then \(a\|p\|\ge\rho_0/2\). The previously proved first-block phase bound for base columns, Eq. (6) of the cubic profile proof, gives
\[
 \Big(\sum_i\operatorname{dist}(\langle p,x_i\rangle,\mathbb Z)^2\Big)^{1/2}
                         \ge c_0\sqrt m
\]
for an absolute \(c_0>0\) depending on \(\rho_0\). That proof applies to the marginal \(X\) under (1); no restriction of its law via \(V\) has been made. The base upper Gram bound for the second block implies \((\sum_i\langle q,v_i\rangle^2)^{1/2}\le C\sqrt m\,\eta\). Distance to \(\mathbb Z\) is 1-Lipschitz, so the \(\ell_2\) norm of the joint phase distances is at least \((c_0-C\eta)\sqrt m\). Choose \(\eta\le c_0/(2C)\) before making the net in the other case. In both cases the rotation \(U_j^{\mathsf T}\) preserves the torus cube and both block norms. Summing the squared lower bound over rotations supplies the third line of (8) for \(\rho\ge\rho_0\). The large-phase conditional failure becomes \(e^{-c\ell}\) by (1) and the polynomial width bound.

## 3. The two lattices and the fixed-width comparison

The first line of (8) gives full real rank. An element of the real dual of \(A\mathbb Z^N\) can be reduced modulo \(\mathbb Z^{2D}\) into the torus cube; after reduction its phase distance is zero. The last line of (8) forces it to be zero. This is an integral surjection proved by all torus phases, not by fullness over a selected modulus. Consequently \(L=A^{\mathsf T}\mathbb Z^{2D}\) and \(AA^{\mathsf T}\succeq cN S^2\), which gives (2).

For clarity, the deterministic kernel count of the [iid cubic proof, §3](dyadic-kernel-logarithmic-oversampling.md) transfers with the following exact substitutions. The projection \(P_\perp\) onto \(W^\perp\) satisfies \(K^*=P_\perp\mathbb Z^N\). Choose one integer representative \(z\) of each projected point; subtract \(A^{\mathsf T}k\) to put its real least-squares coordinate \(\alpha=(AA^{\mathsf T})^{-1}Az\) in the cube. Then \(P_\perp z=z-A^{\mathsf T}\alpha\). The projector onto \(W\) is unchanged by multiplying the matrix on the left by \(S^{-1}\). Accordingly the first two lines of (8) give both bounds from that proof, for support size \(k\):
\[
  \|P_W z\|^2\le
  C\min\!\left\{\frac{M_0}{m}+\frac{k}{N}\log(eN/k),
                   \frac{kM_0}{N}\right\}\|z\|^2.                        \tag{9}
\]
The second estimate uses maximum diagonal leverage \(CM_0/N\) and the triangle inequality followed by Cauchy–Schwarz. High integer energies \(\|z\|^2>\alpha_0 N\) for small fixed \(\alpha_0>0\) have projected energy \(\ge c(\alpha_0)N\): either \(\|S\alpha\|\) is small and the upper Gram bound makes \(\|A^{\mathsf T}\alpha\|\le\sqrt{\alpha_0N}/2\), or the phase bound in (8) supplies the lower bound. The high-energy cover uses the same cube net in the **weighted** metric \(\|S(\alpha-\alpha')\|\) with an absolute radius depending on \(\alpha_0\). This still costs \(\exp(O_{\alpha_0}(D\log N))\). Orthogonality gives \(\|z-A^{\mathsf T}\alpha'\|^2=\|P_\perp z\|^2+\|A^{\mathsf T}(\alpha-\alpha')\|^2\); the centered maximum of a shifted cubic Gaussian mass proves the same \(e^{-\Omega_{\alpha_0}(N\log N)}\) high-energy bound at \(\log N-B\). For lower integer energies \(e=\|z\|^2\le\alpha_0N\) the first bound in (9) gives projected energy \(\ge3e/4\) and, at \(\log N-B\), cost per energy unit in the exponent at most \(o(1)+\tfrac12\log(e+1)\). The count \((CN/e)^e\) gives the same summable tail \((C_B/\sqrt e)^e\), uniform after division by \(Ne^{-h}\) because shells \(e\ge2\) have energy larger than 1. At each fixed energy the second bound in (9) controls the relative error throughout \(H_N M_0/N=o(1)\); projected signed \(e\)-sparse unit vectors are distinct by the same bound applied to their differences. Their number is \(2^e\binom Ne\) and vectors with a larger-magnitude coordinate number \(O_e(N^{e-3})\). Thus the old deterministic summation proves (3) with no iid requirement on the stacked matrix. The minimum assertion follows by separating \(e=1,\ 2\le e\le\alpha_0N\), and high energies. Taking \(h=\log N\) in (3) and dilating the exponent using this minimum proves (4) even beyond the window for the relative profile.

Now \(T^{\mathsf T}T=I+VX+(VX)^{\mathsf T}+X^{\mathsf T}(I+V^{\mathsf T}V)X\). Its difference from \(I\) has range in \(W\) and vanishes on \(W^\perp\). The coarse \(U\) follows from the first line of (8) and \(\|VX\|\le\|V\|\|X\|\). For the finer one, canonical evaluation gives the place matrices of \(X,V\), unitarily equivalent in normalized coefficient and canonical charts. At each place the marginal \(X_\zeta X_\zeta^*/(N\nu_a)\) and the conditional \(V_\zeta^*V_\zeta/(d\sum_i\operatorname{Var}(G_{b\sqrt{u_i}}))\) differ from \(I\) in norm by \(O(\sqrt{(r+\ell)/m})\) outside failure \(e^{-c\ell}\) after union over places. To see this, use a fixed-radius real net for unit vectors in \(\mathbb C^r\) (or \(\mathbb R^r\) at a real place), and Bernstein for squared absolute linear forms whose real and imaginary parts are subgaussian of parameter \(O(a\sqrt d)\) or \(O(b\sqrt d)\). Their mean quadratic forms are scalar, with the denominators as given, since different original coefficients are independent and centered. The conditional bound is uniform in \(X\). Poisson differentiation gives
\[
 d\sum_i\operatorname{Var}(G_{b\sqrt{u_i}})
             =Nb^2(1+O(b^2e^{-\pi^2 b^2}))
\]
when \(\sum_i u_i=m\). The squared singular values of the product at each place are the eigenvalues of \((V_\zeta^*V_\zeta)^{1/2}X_\zeta X_\zeta^*(V_\zeta^*V_\zeta)^{1/2}\) on its \(r\)-dimensional image. This combination does not require independence across places or between the two blocks. In the expansion for \(T^{\mathsf T}T\), the terms other than \((VX)^{\mathsf T}VX\) have norm \(O(1+Nab+Na^2)\). This proves \(|\|T\|^2/B_0-1|\le C h_*\) and justifies (7). Also \(U\ge cN\min(a^2,b^2)\) for all large indices. Certify scalar \(\nu_a\) via its one-dimensional Gaussian/Poisson sums (the nonzero dual tails decrease at least geometrically for \(a\ge1\)). A rational upper rounding of the declared threshold and of the log bounds can preserve the safety inequalities without changing their asymptotic orders.

In the good event the conditional posterior width square from completing the square in the stipulated input \(\xi\) is \(C=w^2 I_N-w^4 T^{\mathsf T}T/t^2\). On \(W^\perp\) it is exactly \(w^2(1-w^2/t^2)I\), and on \(W\) it is at least \(w^2\delta_0I\). The mixed terms are zero. The first scalar is at least \(w^2/2\) since \(U\ge2\). Use (4) to bound the projected theta factor at that scalar by \(1+\epsilon/4\), increasing \(C_2\) if necessary, and (2), \(H\ge\log(32D/\epsilon)\) to give the same bound for the row factor. These are the two factors in the [two-lattice certificate](ring-lwe-two-lattice-padding-certificate.md). Its proof applies to this rectangular map without requiring that \(T\) be onto: for every integer output \(y\), \(y-Tx\) is an integer padding argument for **all** integer \(x\); the Gaussian sum over \(x\) has the same domain. Completing the square and applying Poisson therefore gives the uniform relative \(1\pm\epsilon\) bound before final normalization, and TV at most \(\epsilon/(1-\epsilon)\). Moreover
\[
 \lambda_{\min}(Q)\ \ge\ \delta_0 t^2
          \ \ge\ H/\pi
\]
by the displayed lower bound on \(U\) with \(c_1\) chosen small. Thus the fallback is not used on the good event. This is a polynomial-bit positive-definiteness check on a given rational form; computing the invariant lattice or testing its smoothing is not part of sampling.

The same certificate's positive continuous-mixture implementation applies to \(Q\) at bit target \(P+\lceil\log_2(2J)\rceil+O(1)\). Namely subtract a scalar width square proportional to \(H/\pi\) below the minimum, sample a continuous Gaussian for the remainder to sufficient accuracy, and then conditionally sample scalar integer Gaussians with those centers and the common scalar width. The product of shifted scalar normalizers is uniformly close to a constant; the numerical approximation concerns the final discrete law by coupling centers and using scalar center-to-TV continuity. Consequently the padding precision does not secretly appeal to a high-dimensional discrete Gaussian oracle, and no finite-vs-continuous identification in TV is used. With the label retained, tensorize conditional TV over \(J\) draws and then average over the original matrix law. In particular the good-matrix exceptional mass is paid **once**, not multiplied by \(J\). This proves (6).

## 4. Connection and exclusions

[The same-draw diagonal-incidence result](ring-lwe-joint-diagonal-incidence-compatibility.md) uses \(a=s_X/\sqrt{2\pi}\) and \(b=\sigma/\sqrt{2\pi}\) in the present notation. Its illustrative polynomial oversampling satisfies (1), for example with \(s_X=3\) and \(b\to\infty\). If the accuracy and precision exponents are of the same order and \(J\) is polynomial, (5) is compatible with exponentially small error in that declared exponent. No new relation between the stipulated integer modulus and these widths is needed for the **forward noise comparison**: simultaneous reduction modulo an integer, or adjoining additional labels sampled from \((X,V)\) independently of all noises conditional on \((X,V)\), is postprocessing. This says nothing about other input requirements of a reduction. In particular comparing the law that also retains \(\xi\) is not covered.

[AFLLW, Lemmas 7.1–7.2 and the LWE paragraph at the end of §7 in its 59-page draft](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) use a related integer completion and sketch a fresh padding step. [Düzlü–Gargava–Tairi, fixed 2026-11-12 draft, Proposition 5.1, Theorems 5.8–5.9 and Lemmas 6.4–6.5](https://opencryptology.org/2026/2180/versions/20261112T135305Z.pdf) already develop theta/counting, Gaussian image comparisons and completion results. Their Corollary 6.2 achieves a fixed spherical *image* by changing the input width matrix; here the independent scalar input width is kept fixed and fresh output padding is added. Their Theorem 6.8 is a SIS-to-k-SIS statement, not the present padding claim; the underlying [general linear-image Gaussian tool](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) is also prior. The novelty here is not Gaussian convolution, spherical padding in isolation, or an iid smoothing order. It is a simultaneous certificate for the **two** actual lattices of the specified correlated bounded-diagonal completion, using conditional phase contraction and a centered cross Gram estimate, and its fixed-target application with the matrix label still present. It does not apply directly to an unrestricted matrix-dependent elliptical draw of \(V\) with arbitrary correlated coefficients, nor imply the source and target assumptions of a complete reduction. It supplies no decision oracle, quantum-step replacement, unknown-center procedure, or solution of general Ring-LWE.

The companion standard-library checker uses only small synthetic integer and rational matrices. It checks the adjoint rotations, the exact expansion and its action on the projected subspace, saturation identities on split examples, and projected/row quadratic form identities. It does not test the asymptotic probability or implement any sampling or inference routine.
