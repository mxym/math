# Higher-cumulant overlap witnesses and deterministic active long-cat transitions

**Theorem.** Fix an even integer \(b\ge4\) and a positive additive tolerance \(\eta\). Let \(C,D\) be arbitrary products of normalized \(b\)-mode cats \(\alpha_j|0^b\rangle+\beta_j|1^b\rangle\) on their respective whole blocks, possibly after supplied local even Gaussian transformations. There is a uniform deterministic polynomial-bit-time additive estimator, to error \(\eta\), for the specified rank-one probability \(|\langle D|U|C\rangle|^2\) under any even fermionic Gaussian \(U\), including active pairing. Both endpoints may have arbitrarily weak or zero local magic; no lower bound on their occupations is assumed. The constants and polynomial exponent may depend on \(b,\eta\). As with the [four-mode theorem](FactorFourModeActiveDeterministicTransitions.md), this does not give an adaptive or sampling simulation, arbitrary correlators, a complex overall phase, or a resolution of P versus BQP. At \(b>4\) the theorem concerns the stated cat orbit, **not arbitrary local even states**.

The proof also gives a general dimension-independent inverse principle: for two Gaussian-rotated products of bounded-size parity eigenstates with squared overlap bounded below by a positive constant, **all fixed-order exterior cumulant discrepancies** are bounded in Euclidean norm, independently of how many blocks there are. The degree-four Wick witness is one instance. This enables a square-root-occupation signal at order \(b\), where the degree-four connected tensor of a long cat has only an order-\(p\) signal.

## 1. Cumulants and their normal-ordered observables

For an increasing subset \(I\) of Majorana indices, let \(c_I\) be its ordered Majorana product, with the empty product identity. Use exterior generators \(\theta_I=\bigwedge_{a\in I}\theta_a\), and choose \(\lambda=e^{i\pi/4}\). Form the operator-valued exterior series
\[
 W(\theta)=\sum_I \lambda^{|I|}c_I\,\theta_I .
\]
Coefficients commute with the formal exterior variables, and multiplication of operator coefficients, when used, is ordered. Each even-degree coefficient is Hermitian, since the reversal sign of \(c_I\) is \((-1)^{|I|/2}\) for even \(|I|\). For a parity eigenstate \(\psi\) write \(F_\psi=\langle W\rangle_\psi\) and \(K_\psi=\log F_\psi\), truncated at whatever fixed order is needed. These are scalar even formal series, \(F_\psi\) having constant one and \(K_\psi\) constant zero. All inverses, logs and exponentials are the finite nilpotent formal expansions; no analytic convergence is used. Degree two of \(K_\psi\) is the usual covariance, and degree four is the connected quartet, since the \(F_2\wedge F_2/2\) coefficient at a four-set is its covariance Pfaffian.

Define the operator-valued series normal-ordered at \(\psi\) by
\[
        N_\psi=F_\psi^{-1}W.
\tag{1}
\]
Its expectation on \(\psi\) is 1 as a formal series. Gaussian rotations carry each degree by its exterior representation, in \(W,F,K,N\): transformed Majoranas are orthonormal, so their product for distinct labels is exactly the exterior action, with no lower-degree contribution. The even scalar series commute and preserve the covariance of the construction.

Fix a product of pure fixed-local-parity factors, each on at most \(b_*\) modes. In its product coordinates we have \(F_\psi=\prod_j F_j\) where \(F_j\) is the local expectation series. To see it, odd counts on any local factor have zero expectation; Jordan–Wigner prefixes in the remaining even products cancel. We also have the **ordered** factorization of \(W\) by blocks (as a product of embedded operator-valued factors in their coordinate order), because the exterior factors and Majoranas are listed in the same block order. It follows that \(N_\psi\) factors in that order into the local normalized factors \(F_j^{-1}W_j\). The scalar \(F_j^{-1}\) is even, so moving it introduces no signs.

For any nonempty local subset, the local normalized coefficient has zero expectation on its reference, by (1). It has the parity of that subset: its terms differ in degree only by even integers. Thus when an embedded coefficient of \(N_\psi\) acts on the whole product, each block touched by its label is in the orthogonal complement of its local reference (or the action is zero). An odd local coefficient flips parity. An even one preserves parity and is centered. Jordan–Wigner prefixes at untouched sites are scalars and at touched sites do not affect this conclusion; on a fixed-parity reference or its same-parity descendant they also act by scalars. This argument works for odd local reference parities as well as even. Distinct touched sets of blocks give orthogonal vectors.

