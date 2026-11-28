# The Mahler exponent of gaps in full-block coefficient rounding

## 1. Uniform theorem

Fix a nonconstant polynomial \(F\in\mathbb Q[X]\) with \(F(0)\ne0\), let \(D=\deg F\), and write \(x\) for the class of \(X\) in \(A=\mathbb Q[X,X^{-1}]/(F)\). Factor \(F\), up to a rational constant, as \(\prod_j p_j^{e_j}\) with distinct primitive irreducible \(p_j\in\mathbb Z[X]\), \(d_j=\deg p_j\). Write \(\mathcal M(p)=|\operatorname{lc}p|\prod_{p(\alpha)=0}\max(1,|\alpha|)\), with roots counted with multiplicity. Set
\[
 \eta(F)=\max_j\frac{\log\mathcal M(p_j)}{d_j}.
\]
For \(s\ge2\) and integers \(u_1<\dots<u_s\) such that \(g_i=u_{i+1}-u_i\ge D\), take the full coefficient blocks \(W=\bigcup_i\{u_i,\dots,u_i+D-1\}\). On \(\mathbb R^W\) observe the single vector \(\mathcal E_W(a)=\sum_{\nu\in W}a_\nu x^\nu\in A\otimes_{\mathbb Q}\mathbb R\). Let \(K_W=\ker\mathcal E_W\), \(L_W=K_W\cap\mathbb Z^W\); the kernel is rational and \(L_W\) is a full lattice in it. Define the uniform rounding radius
\[
 R(W)=\sup_{a\in K_W}\ \inf_{b\in L_W}\ \max_{\nu\in W}|a_\nu-b_\nu|.
\]
The same radius governs every affine observation fiber with an integer point, by translating that point. Let \(G=\max_i g_i\).

**Theorem.** If \(F\) has no complex root on the unit circle, there are constants \(0<c_F\le C_F<\infty\) such that for all such \(W\)
\[
 c_F \exp\bigl(\eta(F)G\bigr)\ \le R(W)\ \le C_F\exp\bigl(\eta(F)G\bigr).       \tag{1}
\]
Neither constant depends on \(s\), the absolute starting index, or the locations of the other gaps. Repeated irreducible factors and nonmonic factors are allowed. If there are exactly two blocks and \(F\) is squarefree, (1) holds without the exclusion of unit-circle roots.

This is a worst-case covering-radius estimate for fixed \(F\), not a variable-input construction of ideal representatives or units. It assumes whole \(D\)-coefficient blocks. It is not an unrestricted assertion for sparse sets having the same maximum gap.

## 2. Normalize the algebra and the block lattice

