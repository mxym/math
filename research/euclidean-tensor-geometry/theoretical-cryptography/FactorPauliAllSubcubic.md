# Additive transition amplitudes on every simple subcubic Pauli flip graph

Let \(V=\prod_e (I+i\tau_eP_e)/\sqrt{1+\tau_e^2}\) be an explicitly ordered product of Hermitian Pauli rotations with rational \(\tau_e\) of arbitrary magnitude. Every \(P_e\) flips two computational coordinates, and its \(Z\)-mask can have arbitrary support. Distinct gates must have distinct unordered flip pairs, so their flip graph is simple; suppose its maximum degree is three. For any specified computational basis input and output, the complex transition amplitude has a deterministic approximation to absolute error \(\varepsilon\) in \(\operatorname{poly}(L,1/\varepsilon)\) bit time, where \(L\) is the bit input length. There is **no** restriction on the number of \(K_4\) components, the Pauli order, the commutation graph, the input or output weight, the rotation angles, or the treewidth of the flip graph.

This completes the simple subcubic case left open by the [fractional information-packing theorem](FactorPauliInformationPacking.md). The new step uses the quadratic nature of the ordered Pauli phase. In particular we are **not** extending its broader arbitrary nonlinear diagonal-phase interface to circuits with arbitrary many \(K_4\)'s. We estimate one specified matrix entry, not an entire sample distribution or an arbitrary output marginal, and no statement equating P and BQP follows.

## 1. Reduction to \(K_4\) cells

Expand each rotation by a selector \(s_e\). The output constraint is \(Xs=b\), where \(X\) is graph incidence and \(b\) is the output mask relative to the input. Each feasible branch has absolute weight
\[
 w(s)=\prod_e\sqrt{\mu_e(s_e)},\qquad
 \mu_e(0)=\frac1{1+\tau_e^2},\quad \mu_e(1)=\frac{\tau_e^2}{1+\tau_e^2}.
\]
Its unit phase is \(i^{Q(s)}\) where \(Q\) is an integer polynomial modulo four with arbitrary linear coefficients and **even** quadratic coefficients. Explicitly the gate \(P_e=i^{u_e}X^{x_e}Z^{z_e}\) contributes its own \(u_e+1\) and the sign of \(\tau_e\), ordered products contribute \(2\,z_e^Tx_f\,s_es_f\) for \(e<f\), and the input string gives another even linear phase. Zero-weight branches can be assigned any phase. After substituting any affine binary parametrization of \(s\), the form of \(Q\) is preserved: an XOR written modulo four has degree at most two with even quadratic coefficients, and a term with factor two needs only its binary value.

The computation is zero if there is no feasible selector. The affine selector space otherwise factors over graph components, **but phases need not factor over them**. Any \(K_4\) subgraph is an entire connected component by the degree bound. Separate these components and call everything else the remainder. By the packing theorem, remainder branch magnitudes have total mass at most one and all but mass \(\varepsilon/8\) can be covered by a polynomial-size list of remainder selectors. The \(K_4\) cell analysis below also gives mass at most one per cell, so omitting those remainder branches changes the full amplitude by at most \(\varepsilon/8\) even when there are arbitrary phases between all components. Fix one retained remainder selector temporarily, keeping its full effect on the phase on the other components.

## 2. The local \(K_4\) distribution and its two regimes

On a \(K_4\) with vertices \(0,1,2,3\), let \(x=(s_{01},s_{12},s_{23})\) be the three bits on one path and \(y=(s_{02},s_{03},s_{13})\) those on the complementary path. Both paths are information sets for the cycle space. For each consistent syndrome we have, over \(\mathbb F_2\),
\[
    y=(x_2+x_3,\ x_1+x_2+x_3,\ x_1+x_2)+c ,                 \tag{1}
\]
where \(c\) is fixed. This is invertible. Write \(P(x)\) for the product of the three \(\mu\)-probabilities on the first path and \(T(y)\) for the other product. Thus \(P\) and \(T\circ(1)\) are both probability distributions on the eight codewords. The actual branch magnitude in this cell is \(W(x)=\sqrt{P(x)T(y)}\). Let
\[
       \gamma=\sum_x W(x)\le1,\quad d=1-\gamma^2,\quad
       \nu(x)=W(x)/\gamma \quad(\gamma>0).
\]
The inequality is Cauchy–Schwarz. All comparisons for \(d\) and all probabilities \(\nu\) can be computed exactly rationally: every \(W(x)\) is a rational numerator, the product of selected \(|\tau|\)'s, divided by the **same** positive \(\sqrt{\prod_e(1+\tau_e^2)}\). A zero \(\gamma\) makes the whole amplitude zero.

