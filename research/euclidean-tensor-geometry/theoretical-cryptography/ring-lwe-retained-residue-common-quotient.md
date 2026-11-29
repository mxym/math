# Which parts of a given Gaussian input can be retained in a spherical-image comparison?

A Gaussian image cannot be made independent of its original input while retaining the entire input exactly: the image is a deterministic function of it. Finite congruence labels are different. For a prescribed linear image and *any prescribed finite residue label* of the input, there is an exact common quotient to keep, and, under an intrinsic smoothing condition, there is negligible dependence beyond it. This works in the same dyadic experiment as the earlier diagonal shaping theorem, retaining all the actual input coefficient parities with no change to that example's width. We also give the TV price of discarding part of the common quotient, even for a randomized discarding rule.

## 1. The exact quotient

Let \(A\) be a supplied full-row-rank integer \(D\times N\) matrix. Let \(B:\mathbb Z^N\to G\) be a given surjection onto a finite abelian group, and write
\[
 K=\ker_{\mathbb R}A,\quad L_0=\ker B,\quad
 \Lambda=K\cap\mathbb Z^N,\quad \Lambda_0=K\cap L_0,\quad
 \Gamma=A\mathbb Z^N,\quad \Gamma_0=A L_0 .
\]
The finite group \(T=\Gamma/\Gamma_0\) is also canonically \(G/B(\Lambda)\). More precisely, define \(\omega:G\to T\) by \(\omega(Bv)=Av\bmod\Gamma_0\), and write \(\gamma(y)=y\bmod\Gamma_0\) on \(\Gamma\). Then
\[
       \{(Bv,Av):v\in\mathbb Z^N\}
         =\{(z,y)\in G\times\Gamma:\ \omega(z)=\gamma(y)\}.                \tag{1}
\]
To prove it, well-definedness and surjectivity follow directly from the definitions. If \(\omega(Bv)=0\), subtract an element \(v'\in L_0\) with \(Av'=Av\) to get \(Bv=B(v-v')\in B(\Lambda)\). The other inclusion is immediate. If a pair has matching common quotient, first lift \(z\) by any \(v\); the remaining difference \(y-Av\) lies in \(\Gamma_0\) and can be obtained by some element of \(L_0\).

If \(V\) has full support on \(\mathbb Z^N\), (1) is the exact joint support. In particular any deterministic common variable \(f(BV)=g(AV)\) is a function of \(\omega(BV)\): at each common-quotient value the support is the full Cartesian product of the corresponding two fibers. This is also a direct characterization of what must be retained, not an assumption that arbitrary quotient labels are independent. For a matrix \(B\) given modulo a binary-encoded integer \(p\), the quotient can be computed using integer kernel and Hermite normal form on the supplied matrices: use the integer kernel of \([B\mid-pI]\), project onto the first \(N\) coordinates to obtain \(L_0\), and take image bases under \(A\). No factorization is needed. This calculation only specifies the common quotient of the given maps.

## 2. A joint approximation with the actual label unchanged

Take \(V\sim D_{\mathbb Z^N,\sqrt\Sigma,c}\), with given positive definite width square \(\Sigma\) and center \(c\). The density weights are proportional to \(e^{-\pi(v-c)^{\mathsf T}\Sigma^{-1}(v-c)}\). Put \(Z=BV\), \(Y=AV\), and \(\Omega=A\Sigma A^{\mathsf T}\). Write \(J\) for the inverse of the restriction of the quadratic form \(\Sigma^{-1}\) to \(K\), in the intrinsic Euclidean coordinates of \(K\). Assume
\[
                 \sum_{w\in\Lambda_0^*\setminus\{0\}}
                                      e^{-\pi w^{\mathsf T}J w}\le\varepsilon<1.             \tag{2}
\]
If \(K=0\), this sum is empty. For each \(t\in T\), let \(g_t\) be the discrete Gaussian of width square \(\Omega\) and center \(Ac\) on the coset \(\gamma^{-1}(t)\). Let \(P\) be the actual joint law of \((Z,Y)\). Keep the *actual marginal* of \(Z\) and, conditional on it, replace \(Y\) by \(g_{\omega(Z)}\). The resulting law \(P^\circ\) satisfies
\[
             \operatorname{TV}(P,P^\circ)\le e_\varepsilon,\qquad
                       e_\varepsilon:=\frac{\varepsilon}{1-\varepsilon}. \tag{3}
\]
In \(P^\circ\), \(Z\) and \(Y\) are conditionally independent given just their common quotient. Moreover the actual law satisfies the uniform relative bound
\[
 a\,g_{\omega(z)}(y)\ \le\ P[Y=y\mid Z=z]\ \le\ a^{-1}g_{\omega(z)}(y),
                      \qquad a=\frac{1-\varepsilon}{1+\varepsilon}.      \tag{4}
\]

Indeed, fix \(z\), so \(V\) is the original Gaussian restricted to \(v_z+L_0\). Complete the square under \(\Sigma^{-1}\) in any nonempty fiber \(Av=y\) using the minimizing point \(c+\Sigma A^{\mathsf T}\Omega^{-1}(y-Ac)\). The input fiber is a coset of \(\Lambda_0\). Its Gaussian mass is the output Gaussian weight times the kernel Gaussian mass of a translate of \(\Lambda_0\) with width square \(J\). Poisson summation and (2) put the latter between \(1-\varepsilon\) and \(1+\varepsilon\) times the same volume main term for every shift and every \(z,y\). By (1) all points of the indicated output coset occur. Normalizing the fiber masses proves (4), which gives (3). This proof does not assume the retained residue law is uniform, and does not replace or round the observed label.

There is also a dual orientation. Conditioning on \(Y=y\), the original Gaussian lives on a coset of \(\Lambda\); its feasible \(Z\)'s are the cosets of \(\Lambda_0\) in that fiber, in bijection with \(\omega^{-1}(\gamma(y))\). The translated masses just used show that \(Z\mid Y=y\) is within \(e_\varepsilon\) of uniform on that set. This statement does not make \(\gamma(Y)\) itself uniform. For a general exponent-\(p\) label, \(p\Lambda\subseteq\Lambda_0\), so (2) follows from a spherical width floor \(p\,\eta_\varepsilon(\Lambda)\) in the kernel: dual inclusion reverses the lattice inclusions. If \(B\) is purely a function of the image, \(\Lambda_0=\Lambda\) and there is no new width floor. The condition needed is the intrinsic bound (2), not a smoothing bound guessed from the number of labels.

For a batch of \(k\) conditionally independent draws with the same given \(A\), the product comparison conditional on \(A\) costs at most \(k e_\varepsilon\); their actual residue labels are all kept. If \(A\) is a public random matrix and the premise fails together on a set of probability \(\delta\), add \(\delta\) once. The argument does not replace a matrix label by its average or make latent variables left out of the comparison independent.

## 3. Exactly what is lost by forgetting part of the quotient

Let \(U\) be any additional finite summary obtained from \(Z\) by a given channel, with fresh coins independent of \(Y\) conditional on \(Z\). This can be a deterministic coarsening. Attach \(U\) to \(P\) and \(P^\circ\) using the same channel. Set
\[
       p_t(u)=P[\omega(Z)=t\mid U=u].
\]
Consider all comparison laws on \((Z,U,Y)\) keeping the actual marginal of \((Z,U)\) and imposing conditional independence of \(Z,Y\) given \(U\). The best TV distance satisfies
\[
 1-\mathbb E_U\max_t p_t(U)
 \ \le\ \inf \operatorname{TV}(P,Q)\
 \le\ 1-\mathbb E_U\max_t p_t(U)+e_\varepsilon .                         \tag{5}
\]
The lower bound is exact for the ideal law \(P^\circ\). If the comparison must also retain the actual joint marginal \((U,Y)\), there is just one choice \(Q_{\rm marg}=P_U P_{Z|U}P_{Y|U}\); then
\[
 1-\mathbb E_U\sum_t p_t(U)^2
 \ \le\ \operatorname{TV}(P,Q_{\rm marg})\
 \le\ 1-\mathbb E_U\sum_t p_t(U)^2+2e_\varepsilon .                      \tag{6}
\]
There is equality in (6) without an additive error if, for every \(u\) of positive mass, \(\max_t p_t(u)\le a^2\) with \(a\) from (4).

**Proof.** On the event \(E=\{\omega(Z)=\gamma(Y)\}\), \(P\) has mass 1, whereas any comparison satisfying the conditional independence constraint assigns mass \(\mathbb E_U\sum_t p_t(U)Q[\gamma(Y)=t\mid U]\), bounded by \(\mathbb E\max_t p_t(U)\). This proves the first bound in (5). In the ideal experiment choose any maximizing quotient value \(t(u)\) and draw from \(g_{t(u)}\). Conditional on \(U=u\), the overlap of this comparison with \(P^\circ\) is exactly \(p_{t(u)}(u)\), because distinct cosets are disjoint and the density agrees on the matching coset. Then use (3). In (6), the probability of \(E\) under \(Q_{\rm marg}\) is exactly \(\mathbb E\sum_t p_t(U)^2\), since \(\gamma(Y)=\omega(Z)\) under the actual law. Under \(P^\circ\) and its independent comparison with their own two marginals the total overlap equals that same quantity, by the disjoint-coset argument. The actual and ideal \((U,Y)\) marginals differ by at most \(e_\varepsilon\), while their \((Z,U)\) marginals are identical, so the triangle inequality gives the upper bound in (6). For the last claim, on the forced support and at fixed \(z,u\), the conditional \(Y\)-density of \(P\) is at least \(a g_t\). The independent comparison density is at most \(a^{-1}p_t(u)g_t\) there by (4). Under the stated hypothesis the latter never exceeds the former. Its mass on \(E\) therefore is exactly the overlap, proving equality. \(\square\)

For instance, if the label is uniform on a finite module and the summary and quotient maps are linear, the conditional common quotient is uniform on a translate of a fixed image \(H\) of the summary kernel. Both structural costs are \(1-|H|^{-1}\). This formula concerns the optimum over all comparison laws, rather than the error of a particular attempt to choose an independent Gaussian.

At the opposite extreme, if the **entire exact input** \(V\) is retained, \(Y=AV\) is deterministic given it. For any finite summary \(U\) of \(V\), the best comparison preserving \(P_{V,U}\) and making \(Y\) independent of \(V\) given \(U\) has distance exactly \(1-\mathbb E_U\max_yP[Y=y\mid U]\), by the same support argument and a point-mass comparison attaining it. This identity does not require smoothing. If \(U\) has at most \(J_0\) values, the overlap is at most \(J_0\max_yP[Y=y]\). For example, when \(\Gamma=\mathbb Z^D\), \(\Omega=\tau^2I\), \(Ac\) is integral, and (2) holds, applying (4) also with the trivial label gives \(\max_yP[Y=y]\le a^{-1}\tau^{-D}\): Poisson gives \(\rho_\tau(\mathbb Z)\ge\tau\), and the product normalizer is the same at every integer center. Thus in a broad spherical comparison a small exact summary cannot make the full \(V\) independently replaceable.

## 4. Retaining all original parities in the same dyadic width regime

Apply this to a good coefficient map \(A\) of the [diagonal shaping theorem](ring-lwe-diagonal-spherical-shaping.md), so \(\Gamma=\mathbb Z^D\), \(\Sigma\succeq(\sigma^2/2)I\), and \(\Omega=\tau^2I\). Take \(Bv=v\bmod2\). Then \(\Gamma_0=2\mathbb Z^D\), \(\omega(z)=Az\bmod2\), and \(\Lambda_0=2\Lambda\). In the [polynomial-size example of the companion compatibility theorem](ring-lwe-joint-diagonal-incidence-compatibility.md), use its same
\(\sigma^2=4(\ell+b+2)\), \(b=\lceil\log_2(2N)\rceil\), \(\varepsilon=e^{-\ell}\). The kernel profile there has \(\pi\eta_\varepsilon(\Lambda)^2=\log N+\ell+O(1)\). For retained parity (2) needs only \(\sigma/(2\sqrt2)\ge\eta_\varepsilon(\Lambda)\), which already holds since
\[
          \pi\sigma^2/8=(\pi/2)(\ell+b+2)>\log N+\ell+O(1)
\]
for all large indices. Consequently, with the full original parity vector unchanged, the spherical replacement is independent of that vector beyond the forced output parity, at the same negligible order of error. For several columns, add the ordinary conditional product budget. The prescribed shifts of output columns only relabel their forced parity.

For the completion of that example at \(q=2\), the entire actual matrix \(E\bmod 2\) (and its image under the independent \(A_0\)) may also be retained exactly: it is a prescribed function of \(X_1\) and these parities. It therefore stays unchanged by the same comparison. The new \(X_2\) agrees with the original one modulo 2; given the forced residue and the original \(X_1\), its finer lift is independent of the retained parities and modular completion in the reference law. By contrast, retaining the integer completion, which is not a function of the parities alone, is not justified by this argument.

At this width the actual input parity distribution, conditional on any feasible \(A\), is within \(C N e^{-\pi\sigma^2/8}\) of uniform. For one factor use Poisson on \(2\mathbb Z\), giving deviation of either parity from \(1/2\) at most \(C e^{-\pi w^2/4}\) for scalar width \(w\ge\sigma/\sqrt2\); sum across the independent coefficients. For any supplied linear summary \(U=LZ\) over \(\mathbb F_2\), the fixed group \(H\) in the uniform calculation is \(A(\ker L\bmod 2)\), of dimension
\[
               h=\operatorname{rank}\binom{L}{A}-\operatorname{rank}L
                             \quad\text{over }\mathbb F_2 .
\]
The true structural terms in (5) and (6) differ from \(1-2^{-h}\) by at most \(C' N e^{-\pi\sigma^2/8}\), uniformly in \(L\). The maximizing-overlap functional in (5) is the supremum of probabilities of events of the form \(t=t(u)\), so is 1-Lipschitz in TV of \((U,t)\). For the collision functional in (6), for a row of joint masses \(a_i\) it is \(\sum_i a_i^2/\sum_i a_i\), defined as zero for an empty row. Its partial derivatives where the row sum is positive are \(2p_i-\sum_j p_j^2\), of absolute value at most 2; summing implies Lipschitz constant at most 4 in joint TV, including zero rows by continuity. Combining with (5)–(6) proves the claimed uniform error. In fact the same componentwise Poisson bound gives a uniform multiplicative ratio \(1+O(N e^{-\pi\sigma^2/8})\) to the uniform parity law. Thus if \(h\ge1\), even after conditioning on each value of \(U\), \(\max_t p_t(u)\le 2^{-h}(1+o(1))\) uniformly. Inequality (6) then has exact equality at the true structural collision term for all sufficiently large indices. The reference coset law \(g_t\) here is a product of scalar shifted integer Gaussians in its given parity classes. It can be sampled to arbitrary extra bit precision without evaluating any deconvolution or unknown quantity.

This is a statement for the supplied forward Gaussian batch, retaining a precise original finite variable. It does not retain the full integer \(V\), does not assume any unknown noise or input is available, and does not change the source hardness assumptions or oracle steps. No claim is made that a growing retained modulus \(p\) also fits the same width; its own intrinsic condition (2) must be checked.

## 5. Scope against primary tools

The exact subdirect-product structure in (1) is the abelian case of [Goursat's lemma, as stated by Bauer–Sen–Zvengrowski, Theorem 2.1](https://arxiv.org/abs/1109.0024). The smoothing of a Gaussian linear fiber is the standard projection tool of [Genise–Micciancio–Peikert–Walter, Theorem 3.1](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf), and the separate [joint residue Gaussian note](joint-residue-gaussian-smoothing.md) uses mixed discrete/continuous additive convolution. The point here is the preserved residue conditional law and the two sharp structural costs for arbitrary coarsenings of its common quotient, with a same-width parity consequence in the dyadic shaping experiment. Neither the general Gaussian projection nor the group decomposition is claimed as new.

The checker verifies small exact support diagrams and finite comparison identities. It does not generate a solver, implement conditional input lifting, or replace the probabilistic proof.
