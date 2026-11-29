# A balanced affine-path receiver for quantum decision amplitudes

Consider a word of Pauli rotations \(U_m\cdots U_1\) with \(U_j=c_jI+i s_jP_j\), \(P_j\) a signed Hermitian Pauli and \(c_j,s_j\) real, from a fixed finite algebraic alphabet with \(c_j^2+s_j^2=1\). The readout is a computational-basis matrix element. One may track known Clifford factors into the Pauli axes and one endpoint, **provided that endpoint is still a computational basis word**; a general stabilizer endpoint is not included in this assertion. Known overall phases are harmless. Rotations with a zero coefficient are known scalar Pauli or identity gates and may be moved out with tracked phases before applying the criterion.

In the resulting path flip matrix \(X\), column \(j\) gives the computational bit flip of \(P_j\). If \(K=\{y:Xy=b\}\) is the nonempty affine set of paths reaching the requested endpoint, regard each coordinate as an affine function on \(K\). Call a nonconstant coordinate **single** if its linear part on \(K\) occurs only once. Constant coordinates are not single. There is a uniform deterministic additive-\(\varepsilon\) algorithm in time
\[
                           2^{O(s)}\operatorname{poly}(m,n,1/\varepsilon)
\]
when there are \(s\) single coordinates. The constants may depend on the fixed alphabet. The number of rotations, the dimensions of \(K\), the number of high-weight constraints in \(X\), and the number of pairwise anticommutations can all be large. The criterion is invariant under invertible linear scrambling of the computational words and is found by binary elimination, not an assumed pairing of adjacent gates.

Two extensions are useful. If the path coordinates are partitioned into supplied blocks of uniformly bounded size, it suffices that the product of the unsigned *projected* path masses of those blocks be polynomial; one simple sufficient certificate in each block is two disjoint information sets of its projected affine code. If the entire affine code has two disjoint information sets but does not admit such a small-block decomposition, there is still a randomized polynomial-time additive estimator by an importance second-moment bound. We do not infer a deterministic algorithm for this last global case.

## 1. Fourth-root phase and affine support

On input \(|w\rangle\), write \(P_j=i^{e_j}X^{x_j}Z^{z_j}\), where \(x_j,z_j\) are binary vectors and the exponent \(e_j\) includes the sign. In the ordered gate expansion choose \(y_j=0,1\) for the identity or the Pauli term. A nonzero path to the designated output satisfies \(Xy=b\), with \(b\) the exclusive-or of input and output labels. Its positive modulus is
\[
                     W(y)=\prod_j w_j(y_j),\qquad
            w_j(0)=|c_j|,\quad w_j(1)=|s_j|.
\]
Its phase is \(i^{L(y)+2Q(y)}\), where \(L\) is an ordinary linear mod-4 expression (with a constant) and \(Q\) is quadratic over the binary field. Explicitly, selecting \(P_j\) introduces exponent \(e_j+1\), plus twice its \(Z\) sign against the current position \(w+\sum_{i<j}y_i x_i\); coefficient signs give further linear terms and a constant. This accounts for noncommuting orders. Summing \(W(y)i^{L(y)+2Q(y)}\) over \(K\) gives the **original** amplitude, with no postselection renormalization. If \(K\) is empty, output zero.

Under any affine binary substitution for \(y\), the phase still has this form. Lifting a binary parity to integers modulo 4 gives its ordinary linear sum minus twice the quadratic pair sum; higher terms vanish modulo 4. An affine parity with constant one is its complement. After substitution, write \(L=L_0+2L_1\bmod4\) with low bit \(L_0\) affine and high bit \(L_1\) quadratic. Then
\[
 i^{L+2Q}=\tfrac{1+i}{2}(-1)^{Q+L_1}
                 +\tfrac{1-i}{2}(-1)^{Q+L_1+L_0}.
\]
Additional affine constraints are handled **without enumerating their syndromes**: \(1_{A u=d}=\mathbb E_z(-1)^{z\cdot(Au+d)}\) on uniform dual bits. The added phase is quadratic, and the average is normalized regardless of the number of constraints.

## 2. Quadratic estimation on a product of bounded blocks

