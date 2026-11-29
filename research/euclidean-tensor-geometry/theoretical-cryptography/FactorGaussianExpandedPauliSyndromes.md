# Expanding Gaussian covariance and arbitrary commuting Pauli readout

This extends the [occupation-affine result](FactorGaussianCovarianceExpansion.md) beyond diagonal qubit measurements. The state may be pure or mixed, and the specified syndrome may contain arbitrarily many nonlocal Pauli checks whose restrictions to some blocks do not commute. The algorithm gives pointwise additive probabilities, not dense sampling or relative precision.

**Theorem.** Give an exact fermionic Gaussian covariance \(\Gamma\) on \(n\) modes over a fixed represented number field and any commuting Pauli syndrome on the same \(n\) physical qubits. There is a deterministic additive fully polynomial scheme for its point probabilities under either of the following certified hypotheses, with constant \(\lambda>0\):
1. The weighted covariance graph on the **individual \(2n\) Majorana indices**, with weight \(w_{ij}=\Gamma_{ij}^2\), has Laplacian spectral gap at least \(\lambda\), or has Dirichlet spectral gap at least \(\lambda\) after including local covariance deficits described below.
2. \(\Gamma\) is exactly block diagonal in a supplied partition into even-sized sets of Majorana indices, and the covariance graph induced in each block has spectral gap at least \(\lambda\).

The blocks need not coincide with consecutive modes or pairs of original Majorana indices. The scheme may produce a sparse simultaneous approximation to every syndrome point. No bound on the physical Schmidt rank or the number of generators is assumed. It is not a simulation of arbitrary non-Gaussian quantum circuits or a resolution of \(P\) versus \(BQP\).

## 1. Fourier masks for a general Pauli syndrome

Write the given independent Hermitian commuting Pauli generators as \(P_1,\ldots,P_r\), with each eigenvalue recorded as \((-1)^{b_i}\). Dependent generators can be removed and their known signed relations restored. For \(u\in\mathbb F_2^r\) put \(P(u)=\prod_i P_i^{u_i}\). This is an actual group homomorphism; do not drop its Pauli phases. By the Jordan–Wigner change of generators there is an injective binary matrix of Majorana masks \(m(u)\in\mathbb F_2^{2n}\), such that \(P(u)\) is its ordered Majorana monomial times a phase in \(\{1,-1,i,-i\}\). Both the mask and the phase are polynomial-time computable by a Pauli tableau or ordered monomial multiplication.

The exact probability of one syndrome is
\[
 p(b)=2^{-r}\sum_u(-1)^{b\cdot u}\langle P(u)\rangle.
\]
The expectation of an odd Majorana mask is zero, and for an even mask it is its signed covariance Pfaffian by Wick's rule. In particular for \(S=\operatorname{supp}m(u)\) its magnitude satisfies
\[
 |\langle P(u)\rangle|\le
 \exp\!\left(-\tfrac14\Big(\sum_{i\in S,j\notin S}\Gamma_{ij}^2
                       +\sum_{i\in S}d_i\Big)\right),
 \qquad d_i=(I+\Gamma^2)_{ii}\ge0.                                  \tag{1}
\]
This is the same trace identity as in the [mode-covariance result](FactorGaussianCovarianceExpansion.md), now on arbitrary subsets of individual Majoranas. For even \(S\) the absolute Pfaffian is the product of the singular paired skew parameters \(\lambda_j\le1\), and \(\log\lambda_j\le-(1-\lambda_j^2)/2\); the trace of \(I+\Gamma_{S,S}^2\) is the parenthesized energy. Odd masks satisfy the bound trivially.

For a single connected graph with its usual spectral certificate, (1) bounds the Fourier summands by \(e^{-(\lambda/8)\min(|S|,2n-|S|)}\). For the Dirichlet test require \(L_w+\operatorname{diag} d\succeq\lambda I\), and the bound is \(e^{-(\lambda/4)|S|}\). An information set of the rank-\(r\) mask subspace makes \(r\) of its uniform coordinates independent fair bits. Taking absolute values and averaging therefore gives respectively
\[
       p(b)\le 2\big((1+e^{-\lambda/8})/2\big)^r,\qquad
       p(b)\le \big((1+e^{-\lambda/4})/2\big)^r .
\]
Use the same rational cutoff as before (one can take \(0<\lambda\le1\)), and either output all zero within the tolerance or enumerate the \(2^r\) exact phased Pfaffians and use a Walsh inversion. This proves the first case, in deterministic polynomial bit time in \(1/\epsilon\) for fixed \(\lambda\). It includes, for example, the exponentially entangled Sylvester-Hadamard covariance of the previous note: on individual Majoranas the graph is complete bipartite with weights \(1/n\), whose spectral gap is one.

## 2. The blockwise constant mask subspace

Now assume a partition \(I_1,\ldots,I_s\) as in the second case. Let
\[
           K=\{u:\;m(u)\text{ is constant within each }I_j\},
           \qquad R=r-\dim K .
\]
This codimension is the rank of the within-block differences of mask columns. As in [the previous contrast bound](FactorGaussianCovarianceExpansion.md), choose a vertex-disjoint matching of subset pairs within the blocks whose mask column differences are linearly independent, greedily maximal. Its size is at least \(R/2\): modulo the span of those differences, paired vertices have identical labels and unmatched vertices in any one block have a common label. The component minority sizes dominate the number of mismatched pairs, with each induced graph giving energy at least \(\lambda/2\) times its minority size. The selected mismatches are independent fair bits. Thus (1) and absolute Fourier averaging yield
\[
                         p(b)\le \big((1+e^{-\lambda/8})/2\big)^{R/2}.
\]
This bound itself does **not** use exact block diagonality. For the algorithm one can use the rational version on the actual integer matching size; if it is not small enough to output zero, \(R=O(\lambda^{-1}\log(1/\epsilon))\).

