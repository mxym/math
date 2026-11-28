# A principal-density law for forward linear convolution

**Scope.** A finite-field probability model with all maps and all input laws given. The output is a probability bound or an approximation to the specified forward law. The paper concerns neither inference of a hidden input nor the complexity or security of general Ring-LWE.

Let \(V=\mathbb F_q^d\), let \(H_1,\ldots,H_m\) be specified linear subspaces, and let \(X_i\) be independent, valued in \(H_i\). Use a fixed nontrivial additive character of \(\mathbb F_q\) to identify characters with linear forms. A form induces the trivial character on a linear subspace exactly when it vanishes on that subspace. Write \(\mu\) for the law of their sum and \(L=q^d\mu\) for its density relative to uniform. Suppose the magnitude of every nontrivial Fourier coefficient of the \(i\)-th law on \(H_i\) is at most \(\rho_i\), where \(0<\rho_i<1\).

There are three different notions of structure here:

* The whole arrangement of the \(H_i\) determines the *exact worst-case* height and all integer moments through independent random subspace ranks.
* For scalar inputs, one polynomial-time-computable weighted principal flag gives the *best fractional-basis bound* on all those quantities at once. The bound is exact precisely for columns on independent lines. A high-density prefix can be dropped from point-mass computation, with certified relative error, even when the original dimension is large.
* The flag is not a complete smoothing invariant. In particular, exact point-mass computation remains #P-hard even with a certified exponentially small pointwise relative error from uniform.

## 1. Exact heterogeneous rank formula

For a finite-dimensional space \(G\), subspaces \(K_a\subset G\), and independent activations with probabilities \(p_a\), define
\[
  \mathcal R(G;K,p)=\mathbb E q^{\dim G-\dim\sum_{a\ {\rm active}}K_a}.
\]
Unless noted, moments are with respect to uniform on \(V\), not with respect to \(\mu\).

**Theorem 1.** \(\sup\|L\|_\infty=\mathcal R(V;H,1-\rho)\). For an integer \(t\ge2\), set \(G=V^{t-1}\). For each \(i\), use \(t\) separately and independently activated subspaces \(H_i^{(\ell)}\subset G\), all with probability \(1-\rho_i\). The first \(t-1\) are the coordinate embeddings, and the last is \(h\mapsto(-h,\ldots,-h)\). Then
\[
 \sup\mathbb E_{U_V}L^t
 =\mathcal R(G;\{H_i^{(\ell)}\},\{1-\rho_i\}_{i,\ell}).
 \tag{1}
\]
All these suprema are attained simultaneously by \(X_i\) with law \(\rho_i\delta_0+(1-\rho_i)U_{H_i}\). In particular the second moment equals the one-copy rank formula with \(1-\rho_i^2\) as activation probabilities, at the supremum.

**Proof.** Fourier inversion bounds the height by
\[
 Z_\infty=\sum_{\chi\in V^*}\prod_i\rho_i^{1_{\chi|H_i\ne0}}.
\]
At \(0\), the stated laws attain every absolute-coefficient bound with positive sign. To bound the \(t\)-th moment, expand \(L^t\) and use orthogonality. The \(t\) characters must sum to zero. Replace every factor by its magnitude bound; the same laws make all resulting terms positive and attain them. Eliminate the last character using \(\chi_t=-\sum_{\ell<t}\chi_\ell\); this gives exactly the restrictions on \(H_i^{(\ell)}\). In either sum write \(\rho_i^{1_{\chi|K\ne0}}\) as the probability that \(\chi\) annihilates \(K\) if it is active. For a given active set the number of such characters is \(q^{\dim G-\dim\sum K}\), which proves the rank identity. When \(t=2\) the two constraints are on the same subspace and the probability that neither is active is \(\rho_i^2\). ∎

This is an exact envelope for infinity and **integer** moments, not an identical claim for total variation. For example with just one \(H=\mathbb F_5\), take the density \((1,1+a,1-a,1-a,1+a)\), \(a=11/20\). All four nontrivial Fourier magnitudes are \(a/\sqrt5<1/4\), while its total variation from uniform is \(11/50>1/5\), the value for the stated attaining law at \(\rho=1/4\).

## 2. One flag optimizes all fractional-basis bounds