Let \(H^r_\psi(v)\) be the observable obtained by pairing a real \(r\)-form coefficient vector \(v\) with the \(r\)-th normal-ordered coefficients, for fixed even \(r>0\). There is a constant \(A_{b_*,r}\) with
\[
     \operatorname{sd}_\psi H^r_\psi(v)\le A_{b_*,r}\|v\|_2.
\tag{2}
\]
Indeed a fixed label of degree \(r\) touches at most \(r\) blocks; its operator norm is bounded by a constant depending only on \(b_*,r\). Each local inverse series has finitely many terms with bounds from local expectation coefficients of modulus at most one. For any one touched set there are at most \(\binom{2b_*r}{r}\) labels, so Cauchy–Schwarz on that set and orthogonality over the sets give (2). By equivariance the same bound holds on any Gaussian image of such a block product with its own normal ordering.

### The overlap-to-cumulant inverse

Suppose \(u,v\) are any two such Gaussian images; their product partitions may differ. Set \(\Delta=K_u-K_v\). For each fixed even \(r\) and each \(P_0>0\), there is a uniform constant \(C(b_*,r,P_0)\) such that
\[
 |\langle u|v\rangle|^2\ge P_0\quad\Longrightarrow\quad
          \|\Delta_r\|_2\le C(b_*,r,P_0).
\tag{3}
\]
Prove this by induction on even degrees. The formal identities are
\[
        N_v=e^\Delta N_u,\qquad
        \langle N_v\rangle_v=1,\qquad \langle N_v\rangle_u=e^\Delta .
\]
In degree \(r\), the last nonconstant expectation is \(\Delta_r+B_{<r}\), with \(B_{<r}\) a polynomial in the lower-degree differences. The induction bounds its norm. For precision about dimension-independence, whenever \(A\) and \(B\) are exterior forms of fixed degrees \(a,b\),
\[
 \|A\wedge B\|_2\le\sqrt{\binom{a+b}{a}}\|A\|_2\|B\|_2 .
\tag{4}
\]
This follows from Cauchy–Schwarz on each set split and summing the disjoint products. The dual contraction bound has the same factor. This controls all the lower-degree polynomials, independent of ambient dimension.

For the degree-\(r\) observable of \(N_v\) with coefficient vector \(f\), (2) bounds its standard deviation on \(v\). On \(u\), expand \(N_v=e^\Delta N_u\). The degree-\(r\) scalar multiplying \(N_u^{(0)}=I\) does not contribute to the variance, and all other scalar multipliers are lower-degree and bounded by (4) and induction. Their contractions into \(f\), followed by (2) on the resulting positive-degree observables, bound the standard deviation on \(u\) by \(O(\|f\|_2)\). Now choose \(f=\Delta_r\); the expectation difference is at least \(\|\Delta_r\|_2^2-\|B_{<r}\|_2\|\Delta_r\|_2\). The elementary normalized-state overlap inequality
\[
 \sqrt P\,|\langle H\rangle_u-\langle H\rangle_v|
       \le\sqrt{1-P}(\operatorname{sd}_u H+\operatorname{sd}_v H),
       \qquad P=|\langle u|v\rangle|^2
\]
follows by taking centered cross inner products. It bounds \(\|\Delta_r\|_2\) after division if it is nonzero. In degree two \(B_{<r}=0\), starting the induction. This proves (3). The constants can be chosen explicitly by these finite recursive inequalities, so (3) supplies deterministic screening tests, not just existential compactness.

## 2. A long cat has a high-order weak-magic response