Choose a binary complementary basis to \(K\) and enumerate its \(2^R\) representatives \(w\); \(u=w+z\) with \(z\in K\). There can be a very large number of \(z\)'s, so do not enumerate them. For each block define its full parity monomial \(\Pi_j\), choosing any Hermitian unit normalization of the product of all its Majoranas. These operators commute. For \(z\in K\) there is a linear binary label \(a_j(z)\), one bit per block, recording whether that whole block is selected. There is also a known linear sign \(\eta(z)\) such that
\[
                 P(z)=(-1)^{\eta(z)}\prod_j\Pi_j^{a_j(z)} .
\]
Indeed the two sides agree at the level of labels and both products define group homomorphisms, so the difference is a sign character. Compute it on a basis of \(K\).

For a fixed \(w\), if its local mask in some block has odd size, every \(w+z\) retains that locally odd size modulo two (each block is even). For block-diagonal \(\Gamma\) all these expectations are zero: in a Wick pairing, any locally odd block must have a crossing pair of covariance zero. Discard this \(w\).

For the remaining \(w\), write
\[
                    P(w)=\sigma_w\prod_j Q_{w,j},
             \qquad \sigma_w=\pm1,
\]
with \(Q_{w,j}\) the canonical Hermitian even monomial of its local mask in \(I_j\). Choose and compute the sign with ordered Majorana multiplication, including when the \(I_j\)'s interleave. Each \(Q_{w,j}\) commutes with \(\Pi_j\), and factors on different blocks commute. This statement only concerns the current \(w\); the restrictions of two different complement representatives need not commute locally.

## 3. Removing the large commuting center by positive probabilities

For this one \(w\), the two commuting observables \((\Pi_j,Q_{w,j})\) have a positive joint law of eigenvalues \((-1)^{x_j},(-1)^{y_j}\), with the four exact probabilities
\[
  \frac{1+(-1)^{x_j}\langle\Pi_j\rangle
           +(-1)^{y_j}\langle Q_{w,j}\rangle
           +(-1)^{x_j+y_j}\langle\Pi_jQ_{w,j}\rangle}{4}.
\]
They are evaluated by local phased Pfaffians, including zeros or dependency when two observables coincide. The laws across the blocks are independent: expand the joint projectors into even local monomials and use Wick's rule in block order. All cross-block pairings vanish and the surviving even-block expectations factor, regardless of the original interleaving.

Use \(P(w+z)=P(w)P(z)\). Averaging the Fourier terms over \(z\in K\) imposes only the following affine test of the independent block parities \(x=(x_j)\):
\[
             \sum_j a_j(z)x_j=b\cdot z+\eta(z)
                        \quad\text{for a basis of }K.
\]
Call its event \(E_b(x)\). Thus the contribution of the whole \(w\) coset, including normalization, is
\[
               2^{-R}(-1)^{b\cdot w}\sigma_w
                     \mathbb E\!\left[(-1)^{\sum_j y_j}\mathbf1_{E_b(x)}\right].
\]
This identity follows from exact character orthogonality on the center coordinates, not from approximating individual phases. Compute the last expectation to additive \(\epsilon\) as a difference of two probabilities for an affine output on independent **four-outcome** block variables, keeping one extra parity bit for \(\sum_jy_j\). Use the scalar positive convolution pruning of [the tree readout note](FactorPositiveTreeAffineReadout.md), with sufficiently small additive tolerance per probability. The weighted sum over \(w\)'s costs at most \(\epsilon\) in total since the absolute weights are \(2^{-R}\). At no step is the exponentially large center enumerated.

For all labels simultaneously, the trimmed dictionaries are on the \(K\)-syndrome coordinates and the extra parity bit. The union of their supports over \(w\) is polynomial-size. The complementary syndrome has only \(R\) bits, so one can enumerate its possible labels for those dictionary entries and compute the signed average. Outside this explicit list, estimates are zero. Clipping to \([0,1]\) retains the pointwise absolute error guarantee. The proof needs block diagonal covariance and fixed \(\lambda\) for the complete second scheme; if there are cross-covariances the high-\(R\) bound can still be used, but the low-\(R\) independence inference is not justified.

The exact problem is not thereby solved: the product probabilities \(9/25,16/25\) from the [tree readout note](FactorPositiveTreeAffineReadout.md) are one-mode mixed Gaussian states, each having a two-vertex Majorana covariance graph of constant spectral gap \(2(7/25)^2\). Its affine exact \(\#P\)-hardness therefore falls inside the second certified family. This only concerns exact precision.

The finite companion check represents true ordered Majorana phases, computes exact Gaussian block-Pfaffian Fourier sums and compares them against the factored center formula. It passes 45 commuting groups, 568 exact probabilities, 35 nontrivial centers, 202 locally odd zero cosets, and 43 retained negative phases, including interleaved blocks. The pruning algorithm itself uses the preceding proven scalar cutoff rather than enumerating the independent block configurations, which the small regression does for verification.

For prior Gaussian moment identities see [Bravyi](https://arxiv.org/abs/quant-ph/0404180); compare [Extending Simulability of Cliffords and Matchgates](https://arxiv.org/abs/2410.10068) for efficiently evaluable Pauli *expectations*. The present deterministic sum can include high-rank joint syndromes, via the covariance expansion cutoff and the exact treatment of an arbitrarily large block-parity center.
