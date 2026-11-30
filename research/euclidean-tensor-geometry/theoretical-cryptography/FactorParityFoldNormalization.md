# A sharp normalization obstruction to separating the odd and even Forrelation layers

**Result.** Simply folding a polynomial-length explicit \(k\)-fold Forrelation computation into a two-state overlap by independently encoding all odd and all even layers loses the physical normalization. The obstruction persists for nonlinear separate state encoders of arbitrarily large dimension, at constant additive error, even on **one-wire linear-phase** examples. With \(c\) bits of classical interaction between the two input groups and total absolute signed-overlap weight \(L\), the sharp tradeoff on these examples is \(L\,2^{(c-r)/2}\), capped by \(L\), where \(r\) is the binary cross rank of the cut. This limits a proposed extension of the verified two-state Fourier method; it is not an algorithmic lower bound for \(P\) or for general simulations of BQP.

## 1. Where the ordinary algebraic folding loses the factor

Put \(k=2m\), with \(n\) bits per layer and \(N=mn\). For functions \(f_1,\ldots,f_{2m}:\mathbb F_2^n\to\{-1,1\}\), the physical normalized fold is
\[
 \Phi_{2m}=2^{-(2m+1)n/2}
       \sum_{z_1,\ldots,z_{2m}}\prod_i f_i(z_i)
                         (-1)^{\sum_{i<2m}z_i^{\mathsf T}z_{i+1}}.
\]
It is the amplitude between uniform endpoints of the phase gates separated by normalized Hadamards. In particular it lies in \([-1,1]\).

Group the odd layers into \(x=(x_1,\ldots,x_m)\), the even ones into \(y=(y_1,\ldots,y_m)\), and let \(F(x),G(y)\) be the two products of the phase functions. The exponent between groups is \(x^{\mathsf T}My\), with \(M\) the unit lower-bidiagonal matrix in \(n\)-bit blocks: \(x_i\) pairs with \(y_i\), also \(y_{i-1}\) if \(i>1\). This is invertible. Thus after replacing \(G\) by \(G\circ M^{-1}\), the raw signed sum is literally the raw sum of a two-fold Forrelation on \(N\) bits. But that normalized two-fold amplitude has prefactor \(2^{-3N/2}\), not \(2^{-(2m+1)n/2}\). The exact relation is
\[
 \Phi_{\rm fold}
 =2^{(m-1)n/2}\,
   \Phi_{\rm two}\bigl(F,G\circ M^{-1}\bigr).
\]
The original numerator and its sign are preserved; a constant additive approximation to the normalized two-state output is not preserved.

For exact linear coefficient matching there is already a dimension-independent obstruction to improving the factor by ancillary coordinates. Suppose a separate linear encoding takes
\(\sum_x F(x)a_x\) and \(\sum_y G(y)b_y\) to vectors of norm at most one for all signs supplied independently at each individual layer, and the final overlap uses any fixed contraction \(U\). For these factorized phase functions, the monomials \(F(x)\) on the independent local sign tables are pairwise orthogonal, and similarly for \(G\). Averaging the squared norms gives \(\sum_x\|a_x\|^2,\sum_y\|b_y\|^2\le1\). The matrix of overlap coefficients therefore has nuclear norm at most one, since it is \(A^\dagger U B\) with both column matrices of Frobenius norm at most one. In order to match the original sum for all those phases it must contain the correctly normalized full-rank Walsh kernel as its coefficient matrix (again by character orthogonality). That kernel has nuclear norm \(2^{(m-1)n/2}\). This explains the loss even with nonorthogonal ancillary vectors. Below no linearity of the encoders is needed.

## 2. Constant-gap tests from explicit linear phase gates

Choose \(f_{2i-1}(x)=(-1)^{\lambda_i^{\mathsf T}x}\) and \(f_{2i}(y)=(-1)^{\mu_i^{\mathsf T}y}\). The \(\lambda,\mu\) are the concatenated explicit layer descriptions, not truth-table oracles. As \(M\) is invertible, summing over \(x\) forces \(y=M^{-1}\lambda\). Hence
\[
 \Phi_{2m}(\lambda,\mu)=a\,\chi(\lambda,\mu),
 \qquad
 a=2^{-n/2},\quad
 \chi=(-1)^{\mu^{\mathsf T} M^{-1}\lambda}.
\]
When \(n=1\), \(a=1/\sqrt2\) is independent of the number of layers. These are particularly simple circuits; any claimed robust folding must still account for their signs in physical units.

Consider any partition of the \(2m\) **layer descriptions** into two nonempty groups, and call their words \(u,v\) of lengths \(n_A,n_B\). The phase of \(\chi\) is a degree-two binary form in all descriptions. Absorb its within-group terms into known local signs; the remaining sign matrix is \(W(u,v)=(-1)^{u^{\mathsf T}Rv}\), up to those row and column signs. Here \(r=\operatorname{rank}_{\mathbb F_2}R\). With \(D_A=2^{n_A}\), \(D_B=2^{n_B}\), its \(2^r\) nonzero singular values are all \(\sqrt{D_AD_B/2^r}\). Indeed binary row and column basis changes reduce \(R\) to an \(r\)-coordinate inner product, and every resulting Walsh row and column is repeated equally often. Local signs do not change singular values.

For the odd/even partition \(r=mn\). For any single chronological cut \(r=n\): in the phase \(\sum_{j\le i}\mu_i^{\mathsf T}\lambda_j\), the crossed pairs are exactly all earlier odd descriptions with all later even descriptions, forming one all-ones block tensored with the \(n\)-coordinate identity. This distinction is useful: the norm obstruction below diagnoses the parity partition, not a chronological split that keeps a full intermediate quantum state.

