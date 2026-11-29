# Deterministic long-cat transition estimates in free-fermion dynamics

**Theorem.** Fix an even block length \(b\ge6\), a rational \(0<\gamma\le1/2\), and a fixed rational additive tolerance \(\eta>0\). There is a uniform deterministic polynomial-bit-time estimator, to error \(\eta\), of
\[
 \big|\langle D|U|C\rangle\big|^2,
 \quad
 |C\rangle=\bigotimes_{j=1}^k(\alpha_j|0^b\rangle+\beta_j|1^b\rangle),\quad
 |D\rangle=\bigotimes_{j=1}^k(\alpha'_j|0^b\rangle+\beta'_j|1^b\rangle)
\]
for any even fermionic Gaussian unitary \(U\) on \(N=bk\) modes, if on at least one whole endpoint the occupied probabilities of **every** block belong to \([\gamma,1-\gamma]\). No such restriction applies to the other endpoint. Blocks are ordered consecutively and the two factors of each local state are normalized. Inputs can be an exact rational \(SO(2N)\) covariance action, or the usual polynomial-size rotation list with efficiently approximable entries, and rational occupation probabilities and efficiently approximable phases as detailed below. The exponent and constants are allowed to depend on \(b,\gamma,\eta\); this is not a fully polynomial approximation scheme. The output is a specified rank-one product-cat projector probability, not an additive estimate of arbitrary correlators or a simulation of adaptive circuits.

A structural bound used here also gives a converse to the small-leakage theorem in [Gaussian repetition rigidity](FactorGaussianRepetitionRigidity.md): for every even \(b\ge4\), if the average squared retention of the logical occupation basis is \(\delta>0\), the Majorana matrix is within squared Frobenius distance \(352b\log(1/\delta)\) of a signed-block complex normalizer. This converse is useful even when \(\delta\) is far from 1. The new deterministic estimate is outside the Gaussian-endpoint result of [the two-word envelope](FactorFermionicTwoWordEnvelope.md); both endpoints may contain an extensive number of non-Gaussian factors. Neither result answers P versus BQP.

## 1. A covariance loss that penalizes long-cat overlaps

Let \(P\) project onto the full \(2^k\)-dimensional repetition space, with code Fock words \(x\). Use \(J_j\), \(P_j=-J_j^2\), \(\Gamma_s=\sum_j s_jJ_j\), and \(R\in SO(2N)\) as in the rigidity proof, and write
\[
 A_{ij}=\frac{\langle J_i,RJ_jR^T\rangle_F}{2b},\qquad
 r(s)=\|R\Gamma_sR^T-\operatorname{proj}_{\operatorname{span}\{J_i\}}R\Gamma_sR^T\|_F^2/(2b)
     = k-\|A s\|_2^2,\qquad
 \mu=k-\|A\|_F^2 .
\]
Both \(I-A^TA\succeq0\) and \(I-AA^T\succeq0\) because \(A\) compresses the induced isometry on skew matrices. A further constraint specific to these block complex structures is that \(W=|A|\) is doubly substochastic **entrywise**. Indeed, with \(B_{ij}=P_iRP_j\) restricted to its rectangular block,
\[
  |A_{ij}| = |\langle J_i,B_{ij} J_j B_{ij}^T\rangle_F|/(2b)
      \le \|B_{ij}\|_F^2/(2b).
\tag{1}
\]
This follows by writing the trace as an inner product between real matrices of equal Frobenius norm \(\|B_{ij}\|_F\). For each fixed row or column index the right side in (1) sums to 1 by orthogonality of \(R\).

