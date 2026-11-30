# Incidence zero-free relative estimates and the actual read-three threshold

**Results.** (i) A simple incidence disk criterion yields deterministic **relative** estimates for some uniform phase ANFs beyond total read twice, even with read-three variables and with no lower bound on the signed bias. (ii) There is a complementary sharp obstruction to merely extending the previous [read-twice theorem](FactorReadTwiceBooleanPhases.md) by one occurrence: the standard physically normalized \(P\)-versus-\(BQP\) decision signal can already be represented by a total-read-three ANF with pairwise **disjoint cubic monomials**, a **quadratic forest**, and every read-three variable appearing only inside that forest. Computing the exact sign class without a physical-gap promise is PP-complete even under those restrictions. An arbitrary-read-three signed relative scheme would therefore be much stronger than the restricted estimate below.

[Montanaro](https://arxiv.org/abs/1607.08473), Proposition 1 and Proposition 7, already provides the circuit/ANF correspondence and three-occurrence hardness by inserting two Hadamards between gates. We do not claim the plain occurrence-three phenomenon as new. The particular extra restrictions here come from an explicit copy forest that places all three-read incidences outside the disjoint cubic ports, while keeping the *actual* normalization visible.

## 1. The dual incidence polynomial at arbitrary occurrences

Let \(f=\sum_{v\in V}\prod_{i\in S_v}x_i\) in square-free ANF (a constant only contributes a known sign). Write \(k_v=|S_v|\) and \(d_i\) for the number of monomials containing variable \(i\). Variables which do not occur are irrelevant. Select a set \(A\) of monomials in the expansion of the factors \(1-2\prod x_i\). The normalized bias is
\[
 \sum_{A\subseteq V}\prod_{v\in A}\lambda_v
          \prod_i 2^{(|\{v\in A:i\in S_v\}|-1)_+},
 \qquad \lambda_v=-2^{1-k_v}.
\]
The factor counts a selected variable's averaging probability only once, no matter how many selected monomials contain it.

Introduce a separate incidence variable \(z_{i,v}\) for each \(i\in S_v\). At each \(i\) use the symmetric multiaffine polynomial
\[
 g_{d_i}(z_1,\ldots,z_{d_i})=\frac{1+\prod_{j=1}^{d_i}(1+2z_j)}2 .
\]
Its coefficient at a nonempty local subset of size \(k\) is exactly \(2^{k-1}\). On the diagonal its nearest root has modulus
\(\rho_{d_i}=\sin(\pi/(2d_i))\), by \((1+2z)^{d_i}=-1\). The [Grace–Walsh–Szegő coincidence theorem](https://annals.math.princeton.edu/2009/170-1/p14) gives zero-freeness throughout the product of open disks \(|z_j|<\rho_{d_i}\): the domain is a convex circular disk and the polynomial is symmetric multiaffine. The radius is sharp for the local polynomial because the nearest diagonal root is present.

In \(\prod_i g_{d_i}\), at each monomial \(v\) retain only terms that choose either all incidences \(z_{i,v}\), or none, and replace the product of all of them by one variable \(t_v\). This is repeated disk [Asano contraction](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p16-p.pdf), with an elementary disk proof: if \(A+Bz_1+Cz_2+Dz_1z_2\) is nonzero for \(|z_j|<r_j\) with other variables fixed, the quadratic \(A+(B r_1+C r_2)w+D r_1r_2 w^2\) has no root in the unit disk. The product of its roots implies \(|D|r_1r_2\leq |A|\), so \(A+Dt\) is nonzero for \(|t|<r_1r_2\). The case of a missing top term is immediate. Apply the same argument while fixing other variables in their allowed open disks. After contraction at every \(v\), the resulting multiaffine selection polynomial \(P(t)\) is nonzero when
\[
 |t_v|<R_v:=\prod_{i\in S_v}\rho_{d_i}\quad\text{for every }v,
\]
and its evaluation at \(t_v=\lambda_v\) is the desired signed bias, up to the known constant sign. No graph planarity or variable-weight approximation is used for this radius certificate.

## 2. A relative FPTAS when incidence slack also controls enumeration

Suppose one has positive integer site weights \(w_v\) with
\[
 |\lambda_v|\leq R_v\,2^{-w_v/2},\qquad
 \deg_{\rm overlap}(v)\leq D w_v
\]
for some fixed \(D\), and that their sum is polynomial in the input. The overlap graph has one vertex per monomial, joining co-occurring monomials through a shared input variable. Then \(P(t_v=z^{w_v}\lambda_v)\) has constant one and is nonvanishing at every \(|z|<\sqrt2\). Its logarithm can be truncated to degree \(m=O(\log(\sum_v w_v/\varepsilon))\) at one, with absolute log error \(O((\sum_v w_v) 2^{-m/2})\), by the root expansion. The real polynomial at \(z=1\) is positive, so the exact sign comes only from the ANF constant.

For the algorithm, turn each vertex of the overlap graph into a path with a port per incident edge, using at most \(\max(1,\deg v)\leq\max(1,D)w_v\) proxies. The new graph has degree at most three. Every connected support of weight at most \(m\) lifts to a connected union of at most \(\max(1,D)m\) proxies. Enumerate those unions in polynomial time by rooted walks as in the [weighted read-twice algorithm](FactorReadTwiceBooleanPhases.md). For each small retained support compute its subset-restricted \(P\)'s by direct selection sums; the incidence multiplicities in Section 1 are computed from the input. Use the same connected Möbius logarithm identity: restrictions to disjoint overlap components factor, and a term covering a support pays at least its total weight in \(z\)-degree. All coefficients here are rational dyadics before the formal logarithm. Their exact truncations and the final exponential need only polynomial bit precision, since the root bound yields \(O(\sum w_v)\) bounds on the absolute analytic logarithm. This gives relative error \(\varepsilon\) without a lower bound on the bias. If a representation carries a known physical prefactor \(\Gamma\) and the actual magnitude \(|\Gamma\beta|\leq1\), the same estimator has physical absolute error at most \(\varepsilon\), including for exponentially small raw bias.

For total read at most three, \(\rho_1=1,\rho_2=1/\sqrt2,\rho_3=1/2\). If a monomial contains \(a_v\) read-once and \(b_v\) read-twice variables, the criterion becomes
\[
 2a_v+b_v\geq3,\qquad w_v=2a_v+b_v-2.
\]
A fixed degree bound ensures the overlap-degree hypothesis. This certifies some mixed read-three systems, but not the neutral equality cases \(2a_v+b_v=2\) in general. The all-read-twice quadratic-chain neutral case was specifically handled by the earlier theorem. The uniform phase sums here need not be Boolean quadratics, and the estimator does not insert an exponentially small \(\varepsilon/\Gamma\) tolerance.

## 3. Exact reduction to disjoint cubics and a quadratic copy forest

Start with an arbitrary explicit cubic-or-less ANF \(f\), with its known physical prefactor if supplied. We may ignore absent variables. First promote every nonempty monomial to a cubic by adding fresh distinct leaves \(z\) as necessary, and for each new leaf include an independent pin \(\alpha+\alpha z\). Averaging the new pin multiplier \(\alpha\) imposes \(z=1\). Averaging its uniform leaf then accounts for a factor \(1/2\) in the raw normalized sum. No two padded monomials use the same new leaf.

Next, for each original input variable with \(r\geq1\) occurrences, take a separate tree with \(r\) designated leaves and maximum degree three; use one vertex for \(r=1\), an edge for \(r=2\), and a full trivalent tree for \(r\geq3\). A different leaf is used for each original occurrence. Introduce a separate multiplier \(y_e\) for each tree edge \(e=(p,q)\), and include the two quadratic monomials \(y_e x_p+y_e x_q\). Averaging over \(y_e\) imposes \(x_p=x_q\) exactly. On all equalities the whole tree has one free uniform bit, and under the original uniform distribution on its vertices the equality probability is \(2^{-(|V_{\rm tree}|-1)}\). This is precisely a simultaneous affine Gaussian elimination, not a probabilistic approximation.

The final polynomial \(F\) has the following syntactic properties:
- every nonconstant monomial has degree at most three, and all cubics are pairwise disjoint;
- its graph of quadratic monomials is a disjoint union of **subdivided copy trees** and individual pin edges;
- every variable occurs at most three times. Read-three variables are non-leaf tree vertices, so all their occurrences are quadratic. Tree multipliers occur twice. Every cubic leaf occurs in at most one additional quadratic monomial, and the only new linear monomials are at pins.

The construction is linear in the number of written occurrences. Let \(s\) be the sum of the numbers of copy edges and the numbers of pin leaves. The exact identity is
\[
 \beta(F)=2^{-s}\beta(f),\qquad
 \Gamma'\beta(F)=\Gamma\beta(f),\ \ \Gamma'=2^s\Gamma.
\]
Thus disjoint cubic support and simple quadratic-side treewidth do not remove the normalization issue. In this normal form eliminating the quadratic copy constraints simply **reconstructs** the arbitrary original cubic interactions. The individual cubic factors all have sufficiently low incidences for the strict disk test; violations are confined to the quadratic/linear auxiliary portion (the linear pins themselves can first be eliminated).

For standard \(BQP\), take the actual circuit echo \(\langle0|U^\dagger Z_t U|0\rangle=1-2p_{\rm accept}\), with known computational input flips included in \(U\). The bounded-arity Hadamard/phase path representation supplies a cubic ANF and a dyadic physical prefactor (Montanaro's correspondence). The usual [real universal gate set](https://arxiv.org/abs/quant-ph/0301040) \(H,\mathrm{Toffoli}\) is available by \(H\)–CCZ–\(H\) on the target, and a complex circuit can first be represented by its standard realification with one extra rebit. The echo biases are promised in opposite constant-sign ranges. The copy transform preserves these actual quantities, with a polynomial written exponent for the new prefactor. Therefore a deterministic polynomial signed additive estimate at the physical gap on this restricted read-three form would imply \(P=BQP\).

Without the constant-gap promise, the sign problem \(\beta(F)>0\) on this form is PP-complete. It lies in PP because checking the phase on a uniform random assignment is a polynomial-time Boolean computation. For hardness, use a polynomial-time classical Boolean verifier for an arbitrary PP computation. Reversibly compute the verifier on a uniform data register, apply the sign of its (possibly complemented) output, and uncompute. Hadamards before and after make the all-zero transition its exact normalized bias. This uses ordinary polynomially many classical reversible gates and Hadamards, hence the same cubic path expansion, then the copy transform. The positive-sign condition distinguishes the strict majority, with ties correctly at zero. Thus a signed relative FPTAS for all these ANFs, including zero inputs, would yield \(P=PP\). This PP statement is **not** claimed under a constant physical-gap promise.

The positive disk criterion and the copy-forest barrier give different information: incidence slack can certify signed *relative* contraction beyond the read-twice regime, but changing only the cubic/graph sparsity description cannot by itself handle the original bounded-error quantum decision problem. Neither an estimator for the missing copy-constrained general case nor a separation is proved here.

**Checks.** Run `python3 verify_factor_incidence_phase_threshold.py` normally next to the earlier echo checker. It validates 150 explicit copy forests with 81 full exhaustive normalization identities, checks the true cubic-incidence polynomial of a connected strict read-three example, and verifies that an actual three-qubit CCZ/H physical bias of one half remains one half after the forest encoding. The uniform zero-free criterion uses the stated analytic theorem, not a finite root search.
