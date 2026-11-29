# Optimal local Fourier normalization and phase-aware product–stabilizer overlaps

Let \(|\psi\rangle\) be a normalized \(m\)-qubit stabilizer state with a **specified global phase**, and let \(|a\rangle=\bigotimes_i |a_i\rangle\) be an arbitrary normalized complex product state. The data can be given by a phase-aware stabilizer preparation (or exact affine/quadratic form) and efficiently approximable one-qubit amplitudes.

**The full complex inner product \(\langle a|\psi\rangle\) has a uniform deterministic additive FPTAS:** bit time is polynomial in the input size and \(1/\varepsilon\). This estimates the signed/complex amplitude, not only its squared modulus. With only signed stabilizer generators a global phase is not defined; one must specify it or choose an explicit canonical convention.

There is also a polynomially recognizable **local-polarization normalization certificate** for scaled overlaps \(\gamma\langle a|\psi\rangle\), allowing an exponentially large supplied \(\gamma\). For arbitrary one-qubit weights it finds a gauge within any desired multiplicative factor \(1+\eta\) of the optimum over local Clifford full-support gauges. For the real nonnegative rational-tangent magnitude pairs of [Pauli path sums](FactorPathMassDefect.md), it finds the optimum exactly. Under a fixed bound on this normalization the scaled amplitude has a deterministic polynomial-time algorithm at fixed additive error. It can strictly improve the information-set angle criterion even with no balanced tangents.

This proves neither arbitrary scaled product-to-product Clifford simulation nor \(\mathsf P=\mathsf{BQP}\). The product-to-product overlap of a Clifford through its normalized Choi state carries an extra \(2^{n/2}\), so the unscaled FPTAS does not suffice there.

## 1. Stabilizer support, transversal bases, and phases

Write an unsigned stabilizer generator matrix \((X\mid Z)\) with \(m\) rows and \(m\) sites. Its row space has dimension \(m\) and is symplectically isotropic:
\[
                       XZ^T+ZX^T=0 .
\]
In the computational basis the support is one affine subspace of dimension \(\operatorname{rank}X\), and amplitudes have uniform modulus on it. We use the [binary affine/quadratic normal form of Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). The existence of a local Clifford graph-state gauge is also classical, see [Van den Nest–Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0308151). We give the particular column-basis argument needed for optimization.

Let \(I\) be any coordinate basis of the columns of \(X\), and \(J\) its complement. Then the \(m\) columns \(X_I,Z_J\) are independent. To see this, apply row operations to make \(X\) have top block \([I_k\ U]\) and zero bottom block, using \(k=|I|\) and ordering \(I,J\). Isotropy gives \((Z_I)_{\rm bottom}=(Z_J)_{\rm bottom}U^T\) by comparing top rows with bottom rows. If \((Z_J)_{\rm bottom}\) had deficient row rank, a nonzero combination of bottom generator rows would vanish in both \(X\) and \(Z\), contradicting full row rank. Thus this square bottom block is invertible. In particular, Hadamards on \(J\) make the transformed \(X\) full rank. This procedure works after any other local Hadamards as well.

More generally any local Clifford gauge gives at site \(i\) a new \(X\)-column chosen from \(x_i,z_i,x_i+z_i\), corresponding to measuring the old \(Z,X,Y\) basis, respectively. A choice of one such column per site has full support precisely when all \(m\) chosen columns are linearly independent. The sign of the measured Pauli only swaps the two local magnitudes and does not affect their sum. Such a full-support choice always exists by the preceding argument.

We track phase as follows. Transform the signed stabilizer generators along with the state. In a full-support gauge, solve for the stabilizers with one-hot \(X\) masks. Write them as \(g_i=i^{a_i}X_i Z^{v_i}\) in the stated order, with \(a_i\bmod4\). Applying \(g_i\) for the bits of a word, in coordinate order, gives the modulus-four quadratic phase relative to the all-zero coefficient:
\[
                Q(s)=\sum_i a_i s_i+
                                 2\sum_{j<i}(v_i)_j s_i s_j .
\tag{1}
\]
The all-zero coefficient after the local transformation is a particular signed quadratic Gauss sum from the original affine/quadratic state. Each local all-zero output row of a one-site Clifford is either supported at one bit or has equal magnitudes with fourth-root relative phases. So in that sum one only restricts some original affine coordinates, adds linear fourth-root terms, and multiplies by known powers of \(2^{-1/2}\) and phases. Exact Gaussian elimination of a binary quadratic phase evaluates this sum in polynomial bit time; it is nonzero in the full-support gauge. Its known modulus is \(2^{-m/2}\). Starting from a Clifford preparation with a recorded phase rather than an affine/quadratic description, one can obtain the latter and a reference coefficient by standard phase-aware stabilizer amplitude algorithms. No unsigned tableau alone is used to infer the absolute phase.

