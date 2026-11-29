# Gaussian covariance expansion makes affine syndrome probabilities deterministic

This is a different regime from [low-bond covariance reconstruction](FactorGaussianCovarianceTreeReconstruction.md). Here the state can have exponentially large Schmidt rank. A spectral or combinatorial certificate on the covariance gives an explicit pointwise probability bound and a deterministic additive algorithm for arbitrary affine occupation readout.

## 1. Covariance cut energy and parity

Let \(X\in\mathbb F_2^n\) be the occupation string of a possibly mixed fermionic Gaussian state, with exact real antisymmetric Majorana covariance \(\Gamma\) in a fixed represented number field. It satisfies \(-\Gamma^2\preceq I\). Each mode has two consecutive Majorana indices. Define the nonnegative weights
\[
 w_{ij}=\|\Gamma_{\{i\},\{j\}}\|_F^2\quad(i\ne j),\qquad
 d_i=\operatorname{Tr}\big((I+\Gamma^2)_{\{i\},\{i\}}\big).
\]
Here the braces specify whole two-index mode blocks, and \(d_i\ge0\). Write \(L_w\) for the graph Laplacian of \(w\). For any subset \(S\) of modes put
\[
 {\cal E}(S)=\sum_{i\in S,j\notin S}w_{ij}+\sum_{i\in S}d_i
           =\mathbf1_S^{\mathsf T}(L_w+\operatorname{diag}d)\mathbf1_S.
\]
The key inequality is
\[
 \left|\mathbb E(-1)^{\sum_{i\in S}X_i}\right|
       \le \exp(-{\cal E}(S)/4).                                      \tag{1}
\]
Indeed the absolute expectation is \(|\operatorname{Pf}\Gamma_{S,S}|\) by Wick's rule. If the skew eigenvalue parameters on this principal block are the pairs \(\pm i\lambda_j\), \(0\le\lambda_j\le1\), it is \(\prod_j\lambda_j\). Use \(\log\lambda_j\le-(1-\lambda_j^2)/2\) (a zero factor is immediate). The trace \(\operatorname{Tr}(I+\Gamma_{S,S}^2)\) equals \(2\sum(1-\lambda_j^2)\), and also equals \(\sum_{i\in S}d_i+\|\Gamma_{S,S^c}\|_F^2\), by block matrix multiplication. This proves (1), also for mixed states. With the covariance convention in the [previous note](FactorGaussianCovarianceTreeReconstruction.md) the signed character is \((-1)^{|S|}\operatorname{Pf}\Gamma_{S,S}\).

## 2. A deterministic scheme under either of two certificates

Consider an arbitrary affine output \(Y=AX+h\in\mathbb F_2^t\) with binary rank \(r\) for \(A\). Dependent rows can be removed, with the relation back to full output labels recorded. Unsupported labels have zero probability. The nontrivial case is rank \(r\) output coordinates on the image, with Fourier masks \(S(v)=\operatorname{supp}(A^{\mathsf T}v)\), \(v\in\mathbb F_2^r\). For every label \(b\), Fourier inversion and (1) give
\[
     \Pr[Y=b]\le 
     2^{-r}\sum_v \exp(-{\cal E}(S(v))/4).                              \tag{2}
\]
For any rank-\(r\) binary linear space of masks, some \(r\) coordinates form an information set: the corresponding mask bits of uniform \(v\) are independent fair bits. For \(0<\alpha<1\), both expectations of \(\alpha^{|S(v)|}\) and \(\alpha^{n-|S(v)|}\) are at most \(((1+\alpha)/2)^r\), by restricting to that information set. No randomness is used to find the set or evaluate the final algorithm.

Fix \(0<\lambda\le1\) as a certified positive lower bound. Each of the following is enough.

* **Expansion.** \(L_w\succeq\lambda(I-\mathbf1\mathbf1^{\mathsf T}/n)\). Then \({\cal E}(S)\ge\lambda |S|(n-|S|)/n\ge(\lambda/2)\min(|S|,n-|S|)\). Consequently (2) is at most
\[
                    2\left((1+e^{-\lambda/8})/2\right)^r .
\]
* **Dirichlet expansion with local deficit.** \(L_w+\operatorname{diag}d\succeq\lambda I\). Then \({\cal E}(S)\ge\lambda |S|\), and (2) is at most
\[
                       \left((1+e^{-\lambda/4})/2\right)^r .
\]
This includes purely local mixed covariances for which the ordinary covariance graph itself is disconnected.

The certificates are checkable by exact PSD tests on the displayed finite matrices (including singular cases). Use the rational sufficient bound \(2(1-\lambda/32)^r\) for either case, since \(0<\lambda\le1\). If this is at most \(\epsilon\), output zero for all labels. Otherwise \(r=O(\lambda^{-1}\log(2/\epsilon))\). Compute the \(2^r\) exact Pfaffian characters and a binary Walsh inversion; this gives the entire compressed output distribution exactly, hence all point queries in the original output coordinates. For constant \(\lambda>0\), the construction is a deterministic additive fully polynomial scheme with simultaneous per-label error \(\epsilon\). The bit bound uses exact fixed-field arithmetic, the same Pfaffian elimination as in the previous note, and a rational geometric test, not transcendental comparisons. The zero case is a pointwise estimate, not a claim that the actual distribution is near zero or uniform in total variation.

