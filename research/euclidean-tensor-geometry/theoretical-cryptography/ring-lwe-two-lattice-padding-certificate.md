# A two-lattice smoothing certificate for forward Gaussian padding near the spectral edge

The usual completion-of-squares proof for padding a known Gaussian image asks whether its conditional Gaussian quadratic form smooths the integer input grid. A bound using only the smallest eigenvalue may be unnecessarily strong. The thin directions can lie in a rational subspace whose actual integer lattice is sparse. We give a two-lattice theta bound that treats that subspace and its orthogonal projection separately. For a given primitive wide dyadic map it permits positive padding within a relative \(O(1/N)\) excess over the spectral lower limit, in a regime of negligible error. This is a forward law and a classical sampler of the prescribed padding only.

## 1. The two-lattice certificate

Let \(W\subseteq\mathbb R^N\) be a prescribed rational subspace with orthogonal projectors \(P\) onto \(W\) and \(P_\perp\) onto \(W^\perp\). Put
\[
       L_{\parallel}=W\cap\mathbb Z^N,\qquad
       \Lambda=W^\perp\cap\mathbb Z^N .
\]
Duals are intrinsic to the indicated spans. For a lattice \(L\) write \(\theta_L(u)=\sum_{x\in L}e^{-\pi u\|x\|^2}\) for \(u>0\), with value 1 for the zero-dimensional lattice. If a width-square form \(C\succ0\) satisfies \(C\succeq bP_\perp+aP\) with \(a,b>0\), then
\[
 \sum_{z\in\mathbb Z^N}e^{-\pi z^{\mathsf T}Cz}
                     \ \le\ \theta_{\Lambda^*}(b)\theta_{L_\parallel}(a).    \tag{1}
\]
This separates a *projected dual lattice* from an unapplied thin-direction Euclidean eigenvalue.

To prove (1), first note that \(P_\perp\mathbb Z^N=\Lambda^*\). One inclusion follows from pairing with \(\Lambda\). Conversely \(\Lambda\) is primitive in \(\mathbb Z^N\), because \(kx\in W^\perp\) for a nonzero integer \(k\) implies \(x\in W^\perp\); a homomorphism \(\Lambda\to\mathbb Z\) therefore extends to one on \(\mathbb Z^N\). The integer vector representing this extension projects to the required intrinsic dual vector. For a fixed projected value \(w\in\Lambda^*\), the \(W\)-components of its preimage in \(\mathbb Z^N\) form a translate of \(L_\parallel\). The Gaussian mass of this translate with exponent \(-\pi a\|\cdot\|^2\) is at most the centered mass by Poisson summation. Sum over \(w\) after taking out \(e^{-\pi b\|w\|^2}\). This also gives the same result if the two scalar forms in (1) are replaced by arbitrary positive definite forms on the two subspaces and \(C\) dominates their direct sum. For a block-diagonal \(C\), the contribution of \(P_\perp z=0\) is exactly the row-subspace theta mass with its actual restricted \(C\).

If \(W=\operatorname{row}(A)\) for an integer \(D\times N\) matrix \(A\) **onto \(\mathbb Z^D\)**, then \(L_\parallel=A^{\mathsf T}\mathbb Z^D\). Choose integral \(B\) with \(AB=I_D\); if \(A^{\mathsf T}x\) is integral, \(x=B^{\mathsf T}A^{\mathsf T}x\) is integral. The reverse inclusion is immediate. Consequently, for any \(b_0\le s_{\min}(A)\),
\[
             \theta_{L_\parallel}(a)
                   \ \le\ \theta_{\mathbb Z}(a b_0^2)^D.                \tag{2}
\]
Without the onto hypothesis, one may only use (2) with the smallest singular value of a **basis of the saturated integer row lattice**, not that of an arbitrary nonsaturated row matrix.

## 2. Direct padding of a prescribed image

Let \(A\in\mathbb Z^{D\times N}\) be onto and \(s\ge1\) a given spherical width of the input \(X\sim D_{\mathbb Z^N,s}\). Width-square notation is used, so the continuous Gaussian of width square \(Q\) has actual covariance \(Q/(2\pi)\). Choose \(t>s\|A\|_{\rm op}\) and set
\[
 \begin{split}
        M &=t^2 I_D-s^2AA^{\mathsf T},\\
        C &=s^2 I_N-s^4 A^{\mathsf T}A/t^2,\qquad
        \delta=1-s^2\|A\|_{\rm op}^2/t^2>0 .
 \end{split}
\]
Let the fresh independent padding be either \(Y\sim D_{\mathbb Z^D,\sqrt M}\) or the continuous centered \(G_M\) of width square \(M\). Respectively compare \(AX+Y\) with \(D_{\mathbb Z^D,t}\), or \(G_{t^2 I_D}\). For \(0<e<1\), suppose
\[
                \theta_{\Lambda^*}(s^2)\le1+e/4,\qquad
             \pi s^2\delta b_0^2\ge\log(16D/e),
                 \quad \Lambda=\ker A\cap\mathbb Z^N.                 \tag{3}
\]
Then either TV distance is at most \(e/(1-e)\).

