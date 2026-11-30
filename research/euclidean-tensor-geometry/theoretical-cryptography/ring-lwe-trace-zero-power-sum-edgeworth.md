# Trace-independent power sums: a leading-order classification of forward Gaussian approximation

At one complex place in a dyadic cyclotomic tower, the independent standard complex Gaussian coordinates of the source error are permuted by the relative Galois group. The relative norm is a poor Gaussian approximation. But it is not true that nonlinear invariants are uniformly far from Gaussian. For fixed degrees, centered trace-zero power sums are **exactly trace-independent**, and are jointly close to Gaussian in TV. We compute when the leading error is of order \(r^{-1/2}\) and give a second-order constant for the quadratic case. This theorem concerns only the fully supplied continuous noise model, not noisy observations or any Ring-LWE algorithm.

## 1. Statement

Let \(r\to\infty\) through powers of two, and let \(Z_1,\dots,Z_r\) be independent standard complex Gaussians, each with density \(g_1(z)=\pi^{-1}e^{-|z|^2}\). Put
\[
 T=r^{-1/2}\sum_i Z_i,\quad
 W_i=Z_i-T/\sqrt r,\quad
 U_j=\frac{1}{\sqrt{r\,j!}}\sum_i W_i^j \quad(j\ge2).
\]
Fix a finite nonempty \(D\subset\{2,3,\ldots\}\). The vector \(U_D=(U_j)_{j\in D}\) is invariant under all coordinate permutations, and therefore under the dyadic relative Galois group. It is independent of \(T\) exactly, since the residual \(W\) is an orthogonal Gaussian complement to the trace. Its degree-\(j\) variance is
\[
 \mathbb E|U_j|^2=(1-1/r)^j+(r-1)(-1/r)^j .
\tag{1}
\]
Its cross covariances and pseudo-covariances vanish for distinct degrees; also each pseudo-variance vanishes. This follows from common phase invariance and the complex Gaussian identity
\(\mathbb E[W_i^j\overline{W_\ell}^{\,j}]=j!(\delta_{i\ell}-1/r)^j\).
Normalizing each variance to one is possible for sufficiently large \(r\), and changes the results below only in the \(O(r^{-1})\) term.

Let \(\gamma_D\) be the product of the standard complex Gaussian laws. In real coordinates rescaled to covariance \(I\), let \(H_D\) be the usual third-cumulant Hermite polynomial for the single vector
\[
 (Z^j/\sqrt{j!})_{j\in D}.
\]
Equivalently, for the corresponding standardized real vector \(X\), its third cumulant tensor is \(\kappa_{abc}=\mathbb E X_aX_bX_c\), and \(H_D(x)=\sum_{a,b,c}\kappa_{abc}(-\partial_{abc}\phi(x))/(6\phi(x))\), with \(\phi\) the standard real Gaussian density. Then the law of \(U_D\), in those same real coordinates, has the expansion
\[
  \mathcal L(U_D)=\gamma_D+r^{-1/2}H_D\gamma_D+O_{\rm TV,D}(r^{-1}),
\tag{2}
\]
where the equality uses finite signed measures and the remainder has total variation norm \(O_D(r^{-1})\). In particular,
\[
 \mathrm{TV}(\mathcal L(U_D),\gamma_D)
     =\frac{\mathbb E_{\gamma_D}|H_D|}{2\sqrt r}+O_D(r^{-1}).
\tag{3}
\]
The coefficient in (3) is positive if and only if \(D\) contains \(j,k,\ell\) with \(j+k=\ell\), allowing \(j=k\). Thus a resonant set, such as \(\{2,4\}\), has distance of order \(r^{-1/2}\), whereas a sum-free set, such as \(\{2,3\}\), has distance \(O_D(r^{-1})\). For a resonant set, even optimizing over **all centered real Gaussians**, with arbitrary covariance, leaves the same first coefficient in (3).

## 2. The finite-dimensional Edgeworth step