It suffices to treat \(b\ge6\) even here; the four-mode theorem covers \(b=4\). By a local even particle-hole complement if needed (since \(b\) is even) and by a local phase rotation, take each canonical cat to have \(p=|\beta|^2\le1/2\). Let \(g=2|\alpha\beta|\), \(J\) its vacuum complex structure, and \(r=b/2\ge3\). In degrees below \(b\) the expectation series is the same as for the diagonal mixture of empty and full words, since a Majorana monomial must flip all \(b\) occupations to connect the two words. Its diagonal contribution in all degrees is
\[
        F_{\rm diag}=(1-p)e^J+p e^{-J},
\tag{5}
\]
where \(J\) is also written as its exterior two-form. Wick holds for both words separately. The first off-diagonal contribution is in degree \(b\), with one Majorana on each mode. In complex single-particle coordinates it is the sum of a holomorphic volume and its complex conjugate, with coefficient modulus \(2^{r-1}g\) on the normalized holomorphic volume. This follows by inserting the normalized combinations of the two Majoranas of a mode, which equal \(\sqrt2\) times creation or annihilation, and evaluating \(\langle a_1^\dagger\cdots a_b^\dagger\rangle\) in the two-word state. The common degree phase is immaterial.

The degree-\(b\) cumulant is exactly the sum of that volume term and \([\log F_{\rm diag}]_b\): the higher-degree factors in \(F_{\rm diag}^{-1}\) cannot affect the first off-diagonal degree. The diagonal term is a scalar polynomial in \(p\) times \(J^{\wedge r}\), with value zero at \(p=0\); this follows by the finite expansion of the logarithm in the single two-form \(J\). At fixed \(b\), its corresponding operator norm in the flattening below is bounded by \(C_b p\), with a computable constant: expand \(J+\log(1+p(e^{-2J}-1))\) to degree \(b\) and bound the sum of absolute polynomial coefficients.

For a \(2r\)-form \(T\) define the real flattening on \(\Lambda^r\) by \(Q_T(I,L)=T_{I,L}\) in increasing \(r\)-set bases. It satisfies \(\|Q_T\|_F^2=\binom{2r}{r}\|T\|_2^2\) by ordered label splits, and is equivariant under exterior rotations. It may be skew for odd \(r\); we use \(Q_TQ_T^T\). Let \(\mathcal A_r\) be the real subspace whose complexification is \(\Lambda^{r,0}\oplus\Lambda^{0,r}\) in the \(2b\)-dimensional real block. Its dimension is \(m_r=2\binom b r\). The volume response has exactly this support and every singular value on \(\mathcal A_r\) has modulus \(2^{r-1}g\), since exterior pairing by a normalized top holomorphic volume sends each \(r\)-set to its complementary \(r\)-set with unit modulus (and similarly for its conjugate). This statement also follows by using the Hermitian complexified pair basis: the bilinear volume couples complementary holomorphic words and vanishes on all mixed words, so the real operator exchanges the appropriate conjugate sectors isometrically up to scale. The diagonal term preserves \(\mathcal A_r\) and its orthogonal complement: it is invariant under the \(U(1)\) center of the unitary group commuting with \(J\), and characters \(\pm r\) are distinct from all the mixed-degree characters. Therefore for a sufficiently small fixed computable threshold \(p_*>0\), chosen at most \(1/4\), there is \(c_b>0\) such that on **weak** blocks \(p\le p_*\),
\[
        Q_{K_b}Q_{K_b}^T \succeq c_b p\,P_{\mathcal A_r}.
\tag{6}
\]
Indeed on that subspace the singular lower bound is \(2^{r-1}g-C_b p\), at least a positive constant times \(\sqrt p\) for the chosen threshold, since \(g^2\ge2p\). The \(p=0\) assertion is automatic. The lower bound is unaffected by a local phase.

For **heavy** blocks \(p\ge p_*\), use the degree-four tensor on its full pair space instead. At \(b\ge6\) the connected quartet has only the coefficient \(g^2\) times the complete-mode-pair four-form. The pair matrix consists of the complete graph on the \(b\) whole-mode pairs and signed two-vertex matchings on pairs joining distinct physical modes, as in [the midpoint proof](FactorMidpointWickRegularTransitions.md). All its singular values on the full local pair space are at least \(g^2\ge2p_*\), so its squared response is at least \(4p_*^2\) times that projector. No global regularity premise is needed; these are just two separate probes for heavy and weak blocks.

## 3. Exterior projection and a gap-free weighted match