Indeed the weighted Gaussian identity obtained by completing the square in \(x\) is
\[
 \frac{\|x\|^2}{s^2}+(y-Ax)^{\mathsf T}M^{-1}(y-Ax)
                  =\frac{\|y\|^2}{t^2}+(x-m_y)^{\mathsf T}C^{-1}(x-m_y),
 \qquad m_y=s^2A^{\mathsf T}y/t^2 .                                    \tag{4}
\]
The same formula shows \(C=(s^{-2}I+A^{\mathsf T}M^{-1}A)^{-1}\). In the discrete case, for every output \(y\in\mathbb Z^D\) the padding argument \(y-Ax\) is an integer vector, so there is no varying lattice domain in the sum over \(x\). In the continuous case it is the same sum for every real \(y\). Since \(C=s^2I\) on \(W^\perp\) and \(C\succeq s^2\delta I\) on \(W=\operatorname{row}(A)\), (1)–(3) give \(\sum_{z\ne0}e^{-\pi z^{\mathsf T}Cz}\le e\). Here \((1+e/4)^2<1+e\), and the row factor is at most \(1+e/4\) because \(2\sum_{j\ge1}e^{-h j^2}\le2e^{-h}/(1-e^{-h})\) at \(h\ge\log(16D/e)\). Poisson gives a uniform relative \(1\pm e\) on the shifted sum in (4), before a final normalization. This yields the claimed TV. This is a near-edge condition on the output width, not a statement that the entire conditional covariance is numerically broad.

For any \(t>s\|A\|\) the given \(M\) is positive. To obtain (3) with small relative excess, take \(a_0\) a sufficiently accurate upper bound on \(\|A\|_{\rm op}^2\), and take
\[
     \delta_0=\frac{H}{\pi s^2 b_0^2},\qquad
     t^2=\frac{s^2 a_0}{1-\delta_0},\qquad H\ge\log(16D/e) ,
\]
when \(0<\delta_0<1/2\). Bounds within relative \(O(\delta_0)\) for the top eigenvalue of the rational \(AA^{\mathsf T}\), and a lower bound \(b_0^2\) within a factor two of its minimum, can be computed by rational eigenvalue bisection using definite-form tests. In a rational implementation choose \(H/\pi\) rounded upward and to constant multiplicative accuracy, preserving the inequalities. Compared to the spectral width \(s\|A\|\), this choice has squared relative excess \(1+O(H/(s^2b_0^2))\). A bound using only \(\lambda_{\min}(C)\) instead would require approximately \(\pi s^2\delta\ge\log(N/e)\), because it smooths the entire unit grid with the thinnest scalar width.

This order of the row factor cannot be uniformly eliminated from a **posterior-theta certificate**. If \(AA^{\mathsf T}=b_0^2 I_D\), the \(2D\) distinct vectors \(\pm A^{\mathsf T}e_i\) contribute \(2D e^{-\pi s^2\delta b_0^2}\) to the nonzero posterior theta sum. Such integral onto examples exist, using disjoint row blocks of repeated ones of the same size. Thus \(\pi s^2\delta b_0^2\ge\log(2D/e)\) is necessary for that smoothing claim on this class. It is not a lower bound on the true TV of all padded laws, for which cancellations can reduce the error.

## 3. A naturally generated dyadic example and padding precision

In the iid dyadic ensemble of the [cubic kernel theorem](dyadic-kernel-logarithmic-oversampling.md), the integral onto condition, \(\lambda_{\min}(AA^{\mathsf T})\asymp N s_X^2\), and the first bound of (3) occur together with high probability. Here \(s_X\ge1\) is the **matrix coefficient** nominal standard-deviation parameter of that theorem, not the input width \(s\). Choose \(\pi s^2\) a fixed sufficiently large multiple of \(\log(N/e)\) within its accuracy window \((\log(N/e))(D+\ell)/N\to0\). Then \(H=O(\log(N/e))\) gives \(\delta_0=O((N s_X^2)^{-1})\). The leading input-to-output gain \(s\|A\|\) is thus approached at negligible error, e.g. for polynomial \(N\) and \(e=2^{-\lambda}\) in the earlier stated large-oversampling range. The matrix is the stipulated forward map, not a sample that has been postselected because of a known response. If the width \(t\) may depend on the given map, this is a comparison retaining its label; it does **not** make a matrix-dependent \(t\) a globally fixed spherical width.