Write \(m=\max D\) and \(S_j=(r\,j!)^{-1/2}\sum_i Z_i^j\) for \(1\le j\le m\), so \(S_1=T\). The complex one-step vector \((Z,Z^2/\sqrt{2!},\dots,Z^m/\sqrt{m!})\) is centered and has identity Hermitian covariance and zero pseudo-covariance (equivalently, real covariance \(I/2\)); all its moments are finite. Pick a fixed power of two \(B\ge m\) and group the \(r\) input coordinates into \(B\)-element blocks. For the first \(m\) coordinates of a block, the holomorphic map
\[
 (z_1,\ldots,z_m)\longmapsto
 \big(\sum_i z_i,\ \sum_i z_i^2,\ldots,\sum_i z_i^m\big)
\]
has Jacobian determinant \(m!\prod_{i<j}(z_j-z_i)\). At a point of distinct input coordinates it is a local diffeomorphism. Gaussian density is strictly positive on a sufficiently small neighborhood of that point, giving the pushforward density a local positive lower bound. If \(B>m\), convolve with the remaining coordinates: some ball of small radius in their output has positive probability, so a smaller ball for the whole block still has a local positive lower bound. Fixed diagonal scalings do not affect this hypothesis.

Apply [Bally–Caramellino, Theorem 2.7 and the explicit Hermite form in (4.38)](https://arxiv.org/pdf/1407.0896) with moment order three in the expansion to these iid normalized blocks in fixed real dimension. The unused moment estimates hold because all moments are finite. The number of blocks is \(r/B\), while their standardized third cumulants are those of the one-step vector divided by \(\sqrt B\). Thus the law of \((T,S_2,\ldots,S_m)\) is
\[
 g+r^{-1/2}H_{\rm full}g+O_{\rm TV,m}(r^{-1}),
\tag{4}
\]
where \(g\) is the product complex Gaussian and \(H_{\rm full}\) is the third Hermite density correction of the original one-step vector. The constants may depend on \(m\). We make no uniform claim when the degrees grow with \(r\).

## 3. Removing the trace keeps only the resonant cumulants

Put \(\epsilon=r^{-1/2}\). By the binomial formula, each residual power sum is
\[
 U_j=\sum_{\ell=1}^j\binom{j}{\ell}(-\epsilon T)^{j-\ell}
                            \sqrt{\ell!/j!}\,S_\ell
       +\epsilon^{j-1}(-T)^j/\sqrt{j!}.
\]
For fixed \(T\) this is a triangular affine map \(A_\epsilon(T)s+b_\epsilon(T)\) of \(s=(S_2,\dots,S_m)\), with matrix diagonal one and polynomial entries in \(\epsilon,T\). Its first derivatives at zero are the shift \(-T^2/\sqrt2\) in coordinate 2, and the coefficient \(-\sqrt j\,T\) on \(S_{j-1}\) in each coordinate \(j\ge3\). They average to zero when \(T\) is standard complex Gaussian.

Here are the needed \(L^1\) facts about this change of variables. The real determinant is identically one. The inverse is polynomial in \(\epsilon,T,s\) since the strict triangular part is nilpotent. For a Gaussian density of \(s\), its pushforward through the map has a twice differentiable \(L^1\) dependence on \(\epsilon\), with second derivative norm bounded by a polynomial in \(|T|\), uniformly on \(0\le\epsilon\le1\). Indeed differentiate the density evaluated at the inverse map, and in each resulting \(L^1\) integral change variables back to \(s\). The coefficients are polynomial in \(T,s,\epsilon\) and derivatives of the Gaussian are polynomial times its density. At first order the derivative is its gradient paired with the negative of the above affine displacement; the determinant contributes nothing. Integrating this derivative against the independent circular law of \(T\) gives zero. The marginal pushforward of \(g\) in (4) therefore changes by \(O(\epsilon^2)\) in \(L^1\) after forgetting \(T\). The same argument with only one derivative for the signed polynomial-Gaussian density \(H_{\rm full}g\) gives a change \(O(\epsilon)\) in \(L^1\) after forgetting \(T\). It is multiplied by \(\epsilon\) in (4). Pushforward and deletion of variables contract the signed remainder norm.

After deletion of all but the \(D\) coordinates, the only terms of \(H_{\rm full}\) that remain are the Hermite corrections from the third cumulants of those selected coordinates; Hermite terms involving any deleted coordinate have Gaussian integral zero in that coordinate. This proves (2). Rescaling the variance in (1) costs \(O(r^{-1})\) in TV against the Gaussian, and changes the signed leading term only by \(O(r^{-1})\) or less, by continuity with bounded density derivatives as just used.

Common complex phase shows that the only possibly nonzero complex third moments, up to conjugation, are
\[
 \mathbb E
 \left[\frac{Z^j}{\sqrt{j!}}\frac{Z^k}{\sqrt{k!}}
       \frac{\overline Z^{\,\ell}}{\sqrt{\ell!}}\right]
   =\mathbf 1_{j+k=\ell}\sqrt{\frac{\ell!}{j!k!}} .
\]
The real and complex moment tensors determine one another by linear transformation. The third Hermite correction is zero exactly when the third cumulant tensor is zero. This proves the resonance statement with (3). Finally, the signed odd part under simultaneous real negation is \(r^{-1/2}H_D\gamma_D+O_{\rm TV}(r^{-1})\) since \(H_D\) is an odd polynomial. Every centered Gaussian is even, and extracting the odd part is an \(L^1\) contraction. Its norm is a uniform lower bound on the distance to any centered Gaussian, matching (3) up to \(O_D(r^{-1})\).

## 4. Exact quadratic mixture and the \(1/r\) term

For \(j=2\) normalize the variance to one and write \(k=r-1\). A **real** orthogonal rotation of the \(Z_i\) takes the normalized trace to its first coordinate and preserves the sum of squares, with no conjugation in this polynomial identity. The normalized residual quadratic is therefore the law of
\[
 Q_k=\frac1{\sqrt{2k}}\sum_{i=1}^k V_i^2
\]
for independent standard complex \(V_i\). It is circular. If \(|t|\) denotes a real Fourier argument's Euclidean norm, its characteristic function is \((1+|t|^2/(2k))^{-k/2}\): along the real direction write \(V_i=X_i+iY_i\) with \(X_i,Y_i\) independent \(N(0,1/2)\), and take the characteristic function of \(\sum(X_i^2-Y_i^2)/\sqrt{2k}\). Equivalently \(Q_k\) is exactly a centered circular Gaussian with a shared random variance \(B_k\sim\operatorname{Gamma}(k/2,2/k)\) (shape, scale). This is a statement about the law of a single polynomial of **given** Gaussian input.

Write \(g_s(z)=(\pi s)^{-1}\exp(-|z|^2/s)\). The mean of \(B_k\) is one, its variance \(2/k\), and its centered fourth moment is \(O(k^{-2})\). On \(B_k\in[1/2,3/2]\) the first three \(s\)-derivatives of \(g_s\) are uniformly \(L^1\)-bounded. Taylor expansion and the centered absolute third moment \(O(k^{-3/2})\) give the density difference
\[
 \mathbb E g_{B_k}-g_1=k^{-1}[(|z|^2)^2-4|z|^2+2]g_1+O_{L^1}(k^{-3/2}).
\]
The complementary event contributes \(O(k^{-2})\), including the discarded Taylor coefficients, by the fourth moment and the fact that \(L^1\) norms of the Gaussian densities are one. The absolute integral of the displayed second derivative is computed by splitting an exponential random variable at \(2\pm\sqrt2\). Consequently
\[
 \mathrm{TV}(\mathcal L(Q_k),g_1)
 =\frac{2\big[(\sqrt2-1)e^{-(2-\sqrt2)}
              +(\sqrt2+1)e^{-(2+\sqrt2)}\big]}{k}
    +O(k^{-3/2}).
\tag{5}
\]
Thus the sum-free \(O(r^{-1})\) conclusion is sharp for a set containing degree two when compared to the specified unit-variance Gaussian.

## 5. Scope relative to Ring-LWE

The [three representation tests](https://github.com/mxym/math/blob/c1b1f0e71b705846dea9b67ad6570fb2ba683643/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-dyadic-three-representation-tests.md) showed that the actual relative norm has TV tending to one from every centered spherical Gaussian and that no nonaffine polynomial has an *exact* continuous Gaussian law at any fixed dimension. Here fixed-degree trace-zero power sums demonstrate good *approximate* laws in a growing tower, with an arithmetic condition on the degrees deciding the leading error. The building blocks (Gaussian chaos identities, the Vandermonde, and the TV-Edgeworth theorem) are standard; the leading-order statement here uses their combination with removal of the common trace.

Nothing here shows that these polynomials transport the affine signal or the uniform null of the standard experiment. Even with one common fixed variance \(v\) at all embeddings, the conditional variances of the degree-\(j\) outputs scale as \(v^j\); approximate independent unit-variance laws for the stipulated source at \(v=1\) do not imply preservation for arbitrary, or shared random, input widths. No response, unknown center, or promise for a decision oracle is constructed. The companion verifier checks the finite factorial and moment identities and the polynomial shear, not the asymptotic proof.