Put \(M_{yx}=\langle y|U|x\rangle\). The two-word proof in the companion in fact gives
\[
 \sum_y |M_{yx}|^q\le1,\qquad \sum_x |M_{yx}|^q\le1,\qquad q=4/b.
\tag{2}
\]
On one block its determinant estimate bounds the two amplitude moduli by \(q_\pm^{b/4}\) where \(q_++q_-\le1\). Raise to \(4/b\), and condition successively on the block words. The conditional occupation probabilities multiply and conditioning a Gaussian state on a Fock word again gives Gaussian or a zero branch. This proves the column bound; the row bound follows with \(U^\dagger\). With the covariance-overlap estimate of the rigidity proof, every entry in column \(x\) satisfies \(|M_{yx}|\le e^{-b r(s)/16}\), where \(s\) is its block occupation sign. Therefore
\[
 \sum_y |M_{yx}|^2\le e^{-b r(s)/16}\quad(b\ge4),\qquad
 \sum_y |M_{yx}|\le e^{-(b-4)r(s)/16}\quad(b\ge6).
\tag{3}
\]
The first uses the \(1\)-norm bound and the maximum entry; the second uses (2) and the power \(1-q>0\).

For signs drawn independently, not necessarily uniformly, \(r(s)\) satisfies a bounded-differences moment bound
\[
 \mathbb E e^{-t(r-\mathbb E r)}\le e^{\,2t^2\mu}\qquad(t\ge0).
\tag{4}
\]
Here is the loss-sensitive constant. If \(a_i\) is row \(i\) of \(A\), then
\[
 r(s)=k-\sum_i\|a_i\|_1^2+
       4\sum_i\sum_{j<l}|A_{ij}A_{il}|\,
         1_{\operatorname{sgn}(A_{ij}A_{il})s_js_l=-1}.
\]
Terms with zero weights are zero regardless of their sign convention. Let \(c_j=4\sum_i |A_{ij}|\sum_{l\ne j}|A_{il}|\), a valid single-sign flip bound. The row and column sums in (1) give \(c_j\le4\) and \(\sum_j c_j=4\sum_i(\|a_i\|_1^2-\|a_i\|_2^2)\le4\mu\), hence \(\sum c_j^2\le16\mu\). Apply the conditional interval moment estimate to the Doob martingale of independent signs. A zero-mean variable supported in an interval of length \(c\) has log-mgf at most \(t^2c^2/8\): its second log-mgf derivative is the variance under a tilted law on the same interval, at most \(c^2/4\), and the first derivative at zero vanishes. Conditioning and iterating prove (4).

For uniform signs \(\mathbb E r=\mu\); in (3) use \(b/16\ge1/4\), then (4) with \(t=1/4\), to get the average retention estimate \(\delta\le e^{-\mu/8}\).

For an endpoint with all occupation probabilities in \([\gamma,1-\gamma]\), the product law on \(s\) has variance at least \(v=4\gamma(1-\gamma)\) per coordinate. Since \(r(s)=s^T(I-A^TA)s\),
\(\mathbb E r\ge v\,\mu\) (the quadratic at the mean of \(s\) is nonnegative). Set \(t=\min\{(b-4)/16,v/4\}\). The second part of (3) and (4) give
\[
 \sum_x |C_x|^2 \sum_y |M_{yx}|\le e^{-tv\mu/2}
\]
if \(C\) is the regular endpoint. Weighted Cauchy–Schwarz applied to \(\sum_{x,y}|C_x||D_y||M_{yx}|\), and the row \(1\)-norm bound for \(D\), give
\[
 |\langle D|U|C\rangle|\ \le\ e^{-t v\mu/4}.
\tag{5}
\]
If \(D\) is regular, use the adjoint. Equation (5) screens out inputs with \(\mu\) greater than a fixed threshold depending only on the required error and \(\gamma,b\).

## 2. Round the remaining covariance action