Suppose now each \(H_i=\langle v_i\rangle\) for a nonzero column, and the columns span \(V\). Use rates \(w_i=-\log_2\rho_i\), weights \(W(S)=\sum_{i\in S}w_i\), and column-matroid ranks \(r(S)\). Denote the polytope spanned by basis indicators by \(B(M)\). Define
\[
 M_{\infty,q}(u)=1+(q-1)u,\qquad
 M_{t,q}(u)=\frac{(1+(q-1)u)^t+(q-1)(1-u)^t}{q}.
\]
For either index \(t\), let \(Z_t\) denote the exact envelope in Theorem 1, so \(Z_t\) is not its \(t\)-th root. The fractional-basis bound is
\[
 Z_t\le \prod_i M_{t,q}(2^{-w_i/c_i})^{c_i},\qquad c\in B(M).
 \tag{2}
\]
A zero coordinate contributes 1.

Construct a weighted flag as follows. From the remaining columns in the quotient by the span of previously chosen columns, take the inclusion-maximal nonempty subset of maximum weight divided by rank. Call its index block \(I_j\), its quotient-rank jump \(d_j\), and its weight divided by rank \(\lambda_j\). Repeat. Let \(F_j=I_1\cup\cdots\cup I_j\) and \(V_j=\operatorname{span}(v_i:i\in F_j)\).

**Theorem 2.** The densities strictly decrease. All bounds (2) are minimized by the same \(c_i^*=w_i/\lambda_j\) for \(i\in I_j\), giving
\[
 Z_t\le \prod_j M_{t,q}(2^{-\lambda_j})^{d_j}.
 \tag{3}
\]
For each \(t=2,3,\ldots,\infty\), the inequality in (3) is equality if and only if all the columns lie on a collection of \(d\) independent lines. Thus (3) cannot be improved based only on its profile \((\lambda_j,d_j)\) if arrangements with arbitrary positive rates are allowed: for any such profile, take one column per coordinate with that block rate. The optimizer only uses the rank oracle and the rates; it is a known weighted principal-base construction applied here to the same family of forward moment bounds.

**Derivation of (2).** On the uniform character domain from Section 1, write \(f_i=\rho_i^{s_i}\), where \(s_i\) counts the nonzero evaluations on \(v_i\), including the last character for finite \(t\). The unnormalized sum of their product is \(Z_t\). Write \(c=\sum_B\theta_B1_B\) over bases, \(\sum_B\theta_B=1\). Drop coordinates \(c_i=0\) (since \(f_i\le1\)) and apply Hölder to the weighted product of functions \(\prod_{i\in B}f_i^{1/c_i}\). For a basis the evaluated characters, with \(t-1\) entries per basis vector (one for the height bound), are jointly independent uniform. By the one-dimensional case of Theorem 1, the sum associated with one coordinate equals \(M_{t,q}(2^{-w_i/c_i})\). The normalization by the size of the character domain cancels, since every basis has size \(d\). This proves (2).

**Optimization.** In a stage with rank \(r'\), the function \(\lambda r'(S)-W(S)\) is submodular. At the maximal density its minimum is zero (also at the empty set), hence its minimizers are union-closed. The largest minimizer contains all columns in its quotient span by positivity of the weights. This also means no loops remain upon contraction. If the next density were at least the previous one, the union would have density at least the previous maximum, either exceeding it or contradicting maximality. In block \(j\) the restriction of \(c^*\) satisfies the quotient matroid's rank inequalities by maximality of \(\lambda_j\), and has total mass \(d_j\). The matroid base polytope is characterized by those rank inequalities with equality for the total rank: for any linear objective, greedy takes a basis attaining the rank on every leading prefix sorted by objective coefficient, and summation by parts shows that no vector satisfying the stated inequalities has larger objective. Independent draws of quotient bases lift, along the nested spans, to a basis for the full space, proving \(c^*\in B(M)\).

