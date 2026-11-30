# Post-trace multisample kernel elimination: exact fixed-width interface and shared-prior limits

The [conditional one-row obstruction](ring-lwe-post-trace-conditional-rank-obstruction.md) does not cover operations that mix several rows. A left-kernel operation indeed removes selected secret coordinates at the same modulus. The exact distributional conditions are stronger than the kernel equation: the output coefficient map must be onto, the Gaussian width must be controlled, and a shared random width prior cannot be treated as a disclosed fixed width. This note gives those conditions in the power-of-two cyclotomic setting of the [trace-image module interface](ring-lwe-trace-image-module-hardness-interface.md).

## 1. An exact fixed-width batch statement

Let (R=\mathcal O_F), (R_q=R/qR), and let (T=F_{\mathbb R}/R^\vee) be the response torus. Start with (m) Module-LWE rows at rank (d=t+k): (A=[A_{\rm keep}\mid A_{\rm drop}]\in R_q^{m\times d}) is uniform, the secret (s=(s_{\rm keep},s_{\rm drop})) is independent of (A), and the response vector is (b=q^{-1}As+e\in T^m). The (e_i) are independent, centered, continuous spherical Gaussians of one fixed width (\sigma), then wrapped onto (T). The null has the same uniform (A) and independent Haar responses.

Let a public algorithm, seeing only (A_{\rm drop}), return an integral (p\times m) matrix (U\in R^{p\times m}). Assume

\[
 UA_{\rm drop}=0\pmod q,
 \qquad U:R_q^m\longrightarrow R_q^p\text{ is surjective}.
 \tag{1}
\]

Then (A'=UA_{\rm keep}\) is jointly uniform in (R_q^{p\times t}), even conditional on (A_{\rm drop},U); the signal is (q^{-1}A's_{\rm keep}). The surjectivity is also what prevents a collapsed or ideal-valued output coefficient. For (p=1), it says that the entries of (u) generate the unit ideal modulo (q). Under the null, (Ub) is Haar on (T^p), because (1) implies that the induced real linear map has full row rank and hence its torus map is onto.

For each archimedean place (j), put (U_j=\sigma_j(U)) and (H_j=U_jU_j^*\succeq0); use the realification on complex conjugate pairs. Conditional on (U), the unwrapped output error (Ue) has width-squared covariance block (\sigma^2H_j). If a **fixed public** (W) obeys

\[
 W^2\ge\sigma^2\max_j\|H_j\|_{\rm op}
 \quad\text{for every output allowed by the algorithm}, \tag{2}
\]