Complete the nonnegative doubly substochastic \(W\) of (1) to a doubly stochastic matrix \(W'\ge W\) by filling row and column deficits (for positive total deficit, use their outer product divided by the total). Average the assignment weight \(\sum_jW_{\pi(j)j}\) over a Birkhoff decomposition of \(W'\). Its mean is \(\sum_{ij}W_{ij}W'_{ij}\ge\|A\|_F^2=k-\mu\). Hence a maximum-weight assignment, obtainable by standard polynomial-time weighted bipartite matching, has this lower bound. Choose \(\sigma_j=\operatorname{sgn}(A_{\pi(j)j})\), using either sign for zero. Then
\[
 \sum_j d_j^2\le4b\mu,\qquad d_j=\|RJ_jR^T-\sigma_jJ_{\pi(j)}\|_F .
\tag{6}
\]
Round the matched blocks using the same graded complex-linear projection as in the rigidity proof. This time no block is required to be almost nonsingular. Let \(B_j=P_{\pi(j)}R P_j\), \(o_j=\|(I-P_{\pi(j)}) RP_j\|_F\), and
\[
 D_j=(B_j-\sigma_j J_{\pi(j)} B_j J_j)/2.
\]
The earlier identities give \(o_j^2\le2d_j^2\), \(\|B_j-D_j\|_F\le d_j/2\), \(\|D_j\|_{\rm op}\le1\). Also \(\|I-B_j^TB_j\|_F\le o_j\), since it equals the Gram of the off-block part, which has operator norm at most 1. Extend a polar factor of \(D_j\) on its kernel to an orthogonal map with the same grade: compose with a fixed conjugation for the negative grade, then take a full complex singular value decomposition. As in the nonsingular case the nearest factor satisfies
\(\|R_{0,j}-D_j\|_F\le\|I-D_j^TD_j\|_F\le d_j+o_j\). Thus \(\|R_{0,j}-B_j\|_F\le(3/2+\sqrt2)d_j<3d_j\). The assembled signed block normalizer \(R_0\) is even (every block has even \(b\)) and obeys
\[
 \|R-R_0\|_F^2\le 11\sum_j d_j^2\le44b\mu .
\tag{7}
\]
Combining with the average retention result proves the stated \(352b\log(1/\delta)\) bound.

For a deterministic bit algorithm choose an exactly rational \(R_0\) within an extra 1 in the global Frobenius bound (7), without taking an ill-conditioned polar factor numerically. For each matched block enumerate a rational \(1/k\)-net in the appropriate copy of \(U(b)\) (and multiply by an exactly rational coordinate conjugation for the negative grade). A complex Givens/phase decomposition uses only \(O(b^2)\) two-level angles, and the rational parametrization \(\big((1-u^2)/(1+u^2),2u/(1+u^2)\big)\) on a mesh of size \(O(1/k)\), with quadrant copies, gives the net at fixed \(b\) after choosing a sufficiently small constant mesh factor. Select the entry of best exact squared distance from \(B_j\), independently by block. The additional total distance is at most \(\sqrt{k}/k\). The lift \(U_0\) acts by logical phases, flips and block permutation. A complex-preserving block is the second quantization of its action on the one-particle space: choose vacuum phase 1 and full phase the one-particle determinant. Coordinate conjugation can be implemented by the product of one fixed Majorana per mode with a known local sign on the two Fock words. Thus its effect on either local endpoint is computable; a global phase has no role in a squared magnitude.

## 3. Constant-rank branch cut and centered quadratic moments

On the surviving inputs \(\mu\le T\) for a fixed \(T\). Thus \(S=R_0^T R\) satisfies \(\|S-I\|_F\le C_0\) for a fixed constant \(C_0\). Let \(E\) be the spectral projector of the symmetric \(T_S=(S+S^T)/2\) on eigenvalues \(<t_0\) for a threshold \(t_0\in(-3/4,-1/2)\) away from its spectrum. The rank \(r_0\) of \(E\) is at most \(C_0^2/3\), since every such real direction contributes more than 3 to \(\|S-I\|_F^2=\operatorname{Tr}(2I-S-S^T)\). It is even: nonreal rotation eigenspaces occur in conjugate pairs, and the \(-1\) eigenspace of \(S\in SO(2N)\) has even dimension. The involution \(F_R=I-2E\) commutes with \(S\). Set \(S_1=F_RS\), so the symmetric part of \(S_1\) has spectrum in \([-3/4,1]\) and \(\|S_1-I\|_F\le\|S-I\|_F\). The real skew logarithm \(K=\log S_1\) has \(\|K\|_F\le(\pi/2)\|S_1-I\|_F\) by the eigenangle-to-chord inequality. A Gaussian lift of \(S=F_RS_1\), up to phase, is
\[
 F e^{iH},\qquad F=\prod_{\ell=1}^{r_0} c(v_\ell),\quad c(v)=\sum_a v_a c_a,\quad
 H=-(i/2)\sum_{a<c}K_{ac}c_ac_c,
\]
where \(v_1,\ldots,v_{r_0}\) is any real orthonormal basis of \(\operatorname{im}E\). For even \(r_0\), conjugating by the product of its Majoranas negates precisely these directions, and the quadratic lift follows by differentiation. The ordering of \(F\) can change a global sign only.

We need a spectral tail in the **input product state**, not a bound on \(\|H\|_{\rm op}\). Let \(H_j\) be its terms within block \(j\), \(H_{jl}\) its terms with one Majorana each in blocks \(j<l\), and
\[
 \widetilde H=H-\langle C|H|C\rangle I
       =\sum_j\widetilde H_j+\sum_{j<l}H_{jl},\qquad
 \widetilde H_j=H_j-\langle C|H_j|C\rangle I .
\]
Interblock terms have zero expectation by even local parity. A particular ordered product of these operators has zero expectation if some block has odd interblock incidence (conjugate by its local parity), or if some block has no interblock incidence and just one centered local term. In the latter case all other operations are identity or parity on that block in the Jordan–Wigner product basis, so it factors and has expectation zero. For any remaining product bound its modulus by the product of operator norms of the selected terms. By Cauchy–Schwarz over at most \((2b)^2\) coefficients, use the nonnegative norm bounds
\[
 a_j=2b\|K_{jj}\|_F\ge\|\widetilde H_j\|_{\rm op},\qquad
 a_{jl}=b\|K_{jl}\|_F\ge\|H_{jl}\|_{\rm op}.
\]
Introduce independent standard real Gaussians \(g_j\) and the scalar quadratic
\[
 Q(g)=\sum_j a_j(g_j^2-1)+\sum_{j<l}a_{jl} g_jg_l
     = g^T B g-\operatorname{Tr}B,\qquad \|B\|_F\le2b\|K\|_F .
\]
In the moment expansion of \(Q\), at each block the expectation counts Wick pairings in which the two legs of a single factor \(g_j^2-1\) cannot pair with each other, by cancellation against the constant. This count is always nonnegative. It is at least 1 for every operator product not excluded above: if there are at least two external legs, link the first two through all local factors in a chain, then pair the remaining external legs; with no external legs and at least two local factors, link the factors in a cycle. The empty block contributes one; the number of external legs in every admissible case is even. Thus for every integer \(m\ge0\),
\[
  \langle C|\widetilde H^{\,2m}|C\rangle\ \le\ \mathbb E Q(g)^{2m}.
\tag{8}
\]
The argument bounds each summand in absolute value, so noncommutativity or complex signs of the spin monomials cause no problem. No independent-Gaussian model for the quantum state itself is assumed.

For real \(a>0\) with \(2a\|B\|_F\le1/2\), diagonalize \(B\). The identity \(\mathbb E e^{s Q}=\prod_\lambda e^{-s\lambda}(1-2s\lambda)^{-1/2}\) and the elementary logarithm expansion give \(\mathbb E e^{\pm a Q}\le e^{2 a^2\|B\|_F^2}\le e^{1/8}\). Sum the nonnegative even-moment series in (8) to obtain
\[
  \langle C|e^{a|\widetilde H|}|C\rangle
       \le 2\langle C|\cosh(a\widetilde H)|C\rangle
       \le 2e^{1/8}<3 .
\tag{9}
\]
One fixed rational \(a>0\) depending on \(C_0,b\) works for every surviving input.

## 4. Deterministic evaluation and bit cost

Fix a polynomial \(p\) with complex rational coefficients such that
\[
 \sup_{z\in\mathbb R} e^{-a|z|/2}|e^{iz}-p(z)|\le\xi
\]
for a sufficiently small fixed \(\xi\) compared with \(\eta\), say \(\xi=\min(\eta,1)/(32\sqrt3)\). Existence is the exponential-weight special case of weighted polynomial approximation, and can also be seen directly. If the functions \(e^{-a|z|/2}z^m\) did not have dense span in \(C_0(\mathbb R)\), their annihilator would contain a nonzero finite signed measure (real and imaginary parts separately). Multiplying the measure by \(e^{-a|z|/2}\) gives a finite measure whose Fourier–Laplace transform is analytic on \(|\Im w|<a/2\). All derivatives at zero vanish by the annihilator equations, so the transform vanishes there and everywhere in the strip; uniqueness of Fourier transforms implies that the original measure was zero. This contradiction proves density. Rational coefficients suffice by uniform exponential-weight control of each monomial. A polynomial with slack can also be found uniformly by searching rational coefficients, certifying the weighted error by interval approximation on a rational compact interval and a tail bound using its degree and coefficients. This search is only over the fixed accuracy parameters, not over input instances.

By (9),
\[
 \|(e^{i\widetilde H}-p(\widetilde H))|C\rangle\|\le\sqrt3\,\xi .
\]
Up to an overall phase, this permits evaluation of \(\langle D|U_0 F p(\widetilde H)|C\rangle\) instead of the original amplitude. Both \(|C\rangle\) and \(U_0^\dagger|D\rangle\) are product over the same blocks. Expand the constant-degree polynomial and the constant-rank Majorana product \(F\): there are at most \(O(N^{r_0+2\deg p})\) terms, up to fixed constants. Each is a Majorana product (including scalar contributions from the centering), hence is a Jordan–Wigner Pauli string with phase. Its matrix element factors over the blocks and uses only two local occupation components per endpoint. The centering scalars are computed from the intra-block quadratic terms. Thus the evaluation is deterministic, and approximating the squared modulus costs only a fixed factor in precision.

For clarity the potentially degenerate numerical steps can be made uniformly bit-polynomial as follows.

1. With rational \(R\), compute \(\mu\) exactly. Use a fixed rational screening threshold \(T\) in (5) with slack, i.e. sufficiently large that \(e^{-tv T/4}\le\min(\eta,1)/8\). Above \(T\) return zero. Otherwise the assignment and finite local net of §2 use rational arithmetic.
2. For the spectral split select one of a fixed number of disjoint closed intervals in \((-3/4,-1/2)\), more intervals than the constant number \(C_0^2/3\) of eigenvalues counted with multiplicity. One interval contains none. Symmetric inertia of rational matrices at endpoints plus rank at equality finds such an interval in polynomial bit time (symmetric elimination using \(1\)- or \(2\)-dimensional pivots, or exact characteristic-polynomial real-root counting). Its midpoint \(t_0\) is a constant distance from the spectrum. An explicit approximate projector is a scalar polynomial in \(T_S\): affine-rescale the spectrum to \([0,1]\) and use the binomial cumulative polynomial for being below the threshold. The binomial Chernoff bound gives uniform approximation error \(e^{-\Omega(d)}\) at degree \(d\) on the two separated spectral sets (the gap is constant). Thus degree \(O(\log(N/\zeta))\) suffices for \(O(\zeta)\) Frobenius error. Its trace determines \(r_0\) by rounding after adequate precision.
3. Extract an orthonormal basis of \(\operatorname{im}E\) by greedy pivoted Gram–Schmidt on its columns. After \(\ell<r_0\) pivots, the squared residual column norms sum to \(r_0-\ell\), so some is at least \(1/(2N)\). Approximate columns and comparisons with inverse-polynomial slack select a pivot with at least half that lower bound. Use the resulting indices and compute the exact-projector Gram–Schmidt to any required inverse-polynomial precision, via the polynomial projector approximation and square roots. The number of pivots is constant, so all accuracy amplification is polynomial.
4. The log of \(S_1\) also has a uniform approximation with no eigenvector precision assumption. Set \(X=(S_1+S_1^T)/2\); then
\[
 K=\frac{S_1-S_1^T}{2}\,\frac{\arccos X}{\sqrt{I-X^2}},
\]
with the scalar function at \(x=1\) defined by continuity. For \(y=(1-x)/2\), the scalar factor is \(\arcsin\sqrt y/(\sqrt y\sqrt{1-y})\), whose rational power series converges geometrically with a polynomial factor in the tail on \(0\le y\le7/8\). Evaluate matrix polynomials truncated at logarithmic degree to inverse-polynomial error. Operator and Frobenius error conversions, and power products with approximate matrices, need only polynomial slack. Entries of \(K\), each basis vector, and each state coefficient can therefore be computed to \(O(\log N)\) fractional bits with arbitrarily large fixed leading constant (plus the input precision). In the final constant-degree expansion all coefficients, intermediate sums, and counts are bounded polynomially; interval propagation or termwise error estimates give fixed final accuracy with these inverse-polynomial errors. There is no stability assumption on the smallest singular value of a matched block or on individual eigenspace gaps.
5. For a finite rotation-gate description, replace each local rotation, if necessary, by a rational circle rotation to inverse-polynomial precision, before multiplying to produce an exactly rational \(R\). Fixed-size efficiently approximable local orthogonal gate matrices can likewise be approximated via rational rotations. For \(L\) gates each of bounded size, the accumulated Majorana Frobenius error is bounded by the sum of the local errors. Up to a global phase, a small relative Majorana error has a small real skew logarithm and a spin quadratic operator norm \(O(N)\) times its Frobenius norm (sum its coefficient magnitudes). Hence accuracy inverse polynomial in \(N,L\) suffices to make the induced error in this probability arbitrarily small compared with fixed \(\eta\). Rational input probabilities and efficiently approximable phases define local normalized two-word factors; approximating them to inverse-polynomial precision likewise bounds the product-state norm error by telescoping. Allow slack in the fixed per-step error allocation. Standard succinct descriptions of coefficients must provide their stated polynomial-bit evaluation, not a real-number oracle.

This algorithm estimates only the modulus or its square if the input specifies just \(R\). A phase-sensitive amplitude would require the independent overall spin phase.

## Sharp limitation of the screening method and context

At \(b=4\) take equal cat inputs and outputs on every block and the Gaussian gate which rotates two disjoint pairs of modes equally, with real cosine \(t\) and sine \(u\): \(e^{\theta c_0c_2}e^{\theta c_4c_6}\) in one block. Choose, for example, \(t=3/5,\ u=4/5\). Its compression is \(t^2 I+u^2 X\) on the two words. Their equal positive superposition is fixed because this compression already has norm one on it. Yet \(A_{jj}=t^2-u^2\), giving a positive \(\mu\) per block. In fact for any signed-block normalizer the total squared residual in (6) is at least \(4bk(1-|t^2-u^2|)\); by expanding the difference of the two conjugations of each \(J_j\) it is at most \(4\|R-R_0\|_F^2\). Thus its squared distance from every such normalizer is macroscopic. Thus the positive \(1-q\) in (3) is a real distinction, and this proof does not derandomize the four-mode two-non-Gaussian-endpoint problem.

[Heo, Reardon-Smith, Oszmaniec, Zimborás and Oh, arXiv:2609.40187v1](https://arxiv.org/html/2609.40187v1), Theorem 6, establish a randomized estimator for arbitrary even four-mode block products at both endpoints, with polynomial dependence on the requested additive accuracy; their Theorem 7 treats number correlators. The different scope here uses \(b\ge6\), a specific two-word family and one nondegenerate endpoint, but is deterministic for every fixed additive accuracy. The Gaussian-output FPTAS in the two-word companion allows more general input blocks at size four and is fully polynomial in inverse error, but does not provide a two-non-Gaussian-endpoint estimator. For weighted approximation context see [Poltoratski, Bernstein's problem on weighted polynomial approximation](https://arxiv.org/abs/1110.2540); the exponential-weight step above is separately proved. No external priority claim is made.

Reproduction: run `python3 verify_factor_long_cat_transition.py` in the normal interpreter (without -O). Exact small fixtures test the signed-cut expression, matching bound, Gaussian moment domination, bounded-rank branch split and the four-mode counterexample. The statements for arbitrary sizes and fixed-precision bit simulation are proved above; the checker is not a practical general-purpose simulator.