The following dichotomy, with deliberately loose fixed constants, is useful. Call a cell "good" if \(d\le10^{-10}\). Let \(m_1,m_2,m_3\) be the means of \((-1)^{x_i}\) under \(P\). A good cell is treated in one of two ways:

* If \(|m_1|,|m_3|<1/2\), its density \(D(x)=8\nu(x)\) relative to the uniform law satisfies \(|D(x)-1|\le30\sqrt d\) pointwise, and \(\mathbb E_{\rm unif}(D-1)^2\le900d\).
* Otherwise \(P\) has a preferred word \(x^*\) given by the more likely value of every \(x_i\); for all \(x\ne x^*\), \(\nu(x)\le10 d^{3/2}\). In particular \(\sum_x \nu(x)^{2/3}\le1+40d\).

Here is the quantitative proof. Put \(\delta=\sqrt d\). The total variation distance of \(P,T\circ(1)\) is at most \(\delta\): apply Cauchy–Schwarz to \(|P-T|=|\sqrt P-\sqrt T|(\sqrt P+\sqrt T)\). Each sign expectation under the two laws differs by at most \(2\delta\). Under \(T\) the three \(y\)-signs are independent. Under \(P\) their means, up to the fixed signs from \(c\), are \(m_2m_3,m_1m_2m_3,m_1m_2\). Comparing the first pair, the last pair and the triple joint moments to the products of their marginals gives
\[
 \begin{split}
 |m_1|(1-m_2^2m_3^2)&\le6\delta,\\
 |m_3|(1-m_1^2m_2^2)&\le6\delta,\\
 |m_2|(1-m_1^2m_2^2m_3^2)&\le8\delta.                         \tag{2}
 \end{split}
\]
For example the first two binary \(y\) rows xor to \(x_1\), and their means multiply to \(m_1m_2^2m_3^2\) with the same fixed sign. Each difference of joint moments costs at most \(2\delta\), and replacing the individual factors costs at most \(2\delta\) per factor. The xor of all three rows is \(x_2\); this gives the last line.

In the first case of the dichotomy, the denominators in the first two lines give \(|m_1|,|m_3|\le8\delta\), and the last line gives \(|m_2|<9\delta\). The density \(8P\) differs from 1 by at most \(28\delta\), since it is a product of three factors \(1\pm m_i\) and \(\delta\le10^{-5}\). The \(T\)-marginal sign means are at most \(3\delta\) in absolute value by the bound \(2\delta\) and the corresponding \(P\)-products. Hence \(8T(y)\) differs by at most \(10\delta\). Their geometric mean \(8W\) differs by at most \(28\delta\), and division by \(\gamma\ge1-d\) gives the stated \(30\delta\) bound for \(D\).

In the second case, if \(|m_1|\ge1/2\), the first line of (2) gives \(|m_2|,|m_3|\ge1-12\delta\). This makes \(|m_3|>1/2\), so the second line gives the same estimate for \(|m_1|\). The argument is symmetric if we start with \(|m_3|\ge1/2\). Put \(p=1-P(x^*)\) and \(q=1-T(y^*)\) with \(y^*\) the image in (1). Then \(p\le18\delta,\ q\le p+\delta\le19\delta\), and each bit's local probability of disagreeing with its preferred value is at most the corresponding \(p\) or \(q\). In particular \(y^*\) is also the preferred word of \(T\). For \(x\ne x^*\), at least two coordinates differ on one of the two sides: if only one differs in \(x\), the corresponding column of (1) has at least two ones. At least one coordinate differs on the other side since (1) is invertible. Consequently \(W(x)\le(p+q)^{3/2}\) for each such \(x\). With \(p+q\le37\delta\), the total tail is at most \(7(p+q)^{3/2}\le(p+q)/4\), using the chosen cutoff. The preferred coefficient obeys \(\sqrt{(1-p)(1-q)}\le1-(p+q)/2\). Adding proves \(\gamma\le1-(p+q)/4\), so \(p+q\le4(1-\gamma)\le4d\). Dividing the pointwise tail bound by \(\gamma\ge1-d\) gives \(10d^{3/2}\). Taking two-thirds powers and summing the seven tail terms plus the preferred term gives the \(1+40d\) bound. This includes \(d=0\); then the local saturation is either a uniform weight or a single deterministic word.