add an independent centered Gaussian with width-squared block (W^2I_p-\sigma^2H_j), and wrap it. Each conditional output error is now exactly a product of (p) spherical width-(W) Gaussians, independent of (A') and (s_{\rm keep}). Since the conditional output law is the same for every (U), discarding (U) gives an exact (p)-row rank-(t) Module-LWE distribution and an exact uniform null. This proves a same-modulus, no-rejection reduction **conditional on a polynomial-time algorithm meeting (1)–(2)**. The operator (U) may depend on the dropped coefficient columns, but must not depend on the error, kept columns, or response.

In particular, for (p=1), set (c_j(u)=\sum_i|\sigma_j(u_i)|^2) and (L(u)=\max_jc_j(u)). The correct compensation block is (\sigma^2(L(u)-c_j(u))), and the output width is (\sigma\sqrt{L(u)}). Equivalently, if (\Sigma_u=\sigma^2\operatorname{diag}_j c_j(u)) denotes the **already scaled** covariance, the added matrix is (\sigma^2L(u)I-\Sigma_u). Multiplying (L(u)I-\Sigma_u) by another (\sigma^2) would double-scale one term. A width selected separately as (W(U)=\sigma\sqrt{L(u)}) gives a public *variable-width* mixture after (U) is discarded; a fixed target width uses a deterministic (W) as in (2).

The algebraic existence of (1) is elementary at a split prime. If (F=\mathbb Q(\zeta_{2^b})), (n=[F:\mathbb Q]), (q\equiv1\pmod{2^b}) is prime, and (m>k), then (R_q\simeq\mathbb F_q^n). At each CRT component the left kernel of the (m\times k) dropped matrix has dimension at least (m-k); choose (p\le m-k) independent rows there and combine them by CRT. Thus a surjective (U) can be computed by field linear algebra, with no rejection, for **every** dropped matrix. Lift its entries to degree-(<n) polynomials with centered coefficients of magnitude at most (q/2). Then (|\sigma_j(U_{ab})|\le nq/2), and the crude deterministic choice

\[
 W=\sigma(nq/2)\sqrt{pm}
 \tag{3}
\]

is sufficient if (W) is set equal to the right side. This is polynomial for polynomial (q,m,n), but can make the wrapped error nearly Haar. An informative rank reduction requires a much smaller certified (W) in the target oracle's permitted range; polynomial size alone is not such a certificate.

## 2. Why the trace-image shared prior changes the conclusion

The error law attached to the [existing Langlois–Stehlé comparison](ring-lwe-trace-image-module-hardness-interface.md) does **not** have a disclosed fixed (\sigma). Conditional on one random width vector drawn once for the entire batch, its rows are independent. At a complex place (j) its width squared has a nondegenerate shifted-Gamma law (X_j=A_j+B_jG_j); the LPR trace image has shape (2r), and the PRSD trace image has shape (r). After the public kernel matrix (U), the place-(j) covariance is

\[
                 X_jH_j,\qquad H_j=U_jU_j^*. \tag{4}
\]

Knowledge of (U) determines (H_j), but not the latent (X_j). An independent public Gaussian covariance (C_j(U)) cannot make (4) equal to a *fixed* sphere (W^2I_p) almost surely unless (H_j=0): taking the trace against (H_j) would make a nondegenerate multiple of (X_j) constant. This defeats the claimed TV-zero fixed-sphere compensation for the actual trace-image decision prior, even when (p=1).

There is a stronger all-batch prior constraint. Suppose padding may have an independent random positive semidefinite covariance (B_j), and the desired target shared prior is supported on scalar matrices (Y_jI_p). If (H_j) is nonscalar, take its traceless part (H_j^0=H_j-\operatorname{tr}(H_j)I_p/p\ne0). The scalar linear functional (Z\mapsto\operatorname{tr}(H_j^0Z)) would give

\[
 X_j\|H_j^0\|_F^2+\operatorname{tr}(H_j^0B_j)=0
 \quad\text{almost surely}. \tag{5}
\]

The two summands are independent, and the first is nondegenerate, which is impossible. The [wrapped covariance-prior theorem](ring-lwe-wrapped-gamma-batch-padding.md) extends this necessity to exact independent additive padding for arbitrarily long batches, even if the proposed padding is non-Gaussian and correlated across rows. It is not a no-go theorem for every fixed finite batch or for transformations using the latent width.

If (H_j=c_jI_p) with (c_j>0) at every place, exact scalar-prior retuning is possible: for a desired shifted-Gamma target (A'_j+B'_j\Gamma(k'_j,1)), independent positive variance padding exists precisely when

\[
 A'_j\ge c_jA_j,\qquad B'_j\ge c_jB_j,\qquad k'_j\ge k_j. \tag{6}
\]

The target parameters (A'_j,B'_j,k'_j) must be fixed in advance and (6) must hold for every (U) the algorithm can output; otherwise discarding (U) leaves another shared mixture. Draw each increment once per place and use conditionally independent Gaussian rows. This follows from the Gamma convolution criterion in the [trace-image interface](ring-lwe-trace-image-module-hardness-interface.md). In particular a trace-image shape (2r>2) for LPR, or (r>2) for PRSD, cannot be independently padded *down* to the shape-two LS law. Enlarging to a compatible higher-shape prior is a different possible target, still subject to (1), the shortness of (U), and the theorem's rank/modulus conditions.

## 3. The short-kernel parameter is an algorithmic question

For a power-of-two cyclotomic power basis write (u_i=\sum_{\ell=0}^{n-1}z_{i\ell}X^\ell) with integers (z_{i\ell}). Parseval gives

\[
 \frac1n\sum_{j=1}^n\sum_{i=1}^m|\sigma_j(u_i)|^2
 =\sum_{i,\ell}z_{i\ell}^2,
 \qquad L(u)\ge\sum_{i,\ell}z_{i\ell}^2. \tag{7}
\]

For random uniform (A_{\rm drop}\), every *fixed unimodular* (u\bmod q) satisfies (uA_{\rm drop}=0) with probability (q^{-kn}). Therefore, putting (D=mn) and (\Theta(t)=\sum_{z\in\mathbb Z}e^{-tz^2}), a union bound proves the genuine random-instance estimate

\[
 \Pr\bigl[\exists\text{ unimodular }u:\ uA_{\rm drop}=0,
                         \sqrt{L(u)}\le B\bigr]
 \le \min\left\{1,\ q^{-kn}\inf_{t>0}e^{tB^2}\Theta(t)^D,
                  \ q^{-kn}(2\lfloor B\rfloor+1)^D\right\}. \tag{8}
\]

The last term is an alternative box count, not a consequence of the theta bound. This statement includes the required unimodularity and makes the probability explicit. It gives no efficient algorithm. The coefficient kernel has index (q^{kn}) **when** its map onto (R_q^k) is surjective; rank deficiency changes that index. Minkowski's theorem gives an **upper** bound on a shortest lattice vector from this index, not a lower bound on every nonzero vector, and the shortest vector can be divisible by (q) and hence nonunimodular.

The proposed universal lower bound (\sqrt{L(u)}=\Omega(\sqrt m\,q^{k/m})) is false. If two dropped rows agree, (u=(1,-1,0,\ldots,0)) is a unimodular kernel vector with (L(u)=2) for arbitrarily large (m). Appending unused rows never lengthens an existing kernel vector. Short-vector search is a Module-SIS instance with **ambient** integer dimension (mn) and (kn) modular constraints; the constraint count alone is not its algorithmic dimension. With (kn=O(\log N)), (q=\operatorname{poly}(N)), and (m=O(k\log q)), the ambient dimension can be (\Theta(\log^2N)); the generic LLL factor (2^{O(mn)}) is then quasipolynomial rather than a polynomial width guarantee. Choosing a small (m) and lifting a field-kernel basis gives a polynomial bound like (3), but does not ensure a useful error below the torus smoothing scale. No claimed polynomial-time, useful-noise rank reduction follows from these facts, nor does a universal multiplicative (\sqrt m) loss for every staged construction.

The fixed-width result in §1 is an exact conditional distribution statement, not a new worst-case hardness theorem. It identifies the precise remaining problem: find a polynomial-time, surjective left-kernel operator with enough short rows and an error-prior conversion matching a stated lower-rank decision oracle. The shared-prior constraint in §2 must be met before using the [existing module hardness theorem](ring-lwe-trace-image-module-hardness-interface.md).