## 3. Multiple expanding blocks and dependent parity directions

A useful certificate does not require the whole graph to be expanding. Suppose a specified partition of the modes has an induced weighted graph with Laplacian gap at least \(\lambda\) on each nonsingleton part. Edges between parts are allowed. Let \(a_i\) be the reduced output columns of \(A\), and put
\[
 R_{\rm rel}=\dim\operatorname{span}\{a_i+a_j:\ i,j\text{ in a common part}\}.
\]
This counts the independent mask contrasts within the parts, not the number of component-constant mask bits. Then for any label \(b\)
\[
          \Pr[Y=b]\le
              \left((1+e^{-\lambda/8})/2\right)^{R_{\rm rel}/2}.         \tag{3}
\]

Here is an elementary proof that avoids enumerating cut partitions or directions. Greedily select a vertex-disjoint matching of pairs within the parts, requiring that each selected difference \(a_i+a_j\) increase the binary span of earlier selected differences. If \(k\) pairs were selected, modulo their span the two ends of a pair have identical images, and all unmatched vertices in a fixed part have a common image, by maximality. Thus within that part the remaining difference space has dimension at most the number of chosen pairs there. Summing gives \(R_{\rm rel}\le2k\). For any mask, the number of mismatches on the selected pairs cannot exceed the sum of minority sizes in the parts, because the pairs are disjoint. Each induced Laplacian gives energy at least \(\lambda/2\) times its minority size. The independent selected differences give \(k\) independent fair mismatch bits under uniform \(v\). Now apply (2) and the binomial expectation, yielding (3). The actual \(k\) is a directly computable rational-cutoff certificate, even if the parts are correlated.

When the covariance is **block diagonal** across the same partition, one additionally gets a complete fully polynomial scheme even with large total output rank. Occupations in the parts are independent: the Fourier parity characters factor by block diagonality and the Pfaffian formula (reordering complete Majorana pairs has even sign). For every nonsingleton part run the scheme of §2 on its local affine contribution; a singleton is computed directly. If some part has all mass entries at most \(\epsilon\), so does the full convolution, and we return zero. Otherwise each part's local rank is \(O(\lambda^{-1}\log(2/\epsilon))\), so compute its local distribution exactly. Sum these independent affine contributions by sparse XOR convolution with trimming after each part at threshold \(\epsilon/n\), the scalar instance of [positive relative pruning](FactorPositiveTreeAffineReadout.md). Each convolution by an exact probability measure contracts sup norm; trimming costs at most \(\epsilon/n\) per entry and leaves at most \(n/\epsilon\) entries. The resulting error is at most \(\epsilon\) for every label, even when the total rank is \(n\). Without actual block independence, (3) still holds but does not by itself solve the complementary low-\(R_{\rm rel}\) cases.

## 4. A family genuinely outside the low-bond route

Take \(n=4^k\) and the real rational orthogonal matrix \(O=H_n/\sqrt n\), where \(H_n\) is the Sylvester Hadamard matrix. In the order grouping the first Majorana of every mode and then the second, put
\[
                 \Gamma=\begin{pmatrix}0&O\\-O^{\mathsf T}&0\end{pmatrix}.
\]
This is an exact pure Gaussian covariance. Every off-diagonal weight is \(2/n\), so the covariance graph is the complete graph with spectral gap \(2\). In physical mode order, across the contiguous half-system cut its crossing Majorana rank is \(n\): the two off-diagonal rectangular blocks of the Sylvester matrix are themselves invertible smaller Hadamard matrices. Thus the physical qubit Schmidt rank on this cut is \(2^{n/2}\), even though the expansion algorithm applies deterministically to all affine occupation syndromes. No low-bond TTN is assumed or constructed by this theorem.

This is an additive readout theorem on a testable covariance family, not a classical simulation of arbitrary Gaussian postprocessing, a weak-sampling claim, or a resolution of \(P\) versus \(BQP\). For distinct prior questions compare [Bravyi's covariance/Wick formalism](https://arxiv.org/abs/quant-ph/0404180) and [Lami's Fermionic Porter–Thomas statistics](https://arxiv.org/abs/2611.05479) about random ensembles and collision behavior. The bounds here are deterministic, per given covariance, and for arbitrary syndrome maps. The novel step is the cut-energy character estimate combined with independent affine contrasts, not the Gaussian Pfaffian identity.

The finite rational checker reconstructs pure and scaled mixed Gaussian covariances, tests 196 cut/Pfaffian inequalities (using an exact rational weaker upper bound on the exponential), 12 syndrome distributions, 6400 contrast words, and 25 block convolution identities. It separately verifies the covariance graph and full crossing rank of two explicit Hadamard examples.
