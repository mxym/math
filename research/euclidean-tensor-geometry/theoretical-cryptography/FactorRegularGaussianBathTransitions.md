# Regular fermionic transitions with arbitrary pure Gaussian baths

**Theorem.** Fix a block size \(b\ge4\), a strictly positive connected-pair singular-value threshold \(\nu\), and a fixed additive error \(\eta>0\). On each endpoint separately, divide \(N\) modes into any number of \(b\)-mode blocks of pure even states and a remaining **pure Gaussian bath**. Each non-Gaussian block must have the local connected quartic pair matrix from [Midpoint Wick witnesses](FactorMidpointWickRegularTransitions.md) with least singular value at least \(\nu\). The bath is an arbitrary pure, possibly internally entangled Gaussian state given by a Gaussian preparation and an occupation word. Either bath may be empty, the number of non-Gaussian blocks may differ between endpoints, and the set of bath modes need not coincide. Given any even fermionic Gaussian \(U\), a deterministic algorithm estimates the specified rank-one probability
\[
  p=|\langle D|U|C\rangle|^2
\]
to additive error \(\eta\) in polynomial bit time, for fixed \(b,\nu,\eta\). The bath cannot be entangled with the non-Gaussian blocks at an endpoint. The total states have definite parity; if their parities differ, \(p=0\).

At \(b=4\), each counted non-Gaussian block may be any even four-mode pure state with its two normal-form cat probabilities uniformly bounded away from 0 and 1. Thus arbitrarily many exactly Gaussian factors may be mixed with regular non-Gaussian ones on either endpoint without a lower bound on the fraction of strong blocks. This new promise is not the same as the one-endpoint theorem in the midpoint paper: there neither bath is needed but the other endpoint can contain arbitrarily weak non-Gaussian blocks. Here **every** non-Gaussian block on either endpoint must be regular, aside from the constant number automatically relegated to a residual calculation. There is no claim of a fully polynomial approximation scheme, of unrestricted weak magic, of arbitrary readout, or of a solution of P versus BQP.

## 1. Two different active pair spaces

Absorb each supplied Gaussian bath preparation into the central \(U\), separately on the left and right. The two endpoint baths can now be represented by occupation-basis words. Whole mode permutations can arrange block intervals in any desired order. They have their usual fermionic signs, which are scalar on products of definite local parity. The Gaussian preparations, fermionic permutations and \(U\) compose in the Majorana representation with polynomial bit precision.

The midpoint Wick estimates apply after this normalization, using block sizes at most \(b\) (partition the occupation bath into single modes). Indeed their only tensor-product hypotheses are definite local parity and the stated maximum block dimension. Write \(g=\|\Gamma_{UC}-\Gamma_D\|_2\) and \(z=\|T_{UC}-T_D\|_2\) for the exterior two-form and connected four-form discrepancies. These are exactly computable in polynomial bit time on rational data. For each fixed \(p_0>0\), substantial overlap \(p\ge p_0\) implies upper bounds on \(g,z\) depending only on \(p_0,b\), by the two midpoint test inequalities. With enough slack set constant cutoffs and return zero on violations for \(p_0\) less than the target tolerance. It suffices to estimate instances with \(z\) at most a fixed constant.