Set \(h(\lambda)=\log M_{t,q}(2^{-\lambda})\), with natural logarithm. It is strictly convex: \(M_{t,q}(u)\) has nonnegative coefficients, a positive constant coefficient, and a positive quadratic coefficient for integer \(t\ge2\); the height case has positive constant and linear coefficients. Hence \(\log M_{t,q}(2^{-\lambda})\) is a strictly convex log sum of exponentials. Take a supporting tangent to each convex perspective \(c_i h(w_i/c_i)\), extended continuously at \(c_i=0\). Its derivative at \(c_i^*\) is \(u_j=h(\lambda_j)-\lambda_jh'(\lambda_j)\). These derivatives increase with \(j\), because the derivative of this expression in \(\lambda>0\) is \(-\lambda h''(\lambda)<0\). For any other \(c\), its mass on the first \(j\) blocks is at most \(\dim V_j\), with equality for \(c^*\). Put \(D_j=c(F_j)-c^*(F_j)\le0\), with \(D_{\rm final}=0\). Summation by parts gives the slope term
\[
 \sum_j u_j(D_j-D_{j-1})=\sum_{j<{\rm final}}(u_j-u_{j+1})D_j\ge0.
\]
This proves minimization and (3).

**Equality.** At \(c^*\) every coordinate is positive. In any chosen basis decomposition each column therefore occurs in a positive-weight basis. Equality in Hölder requires the positive basis functions to be proportional everywhere on the character domain. At the all-zero point each equals 1, so they must coincide. In the moment case evaluate the functions on \((\chi,0,\ldots,0)\); the remaining negative-sum character is \(-\chi\), so the score is twice the one-copy score. Thus for any two of those bases we get equality, as functions of \(\chi\), of sums of terms \(\lambda_{j(i)}1_{\chi(v_i)\ne0}\). The Fourier transform on \(V^*\) of \(1_{\chi(v_i)=0}\) is supported on \(\langle v_i\rangle\), with coefficient \(1/q\) at every point there. Distinct lines have disjoint nonzero supports, and a basis meets each in at most one column. Equality of the score functions forces the sets of lines of both bases to be identical. These \(d\) independent lines contain all the columns. Conversely, for columns on independent lines, every line has accumulated rate \(\sum_{i:v_i\in\ell}w_i\). The profile consists of the distinct accumulated rates sorted in decreasing order, with jumps given by their multiplicities. The attaining model from Section 1 convolves independently on these lines and gives equality in (3).

## 3. Relative point-mass compression

Write \(A_j=\prod_{k\le j} (1+(q-1)2^{-\lambda_k})^{d_k}-1\). Take \(H=V_j\), \(\pi:V\to V/H\), and let \(\nu\) be the law of the sum of the columns outside \(F_j\). If \(A_j\le\epsilon<1\), then, for every \(x\),
\[
 (1-\epsilon)\frac{(\pi_*\nu)(\pi x)}{|H|}
 \le\mu(x)\le
 (1+\epsilon)\frac{(\pi_*\nu)(\pi x)}{|H|}.
 \tag{4}
\]
This includes zeros exactly. Indeed the first \(j\) blocks are the principal flag of the prefix instance as well: at every prefix stage its max-density block is available, maximal already among all remaining columns. In the Fourier proof of Theorem 1 the trivial term is 1, so the sum bound minus 1 controls the two-sided error from uniform in height, not just the upper value of the density. Convolve this pointwise bound with \(\nu\); replacing the prefix with uniform on \(H\) gives the middle expression of (4).

For fixed \(q\) (or with an explicitly presented, efficiently computable field), the flag is computable in deterministic polynomial bit time for positive rational certified rates. After clearing denominators, maximize the ratio by using polynomial-time submodular minimization as a sign oracle for \(\min_S (\lambda r'(S)-W(S))\). The scaled optimal ratio has denominator \(\le d\); bisect until a strictly lower endpoint is less than \(1/d^2\) below the upper endpoint. A negative-value witness at that lower endpoint must attain the true maximum, since distinct candidate ratios differ by at least \(1/d^2\). At the exact maximum \(a/b\), perturb the objective by \(-|S|/(b(m+1))\); all unperturbed value gaps are multiples of \(1/b\), so this selects the largest minimizer without changing the optimal unperturbed value. Gaussian elimination supplies each quotient rank. One simple certified rate for an explicit scalar rational law \(P_i\) is \(w_i=q\min_a P_i(a)>0\): splitting that much uniform mass bounds the magnitude by \(1-w_i\le2^{-w_i}\). Uncertified factors may simply be convolved afterward.

The flag/error test need not compare transcendental products exactly. For rational \(0<\epsilon<1\), put \(B=\lceil\log_2(2d(q-1)/\epsilon)\rceil+2\) and use the sufficient rational test
\[
 \sum_{k\le j}d_k(q-1)2^{-\min(\lfloor\lambda_k\rfloor,B)}
 \le \epsilon/2.
 \tag{5}
\]
Its arithmetic has polynomial bit complexity, and \(\prod(1+a_k)^{d_k}\le e^{\sum d_k a_k}\le1+\epsilon\) under the test. Given explicit rational one-factor tables, exact convolution in the residual \(V/H\) costs polynomial time when \(q^{d-\dim H}\) is polynomial in their explicit input length, using direct finite convolution; the bit size of the rational products and sums is polynomial by using a common denominator per table. More generally (4) can be composed with an independently certified exact computation on that quotient. No table algorithm for the full-dimensional likelihood is implied.

### Subspace and conditional-fiber version

If a factor is supported on a positive-dimensional \(K_i\) and has certified Fourier budget \(\rho_i\), choose any basis \(e_{i,a}\) of \(K_i\). In a Fourier envelope one can replace its attenuation factor by
\[
 \rho_i^{1_{\chi|K_i\ne0}}
 \ \le\ \prod_{a=1}^{\dim K_i}(\rho_i^{1/\dim K_i})^{1_{\chi(e_{i,a})\ne0}}.
 \tag{6}
\]
The same comparison holds for every replica. Thus a scalar flag on these basis directions, with rate \(w_i/\dim K_i\) per direction, gives a conservative bound on the entire corresponding subspace envelope. This replacement is a coefficient bound, not independence of coordinates inside the original factor.

For a different sufficient condition for (4), start with any specified \(H\), and take \(K_i=H_i\cap H\). Given \(\pi(X_i)=y_i\), shift its conditional law into \(K_i\). Suppose these laws have certified nontrivial Fourier bounds \(\rho_i\) uniform over all \(y_i\) of positive mass. Omit zero-dimensional \(K_i\) and assume the others span \(H\). If the one-copy random-rank envelope on \(H\), minus 1, is at most \(\epsilon\), then (4) holds with \(\pi_*\mu\) replacing \(\pi_*\nu\). A sufficient scalar test comes from (6) and the full profile on \(H\). To prove the claim, condition on the **tuple** of all \(y_i\). The shifted laws remain independent, and the conditional sum is \(\epsilon\)-flat on the appropriate fiber. Mixing such bounds over tuples with the same projected sum proves (4). This can apply when no original factor is contained in \(H\). It is essential that the budgets apply conditionally: on \(\mathbb F_2\oplus\mathbb F_2^r\), take the second coordinate uniform, and the first coordinate fair except that it is zero on the fiber over 0. All nontrivial unconditional Fourier magnitudes are at most \(2^{-r}\), yet the first coordinate in that fiber is deterministic.

## 4. What the profile cannot decide

**Same profile, opposite smoothing.** Take \(q=2\), \(k=16\), and \(k\) whole bases of dimension \(d\), all rates 1. Every subset has weight at most \(k\) times its rank (each basis contributes at most its rank), with equality for the full set; all arrangements thus have the single profile \((k,d)\). Use the attaining local laws with attenuation \(1/2\). For \(k\) aligned copies of one basis, output coordinates are independent, each with fixed nonzero bias \(2^{-k}\), so total variation from uniform tends to 1 by separating the empirical mean at a midpoint.

Take instead \(k\) independent uniform ordered bases. For each fixed nonzero character its coordinate word in each basis is uniform over nonzero binary words. Comparing these words to \(kd\) fair bits costs at most the factor \(2^k\) from conditioning each block to be nonzero. The probability that any character has combined weight below \(kd/4\) is at most \(2^{d+k-kd(1-h_2(1/4))}\), which tends to zero; this is the binary volume bound, and \(16(1-h_2(1/4))>1\). For those arrangements the Fourier sum outside the trivial character is at most \(2^{d-kd/4}\). In particular the entire law is exponentially flat. This example concerns the actual forward law at specified factors, not the maximal error a certificate must cover uniformly across arrangements.

**Exact evaluation stays hard even very close to uniform.** Let \(a\ge1\) be any fixed integer. Given only binary directions on a known span of rank \(d\), and the same independent law \((3/4,1/4)\) on each direction, computing the exact mass at 0 is #P-hard under a polynomial-time reduction with one oracle call, even under the promise \(\max_x|2^d\mu(x)-1|\le2^{-d^a}\). The natural integer output (mass times \(4^{\#\text{factors}}\)) is a #P count on these inputs.

First use the columns of a graph's binary incidence matrix on their span, with \(m\) columns. For \(w(\chi)=\#\{i:\chi(v_i)\ne0\}\), the one-copy identity gives
\[
 2^d\mu(0)=\sum_\chi2^{-w(\chi)}
 =2^{-m}\sum_{S\subseteq E}2^{d-r(S)}
 =2^{-m}T_G(3,2).
\]
Evaluating the latter on general graphs is #P-hard by Jaeger–Vertigan–Welsh, Proposition 1. Now append \(K\) copies of each of the \(d\) basis directions (any basis of the known span), with the same law. Their Fourier sum bounds relative error by \((1+2^{-K})^d-1\) even after convolution with the original factors. Take \(K\ge d^a+\lceil\log_2 d\rceil+2\) and \(K>m+d\) (trivial \(d=0\) inputs require no oracle). If \(b(\chi)\) is the number of basis directions on which \(\chi\) does not vanish, then
\[
 C_b=\sum_{\chi:b(\chi)=b}2^{m-w(\chi)} \quad\text{is an integer in }[0,2^{m+d}].
\]
Writing \(B_0=2^K\), multiply the oracle answer by \(2^{m+d} B_0^d\). The resulting integer is exactly \(\sum_{b=0}^d C_b B_0^{d-b}\). All digits fit, so one call and polynomial-time radix decoding recover \(T_G(3,2)=\sum_b C_b\). There are polynomially many explicit columns and all intermediate integers have polynomial bit length. Membership of the scaled output follows by using two fair bits per factor, exactly three choices giving zero. This separation is about exact rational output, **not** hardness at the promise's relative accuracy: uniform is already a certified approximation on these instances.

## Sources and relation to known methods

* [Greene, *Weight Enumeration and the Geometry of Linear Codes* (1976)](https://doi.org/10.1002/sapm1976552119) is the classical unweighted scalar code/Tutte relation; [Barg, *On Some Polynomials Related to Weight Enumerators of Linear Codes* (2002)](https://doi.org/10.1137/S0895480199364148) treats closely related rank/weight/Potts polynomial expansions. Section 1 uses this kind of expansion, not a new weight-enumerator or general rank-polynomial identity.
* [Christ, *The optimal constants in Holder-Brascamp-Lieb inequalities for discrete Abelian groups*](https://arxiv.org/abs/1307.8442), provides the general discrete inequality context; (2) is just the rank-one fractional-basis Hölder argument. [Fujishige (1980)](https://doi.org/10.1287/moor.5.2.186) supplies the weighted lexicographically optimal polymatroid base/principal decomposition. [Schrijver (2000)](https://homepages.cwi.nl/~lex/files/minsubm6.pdf) gives strongly polynomial submodular minimization. We do not claim these optimization methods.
* [Pathegama–Barg, *Smoothing of binary codes*](https://arxiv.org/abs/2308.11009) and [*Rényi divergence guarantees for hashing with linear codes*](https://arxiv.org/abs/2405.04406) connect weight distributions/integer moments to smoothing; in particular the latter bounds the ensemble average for random linear hashing. The present statements fix a heterogeneous arrangement and optimize a deterministic certificate, then distinguish tightness of that certificate, actual flattening, and exact evaluation. They are not random-ensemble guarantees.
* [Jaeger–Vertigan–Welsh (1990), Proposition 1](https://doi.org/10.1017/S0305004100068936) supplies the hardness without a flatness promise. The radix construction above supplies the promise with a single oracle query.
* Nearby repository work: [the uniformity decision problem with different specified source laws](fixed-source-convolution-uniformity-dichotomy.md), [forward evaluation given small exact interfaces](finite-abelian-ternary-interfaces.md), and [random ensemble information-spectrum limits](module-information-spectrum.md) are separate problems. The flag here certifies replacement by uniform on a large subspace **before** any residual exact computation. No result assumes an unknown secret, relies on typical Ring-LWE matrices, or implies a Ring-LWE solver.