Let a single source block be carried by the orthogonal Majorana action into the target modes. The target-coordinate projectors pulled back to this block give real symmetric contractions \(B_i\succeq0\), \(\sum_i B_i=I\). Set \(w_i=\operatorname{Tr}B_i/(2b)\). For the weak probe \(\mathcal A_r\),
\[
    \operatorname{Tr}(P_{\mathcal A_r}\wedge^r B_i)
             \le m_r w_i^r .
\tag{7}
\]
Indeed in the complexification, compress \(B_i\) to either of the \(b\)-dimensional one-particle holomorphic and antiholomorphic spaces. They are conjugate positive contractions, each of trace \(\operatorname{Tr}B_i/2\). The compression of \(\wedge^r B_i\) to the pure holomorphic exterior power is the exterior power of that compressed one-particle operator: its matrix entries are determinants of the compressed overlaps. The trace is the \(r\)-th elementary symmetric function of its eigenvalues. For nonnegative eigenvalues it is at most \(\binom b r(\operatorname{Tr}B_i/(2b))^r\) by averaging pairs of eigenvalues at fixed sum (the term in their product is nonnegative, so smoothing cannot decrease it). Apply this to both conjugate spaces for (7). Thus with \(M=\max_i w_i\), loss out of all target pure-block exterior sectors is at least \(m_r(1-M^{r-1})\ge m_r(1-M)\). For the full pair probe at heavy sites, the same argument without complex splitting gives loss at least \(\binom{2b}2(1-M)\), using \(r=2\) and the full \(2b\)-dimensional space.

Use (3) to screen at a fixed probability scale below the accuracy: the covariance and degree-four and degree-\(b\) cumulant discrepancies of \(UC,D\) are all bounded when their overlap is substantial. Use exact or suitably rounded rational arithmetic on those arrays; they have polynomial size at fixed \(b\). After screening, compare the transported source flattenings to the target flattenings. The target cumulants are sums of tensors wholly within coordinate blocks by the product logarithm, so the projection of their flattenings out of all target-block exterior spaces vanishes. The squared norm of the resulting projected source is bounded by the squared Frobenius norm of the flattening difference. Because source blocks have orthogonal exterior support, (6), (7) lower-bound this square by a positive constant times \(\sum_{\rm weak}p_j(1-\max_iw_{ij})\). The degree-four heavy probe likewise bounds \(\sum_{\rm heavy}(1-\max_iw_{ij})\). The reverse application to \(R^T\) bounds the corresponding row costs. Here \(w_{ij}\) is the normalized squared block Frobenius mass and is doubly stochastic. We have obtained bounded costs
\[
 \sum_j p_j(1-\max_iw_{ij})=O(1),\qquad
 \sum_i p'_i(1-\max_jw_{ij})=O(1),
\tag{8}
\]
plus bounded unweighted loss on the heavy sites. In particular, match \(w_{ij}>1/2\) and all unmatched occupation weight is bounded on either endpoint. No assumption on the smallest positive occupation appears.

## 4. Transfer to the active weighted algorithm

The rest of [the four-mode active proof, §§3–5](FactorFourModeActiveDeterministicTransitions.md) uses only a fixed local dimension, canonical vacuum-dominant cats, a bound on the covariance discrepancy, and the weighted costs (8). For clarity, its steps in the present general size are as follows; each \(8\) in the local Majorana sizes is replaced by \(2b\).