We use a block version of [the biased quadratic rank bound](FactorBiasedQuadraticRank.md). Let independent blocks of at most \(D\) binary coordinates have distributions \(\nu_j\), each dominating \(\alpha\) times its uniform distribution, where \(\alpha>0,D\) are fixed. Uniform auxiliary bits are legitimate one-coordinate blocks. For a quadratic \(Q\) with alternating polar matrix of rank \(r\),
\[
             |\mathbb E\,(-1)^Q|
               \le (1-\alpha^2/2)^{\lceil r/(2D)\rceil}.
\]
To see this, realize each block as an independent choice of a uniform component (probability \(\alpha\)) or a residual component. For a given selected set of uniform blocks, condition on all other values. The Gaussian sum over selected coordinates has magnitude at most \(2^{-\operatorname{rank}(B_S)/2}\) for their principal polar matrix \(B_S\). Expose which blocks are selected using elimination on the current alternating matrix. Choose a nonzero pivot pair. Probe one containing block, and if missing delete that entire block without probing the other. If present, check the second block (if distinct); if missing, delete it. Otherwise Schur-eliminate the two selected coordinates. Exposed absent blocks never remain in the matrix, so each attempted pair has conditional probability at least \(\alpha^2\) of success. One trial lowers rank by at most \(2D\), including a failed deletion. There are therefore at least \(\lceil r/(2D)\rceil\) trials, and the number of successful 2-by-2 eliminations is at most \(\operatorname{rank}(B_S)/2\): deleting unselected coordinates does not affect the earlier pivots on selected coordinates. Taking successive conditional expectations of a factor \(1/2\) for success proves the displayed bound. This reasoning allows both pivot indices to be in the same block.

For additive tolerance \(\eta\), large rank \(r= \Omega_{\alpha,D}(\log(1/\eta))\) can be discarded with the certified bound. At smaller rank choose an extension of the linear part of \(Q-Q(0)\) on its radical. Subtracting that linear character makes the remaining sign a function of \(r\) linear coordinates. Its \(2^r\)-term Walsh expansion is computed by enumerating the quotient. The expectation of each resulting linear character factors by the independent blocks, and each local factor is explicitly computable. This gives deterministic polynomial cost at fixed \(\alpha,D\), using polynomial bit precision, and exact evaluation in the small-rank branch with the fixed algebraic alphabet.

For the block extension, for each coordinate block \(C\) enumerate its affine projection \(K_C\) and define
\[
                  \lambda_C=\sum_{y_C\in K_C}\prod_{j\in C}w_j(y_j),
             \qquad \Lambda=\prod_C\lambda_C.
\]
Choose arbitrary linear coordinates on each affine \(K_C\), and give them the distribution proportional to the displayed positive product weights. The original amplitude equals \(\Lambda\) times the expectation of its fourth-root phase multiplied by the indicator of the still missing global affine constraints. This follows by multiplying the separate local weights and then exactly selecting \(K\) inside \(\prod_C K_C\). Because the alphabet and \(|C|\le D\) are fixed and coefficients nonzero, each local distribution dominates a fixed positive fraction of uniform. By §1, form two quadratic-sign expectations with added uniform dual bits and evaluate each to tolerance \(O(\varepsilon/\max(1,\Lambda))\). This proves deterministic \(\operatorname{poly}(m,n,1/\varepsilon,\max(1,\Lambda))\) time. A block need not be dynamically contiguous or sparse in physical qubits.

A sufficient witness for \(\lambda_C\le1\) is disjoint information sets \(I,J\) in \(K_C\), meaning projection onto each is injective (one may choose actual bases so it is bijective). Dropping the other weights, which are at most 1, and using Cauchy--Schwarz gives
\[
 \sum_{y_C\in K_C}\prod_{\ell\in C}w_\ell(y_\ell)
       \le \left(\sum_{y_C\in K_C}\prod_{\ell\in I}w_\ell(y_\ell)^2\right)^{1/2}
           \left(\sum_{y_C\in K_C}\prod_{\ell\in J}w_\ell(y_\ell)^2\right)^{1/2}
       \le 1.
\]
The last inequality is injectivity and \(w_\ell(0)^2+w_\ell(1)^2=1\). This certificate is sufficient, not necessary for the actual masses.

## 3. Discovering all aliases and handling long classes

Choose one particular solution and a basis of \(\ker X\). The coordinate coefficient vectors on that basis are computed without enumerating paths. A zero vector forces a coordinate. For each repeated nonzero coefficient vector there is a class in which all coordinates are one common binary value, with known individual affine offsets; any equality or complemented equality implied by \(K\) is found this way. Equivalently the affine-weight-one and affine-weight-two tests in the row space of \(X\) produce these same classes. There can be arbitrary further higher-weight affine tests, retained by the exact dual-bit step in §1.

A freely varying class of length \(\ell\ge2\) has unsigned mass at most \(a^{\ell-2}\), where \(a=\max_{\text{alphabet}}\max(|c|,|s|)<1\) after stripping zero coefficients. Indeed use the disjoint-information-set inequality on any two distinct coordinates of that class and drop the remaining \(\ell-2\) weights at cost at most \(a^{\ell-2}\). Each singleton mass is at most \(\sqrt2\). Forced coordinate weights are scalars at most 1. Put \(E=\sum_{\ell\ge3}(\ell-2)\) over classes. The amplitude is at most \(2^{s/2}a^E\) in magnitude. If this certifies an amplitude at or below the requested error, return zero; otherwise \(E=O_{\text{alphabet}}(s+\log(1/\varepsilon))\). With a fixed strict rational upper bound for \(a\) and a rational upper bound \(2^s\) the same test avoids transcendental comparisons.