The discrete padding can be generated with no additional high-dimensional Gaussian oracle at a chosen additive precision \(2^{-P}\) *within a compatible width budget*. It suffices to choose \(H\ge C_1(P+\log(2D/e))\) with a sufficiently large constant and still require \(\delta_0<1/2\). This changes the stated excess to \(O((P+\log(N/e))/(s^2 b_0^2))\), not to an uncharged arbitrary-precision assertion at a fixed minimal \(t\). Indeed \(\lambda_{\min}(M)\ge\delta_0 t^2\ge H/\pi\). Take a rational scalar width square \(r_0^2\) between \(H/(4\pi)\) and \(H/(2\pi)\); \(M-r_0^2 I\) is positive. Draw a continuous Gaussian \(G\) of this latter width square, then independent scalar discrete Gaussians of widths \(r_0\) and centers \(G_j\). Before replacing the individual scalar normalizers, the exact positive mixture weights would multiply the \(G\)-density by \(\prod_j \rho_{r_0}(\mathbb Z-G_j)\): integrate the unnormalized scalar Gaussian weights and use ordinary Gaussian convolution. The normalized multiplier differs uniformly from 1 by \(O(D e^{-\pi r_0^2})\) via scalar Poisson. Hence the unweighted proposal is within \(O(D e^{-\pi r_0^2})\) of the stipulated discrete padding, small enough for the allocated budget.

For finite computation, couple independent scalar ordinary normals to sufficiently accurate rational approximations on a box with tail probability exponentially small in the required bit precision. Inversion of the scalar Gaussian CDF on such a box by bisection is polynomial bit time; use a rational positive definite factorization of \(M-r_0^2 I\) with square roots computed to the necessary guard bits. Do not compare a discretized continuous law in TV to a continuous one. Instead the conditional scalar discrete Gaussian varies Lipschitz in its center in TV, with constant \(C/r_0\) for \(r_0\ge1\): differentiating the mass introduces \(2\pi(z-\mathbb E z)/r_0^2\), and the variance is \(O(r_0^2)\) uniformly by the completed square and the Poisson bounds on scalar normalizers. Thus the coupling error in the centers is summable in the final **discrete** law. Each conditioned scalar draw uses a truncated uniform-box rejection with tails \(e^{-cK^2}\) at a cutoff \(K r_0\) about its given center and acceptance \(\Omega(1/K)\), by the same normalizer bound. Capping the number of attempts and allocating precision to the Bernoulli evaluations gives the claimed error in time polynomial in the explicit input bits and \(P\). For \(P\) outside the given spectral slack budget this argument does not certify that the same \(t\) suffices. The continuous version of the statistical comparison in §2 refers to the ideal continuous law; subsequent quantization can be treated by a stipulated accuracy model, not by claiming finite support is TV close to it.

There is a useful separate check for a rectangular public map \(T:\mathbb Z^N\to\mathbb Z^{D'}\) for which \(T^{\mathsf T}T-I\) has range inside a prescribed rational space \(W\). The same proof applies with \(A\) in (4) replaced by \(T\) and with \(b=s^2(1-s^2/t^2)>0\) on \(W^\perp\) in (1); on \(W\) use \(a=s^2(1-s^2\|T\|^2/t^2)\) or the actual restricted form. In the previously used modular completion, the given block matrix \(T=\binom{I+V X_1}{-X_1}\), in integer Euclidean coefficient charts, has this property for the span of the columns of \(V\) and of the transpose of \(X_1\) in those charts. This follows by expanding \(T^{\mathsf T}T-I\). Thus this certificate points to an actual lattice pair for the noisy-forward step sketched by the source. We do **not** assume that the two theta bounds hold for this correlated completion ensemble; this is distinct from the iid matrix example proved above.

## 4. Relation to the original Gaussian tools

[Genise–Micciancio–Peikert–Walter, Theorem 3.1](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) gives the general linear-image smoothing tool underlying the discrete case; [Peikert, Theorem 3.1](https://eprint.iacr.org/2010/088.pdf) is the mixed Gaussian precedent used, for example, in [PRSD Lemma 6.8](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). The block normalization and positive Gaussian mixture for padding are not new. The additional result is the explicit **two-lattice posterior certificate** (1) and its application to the spectral edge without smoothing all directions at the thinnest eigenvalue. [AFLLW §7, last paragraph](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) motivates a related noise-padding step for an already specified public completion; that larger reduction also has a distinct input and output model. No inference about it follows without checking its own two lattice geometries, shared conditional laws and other hypotheses.

All supplied maps, widths and laws here are given forward quantities. The theorem does not recover a noise sample, determine an unknown center, provide an oracle, establish any security reduction against an actual system, or solve Ring-LWE. The attached exact checker tests finite projection-fiber and completed-square identities, and does not implement any inference or lattice-conditioning algorithm.