## 3. A Fourier-rank bound for the near-uniform part

We record the calculation needed to avoid a quasipolynomial or randomized step. Let \(\nu_j\) be independent laws on three-bit blocks, let \(D_j=8\nu_j\), and write
\[
 S_2=\sum_j \mathbb E_{\rm unif}|D_j-1|^2,\qquad D=\prod_jD_j .
\]
Let \(\phi(x)=i^{Q(x)}\) be any phase of the form in Section 1 on these blocks, with other selector choices fixed. Its Fourier transform (normalized averaging on uniformly random bits) has an affine support of dimension \(r\), with magnitude \(2^{-r/2}\) on every point of that support. To see this, let \(q(x)=Q(x)-Q(0)\). Using binary addition of the arguments, there is a symmetric binary matrix \(B\), diagonal allowed, such that
\[
                q(x+h)-q(x)=q(h)+2x^TBh\pmod4 .
\]
The diagonal comes from the parity of the linear coefficients, and off-diagonal entries from the even cross coefficients. Averaging the squared Fourier modulus by pairs of inputs gives
\[
       |\widehat\phi(u)|^2
           = 2^{-N}\sum_{h\in\ker B} i^{q(h)}(-1)^{u^Th},
\]
where \(N\) is the number of bits in these blocks. On \(\ker B\), \(q\) is additive by the displayed polarization identity and even because every element has additive order at most two, so \(i^{q(h)}\) is a binary character. Thus \(r=\operatorname{rank}_{\mathbb F_2}B\), and the support consists of the \(u\)'s agreeing with that character on \(\ker B\). The support or one of its affine information sets is found by binary linear algebra.

By Parseval on a single block, and by positivity of its probability distribution, every nonconstant coefficient of \(D_j\) has modulus at most
\[
 t_j=\min\{1,\sqrt{\mathbb E_{\rm unif}|D_j-1|^2}\},
 \qquad \widehat D_j(0)=1 .
\]
Choose \(r\) information coordinates of the affine Fourier support. If a choice of projection pattern uses any nonzero bit in block \(j\), the whole block is nonzero and its coefficient has modulus at most \(t_j\). If it uses none, we can bound by one regardless of the other coordinates of the full Fourier word. A block with \(r_j\) information coordinates contributes at most \(1+(2^{r_j}-1)t_j\) upon summing its projected choices. Blocks with \(r_j=0\) do not cost anything. Therefore
\[
 \begin{split}
  |\mathbb E_\nu \phi|
    &\le 2^{-r/2}\prod_{j:\ r_j>0}(1+(2^{r_j}-1)t_j)\\
    &\le 2^{-r/2}\exp(7\sqrt{rS_2}).                           \tag{3}
 \end{split}
\]
We used that there are at most \(r\) blocks meeting the information set and Cauchy–Schwarz. This takes into account the *true* Fourier support size, not an enumeration of all low-weight characters.

For a target error \(\eta\), if \(r\ge3136S_2+8\lceil\log_2(1/\eta)\rceil\) then \(7\sqrt{rS_2}\le r/8\), and since \((\log 2)/2>1/4\), (3) is at most \(\eta\). Return zero in that case. Otherwise \(r=O(S_2+\log(1/\eta))\). Enumerate the \(2^r\) support characters. For each, the summand in its Fourier coefficient is constant on the cosets of \(\ker B\); average over a linear complement of dimension \(r\) to compute it exactly. Even doing this separately costs only \(4^r\) evaluations of a fixed quadratic form. Multiply by the exact product of the \(\widehat D_j\)'s and sum. This proves a deterministic estimate in \(\operatorname{poly}(L)\exp(O(S_2+\log(1/\eta)))\) time. It works for arbitrary quadratic cross phases and in the case \(r=0\); there is no sampling or unproved claim about arbitrary biased product distributions.