Enumerate the assignments of all long classes (their count, and also total length, is at most \(O(E)\)). Weight those assignments by their probabilities in the product of normalized class distributions. For each choice the remaining free classes have size one or two, with probabilities uniformly bounded away from zero and one. Fixed weights and the remaining affine constraints cause no expansion of unsigned mass; evaluate these latter quadratic expectations as in §2. In the final mixture the probability weights sum to one, so it suffices to evaluate each inner expectation to \(O(\varepsilon/\max(1,\Lambda))\) with \(\Lambda\le2^{s/2}\). This gives the claimed parameter bound. A supplied \(r\)-dimensional linear restriction by whose fibers the single count drops to \(s\) can also be used, by summing at most \(2^r\) nonempty affine slices to precision \(\varepsilon/2^r\) each. No efficient search for such a restriction at logarithmic rank is assumed.

For example take \(d\) axes \(P_j=X_j\) followed by \(d\) axes \(P'_j=X_j\prod_{k>j:\,jk\in E(G)}Z_k\) in increasing \(j\), using rotations of angles \(\theta\) and \(-\theta\), respectively. Vacuum return forces the two selections on each \(j\) to agree. Writing \(p=\sin^2\theta\), the exact answer is \(\mathbb E_{\operatorname{Ber}(p)^d}(-1)^{\sum_{jk\in E(G)}y_j y_k}\). The unscreened coefficient mass is \((|\cos\theta|+|\sin\theta|)^{2d}\), yet the paired mass is exactly 1. For a star the amplitude is \(1-p+p(1-2p)^{d-1}\), of constant scale whenever \(0<p<1/2\). A reversible scramble of the computational coordinates can make the displayed flip rows dense while leaving the same affine pairings and output. For the [homogeneous second-row model](FactorSingleRowIsing.md), at its eighth-root target a signed Majorana moving frame can instead route disjoint cubic Majorana axes, undo each route, and repeat the same list in the same order with opposite signs. Their pairwise anticommutation gives the exact phase \((-1)^{\binom{|y|}{2}}\) on the paired paths; those paths need not be a commuting simplification.

## 4. Two global information sets: controlled variance, not yet a deterministic bridge

Suppose instead \(K\) itself has disjoint information sets \(I,J\) each of size \(\dim K\). They may be found by two-copy matroid union on the coordinate functionals (see [Edmonds and Fulkerson](https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf)); this is the rank oracle of binary elimination. Sample the \(I\)-coordinates independently with laws \(w_i(0)^2,w_i(1)^2\), and reconstruct the unique \(y\in K\). Divide that path's complex weight by its proposal probability \(p_I(y)=\prod_{i\in I}w_i(y_i)^2\). The estimator is unbiased and
\[
            \mathbb E|Z|^2
             =\sum_{y\in K}\prod_{i\notin I}w_i(y_i)^2
             \le\sum_{y\in K}\prod_{i\in J}w_i(y_i)^2=1 .
\]
Truncating \(|Z|\) above \(O(1/\varepsilon)\) costs at most \(O(\varepsilon)\) in expectation by this exact moment bound. This also permits capped estimators and polynomial-bit approximations to all product sampling probabilities; inverse-polynomial total variation of the proposal with its truncated magnitudes incurs only a controlled additive error. Polynomially many samples with the usual variance estimate suffice. This does not turn a global information-set basis into an independent bounded-block distribution. In particular, even the standard decision echo \(U^\dagger O U\) with \(m\) original rotations and a diagonal Pauli \(O\) has paired duplicate **columns** of the flip matrix, not necessarily duplicate **coordinate functionals on its kernel**. Its full path code has dimension \(2m-\operatorname{rank}(X_U)\); two global information sets would require \(\operatorname{rank}(X_U)=m\). There is no general BQP source compiler to any of the deterministic criteria here.

The Pauli path expansion and binary matroid algorithms are established ingredients. The scope here is the specific unsigned-mass reduction by *projected* balanced affine constraints, deterministic evaluation of the resulting arbitrary correlated phase over independent bounded blocks, and the distinction from large global bases. [Liu and Meng, *A dichotomy for exact quantum circuit amplitudes*](https://liuchliuch.github.io/files/dichotomy-exact-quantum-circuit-amplitudes.pdf) studies different exact-amplitude conditions, not this receiver for a normalized additive scale. Run \(\texttt{python3 verify_factor_balanced_affine_paths.py}\) in normal mode for exact comparisons against direct amplitudes, path classes, rank-tail bounds and importance variances.