## 3. Sharp signed-overlap and communication tradeoff

A separate overlap encoding can use arbitrary maps \(u\mapsto|\alpha_u\rangle\), \(v\mapsto|\gamma_v\rangle\) of norm at most one, any finite Hilbert dimensions, and an input-independent contraction \(U\); its output is \(T(u,v)=\langle\alpha_u|U|\gamma_v\rangle\). The maps need not be linear, efficient, or given by phase states. With them as columns,
\[
 \|T\|_*\le \|\alpha\|_{\rm F}\|U\gamma\|_{\rm F}
         \le\sqrt{D_AD_B}.
\]
Trace duality with the sign witness in §2 therefore gives
\[
 \left|\mathbb E_{u,v}\,\chi(u,v)\Re T(u,v)\right|\le 2^{-r/2}.
\]
The average is over independent uniform descriptions for the two groups. For a signed sum of such outputs with coefficients fixed independently of \(u,v\) and total absolute weight at most \(L\), multiply the bound by \(L\); shared classical randomness cannot increase the bound by convexity. In particular if the average absolute error in reproducing the true physical \(\Phi_{2m}\) is at most \(\epsilon\), one must have \(L\,2^{-r/2}\ge a-\epsilon\). With \(L=1\) and no interaction this rules out robust constant-error odd/even folding even on the explicit one-wire examples.

Allow now at most \(c\) bits of classical communication between the encoders before the final overlaps; after a fixed transcript they may use different known contractions or encoders, and choose transcript-dependent coefficients with an absolute sum at most \(L\). For fixed shared randomness, transcripts partition the input rectangle into at most \(2^c\) rectangles \(A_t\times B_t\). On each restriction the sign witness has spectral norm at most that of the whole \(W\), while the output matrix has nuclear norm at most \(L\sqrt{|A_t||B_t|}\). Cauchy--Schwarz gives
\[
 \sum_t\sqrt{|A_t||B_t|}\le\sqrt{2^cD_AD_B}.
\]
Thus the attainable signed score is at most \(L\min\{1,2^{(c-r)/2}\}\); the cap uses the pointwise bound \(L\). Averaging again handles shared randomness.

This tradeoff is sharp in this encoding model. In normal binary coordinates for \(R\), send \(c'=\min(c,r)\) of the first party's paired coordinates. The second party knows the sign on those coordinates. On the remaining \(r-c'\), the first party prepares its indexed unit basis vector, while the second prepares the normalized Walsh sign vector with the known prefix sign attached. The overlap is exactly \(2^{-(r-c')/2}\chi\); absorb any known local signs into the respective vectors. Scale it downward if necessary within the weight budget. The smallest achievable average absolute error, and also worst-case absolute error, in this model is therefore
\[
   \max\bigl(0,\ a-L\min\{1,2^{(c-r)/2}\}\bigr).
\]
The worst-case upper bound follows from the construction and the average lower bound was proved above. For exact two-state parity folding with \(c=0\) the necessary weight is \(\,2^{(mn-n)/2}\), precisely the factor that appeared in §1. For fixed \(n=1\) at any prescribed error bounded away from \(1/\sqrt2\), \(c+2\log_2 L\ge m-O(1)\).

An independent matrix-interface corollary does not assume unit vectors in the factorization: if a proposed bounded physical output table \(T\) across this cut has real or complex rank at most \(R_0\) and entries of magnitude at most one, then its Frobenius norm is at most \(\sqrt{D_AD_B}\), so its nuclear norm is at most \(\sqrt{R_0D_AD_B}\). The same sign witness implies
\[
 \mathbb E\,|\Phi_{2m}-\Re T|
      \ge a-\sqrt{R_0/2^r}.
\]
Thus small ordinary cut rank cannot replace the odd/even separated encoding either if the desired physical error is fixed and smaller than \(a\).

## 4. Consequence for the verified Fourier route

The previous [verified coordinate method](FactorVerifiedFourierCoordinates.md) and [rank-defect extension](FactorRankDeficientFourier.md) use an actual overlap of two normalized states and certify exactly how much of their physical mass is covered. Those guarantees cannot be lifted to arbitrary multi-fold Forrelation just by grouping odd and even phase descriptions and using one separately encoded overlap, even with arbitrary ancillary states. A successful reduction would need a jointly dependent coordinate construction, more cross-group information, or a different physical composition; merely reporting the sign of an exponentially small normalized overlap does not preserve the required additive accuracy. The obstruction makes no assertion against an algorithm that reads the full explicit circuit and uses both groups before evaluating the output. The one-wire test family itself is trivially simulable.

The exact normal-mode checker \(\texttt{python3 verify_factor_parity_fold_normalization.py}\) uses integer gate propagation on 20,548 explicit linear-phase circuits and checks 40 arbitrary phase table splittings before normalization. It also checks the Walsh row Gram, parity versus chronological ranks, and the attaining coordinate split on finite instances. [Aaronson and Ambainis](https://arxiv.org/abs/1411.5729) give the BQP-complete explicit multi-fold target. Nuclear and factorization norms are standard tools for cut-specific bounds (see [Linial and Shraibman](https://doi.org/10.1002/rsa.20232)); the application here is the normalization diagnostic for this proposed route, not a new general communication lower-bound technique or an unrelativized class separation.