1. Complete the matching by arbitrary whole-block coordinate permutations. Use a full real polar on a matched pair if either endpoint occupation is at least \(p_*\); use a complex-linear polar on the other matched pairs. If the total determinant needs correction, one heavy block suffices and costs a constant: the other factors have even orientation because they are unitary complex maps or whole-mode permutations. Heavy matched pairs have aggregate bounded unweighted off-block mass by (8) and \(p_*>0\). Heavy unmatched count is bounded by (8). With weak block covariance \(z_jJ\), \(z_j=1-2p_j\ge1/2\), the anti-complex part \(B^-_{ij}\) between weak blocks is bounded by the covariance defect, since it is scaled by \(z_j+z'_i\ge1\) in \(B_{ij}\Gamma_j-\Gamma'_i B_{ij}\) and orthogonal to the complex-linear part. Thus the relative orthogonal action has bounded global anti-complex Frobenius defect, and weighted squared distances to the identity are bounded on both endpoints (weak weights \(p_j\), heavy weights 1).
2. Polar round the relative complex-linear contraction to a complex unitary, with trace-norm error at most its squared missing mass, hence a constant. Its logarithm has bounded weighted chord-square cost and operator norm at most \(\pi\). The means on the two products are bounded: matched diagonal blocks are Hermitian up to tolerable rational net error, unmatched weights sum to a constant, and the nuclear-norm polar error plus \(|\theta-\sin\theta|=O(|e^{i\theta}-1|^2)\) bounds the residual mean. The rounded target is still a product, with weak cats and arbitrary fixed-parity heavy factors. The bounded-Frobenius active remainder is obtained by dividing out this passive unitary. The needed bit operations (fixed local rational nets, full complex polar with exact kernel grouping, rational unitary approximation, principal cos/sin phase resolution, and constant-rank real split) are precisely the ones proved there. They are polynomial at fixed \(b\).
3. For the passive lift use the weighted sector moment bound for general heavy parity factors and weak cats. Local creation/annihilation maps are contractions, or annihilation is additionally weighted by \(\sqrt p\) on a weak cat; dimensional constants may be replaced by those for \(b\). The odd-defect CAR swaps and bounded support transfers do not depend on \(b=4\). For the small active lift, the branch factor is a constant product of Majorana linear forms and the remaining logarithm has bounded coefficient Frobenius norm. Use its centered exponential moments on the source. Centering the same generator on source or target differs by a bounded scalar, because the total covariance discrepancy and the covariance effect of the weighted passive change on \(J(I-2P_{\rm occ})\) are bounded. The active operator on a fixed number of relative-defect sectors also has uniformly bounded norm after centering, by the fixed-size support-transfer estimate (9) of that proof. No condition on the local heavy factors besides parity is used.
4. Approximate the passive phase by a fixed-degree weighted polynomial on the target and the active phase by another on the source. The target after the adjoint passive polynomial is in a fixed number of relative-defect sectors; the branch product adds only a fixed count, and the active polynomial adjoint is bounded on those sectors. Thus this composed adjoint has bounded norm and permits truncating the unmatched input occupation list to a fixed number of occupied blocks by Markov's inequality, without discarding the untruncated product target. Evaluate the polynomial number of fixed-length Majorana words as products of local Pauli matrix elements and sparse unmatched coefficient queries. This gives the same uniform deterministic additive estimate with coefficient precision polynomial in the input length. Neither the passive nor the active polynomial is asserted to approximate the full Fock-space operator norm.

These arguments work with inputs having effectively approximable amplitudes or gates. Since \(b\) is fixed, a supplied cat/rotation description can be rounded at inverse-polynomial precision and constant-step error allowances; occupation probabilities can be chosen exactly no larger than \(1/2\) after a local even complement. Products telescope, and a small Majorana action error changes the spin action up to phase by at most a polynomial factor. If only local amplitudes on the promised cat orbit are supplied, a fixed-dimensional rational net of Gaussian rotations and normalized two-word coefficients recovers a fit up to phase to the same required accuracy. In contrast to the four-mode theorem we do not assert that arbitrary local states have such a fit at \(b>4\).

## Context and reproducibility

Grassmann logarithms and fermionic cumulant normal ordering are standard; see for example [Coffman, Smith and Gao, arXiv:2501.06179](https://arxiv.org/abs/2501.06179) for fermionic characteristic functions and cumulants, and [Reduced Density Matrix Cumulants: The Combinatorics of Size-Consistency and Generalized Normal Ordering](https://par.nsf.gov/servlets/purl/10199062) for general normal-ordering context. The overlap inverse here uses the dimension-independent block-support variance of the normalized operator coefficients and the ratio of two reference series. [Heo et al., arXiv:2609.40187v1](https://arxiv.org/html/2609.40187v1) treat the randomized four-mode case; [arXiv:2604.26813v1](https://arxiv.org/html/2604.26813v1) treats randomized passive single-pair geminal block families, distinct from the empty/full cat with active evolution here. We do not claim novelty of the cumulant definitions, Wick formulas or pure exterior projection inequalities.

Run `python3 verify_factor_higher_cumulant_transitions.py` in normal Python, without -O. It tests finite Grassmann expansions and their reference-ratio transport, local higher-order volume responses for weak cats, and the exterior projection bounds in small rational examples. Scaling and uniform bit cost are from the proof, not a claim of finite exhaustive verification.
