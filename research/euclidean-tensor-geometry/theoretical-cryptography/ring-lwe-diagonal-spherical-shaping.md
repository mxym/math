# Exact diagonal spherical shaping for a given random dyadic Gaussian matrix

A conditional Gaussian image with a matrix-dependent elliptical law cannot replace an independent spherical Gaussian at negligible error. [AFLLW, Corollary 6.1](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) and [Düzlü–Gargava–Tairi (DGT), Corollaries 6.2–6.3](https://opencryptology.org/2026/2180/versions/20261112T135305Z.pdf) solve that covariance-matching step by allowing a general Gaussian width matrix in the domain. In the random dyadic model below one can instead keep **all scalar input coordinates independent conditional on the same given matrix**, use a single adjustable numerical width per ring column, and match the prescribed output parameter exactly. The joint error is from the original smoothing premise and a failure event, not an ordinary-error normal approximation.

## 1. Exact matching with a box of scalar weights

Let \(d\ge1\) be a power of two and \(R=\mathbb Z[Y]/(Y^d+1)\). Let \(X\in R^{r\times m}\) have all power-basis coefficients iid with mass proportional to \(e^{-\pi z^2/s^2}\) on \(\mathbb Z\), where \(s\ge1\) is given. All linear maps below use the coefficient Euclidean chart; its metric differs from the full canonical metric by the common factor \(\sqrt d\) on lengths. Set \(D=rd\), \(N=md\), and let \(U\) be simultaneous multiplication by \(Y\) on the \(r\) components of \(\mathbb R^D\), an orthogonal signed permutation with \(U^d=-I\). For the coefficient vector \(x_i\in\mathbb Z^D\) of the \(i\)-th ring column, define
\[
 C_i=\sum_{j=0}^{d-1}U^j x_i x_i^{\mathsf T}(U^j)^{\mathsf T}.
\]
Thus \(C_i=A_i A_i^{\mathsf T}\) where \(A_i\) is the \(D\)-by-\(d\) multiplication block, and \(A=[A_1|\cdots|A_m]\) is the full coefficient map. The real dimension of the space \(\mathcal H\) of symmetric matrices commuting with \(U\) is
\[
                    L=\begin{cases}r(r+1)/2,&d=1,\\ (d/2)r^2,&d\ge2.\end{cases}                       \tag{1}
\]
Indeed the dyadic roots occur in distinct conjugate pairs; the associated real isotypic block has complex dimension \(r\), and a real symmetric operator commuting with the plane rotations is an \(r\)-by-\(r\) complex Hermitian matrix there. For \(d=1\), \(U=-I\) has no restriction.

Let \(\nu=\mathbb E[Z^2]\) for one coefficient of \(X\). Fix, before observing \(X\), a positive rational \(\nu_*\) satisfying \(|\nu_*/\nu-1|\le c_*/(mD)\) for a small enough universal \(c_*>0\). There are universal \(C_0,C_1,c_0>0\) such that for \(\ell\ge1\) and \(m\ge C_0(L+\ell)\), with probability at least \(1-e^{-c_0\ell}\) there are rational weights \(u_i\) satisfying
\[
 \sum_i u_i=m,\qquad \sum_i u_i C_i=md\nu_* I_D,\qquad
              \max_i|u_i-1|\le C_1\sqrt{(L+\ell)/m}\le\tfrac12 .       \tag{2}
\]
In particular, on that event the exact linear equations with box \(1/2\le u_i\le3/2\) can be solved in deterministic polynomial bit time from the given integer matrix. One may ask for a rational box within a factor two of the stated finer radius if that refinement is needed. Taking the larger universal \(C_0\) absorbs that factor. There is no conditioning of the law of the input matrix: on infeasible input the procedure reports failure.

**Proof of (2).** Equip \(\mathcal H\) with Frobenius inner product, and write \(F_i=C_i/(d\nu)-I_D\). For \(H\in\mathcal H\), its commutation with \(U\) gives the exact identity
\[
   \langle H,F_i\rangle_F=\nu^{-1}x_i^{\mathsf T}H x_i-\operatorname{tr}H.   \tag{3}
\]
In particular the feature distribution is centered. An integer discrete Gaussian with \(s\ge1\) is \(O(s)\)-subgaussian uniformly: complete the square in its moment generating function and bound the resulting shifted Gaussian sum by the centered one using Poisson summation. Also \(\nu\asymp s^2\) and \(\operatorname{Var}(Z^2)\asymp s^4\) uniformly. Here the upper bounds follow from the moment estimate; for the lower bounds at \(1\le s\le8\) the masses of 0 and 1 have fixed positive lower bounds. For \(s\ge8\), the intervals \(0\le Z\le s/4\) and \(s\le Z\le2s\) each have positive probability bounded below by an absolute constant, by the number of integers in the intervals and the bound \(1+s\) on the normalizing sum. Using two independent copies and \(\operatorname{Var}(Z^2)=\mathbb E[(Z^2-(Z')^2)^2]/2\) proves the square variance claim. Independence and symmetry then give
\[
 \operatorname{Var}(x_i^{\mathsf T}H x_i)
       =\operatorname{Var}(Z^2)\sum_j H_{jj}^2+
                        4\nu^2\sum_{j<k}H_{jk}^2 .
\]
Thus the variance of (3) is bounded above and below by absolute multiples of \(\|H\|_F^2\).

By [Hanson–Wright, Rudelson–Vershynin, Theorem 1.1](https://arxiv.org/abs/1306.2872), the centered variable (3) has subexponential norm \(O(\|H\|_F)\). Its fourth moment is \(O(\|H\|_F^4)\) by tail integration. Put \(v_i=(F_i,1)\) in \(\mathcal H\times\mathbb R\). For every unit \((H,a)\), the variable \(\langle (H,a),v_i\rangle\) has second moment bounded below by a common constant, fourth moment bounded above by a common constant, and bounded subexponential norm. Paley–Zygmund on its square gives a uniform positive probability of exceeding a fixed constant in absolute value. Its absolute first moment is therefore also bounded below uniformly.

Write \(p(u)=m^{-1}\sum_i|\langle u,v_i\rangle|\), a seminorm. For any fixed unit \(u\), Bernstein's inequality puts \(p(u)\) between two positive universal constants except with probability \(e^{-c m}\). To make this simultaneous, choose a fixed-radius Euclidean net of the unit sphere in the \((L+1)\)-dimensional space. The upper bound transfers first, since \(\sup_{\|u\|=1}p(u)\) is at most the net supremum divided by \(1-\rho\); the lower bound then loses at most the radius \(\rho\) times this global upper bound. A sufficiently small fixed radius and \(m\ge C_0(L+\ell)\) give simultaneously
\[
                             p(u)\ge c\|u\| \quad\text{for all }u.
\]
On a fixed-radius net in \(\mathcal H\), Bernstein applied to the signed centered variable (3) with threshold \(C\sqrt{(L+\ell)/m}\), followed by the norm-net estimate, also gives
\(\|\bar F\|_F\le C\sqrt{(L+\ell)/m}\), where \(\bar F=m^{-1}\sum_iF_i\). These two events hold together with probability \(1-e^{-c_0\ell}\) after fixing universal constants. Neither argument treats the \(d\) rotations of a ring column as independent.

The support function of \(m^{-1}\sum_i[-v_i,v_i]\) is exactly \(p\), so this convex set contains the Euclidean ball of radius \(c\). Consequently for \(\rho_* = C_1\sqrt{(L+\ell)/m}\) and larger \(C_1\), there are \(|b_i|\le\rho_*\) such that
\[
 m^{-1}\sum_i b_i v_i = ((\nu_*/\nu-1)I_D-\bar F,\,0).
\]
The right-hand side has norm at most \(C\sqrt{(L+\ell)/m}+c_* /(m\sqrt D)\). Setting \(u_i=1+b_i\) gives (2). This is a statement about a convex image of a box, not just approximate covariance concentration. The final constraints are rational, as the normalization by \(\nu\) disappears in (2). \(\square\)

The approximation \(\nu_*\) is numerically inexpensive and does not create an output residual. For example, if \(s^2\ge1\) is given rationally, Poisson gives
\[
 \nu=\frac{s^2}{2\pi}\left(1-\frac{4\pi s^2\sum_{j\ge1} j^2e^{-\pi s^2 j^2}}
                                   {1+2\sum_{j\ge1}e^{-\pi s^2 j^2}}\right).
\]
The two tails decay uniformly after rescaling by \(s^2\); the bracket is bounded away from zero by the variance bound above. Computing exponential sums to relative error \(c_* /(mD)\) takes polynomial bit time in the encoded dimensions and width. This rational approximation changes only the public *target* parameter, not the exact matching equation.

## 2. A generic lower bound for any diagonal shaping

Suppose the \(m\) real coefficient vectors now have an absolutely continuous joint distribution. If \(m<L\), with probability one **no** positive scalar multiple of the identity is in the span of the \(C_i\). Indeed \(x\mapsto C(x)\) is \(d\) times the orthogonal projection of \(xx^{\mathsf T}\) onto \(\mathcal H\). Rank-one \(xx^{\mathsf T}\) span all symmetric matrices, so the \(C(x)\) span \(\mathcal H\). Starting with \(I_D\), extend it to a basis using \(C(x)\). This shows that at least one \((m+1)\)-minor testing independence of \(I_D,C(x_1),\ldots,C(x_m)\) is a nonzero real polynomial of total degree at most \(2m\); its zero set is null. Over the actual iid discrete law the same argument bounds the probability of a solution by \(\min(1,2m/s)\): the scalar maximum atom is at most \(1/s\) by Poisson, and the usual induction on variables for a nonzero polynomial bounds its vanishing probability by total degree times the maximal atom. The latter claim is useful only when \(s\) is large compared to \(m\); no assertion is made of an exact threshold for fixed-width discrete entries.

Allowing distinct scalar weights for different rotations inside each block does not bypass this obstruction. If a diagonal set of weights matched a scalar matrix, average the equality under conjugation by all powers of \(U\). The resulting weights are constant on each block of rotations, retain nonnegativity or any common box bounds, and give the same target. Thus the dimension in (1), not the ambient \(D(D+1)/2\), sets the generic order of the cost of restricting to diagonal width, up to constants. For increasing \(r\) it may still be more columns than needed with unrestricted ellipsoids.

## 3. Negligible-error shared-label output under the existing kernel premise

Assume there is a **separately proved**, publicly bounded \(\sigma\ge1\), independent of the draw of \(X\), with
\[
    A\mathbb Z^N=\mathbb Z^D,\qquad
    \eta_\varepsilon(\ker A\cap\mathbb Z^N)\le \sigma/\sqrt2
\]
except with probability \(p_{\rm lat}\); the smoothing parameter is in coefficient units in the span of the kernel. This is satisfied, e.g., by taking \(\sigma=\sqrt2\) times the explicit bound in DGT Theorem 5.9 expressed in coefficient units, under its width, column-count and probability assumptions in addition to \(m\ge C_0(L+\ell)\). Neither the matching equations nor mere real rank alone prove this premise. One may choose a rational squared upper bound for \(\sigma^2\).

Given \(X\) and weights from (2), draw the \(d\) input coefficients in block \(i\) independently with centered integer Gaussian width \(\sigma\sqrt{u_i}\). Let \(V\in\mathbb Z^N\) collect them, and \(\Sigma=\operatorname{diag}(\sigma^2u_i I_d)_{i=1}^m\) be the **width square**, not the actual variance matrix. Then
\[
                     A\Sigma A^{\mathsf T}=\tau^2 I_D,\qquad
                     \tau^2=md\nu_*\sigma^2.
\]
The target \(\tau\) depends on the declared distribution parameters, not the realized matrix. Since \(\Sigma\succeq(\sigma^2/2)I_N\), for every allowed fiber the Gaussian sum along the affine kernel, after normalization by its volume main term, lies in \([1-\varepsilon,1+\varepsilon]\). For clarity, the weight-minimizing real point in the fiber \(Av=y\) is
\(v_0=\Sigma A^{\mathsf T}(A\Sigma A^{\mathsf T})^{-1}y\). The quadratic cross term vanishes along the kernel. The inverse of the restriction of \(\Sigma^{-1}\) to the kernel span is at least \((\sigma^2/2)I\); Poisson summation on the intrinsic kernel lattice therefore bounds every shifted normalized sum by the stated smoothing margin. Dividing by the combined Gaussian mass gives TV at most \(\varepsilon/(1-\varepsilon)\) from \(D_{\mathbb Z^D,\tau}\), uniformly for each \(X\) on the common good event. Surjectivity ensures that this comparison is on the entire target lattice.

Now use \(k\) fresh independent inputs conditional on the **same** \(X\) and the same deterministic choice of weights. Retaining the matrix label, their output batch is within
\[
        p_{\rm lat}+e^{-c_0\ell} + k\varepsilon/(1-\varepsilon)            \tag{4}
\]
of the label and \(k\) independent draws of a common spherical Gaussian, independent of the label. Matching failure and kernel failure are paid once, not per column; the product comparison holds conditionally on \(X\). In canonical units the output width is \(\sqrt d\,\tau\). Adding a prescribed integral shift to each output preserves the joint bound. With polynomial \(k\) and \(\varepsilon,p_{\rm lat},e^{-c_0\ell}\) negligible, (4) is negligible. This is not a replacement by a constant-TV or a matrix-adapted target.

Only scalar integer Gaussian samplers of declared widths are needed, and no high-dimensional Gaussian oracle is needed for this step. A bit-model way to see the claimed precision is to truncate each coefficient at \(H\lceil\max(1,\sigma\sqrt{u_i})\rceil\) with \(H=O(\sqrt{P+\log(2kN)})\), increasing the constant for the desired \(2^{-P}\) error. The completion-of-the-square subgaussian bound controls the omitted tail even for very large widths. Propose a uniformly random integer in the interval and accept against its unnormalized weight in \([0,1]\); the normalizing sum is at least the width by Poisson and at least 1, so each attempt succeeds with probability \(\Omega(1/H)\). Using a slightly larger integer cutoff if the square root is near an integer avoids deciding an exact real comparison. Cap attempts at \(O(H(P+\log(2kN)))\), and approximate each exponential and uniform acceptance threshold to sufficiently many bits so the sum of all elementary error probabilities is at most \(2^{-P}\). Uniform proposals over a non-power-of-two number of integers use binary rejection with acceptance at least \(1/2\), and can be time-capped within the same budget. All arithmetic is polynomial in the input bit length and \(P\), even when the cutoff itself is very large. This adds at most \(2^{-P}\) to (4); the rational equality of squared width parameters itself has no floating-point matching error.

## 4. Source comparison and limits

[Kutyniok–Okoudjou–Philipp–Tuley, Scalable Frames](https://arxiv.org/abs/1204.1880), and [Chen et al., Measures of Scalability, §4](https://arxiv.org/abs/1406.2137), give the deterministic cone viewpoint and probability for random directions on the sphere. Neither the cone viewpoint nor ordinary rank-one scaling is the claim here. The features above are a dependent signed-orbit block for each dyadic ring column; the bounded near-one weights fix the same **affine** gain for all good matrices of a given input size, preserve a kernel width floor, and make the existing conditional discrete-Gaussian comparison applicable. The Fourier block count explains why the sufficient order is \(dr^2\), not \(d^2r^2\). DGT already obtains spherical output and actual negligible accuracy via a general width matrix; the new restriction proved here is nonsequential diagonal scalar sampling using the original iid matrix. This is a simplification of the allowed covariance structure, not a claim that the older broad-ellipsoid step lacked a classical sampler.

The relevant source comparison is [AFLLW Lemma 7.1 item 1](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf), hence the Gaussian-output part of H1 to H2 in Lemma 7.2, not the reverse modular conditioning H0 to H1. The comparison labels are the original \(X\), and the independent Gaussian coins are sampled afresh; the coupled relation \(AV=y\) makes retaining an auxiliary input \(V\) in an *independent* comparison impossible. Existing auxiliary witness bounds, norm conditions and other hybrids of a complete reduction must still be verified. This argument uses neither unknown noise nor a target secret and says nothing about finding either. It does not give a decision oracle, change the outer quantum reduction, or supply a general Ring-LWE algorithm.

The small exact checker illustrates the commutant dimension, the block-averaging obstruction, a strictly positive rational fixture and matrix/fiber normalization identities. It is not a lattice preimage sampler and does not replace the high-probability proof.