## 2. The exact optimal local gauge cost

Transform the product state by the same local Cliffords. Let \(b_i(0),b_i(1)\) denote the resulting **bra** amplitudes on site \(i\), and write \(s_i=|b_i(0)|+|b_i(1)|\). With full support the overlap becomes
\[
\begin{aligned}
 \gamma\langle a|\psi\rangle
       &=\gamma\vartheta\, C\,
                     \mathbb E\left[i^{Q(Y)}\prod_i u_i(Y_i)\right],\\
 C&=2^{-m/2}\prod_i s_i,\quad
 \Pr(Y_i=b)=|b_i(b)|/s_i,\quad
 u_i(b)=b_i(b)/|b_i(b)| .
\end{aligned}
\tag{2}
\]
Here the \(Y_i\)'s are independent, \(|\vartheta|=1\) from the stabilizer phase reference, and the zero-amplitude local phase can be set to one. Up to \(|\gamma|\), the cost factor \(C=\prod_i(s_i/\sqrt2)\) is the product of per-site costs. For an old-basis Pauli \(P\) write \(r_i(P)=\langle a_i|P|a_i\rangle\). The cost of its oriented transverse column is
\[
        c_i(P)=\frac{\sqrt{1+r_i(P)}+\sqrt{1-r_i(P)}}2,
                \qquad
        c_i(P)^2=\frac{1+\sqrt{1-r_i(P)^2}}2 .
\tag{3}
\]
Thus minimizing \(C\) over all local Clifford full-support gauges is a weighted **linear-matroid/partition-matroid intersection**. On the ground set of up to three labeled candidate columns per site, take a common independent set of size \(m\), with weight \(\log c_i(P)^2\). The linear independence oracle is Gaussian elimination, and the partition oracle allows at most one element per site. Use the classical [weighted matroid intersection algorithm](https://www.zib.de/userpage/groetschel/pubnew/paper/groetschellovaszschrijver1988.pdf). Rank is \(m\), and feasible sets exist. This optimizes **exactly the stated gauge family**, not arbitrary local unitaries or the true overlap.

For arbitrary efficiently approximable complex product amplitudes, each \(c_i^2\) lies in \([1/2,1]\). Approximate its logarithm accurately enough that the accumulated weight error over \(m\) sites is at most \(\log(1+\eta)\). Solving weighted intersection with the rational approximations yields a \(1+\eta\) approximation to the minimal product \(C\); bit precision is polynomial in the input size and \(\log(1/\eta)\). Exact optimization is not claimed for general algebraic magnitudes.

For Pauli path magnitudes \(a_i=(1,d_i)/\sqrt{1+d_i^2}\) with \(d_i=|t_i|\) rational and nonnegative, the three squared costs are
\[
    c_i(Z)^2=\frac{(1+d_i)^2}{2(1+d_i^2)},\quad
    c_i(X)^2=\frac{\max(1,d_i^2)}{1+d_i^2},\quad
    c_i(Y)^2=1 .
\tag{4}
\]
The \(Y\)-column \(x_i+z_i\) never strictly improves an optimum: if it is part of an independent transversal, at least one of \(x_i,z_i\) is outside the span of the other selected columns, and both replacement costs are at most one. Repeated replacements leave only \(X,Z\) axes, implemented by local Hadamards. For the rational squared costs in (4), every product of one from each site has numerator and denominator of at most polynomial bit length. Distinct products therefore have separation \(2^{-\operatorname{poly}(N)}\), and distinct log weights of full bases have at least that separation, since all products are at most one. Compute individual logs to more than this many bits so the sum error cannot invert any strict comparison of basis products. Weighted intersection with these fixed dyadic weights finds the **exactly** optimal product. Computing the logs on \([1/2,1]\) to these bits is ordinary deterministic polynomial-time real arithmetic, e.g. by the convergent series in \((x-1)/(x+1)\).

For real weights the same optimum is attained if one additionally allows a **partial-support** local-Hadamard gauge followed by elimination on any information basis of its support. Indeed for a partial gauge of rank \(k\), let \(I\) be such a basis; its selector estimate's normalization is \(2^{-k/2}\prod_{i\in I}\|b_i\|_1\prod_{j\notin I}\|b_j\|_\infty\). The outside max-norm factors are the one-bit Walsh \(\ell_1\) norms \((|b_j(0)+b_j(1)|+|b_j(0)-b_j(1)|)/2\), exact for real \(b_j\). Each outside Walsh coefficient can be sampled independently after this normalization, introducing just a new sign-linear-times-linear term in the phase. Alternatively apply a further Hadamard to every outside site, giving full support by the column argument above. It replaces its local \(\ell_1\) norm by \(\sqrt2\|b_j\|_\infty\) and multiplies the stabilizer normalization by \(2^{-(m-k)/2}\), exactly preserving the certificate. Conversely full-support gauges are a special case. The statement about partial-support factorization is for real amplitudes; the full-support three-axis optimization (3) works for complex amplitudes.

For the [Pauli path tensor](FactorPathMassDefect.md) with support dimension \(k\) in the original selector coordinates, use \(\gamma=2^{k/2}\) in (2). For example, on each of many isolated doubled edges use the Pauli sequence \(X_1X_2,Y_1X_2\) with equal magnitude \(d=3/4\) and the zero return. Its normalized selector tensor is \((|00\rangle+i|11\rangle)/\sqrt2\), whose \(Z\)-columns are independent. The old information-set max-norm certificate has factor \(28/25>1\) per pair, whereas applying Hadamards to both sites gives \(16\sqrt2/25<1\) per pair on the physical amplitude scale. Thus the gain can be exponential in the number of pairs even with no exactly balanced tangent. This example only separates the certificates; the earlier degree-two simulator also covers these circuits.

## 3. Approximate local coefficients without losing the complex amplitude

The [weighted Schur estimator](FactorWeightedSchurDichotomy.md) still holds for its quadratic sign part with arbitrary explicit Gaussian-rational **local multipliers of modulus at most one**. Its large-rank proof uses only that modulus bound on the within-side/local factors before Cauchy–Schwarz. In the small-rank case the ordered dynamic program still multiplies by a number of modulus at most one in each local transition, so both norm contractions hold, and the residual tree/support tail only uses that the background has modulus at most one. Exact arithmetic with rational coefficients remains polynomial in bit length. This is a direct scope check, not another rank theorem.

For (2) one need not accurately extract a phase of a very tiny complex number. Approximate the two normalized complex coefficients \(w_i(b)=b_i(b)/s_i\) by Gaussian rationals \(a_i'(b)\). Choose rational upper bounds \(M_i(b)\ge|a_i'(b)|\) within the same small tolerance of the respective moduli, using rational square-root arithmetic. Let \(S_i=M_i(0)+M_i(1)\) and use rational probabilities \(P_i(b)=M_i(b)/S_i\) and multipliers \(u'_i(b)=a_i'(b)/M_i(b)\). If \(M_i(b)=0\), choose an arbitrary multiplier for that zero-probability event. The resulting local complex vector \(P_i(b)u_i'(b)=a_i'(b)/S_i\) approximates \(w_i\) in \(\ell_1\) by a constant times the local numerical tolerance and has \(\ell_1\) norm at most one. By telescoping products the expectation difference is at most the sum of the local errors. The estimated probabilities themselves approximate the original magnitudes \( |w_i(b)|\) to that tolerance as well. One can therefore use exact rational internal probabilities and multipliers to the required total tolerance without any division by an exponentially small **global** overlap. Ordinary square roots and product rounding similarly handle the positive common prefactor in (2). For exponentially scaled instances we assume the supplied \(\gamma\) has magnitude at most \(2^{\operatorname{poly}(N)}\) and is approximable to polynomially many bits.

If the optimal normalized cost \(|\gamma|C\) is bounded by a fixed constant, the weighted Schur algorithm at fixed internal error now yields the claimed deterministic polynomial-time estimate at fixed requested error. A gauge within a fixed factor of the optimum suffices. A polynomial rather than constant bound on the scale is not silently treated as giving the same fixed-error exponent. The next section addresses the unscaled case more strongly.

## 4. FPTAS for every normalized product–stabilizer overlap

Choose **any** full-support gauge; optimization is unnecessary here. Let \(p_i=\Pr(Y_i=1)\), \(\beta_i=1-2p_i\). Since \(\sum_b|b_i(b)|^2=1\), its local \(\ell_1\) factor satisfies
\[
                     s_i/\sqrt2=(1+\beta_i^2)^{-1/2}.
\tag{5}
\]
Approximate the \(p_i\)'s by the rational internal probabilities \(P_i\) above to within \(1/30\) (and more precisely as needed for expectation error). Call a site bad when either of its two **internal** probabilities is below \(1/6\). Then the true smaller probability is below \(1/5\), so \(|\beta_i|\ge1/2\), and (5) bounds the site's factor by \(2/\sqrt5\). Every other factor is at most one. For \(\ell=\lceil\log_2(16/\varepsilon)\rceil\), at least \(8\ell\) bad sites therefore certify \(C\le2^{-\ell}\) and the original normalized amplitude is small. This count is a stable decision using the internal rounded probabilities, not a comparison of nearly equal exact-real magnitudes. If there are fewer, enumerate their assignments exactly under the internal product law. This costs a polynomial in \(1/\varepsilon\). Remaining probabilities in each branch are bounded below by \(1/6\).

Here is the FPTAS on those remaining sites, including the arbitrary local multipliers. Let \(B\) be the binary pair-interaction matrix on them. Greedily grow an invertible rectangular Schur minor with disjoint row and column sites, choosing a nonzero off-diagonal Schur entry on two unused sites whenever it exists. End with size \(r\). Use a fixed cut putting every pivot row on the left and every pivot column on the right. The box Cauchy bound of the weighted Schur proof gives the fourth power of the modulus bounded by the bilinear character on independent pair-differences on these two sides. Each difference bit \(Y_i+Y_i'\) includes a fair-line mixture flag of probability \(4P_i(0)P_i(1)\ge1/2\), independently by site. In the selected minor first keep flagged rows, then choose a column basis for those rows without seeing the column flags. Retained independent columns from this basis give rank, with each flag probability at least \(1/2\). As before the conditional absolute bilinear mean is at most \(2^{-\mathrm{rank}}\), so averaging flags gives a bound at most \((7/8)^r\) on the fourth power. Fixed offsets and unit-bounded local phases do not alter this bound. If \(r\ge32\ell\), it is enough to return zero at the claimed inner accuracy. Otherwise maximality means the remaining cross interactions agree off the diagonal with the rank-\(r\) Schur completion \(L=UV\). Condition on the \(2r\) pivot bits; the ordered prefix \(U\)-sum determines all remaining pair signs, so the exact rational \(2^r\)-state dynamic program gives the inner expectation. Taking the weighted average of conditioned branches does not amplify error. This estimates the normalized expectation to additive \(2^{-\ell}\) in \(\operatorname{poly}(N,1/\varepsilon)\) bit time, with rigorous outer approximation errors from (2)–(5).

This distinction is important: the probability of a product measurement on a stabilizer state was already a stabilizer-projector special case of [the deterministic polybox](FactorDeterministicAdaptiveCliffordPolybox.md). It did not reveal a signed overlap. Here we use the full phase reference and independent local L1 normalization, with automatic control of high bias at the **normalized** stabilizer scale. Any externally supplied factor \(|\gamma|=\operatorname{poly}(N)\) may be absorbed by increasing inverse precision polynomially. An exponentially large \(\gamma\) does not have that property.

## 5. Comparison with graph-state partition functions

The mapping of Ising partition functions to a product–graph-state overlap is prior work; see [Van den Nest–Dür–Briegel](https://doi.org/10.1103/PhysRevLett.98.117207). Equation (9) of [Matsuo–Fujii–Imoto](https://arxiv.org/abs/1405.2749) uses normalized product and graph states, with scale \(\Delta_0\). For that representation the normalized overlap algorithm gives deterministic error \(\varepsilon\Delta_0\) in polynomial time when the local normalized data and scale are given to the requisite bit precision. This comparison is only at their **initial overlap scale**. Their MBQC reduction changes the scale to \(\Delta=\Delta_0\,2^{-(|\widetilde V|-n)/2}\) in their unitary setting (Equations (18)–(19)); that improvement can be exponential and is not supplied by our algorithm. Neither a relative-error Ising approximation nor a solution of their BQP-complete smaller-scale problem follows.

Run [verify_factor_optimal_selector_polarization.py](verify_factor_optimal_selector_polarization.py) in ordinary Python for finite exact transversal, phase-reference, normalization, and sign-aware overlap checks.