Let \(d=2b\), \(q=\binom d2\), and \(k_C,k_D\) be the numbers of active (non-Gaussian) blocks. The pair spaces \(\mathcal W_C,\mathcal W_D\) are direct sums of \(\bigwedge^2\mathbb R^d_j\) over the respective active blocks. A Gaussian state has no connected quartet tensor. Cross-block connected entries vanish too, so the local spectral premise implies that the respective connected pair matrices have ranges exactly \(\mathcal W_C,\mathcal W_D\), with nonzero singular values at least \(\nu\). This includes the zero-dimensional cases. If \(R\) is the Majorana action from input to output, let \(\mathcal W'=(\wedge^2R)\mathcal W_C\). The symmetric pair leakage
\[
 L_C=\|(I-P_{\mathcal W_D})P_{\mathcal W'}\|_F^2,\qquad
 L_D=\|(I-P_{\mathcal W'})P_{\mathcal W_D}\|_F^2
\]
satisfies
\[
 L_C,L_D\le L_*:=6z^2/\nu^2.
\tag{1}
\]
Apply the inverse of the connected pair matrix on its nonzero range in each direction. The difference of the two pair matrices has Frobenius norm squared \(6z^2\), and the orthogonal component of the other matrix vanishes. If a range is empty its one-sided leakage is zero. The two leakage expressions share the same trace overlap; their difference is \(q(k_C-k_D)\). In particular
\[
 |k_C-k_D|\le L_*/q.
\tag{2}
\]
If many more magic blocks are counted on one side than on the other, substantial overlap is therefore impossible; no same-number-of-blocks assumption was made.

## 2. Partial matching, with one unrestricted residual orthogonal factor

For an active input block \(j\) and active output block \(i\) let \(w_{ij}=\|P_i R P_j\|_F^2/d\) be the normalized one-particle squared mass. Here the \(P_i,P_j\) are coordinate projectors in the two endpoint layouts. The rectangular nonnegative \(w\) is doubly substochastic. Exterior squaring of each compressed block gives
\[
 \operatorname{Tr}(P_{\mathcal W'}P_{\mathcal W_D})
     =\sum_{ij}\|\wedge^2(P_i R P_j)\|_F^2
     \le q\sum_{ij} w_{ij}^2
\]
by the squared singular-value inequality of the paired-magic proof. In particular \(\sum w_{ij}^2\ge k_C-L_C/q\). Pad the smaller side of \(w\) with zeros to make a square matrix, complete to doubly stochastic, and use Birkhoff averaging. A maximum-weight matching of cardinality \(m=\min(k_C,k_D)\) has total placed mass at least \(\sum w_{ij}^2\), since a permutation of the padded matrix matches every vertex on the smaller original side. This is also valid when the smaller side is empty. The misplaced squared mass in the \(m\) matched input blocks is at most
\[
 d\left(m-\sum_{\rm matched}w_{ij}\right)\le d L_*/q.
\tag{3}
\]
Move all unmatched non-Gaussian blocks into the baths. By (2) there are at most a fixed number, on at most one side. At this point there are \(m\) block pairs of dimension \(d\) plus **one** residual pair of equal dimensions (the residuals need not have been original baths of equal dimension). Regroup the input and output modes using explicit coordinate mode permutations. Both parities and the fixed-factor nature of remaining endpoints are preserved up to scalar signs.

The joint off-diagonal mass of \(R\) in these \(m+1\) spaces is at most twice (3): the leakage from the residual input into matched output rows is bounded by the sum of those rows' missing matched mass, which equals the quantity in (3). In every selected diagonal block, including the whole residual block, replace the contraction by a full orthogonal polar factor, with any completion on a kernel. Its squared distance is at most the squared mass missing from that block, because \((1-\sigma)^2\le1-\sigma^2\) on \([0,1]\). The assembly \(R_*\) is orthogonal, possibly with the wrong total determinant, and
\[
 \|R-R_*\|_F^2\le 4d L_*/q=8L_*/(d-1).
\]
If needed flip a column in any nonempty component to make the determinant positive, at cost 2 in distance. We get an even \(R_0\) at bounded Frobenius distance. In particular the distance is bounded regardless of the dimension of its residual component. There is no requirement that this residual orthogonal map be block diagonal within the bath.

### Polynomial bit implementation of the large bath rounding

Use the fixed-dimensional rational \(1/(m+1)\) Givens nets on the matched regular blocks from the earlier proofs, adding at most 1 to the global distance. For the possibly large residual block, the following elementary rational approximation gives a bounded extra cost. It is needed only for **one** block.

Let \(B\) be the exact rational residual compression of size \(s\ge1\). Find an invertible \(B'=B+tI\) for rational \(t\) with \(0<t\le1/(4s^2)\) by testing \(s+1\) distinct such shifts. The determinant polynomial is monic, hence at most \(s\) can fail. The change in Frobenius norm is at most \(1/4\). The full polar factor of \(B'\) is no more than \(1/2\) farther from \(B\) than a closest polar factor of \(B\), by applying its minimizing property and the triangle inequality twice.

This factor \(V=B'(B'^{T}B')^{-1/2}\) has polynomial-bit approximation to any inverse-polynomial accuracy, even without a polynomial *condition number*. One explicit method is to isolate the distinct positive eigenvalues of \(G=B'^TB'\) with exact characteristic polynomial, squarefree reduction and real-root counting by signed subresultants. Clearing denominators gives coefficients of polynomial bit size; the squarefree polynomial retains polynomial coefficient size. A nonzero integer discriminant and the bounded eigenvalue interval give a \(2^{-\operatorname{poly}}\) lower bound on the gap of distinct roots, and the positive rational determinant gives such a bound on their minimum. Use spectral interpolation
\[
 P_i=\prod_{\ell\ne i}\frac{G-\lambda_\ell I}{\lambda_i-\lambda_\ell},
 \qquad G^{-1/2}=\sum_i \lambda_i^{-1/2} P_i .
\]
Repeated eigenvalues are grouped: only distinct roots enter these products. The formulas need only polynomial bits even with exponentially small gaps, since each inverse gap has polynomial bit logarithm and only polynomially many factors occur. Rational Sturm interval refinement and square-root bisection supply those bits. This uses time polynomial in the input bits and the requested output precision, not in the numerical condition number.

To make the rounded bath matrix **exactly rational orthogonal**, factor the real orthogonal \(V\) by Householder reflections and a diagonal sign matrix. At each step on the remaining orthogonal matrix choose the reflection vector \(v=x+s_0 e_1\) for its first unit column \(x\), with \(s_0=\pm1\) chosen by a coarse approximation so that \(s_0 x_1\ge-1/4\). Its norm is bounded away from zero, and the exact reflection sends \(x\) to \(-s_0e_1\); recurse on the trailing matrix. Approximate each of these vectors by a rational vector, and use the exactly orthogonal formula \(I-2vv^T/(v^Tv)\) with that approximation. The exact underlying Householder formulas have bounded denominators and polynomially many steps, so polynomial-bit slack is enough to approximate all vectors to inverse-polynomial error (even a polynomial error amplification per step requires only polynomially many extra bits). Products of orthogonal factors telescope in Frobenius error. This produces a rational orthogonal approximation within, say, \(1/4\) of \(V\), with determinant known exactly. The total even determinant correction on the assembled blocks is a rational coordinate reflection if needed. If the residual is empty, omit these steps. The resulting \(R_0\) is exactly rational, even, and at a bounded Frobenius distance throughout.

## 3. Evaluate the bounded-distance remainder

As in the previous notes, write \(R=R_0 S\) and use the branch-safe constant-rank sign split of \(S\) in [the long-cat estimate](FactorLongCatDeterministicTransitions.md). It is valid because \(\|S-I\|_F\) is bounded independently of \(N\). The part remaining after removing the near-negative sign has a skew logarithm of bounded Frobenius norm, and its relative spin factor is the exponential of a bounded-Frobenius quadratic \(H\). On the **unrounded** input \(C\), partition into all original non-Gaussian blocks (including unmatched ones) and single occupation modes in the bath. The mixed block sizes have the same fixed maximum. The proof of exponential spectral tails for the centered \(H\) applies without a change: local terms are centered in their own product factors, the odd incidence exclusions are by fixed parity, and constant maximal block dimension bounds the comparison real Gaussian quadratic. Thus for fixed additive tolerance replace the exponential by a fixed-degree polynomial on \(C\) in norm, and include the constant-length Majorana product lifting the sign factor. There are polynomially many resulting Majorana words, each of constant length. Global spin and scalar centering phases do not affect the squared modulus.

It remains to evaluate each term with the possibly entangled rounded bath. Arrange both endpoints with matched blocks first and the residual last, as above. The even whole \(R_0\) is block diagonal at this stage. Its lift can be expressed via local even Gaussian or odd Pin factors, with an even number of odd factors. The twisted action of an odd factor is the corresponding odd real orthogonal map; its ordinary adjoint on its own local Majoranas differs by the known sign \(-1\). Embedded product factors yield the prescribed even global action; Jordan–Wigner prefixes on other definite-parity factors yield at most scalar signs. Thus all matched block matrix elements are constant-dimensional and factor. To see the same factorization for an inserted Majorana word, split its indices by the matched blocks and by the residual. Terms on the residual have only whole-block parity prefixes on the matched part; each prefix is a local known parity operator, so the matched part remains a product of local matrix elements.

The original residual endpoint is a fixed occupation word on its original bath together with a fixed number of unmatched local regular blocks. Expand those unmatched pure factors in the occupation basis; the number of terms is a constant by (2), and on either side the expanded words differ from a known reference bath word in at most a constant number of occupations. After applying any of the fixed-length inserted Majorana words the same bounded-distance statement holds, up to an explicitly known phase. We are left with residual Gaussian matrix elements \(\langle y|V|x\rangle\), where \(V\) is the residual Gaussian/Pin lift of \(R_0\), and all \(x\) lie at bounded Hamming distance from a known reference word \(x_0\).

These residual elements can all be evaluated **with a common phase convention** as follows.
1. The state \(|G\rangle=V|x_0\rangle\) is pure Gaussian of known (possibly odd) parity and covariance; it is enough to compute its occupation amplitudes up to one common phase. The corresponding exact rational action and the reference covariance give the transformed covariance directly.
2. Greedily choose conditional occupation prefix bits of probability at least \(1/2\). Pfaffians of the partial occupation projectors give these probabilities. The final reference amplitude \(a\) is nonzero with squared modulus at least \(2^{-s/2}\), where \(s\) is the number of residual Majoranas. Fix this amplitude positive. Every other amplitude is the Gaussian density entry \(\langle y'|G\rangle\langle G|a\rangle\) divided by \(|\langle a|G\rangle|\). These density entries are exact Wick matrix-unit queries as in [Gaussian covariance tree reconstruction](FactorGaussianCovarianceTreeReconstruction.md): a physical occupation matrix unit is an ordered product of Majorana linear forms (with Jordan–Wigner parity correction) and its expectation is a Pfaffian. Only polynomial-bit arithmetic and square roots are needed, including the accuracy needed for a possibly exponentially small anchor.
3. For \(x\) at bounded Hamming distance from \(x_0\), take a constant product of fixed Majoranas mapping \(x_0\) to \(x\) up to known phase. Conjugate this product through \(V\), expanding the resulting constant number of Majorana linear forms. Each expanded term queries one of the known-phase amplitudes of \(|G\rangle\), times the explicitly determined action on a Fock word. The number of terms is polynomial.

Pauli matrix elements on the matched blocks, exceptional factors and the residual anchors can be evaluated to sufficient precision for the polynomial number of summands. Degree, exceptional count and accuracy are fixed; coefficients and counts have polynomial magnitude or polynomial bit lengths as warranted by the rational expressions, and the anchor division costs only polynomial bits. This completes the near-region evaluation with a single common unknown global phase, which disappears on taking the squared modulus.

The source material may use effectively approximable rotations and amplitudes rather than exact rational ones. As in the midpoint note, rational rotation rounding of the overall Gaussian action suffices at inverse-polynomial precision because the small relative spin logarithm has a polynomial operator-norm Lipschitz factor. Local rational state rounding at fixed dimension preserves parity and can keep the promised gap at least \(\nu/2\); errors of the product states telescope. The bath preparations are part of the supplied Gaussian descriptions and can be rationally rounded with the other rotations. This establishes the asserted bit-time estimator, with no phase oracle or measurements.

## Prior art, validation, and limit of this result

[Amidi, Asadian and Moosavian](https://arxiv.org/html/2610.08723v1) study learning with weak Gaussian modes and connected block tensors from measurement data; they do not give this overlap screen, partial matching with unequal active counts, or a deterministic estimator of a specified transition probability. [Heo et al.](https://arxiv.org/html/2609.40187v1) give a randomized polynomial estimator at arbitrary four-mode even product endpoints, a broader weak-magic class at size four. The present proof addresses deterministic fixed accuracy, allows large entangled Gaussian baths given by their Gaussian preparations, and only promises a uniform connected quartic gap on the counted non-Gaussian blocks. Gaussian overlaps and phase conventions are standard; see [Dias and König](https://arxiv.org/abs/2307.12912). The common-phase residual reduction above uses the explicit rational covariance matrix-unit queries from the companion note rather than a phase-free overlap oracle.

Run `python3 verify_factor_regular_gaussian_baths.py` in normal Python, without -O. Small checks reproduce the rectangular mass/pair bounds, determinant correction and rational Householder operations, and a common-phase residual Gaussian anchor with different Fock inputs. The proof supplies the fixed-accuracy bit complexity, not the finite tests.
