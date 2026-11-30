# Gaussian elimination for physical relative-Clifford phase moments

**Result.** In the hybrid [Clifford and diagonal phase frame simulator](FactorPairedCliffordPhaseFrames.md), polynomial work need not be governed by the adjacent Clifford's incompatible-direction count \(h\). For cubic frames the paired Hadamard coordinates have an exact quadratic Gauss elimination. The remaining parameter is the dimension of the **actual supported displacements** after this elimination and, optionally, after clipping to the old block support. Affine cells of arbitrary rank are handled at the true physical scale by a weighted mass screen and small-rank character expansion. A separate matrix-norm screen sometimes discards an entire high-dimensional displacement family. There is no universal guarantee that either screen or a small parameter occurs.

The affine/quadratic Clifford normal form is the usual [Dehaene–De Moor form](https://arxiv.org/abs/quant-ph/0304125); Fourier support and magnitude for a Boolean quadratic are standard Gaussian elimination. The result here tracks the *joint* affine solution space, support clipping and affine-cell approximation within the actual local observable. It does not estimate an isolated Boolean mean to a tolerable error and then exponentially rescale it.

## 1. Eliminate all paired basis variables exactly

Retain the previous notation: the relative Clifford \(V\) has column fibers \(Bx+d+Ts\), \(s\in\mathbb F_2^h\), with relative phase \(i^{P(x,s)}\). For \(u\in L=\ker(B\bmod\operatorname{im}T)\), let \(B u=T\eta(u)\). Before adding external Pauli factors, its physical sandwiched moment uses
\[
 \langle x+u|V^\dagger D_q V|x\rangle
 =2^{-h}\sum_s i^{P(x,s)-P(x+u,s+\eta(u))}
              (-1)^{q(Bx+d+Ts)} .
\]
No other \(u\) can appear. Here \(q\) is quadratic, as it is for the derivative of a cubic frame phase.

The mod-four phase difference is constant modulo two, with a sign-linear dependence on \(x,s\). More precisely, write it as \(c(u)+2\ell(x,s;u)\) modulo four, with \(c(u)\) obtained by setting \(x=s=0\); the coefficients of the linear form \(\ell\) in \((x,s)\) are linear in the translation \((u,\eta(u))\). This follows termwise for a mod-four polynomial with even cross coefficients: an odd or even linear term contributes a constant and twice a linear term under Boolean translation, and an even cross term loses its quadratic part. Thus the inner sum is a fixed Boolean quadratic \(q_T(s)\) plus a linear term in \(s\) whose coefficients are affine in \((x,u)\), and an \(s\)-independent sign. The polar matrix of \(q_T\) is \(T^\top M T\), where \(M\) is the polar matrix of \(q\). Put \(r=\operatorname{rank}(T^\top M T)\), an even integer. 

Choose a symplectic pair basis and a radical basis of this polar form by binary elimination. Each pair's normalized Gauss sum has magnitude \(1/2\) and sign \((-1)^{\alpha(x,u)\beta(x,u)}\), with affine coefficient functions \(\alpha,\beta\). Each radical coordinate instead imposes one affine equation that its total linear coefficient vanish. Thus the actual matrix element for the entire paired sum is
\[
 \langle x+u|V^\dagger D_q V|x\rangle
  = 1_{\mathcal E}(x,u)\, 2^{-r/2}\,i^{c(u)}\,(-1)^{Q_u(x)},
\]
with \(\mathcal E\) one affine subspace of the joint \((x,u)\) domain, \(u\in L\); for each fixed \(u\), \(Q_u\) is an explicitly computable Boolean quadratic in \(x\). For example if a pair has phase \(ab+\alpha a+\beta b\), its unnormalized sum is \(2(-1)^{\alpha\beta}\); a radical bit gives zero or two. No sum over \(2^h\) variables is needed, and the global scalar of \(V\) still cancels. In particular the formula is valid and efficiently constructed even when \(h=N\).

All affine equations and sign polynomials can be obtained by writing the degree-two expressions under the stated affine substitutions, or by exact first/second coefficient extraction for their known degrees. When old cubic frame phases and external Paulis are restored, they translate and affinely relabel \(\mathcal E\); matrix magnitudes \(2^{-r/2}\) are unchanged. At each fixed displacement their contributions add only quadratic or linear signs, exactly as in the paired formula. The old affine computational permutation conjugates a fixed shift to a fixed shift. This includes arbitrary phases of the local Pauli factors.

## 2. Count real displacements and their constraints, not raw paths

Let \(S=V^\dagger D_qV\) for the moment before those sign/shift changes. Its projection of \(\mathcal E\) onto \(x\) is surjective since \(S\) is unitary. Every column has exactly \(2^r\) nonzero entries because each has squared magnitude \(2^{-r}\); therefore \(\mathcal E\) has dimension \(N+r\). Let \(k\) be the affine dimension of its projection onto \(u\); necessarily \(r\leq k\leq h\). For each feasible \(u\) the affine guard on \(x\) has codimension \(k-r\), by the fiber dimension. Compute this whole projection first, and only enumerate its \(2^k\) feasible displacements if useful. One may take a Fourier average over the \(k-r\) guard equations, with total absolute character weight one per displacement.

There is a tableau interpretation confirming what \(k\) measures. With \(Z\) the diagonal \(Z\)-type Pauli label subspace, the annihilator of the direction space of the displacement projection is exactly
\(\ker[(S_{\rm symp}-I)|_{Z}]\).
Indeed a Pauli \(Z(w)\) must be fixed in label under conjugation by \(S\) precisely when \(w\cdot(x+y)\) is constant on the nonzero entries \(S_{y,x}\); its sign is that constant. For \(S=V^\dagger D_q V\), \((S_{\rm symp}-I)|_{Z}\) has rank \(\operatorname{rank}(M X_V)\), where \(X_V\) maps an initial \(Z\) label under \(V\) to its \(X\)-part. This follows because conjugating by \(V\) is invertible and \(D_q\) adds \(M\) of the \(X\)-part to the \(Z\)-part. Hence
\[
 k=\operatorname{rank}(M X_V).
\]
For example a large incompatible subspace with the quadratic phase supported mainly in unaffected directions can have \(k\ll h\); neither the overall rank of \(q\) nor the Hadamard count is the relevant cost.

## 3. Clip to the actual product support and screen in operator norm

For an old product \(w=\bigotimes_i w_i\), let \(A_0\) be the product of affine spans of its local computational supports, an affine subspace containing the support. After restoring all Pauli and affine changes, intersect \(\mathcal E\) with \(x\in A_0\), \(x+u\in A_0\). It stays affine and is computed by elimination. If empty return zero. Let \(k_0\) be the dimension of its displacement projection; only \(2^{k_0}\) shifts are possible on the supported product, even if the original \(k\) was large. For each feasible \(u\) the weights \(\overline w_i(x_i+u_i)w_i(x_i)\) may in fact have smaller, nonaffine support, which can also be clipped before evaluating the guard. Input bit accuracy is maintained by storing the actual approximate block vectors rationally; the clipping is to *those* supported vectors, not to an unverified support of the true target.

There is another inexpensive screen that does not enumerate shifts. Find the dimensions \(r_{\rm col}\) and \(r_{\rm row}\) of the clipped affine support's fibers over \(x\) and \(y=x+u\), respectively, using either coordinate view. All nonempty columns and rows have at most \(2^{r_{\rm col}}\) and \(2^{r_{\rm row}}\) entries, each absolute value \(2^{-r/2}\). By the Schur row/column sum bound the restricted matrix operator norm is at most
\[
 \min\{1,\ 2^{(r_{\rm col}+r_{\rm row}-r)/2}\}.
\]
Indeed the squared \(\ell_2\) norm is bounded by the product of the maximal absolute row and column sums. Use this as a physical absolute error certificate for discarding a term whenever it is small. For instance with a full-rank quadratic on an even number \(N\) of coordinates and \(V=H^{\otimes N}\), take \(N-m\) input wires fixed to a basis vector and leave \(m\) arbitrary. Here \(h=k=r=N\), but \(r_{\rm col}=r_{\rm row}=m\), giving error at most \(2^{m-N/2}\) with no displacement enumeration. The known [stabilizer code sandwich calculus](FactorCodeSandwichedMaps.md) may also give sharper operator bounds; the row/column estimate above alone suffices for this certificate.

## 4. Evaluate affine guards on floored weights without needing a low guard rank promise

For a single retained displacement the remaining sum is
\[
 \sum_x 1_{A x=b}(-1)^{q'(x)}\prod_i \nu_i(x_i),\qquad
 \nu_i(x_i)=\overline{w_i(x_i+u_i)}w_i(x_i).
\]
Each block absolute total is at most one. Suppose normalized nonzero absolute weights have fixed lower bound \(\lambda>0\), as in the [cubic frame rank estimator](FactorCubicFrameRounding.md). Write coordinates in the product of affine spans of the actual \(\nu_i\) supports, choosing a support anchor and basis directions from its differences. Let \(R\) be the guard rank on these coordinates and \(b_0\) the largest local affine span dimension. Use \(R/b_0\) independent guard columns from distinct blocks, by taking independent columns then keeping at most one per block. In each selected block the normalized law contains a \(2\lambda\) mixture of the uniform anchor/one-direction pair. Condition on the other draws and the activated pairs. Their independent fair bits produce a uniform affine space of dimension equal to the number activated in the guard's syndrome. Its probability of landing on the demanded syndrome is at most \(2^{-\#\mathrm{activated}}\). Averaging the independent activation choices gives
\[
 \Pr[Ax=b] \leq (1-\lambda)^{\lceil R/b_0\rceil}\quad (b_0>0).
\]
This directly bounds *absolute* guarded sum magnitude, independent of its sign or of the other phase terms. If it suffices, discard that displacement. Otherwise \(R=O(b_0\lambda^{-1}\log(1/\varepsilon))\), after choosing the desired additive tolerance. Expand only that many guard equations into a uniform average of sign characters, then use the weighted quadratic estimator at the desired additive error. Singleton local spans and inconsistent guards can be tested directly.

Consequently, for floored weights no separate low guard rank promise is needed. With \(k_0=O(\log N)\) enumerate the surviving displacements and allocate inverse-polynomial per-displacement precision, since their coefficient magnitude is \(2^{-r/2}\leq1\). A high-\(k_0\) physical moment term may instead be eliminated by Section 3. For arbitrary weights the same Gaussian elimination and near-zero operator screen are valid, and low rank guards can be enumerated in the earlier way where an appropriate phase estimator applies; the *high*-guard-rank probability bound does require a positive fixed atom floor.

These subroutines feed the same stable marginal-based deterministic evolution when supplied frames and close blocked states exist and every requisite term meets the displacement or norm-screen condition. No such condition has been proved for arbitrary BQP circuits. In particular, the transformation cuts a measurable cost of the existing simulation, not the still-missing general state representation or a proof of \(P=BQP\).

**Checks.** Run `python3 verify_factor_relative_gauss_frames.py` normally alongside the paired, cubic and central-Pauli checkers. It checks 7,008 exact dense-vs-Gauss matrix elements in 13 parameter profiles, affine radical guards, the rank formula for the displacement projection, and clipped row/column counts. It checks 65 guarded masses on nonaffine supports, an analytic 128-wire family with \((h,k,r)=(64,2,2)\), and a 96-wire support clipping screen of \(2^{-16}\). Small dense extraction is solely the reference check.