With \(\alpha_j\) the class of \(X\) in \(K_j=\mathbb Q[X]/(p_j)\), the rational algebra has the decomposition
\[
 A\ \simeq\ \bigoplus_j K_j[\epsilon]/(\epsilon^{e_j}),\qquad
 x\ \longmapsto\ (\alpha_j(1+\epsilon))_j.                              \tag{2}
\]
Indeed, on the \(j\)th component, \(p_j(\alpha_j(1+\epsilon))\) has order one in \(\epsilon\), in the sense of its image as a formal power series before truncation: the first coefficient is \(\alpha_j p_j'(\alpha_j)\ne0\). A polynomial coprime to \(p_j\) evaluates to a unit there. Therefore the kernel of the map to that component is \((p_j^{e_j})\), including \(e_j=1\); the dimensions give (2). Inverting \(X\) causes no change, since \(F(0)\ne0\). Tensoring with \(\mathbb R\), use one embedding representative \(\sigma\) from each real place or pair of complex conjugate embeddings of \(K_j\). For each component use the maximum absolute value across all embedding values of the \(\epsilon\)-coefficients, then take the maximum across components. This archimedean norm and the power-basis coefficient maximum are equivalent with constants depending only on \(F\). The same constants work for the maximum over arbitrarily many blocks.

Under this transformation, one block's integer lattice \(\Lambda\) (the image of \(\mathbb Z^D\) in the power basis) is commensurate with the reference lattice \(R=\bigoplus_j\mathcal O_{K_j}[\epsilon]/(\epsilon^{e_j})\), where \(\mathcal O_K\) denotes the ring of integers. There is a fixed positive integer \(C\) with \(CR\subseteq\Lambda\subseteq C^{-1}R\). The same inclusions hold for the product over all blocks and then within the homogeneous kernel: a vector in the kernel with every block in \(CR\) is \(C\) times a kernel vector with blocks in \(R\). Thus the two kernel-lattice radii are comparable by fixed constants: radius decreases under lattice inclusion, and a scalar dilation multiplies the radius by its magnitude. With the reference lattice and the maximum norm, the radius is the maximum over the independent components of (2). It is enough to analyze one component.

## 3. The exact gap product and uniform inverse bound

Fix one component, abbreviate \(K=K_j\), \(\alpha=\alpha_j\), \(e=e_j\), \(\mathcal O=\mathcal O_K\), \(B=\alpha(1+\epsilon)\), and write \(\|v\|=\max_{\sigma,k}|\sigma v_k|\) for \(v=\sum_{k<e}v_k\epsilon^k\) in its real extension. Put
\[
 I_g=\mathcal O\cap\alpha^{-g}\mathcal O,\qquad
 \|t\|_g=\max(\|t\|,\|B^g t\|).
\]
For each real relation \((v_1,\dots,v_s)\) with \(\sum_i B^{u_i}v_i=0\), there is a unique gap tuple \((t_1,\dots,t_{s-1})\) with
\[
 v_1=-B^{g_1}t_1,\qquad v_i=t_{i-1}-B^{g_i}t_i\ (1<i<s),\qquad v_s=t_{s-1}.
\]
The formulas for the inverse are
\[
 t_i=\sum_{j>i} B^{u_j-u_{i+1}}v_j,\qquad -B^{g_i}t_i=\sum_{j\le i}B^{u_j-u_i}v_j.   \tag{3}
\]
They follow by telescoping, and either recurrence uniquely determines the tuple.

The block relation is integral in the reference lattice **if and only if** each \(t_i\in I_{g_i}[\epsilon]/(\epsilon^e)\), with no coupling between the gap ideals. To prove necessity, work separately at every finite prime \(\mathfrak p\) of \(K\). For every integer \(n\), multiplication by \((1+\epsilon)^n\) has integral coefficients, including negative \(n\), and is invertible over the local integer ring. If \(\alpha\) is \(\mathfrak p\)-integral, the suffix in (3), which uses nonnegative exponents, makes \(t_i\) integral there; so is \(B^{g_i}t_i\). If \(\alpha\) is not integral there, the prefix in (3) makes \(B^{g_i}t_i\) integral there, since the prefix uses nonpositive exponents; multiplication by \(B^{-g_i}\) also makes \(t_i\) integral there. The condition that both are integral is exactly that the \(\epsilon\)-coefficients of \(t_i\) belong to \(I_{g_i}\). The forward two-term formula proves sufficiency.

On the real relation space the forward norm bound is
\[
 \max_j\|v_j\|\le 2\max_i\|t_i\|_{g_i}.                                \tag{4}
\]
With no unit-circle conjugate of \(\alpha\), the reverse inequality holds up to a constant depending only on \((K,\alpha,e)\). At a place \(|\sigma\alpha|<1\), bound the suffix in (3) by
\[
 C_e\sum_{n\ge0}(n+1)^{e-1}|\sigma\alpha|^n\ \max_j\|v_j\|.
\]
Indeed the exponents are distinct nonnegative integers, and the nilpotent binomial coefficients give the displayed bound on every power operator. The complementary norm of \(B^{g_i}t_i\) at that place is controlled since the forward power operators have uniformly bounded norms. At a place \(|\sigma\alpha|>1\), use the prefix and the same convergent bound with \(|\sigma\alpha|^{-1}\) to control \(B^{g_i}t_i\), then a bounded inverse power to control \(t_i\). Taking the largest fixed constant over places proves the claim. This is where the number of blocks disappears from the estimates. When \(s=2\), the two norms are in fact equal for any \(\alpha\), by the two-term formula.

Let \(r_g\) denote the covering radius of the lattice \(I_g[\epsilon]/(\epsilon^e)\) in the real component under \(\|\cdot\|_g\). The max metric on a finite product of independent lattice spaces has radius equal to the max of the individual radii: a nearest point can be chosen independently, and a target in one coordinate can witness that coordinate's own radius. Therefore the reference radius for these blocks is comparable to \(\max_i r_{g_i}\) by (3)–(4), uniformly in \(s\), or exactly that local radius for \(s=2\).

## 4. Removing archimedean nilpotent shears

Let \(w_\sigma=\max(1,|\sigma\alpha|^g)\) and write \(\|t\|_{w}=\max_{\sigma,k} w_\sigma|\sigma t_k|\). If \(e=1\) this is precisely \(\|t\|_g\), including neutral places. If \(e>1\) and all places are off the unit circle, there is an integral unipotent change of variables such that
\[
 \|S_g t\|_g\asymp_{K,\alpha,e}\|t\|_w.                               \tag{5}
\]
Here \(S_g=1+\sum_{k=1}^{e-1}s_k\epsilon^k\in\mathcal O[\epsilon]/(\epsilon^e)\) is chosen separately for each \(g\). It and its inverse act on \(I_g[\epsilon]/(\epsilon^e)\): this lattice is an \(\mathcal O[\epsilon]\)-module and the inverse unipotent finite geometric series has integral coefficients. This requirement is stronger than a free change of real norm.

Write \(N_g=(1+\epsilon)^g\). Recursively choose \(s_k\) as follows. At contracting places the target for \(\sigma s_k\) is zero. At expanding places its target is the negative of the already determined contribution to the \(k\)th coefficient of \(N_gS_g\), namely \(-\sum_{l=1}^k\binom gl\,\sigma s_{k-l}\), with \(s_0=1\). The targets are genuine elements of the ambient archimedean vector space, with complex conjugation respected. The Minkowski embedding of \(\mathcal O\) is a fixed full lattice, so every such target can be met within a fixed absolute error in each place, independent of its size. All \(e-1\) stages use this same finite radius. Thus \(S_g\) at contracting places and \(N_gS_g\) at expanding places have uniformly bounded coefficients, constant term one, and uniformly bounded multiplicative inverses in the truncated real algebra.

The other halves are harmless. At contracting places \(N_gS_g\) has at most polynomial growth \(O_e((g+1)^k)\) in each coefficient of degree \(k\), which is suppressed in \(B^gS_g\) by \(|\sigma\alpha|^g\). At expanding places \(S_g=N_{-g}(N_gS_g)\) has the analogous polynomial bound, suppressed in the comparison by \(|\sigma\alpha|^{-g}\). These inequalities bound \(\|S_gt\|_g\) above by a fixed multiple of \(\|t\|_w\); the bounded inverses of the dominant halves give the reverse inequality. The argument changes only a local gap variable and does not require compatibility of \(S_g\) across gaps.

## 5. Ideal norm and the degree-normalized exponent

For one place per conjugate pair, let \(n_\sigma=1\) at real places and \(2\) at complex places, and \(d=[K:\mathbb Q]=\sum_\sigma n_\sigma\). For any nonzero fractional ideal \(I\) of the fixed field and arbitrary positive weights \(w_\sigma\), the covering radius in the weighted norm \(\max_\sigma w_\sigma|\sigma v|\) is comparable, with constants depending only on \(K\), to
\[
 \left(N(I)\prod_\sigma w_\sigma^{n_\sigma}\right)^{1/d}.              \tag{6}
\]
Here \(N(I)\) is the absolute ideal norm. For completeness, take one fixed ideal \(J\) from each of the finitely many ideal classes. Write \(I=\gamma J\). Multiplying by a unit of \(\mathcal O\) fixes \(J\) and lets us bring \(\bigl(\log(w_\sigma|\sigma\gamma|)\bigr)_\sigma\), minus its weighted mean, within bounded distance of zero, by Dirichlet's full log-unit lattice in the weighted-sum-zero hyperplane. This works also when that hyperplane is zero dimensional. The resulting norm ratios are uniformly bounded above and below after removing the common exponential of the mean; each fixed \(J\) has a finite positive radius. As \(N(I)=|\operatorname{Norm}_{K/\mathbb Q}\gamma|N(J)\), the exponential of the mean agrees with (6) up to one of finitely many constants. This proves the comparison. Taking \(e\) copies in the maximum norm does not change the exact radius of one copy, so no \(e\)th power enters the resulting scale.

For the primitive irreducible \(p\) of \(\alpha\), with leading coefficient \(a_d\), one has
\[
 N(I_g)=\prod_{\mathfrak p} (N\mathfrak p)^{g\max(0,-v_{\mathfrak p}(\alpha))}
       =|a_d|^g.                                                       \tag{7}
\]
The first equality is the local ideal factorization. For the second, at each rational prime \(\ell\) the Gauss norm of \(p\) is one by primitivity. The \(\ell\)-adic Gauss norm is multiplicative: scale the factors to coefficient maximum one and reduce their product over the residue field. Applied to the linear factorization in an algebraic closure, this gives
\[
 1=|a_d|_\ell \prod_{\tau:K\hookrightarrow\overline{\mathbb Q}_\ell}
                         \max(1,|\tau\alpha|_\ell).
\]
Each \(\mathfrak p\mid\ell\) accounts for \(e_{\mathfrak p}f_{\mathfrak p}\) embeddings; its normalized value \(|\tau\alpha|_\ell\) is \(\ell^{-v_{\mathfrak p}(\alpha)/e_{\mathfrak p}}\). The product is precisely the \(\ell\)-part of the ideal norm on the first line of (7), before the power \(g\). Multiplying these local identities proves (7).

Now \(\prod_\sigma w_\sigma^{n_\sigma}=(\prod_{p(\alpha')=0}\max(1,|\alpha'|))^g\). By (5)–(7) the local radius satisfies \(r_g\asymp_{p,e}\mathcal M(p)^{g/d}\). Every \(\mathcal M(p)\) is at least one, so taking the maximum over gaps gives \(\mathcal M(p)^{G/d}\). Taking the maximum over all components proves (1), as well as its squarefree two-block extension.

## 6. Consequences and limits

* For \(F=bX-a\), \(a,b\) coprime, \(b>0\), \(a\ne0\), the local two-block relation, in ordinary coefficient coordinates, is generated by \((-a^g,b^g)\). Its radius is exactly \(\max(|a|,b)^g/2\). In particular the nonmonic denominator can dominate: with \(\alpha=2/3\) there is archimedean contraction yet the radius is \(3^g/2\).
* Removing the off-circle condition with multiplicities is not justified. For \(F=(X-1)^2\), the reference two-block gap has \(I_g=\mathbb Z\), \(N_g=1+g\epsilon\), and the norm of \((a,b)\) dominates \(\max(|b|,|b+ga|)\). At target \((1/2,0)\) every integer correction has \(|a|\ge1/2\), so the radius is at least \(g/4\). Independent rounding of \(a,b\) bounds the radius by \((g+1)/2\). Fixed norm and lattice changes preserve these orders. Here \(\mathcal M(X-1)=1\), but the true radius grows linearly.
* For an independent Bernoulli thinning of the disjoint blocks with starts \(0,D,2D,\dots\), keep each with probability \(\pi\in(0,1)\). Let \(W_n\) use the retained blocks among the first \(n\), and assume the off-circle hypothesis of (1). Almost surely,
\[
 \lim_{n\to\infty}\frac{\log R(W_n)}{\log n}
     =\frac{D\,\eta(F)}{|\log(1-\pi)|}.
\]
Indeed take \(q=1-\pi\). Along \(n=2^m\) the chance of a run of at least \(\lceil(1+\varepsilon)\log n/|\log q|\rceil\) failures is at most \(n q^{\lceil(1+\varepsilon)\log n/|\log q|\rceil}\), summable. For \(k=\lfloor(1-\varepsilon)\log n/|\log q|\rfloor\), the \(\lfloor n/(k+2)\rfloor\) disjoint length-\(k+2\) trials for the pattern success, \(k\) failures, success have success probability \(\pi^2q^k\) each. The probability all fail is \(\le\exp(-\pi^2q^k\lfloor n/(k+2)\rfloor)\), also summable. Borel–Cantelli, monotonicity of the largest completed gap, and neighboring dyadic scales show \(G/\log n\to D/|\log q|\); the distance in block indices for the lower pattern is \(k+1\). Thus there are eventually at least two retained blocks, and (1) gives the limit. This is thinning of **whole blocks**, not independent deletion of the individual powers.

The theorem does not assign a worst-radius formula to arbitrary masks or to growing \(F\), and makes no claim about the degree or running time of computing exact covering radii. It isolates which irreducible of a fixed observable controls long gaps: the **maximum** normalized Mahler exponent, not the total entropy or the degree-weighted sum.