## 4. Global algorithm and uniform error

Let \(\Gamma=\prod_j\gamma_j\) over \(K_4\) cells. If \(\Gamma\le\varepsilon/4\), the whole amplitude has modulus at most \(\varepsilon/4\), by the absolute mass bounds in Sections 1 and 2. This test is exact by squaring. Otherwise
\[
                \sum_j d_j
                 \le -\sum_j\log(\gamma_j^2)
                 =-2\log\Gamma <2\log(4/\varepsilon).          \tag{4}
\]
Compute every \(d_j\) exactly. Cells with \(d_j>10^{-10}\) number \(O(\log(1/\varepsilon))\) by (4), with an absolute constant, so enumerate all their eight-symbol choices. For good cells in the deterministic regime, use their normalized \(\nu_j\)'s as independent eight-symbol laws. The total two-thirds moment of their product is at most
\[
          \prod_j (1+40d_j)\le(4/\varepsilon)^{80}
\]
by (4). As in the packing argument, enumerating all assignments of probability at least \(\zeta_0=(\varepsilon/[8(4/\varepsilon)^{80}])^3\) omits mass at most \(\varepsilon/8\). It is deterministic polynomial time: branch on each of the eight local symbols, keep only prefixes of sufficient probability, and compute rational prefix weights exactly. The surviving count at any depth is at most \(\zeta_0^{-1}\).

Fix a retained choice of the remainder selector, the non-good cell symbols and the deterministic symbols. On the remaining near-uniform cells, the ordered phase is still \(i^{Q}\) as in Section 1. Their \(S_2\) is at most \(900\sum_j d_j=O(\log(1/\varepsilon))\). Apply Section 3 at precision \(\eta=\varepsilon/8\). This is polynomial in the input length and \(1/\varepsilon\), even after iterating over all retained choices. Average these inner estimates with the original nonnegative remainder magnitudes and the normalized probabilities of the fixed symbols, and multiply by \(\Gamma\). The weights used to average sum to at most one, so the errors from the omitted remainder, the omitted deterministic assignments, and the uniform estimation are each at most \(\varepsilon/8\). They do not grow with the number of retained cases.

All cell probabilities, the local Fourier quantities and the finite Fourier sums are rational (or pairs of rationals for complex quantities); their algebraic normalizers can be taken out in common. The bit lengths of exact products and sums are polynomial in the input and required precision, using a common product of the input denominators and the explicitly evaluated rational cell sums. If preferred, each final term can be rounded to \(\varepsilon\) divided by a polynomial upper bound on the number of terms, with polynomial bit precision. Approximation of the remaining positive square-root factors is similarly polynomial bit time, and rounding easily fits in \(\varepsilon/4\). The constants in this construction are large; the claim is uniform polynomial bit time, not a practical runtime estimate.

## Prior scope

Binary quadratic Gauss sums, Cauchy–Schwarz, and matroid packing are classical; related stabilizer techniques include [Aaronson–Gottesman](https://arxiv.org/abs/quant-ph/0406196). The new feature is the quantitative \(K_4\) saturation dichotomy at packing exactly two and the use of the Fourier-support information set in (3). Replacing (3) by a total-degree truncation of the small density deviations would give a generally worse inverse-precision dependence. The argument extends the graph consequence of [the packing note](FactorPauliInformationPacking.md), without any angle or phase-locality restriction, but no result for unrestricted flip graphs or arbitrary BQP computations is asserted.

Run `python3 verify_factor_pauli_all_subcubic.py` next to the packing checker. It checks 185 local rational cells, 38 quadratic product expectations and Fourier estimates, seven complete ordered circuits against direct propagation, and a rank-60 suppression example. These supplement, rather than replace, the proof.
