# Exact width-swap symmetry characterizes the entry law

Over a finite field, a product of independent uniform rectangular matrices has a final rank law unchanged by permuting its successive output widths. Does exact symmetry characterize the entry distribution? Yes. It is already forced by the zero matrix event in very thin, two-step products. With symmetric entry laws even the widths two and three suffice, and the defect of these tests controls the distance to that class.

All matrix entries here have a supplied law, and the results concern its forward product probabilities rather than recovering entries, a latent state, or an applied scheme.

## 1. Statements

Let \(F\) be a finite field of order \(Q\), and let \(\mu\) be a probability law on \(F\). In a chain with widths \(d_0,d_1,\ldots,d_\ell\), draw independent matrices with independent entries of this same law, the \(j\)-th matrix having shape \(d_j\times d_{j-1}\). The statistic is the rank over \(F\) of the whole product, starting on the full coordinate space \(F^{d_0}\).

For \(r,k\ge1\), the *thin swap test* compares the probabilities of a zero product with initial width \(r\) and output widths \((1,k)\) versus \((k,1)\). Write \(z=\mu(0)\).

**Exact theorem.** The following are equivalent:

1. The final rank law is invariant under every permutation of the output widths, for all starting widths and lengths.
2. Every thin swap test is exact for \(r\in\{1,2\}\) and \(1\le k\le Q\).
3. The entry law is \(\delta_0\) or uniform on \(aF_0\) for a nonzero \(a\in F\) and a subfield \(F_0\subseteq F\).

If \(F\) is a prime field, the tests in condition 2 need only initial width \(r=1\). If \(\mu(x)=\mu(-x)\), conditions 2–3 remain equivalent with only \(k=2,3\) tested. With symmetric \(\mu\), the \(k=2\) tests alone have an exact larger class: \(\delta_0\) and the uniform laws on \(\{0\}\cup aH\), where \(H\le F^\times\) is a multiplicative subgroup containing \(-1\). Thus width three is sometimes required even for symmetric laws. Without the symmetry assumption, no maximal test width strictly below \(\operatorname{char} F\) is sufficient in general: the point mass at 1 then passes all the tests.

**Stability for symmetric laws.** Suppose \(\mu(x)=\mu(-x)\), and the maximum absolute difference in zero probabilities for \(r=1,2\) and \(k=2,3\) is \(\delta\). Then for an absolute \(C\) (one may take \(2^{18}\)),
\[
        \min_{\nu\in\{\delta_0,\ \operatorname{Unif}(aF_0)\}}
                                  \|\mu-\nu\|_{\rm TV}
                          \le C Q^3\,\delta^{1/7}.                \tag{1}
\]
No optimality of the exponent or the field-size factor is asserted.

## 2. Two moments of a conditional annihilation probability

In the \((1,k)\) chain the product is the outer product of an iid column of length \(k\) and an iid row of length \(r\). Over a field this is zero exactly when the row or the column is zero, so its zero probability is
\[
                             z^k+(1-z^k)z^r.                    \tag{2}
\]
For the reversed widths condition on the final row \(B=(B_1,\ldots,B_k)\). Set
\[
            p(B)=\Pr\Big(\sum_{j=1}^k B_j X_j=0\ \Big|\ B\Big)
\]
with independent \(X_j\sim\mu\). The reverse zero probability is \(\mathbb E p(B)^r\), because the \(r\) columns of the preceding matrix are independent given \(B\).

The \(r=1,2\) comparisons are especially rigid. Since \(p(0)=1\) and \(\Pr(B=0)=z^k\), subtracting the contribution of \(B=0\) gives
\[
 \mathbb E\big[\mathbf1_{B\ne0}(p(B)-z)^2\big]
   =\big(\mathbb E p(B)^2-(z^k+(1-z^k)z^2)\big)
        -2z\big(\mathbb E p(B)-(z^k+(1-z^k)z)\big).              \tag{3}
\]
Thus exactness for that \(k\) is equivalent to \(p(b)=z\) for every nonzero vector \(b\) in the support of \(\mu^{\otimes k}\). Under errors at most \(\delta\) in both comparisons, the left side is at most \(3\delta\).

If \(\mu\ne\delta_0\), choose a nonzero point \(u\) of its support. The vector \(b=(u,\ldots,u)\) has positive probability, and \(p(b)\) is the return probability \(P_k=\mu^{*k}(0)\) for the additive walk. Consequently \(P_k=z\) for all tested \(k\), and also for \(k=1\) trivially.

## 3. Exact additive and multiplicative structure

Let \(\lambda_\chi=\sum_x\mu(x)\chi(x)\) for the additive characters of \(F\). Fourier inversion gives
\[
                             P_k=Q^{-1}\sum_\chi \lambda_\chi^k.
\]
If \(P_k=z\) for \(1\le k\le Q\), group this sum by its distinct nonzero eigenvalues, including the value 1 from the trivial character. Subtract \(Qz\) from the multiplicity at value 1. The equations say that the resulting coefficients have zero power sums for the first \(s\) positive integers, where \(s\le Q\) is the number of distinct nonzero eigenvalues. The evaluation matrix is a square Vandermonde matrix times the invertible diagonal of these nonzero values. Thus every coefficient is zero. In particular every \(\lambda_\chi\) is 0 or 1. Those equal to 1 are exactly the characters trivial on the subgroup \(V\) generated additively by the support: an average of unit-modulus values can equal 1 only when each positive-weight value is 1. Consequently \(\mu=\operatorname{Unif}(V)\).

If \(\mu\) is symmetric all eigenvalues are real, so \(P_2=P_3\) suffices in place of the Vandermonde test:
\[
                  0=Q(P_2-P_3)=\sum_\chi\lambda_\chi^2(1-\lambda_\chi)
\]
has nonnegative summands, each zero only for \(\lambda_\chi\in\{0,1\}\). This again makes the law uniform on an additive subgroup.

Now suppose \(V\ne0\). For any \(b,c\in V^\times=V\setminus\{0\}\), the sum \(bX_1+cX_2\) is uniform on the additive subgroup \(bV+cV\). Exactness at width two from (3) gives
\[
                 |bV+cV|^{-1}=z=|V|^{-1},
                         \quad\text{hence } bV=cV.               \tag{4}
\]
Fix \(a\in V^\times\) and put \(F_0=a^{-1}V\). It is additive, contains 1 and satisfies \(xF_0=F_0\) for all \(x\in F_0\setminus\{0\}\) by (4). Thus it is a subfield. This proves the new necessity.

For sufficiency, \(\operatorname{Unif}(aF_0)\) gives each matrix as \(a\) times an independent uniform \(F_0\)-matrix. The product scalar does not change rank, and rank of a matrix over \(F_0\) is the same over \(F\). To see the width symmetry for uniform matrices directly, condition a \(k\times m\) second matrix on rank \(t\) and put it into a rank-\(t\) diagonal normal form by left and right invertible maps. The product then has the rank of a uniform \(t\times r\) matrix: the first factor remains uniform after the required invertible transformation, and only \(t\) rows are used. The law of \(t\) is unchanged by transpose of the second matrix, so the result is unchanged on swapping \(m,k\). In a longer chain, conditional on a preceding image of dimension \(r'\), restriction of a uniform independent map to a fixed basis of that image is a uniform matrix with \(r'\) input columns. Future ranks depend only on the incoming rank, not on the ambient width. The adjacent two-width swap thus works at every step. This argument concerns the terminal rank, not an interchange of all intermediate images.

For the exact symmetric width-two frontier, (3) with a repeated nonzero coefficient gives \(z=\sum_x\mu(x)^2\). For any two coefficients \(b,c\) in the nonzero support, the laws of \(bX\) and \(cX\) have this same squared \(L^2\) norm. By symmetry their inner product is \(p(b,c)=z\), so equality in Cauchy–Schwarz makes these laws equal. Thus \(\mu\) is invariant under multiplication by all such ratios \(b/c\). They generate a subgroup \(H\) of \(F^\times\), and the nonzero support is exactly a single coset \(aH\), with equal weights. Symmetry implies \(-1\in H\). The norm identity \(z=z^2+(1-z)^2/|H|\) gives \(z=1/(1+|H|)\) unless \(z=1\). Conversely these uniform laws have \(p(b,c)=z\) for every nonzero supported pair including pairs with a zero coefficient. For example \(\operatorname{Unif}(\{0,\pm1\})\) on \(\mathbb F_7\) passes width two but has \(P_3=7/27\ne1/3\). Without symmetry, \(\mu=\delta_1\) has \(z=0\) and \(P_k=0\) for \(1\le k<\operatorname{char}F\); its only supported coefficient row is all ones, so it passes the claimed tests.

**Prime-field one-column test.** If \(F\) is a prime field, let \(\rho\) be the law of the product of two independent entries. The reversed \(r=1\) zero probability is \(\rho^{*k}(0)\). By (2), \(Q\rho^{*k}(0)=Qz+Q(1-z)z^k\) for \(1\le k\le Q\), and the equality also holds trivially at \(k=0\) by counting every zeroth power as one. Compare the multiset of the \(Q\) additive Fourier values of \(\rho\) with the signed counting measure that puts masses \(Qz\) at 1 and \(Q(1-z)\) at \(z\). It has at most \(Q+1\) distinct candidate points, since 1 already belongs to the spectrum; Vandermonde with powers \(0,\ldots,Q\) forces equality. If \(z=0\) this is impossible by the trivial character, and if \(z=1\) we already have \(\delta_0\). Otherwise \(\rho\) gives positive mass to some nonzero point, so its support generates the prime additive group. The value 1 is attained only by the trivial character, hence \(Qz=1\) and \(\rho\) has all other Fourier values \(z\). Inverting gives \(\rho(x)=(1-z)/Q\) for \(x\ne0\). Consequently the product of two independent draws from \(\mu\) conditioned to be nonzero is uniform on \(F^\times\). On this multiplicative group its Fourier transform is the square of the transform of that conditional law, so the conditional law itself must be uniform. This proves the asserted prime-field reduction.

## 4. Quantitative symmetric case

Assume \(\delta>0\) and first restrict to \(\delta\le 2^{-126} Q^{-21}\); outside this range the right side of (1), with \(C=2^{18}\), is at least one. If \(1-z\le\delta^{1/7}\) the distance to \(\delta_0\) suffices. Otherwise the largest nonzero atom \(w\) is at least \((1-z)/(Q-1)>\delta^{1/7}/Q\). Taking its repeated coefficient rows in (3) gives
\[
             |P_k-z|\le\sqrt{3\delta}\,w^{-k/2},\qquad k=2,3.
\]
In particular the real nonnegative sum
\[
    E=Q(P_2-P_3)=\sum_\chi\lambda_\chi^2(1-\lambda_\chi)
                                \le 4Q^{5/2}\delta^{2/7}.        \tag{5}
\]
Every eigenvalue \(\lambda\le1/2\) has \(|\lambda|\le\sqrt{2E}\); every \(\lambda>1/2\) has \(1-\lambda\le4E\). The high characters \(\lambda>1/2\) form a subgroup: for a high character, \(\|\chi(X)-1\|_{L^2(\mu)}^2=2(1-\lambda)\le8E\), so for a product of two high characters the same squared norm is at most \(32E\) by the triangle inequality. Its eigenvalue is therefore at least \(1-16E>1/2\), by our smallness bound. Inverses and the identity also belong. With \(V\) its annihilator, Parseval and Cauchy–Schwarz give
\[
                      \eta:=\|\mu-\operatorname{Unif}(V)\|_{\rm TV}
                                 \le\sqrt{QE}
                                 \le 2 Q^{7/4}\delta^{1/7}.     \tag{6}
\]

If \(V\ne0\), each atom of \(V\) has \(\mu\)-mass at least \(1/|V|-\eta\ge1/(2Q)\). For \(b,c\in V^\times\), (3) at width two gives \(|p(b,c)-z|\le2Q\sqrt{3\delta}\). The difference between \(p(b,c)\) and \(1/|bV+cV|\) is at most \(2\eta\), by the TV bound for two independent coordinates, and \(|z-|V|^{-1}|\le\eta\). Hence
\[
                \big||bV+cV|^{-1}-|V|^{-1}\big|
                             \le 3\eta+2Q\sqrt{3\delta}.
\]
If the subgroups \(bV,cV\) were distinct, this left side would be at least \(1/(2Q)\), since the size of their sum is at least twice \(|V|\). The right side is strictly smaller by (6) and the stated \(\delta\) threshold. This proves (4) and the claim for \(V\ne0\); \(V=0\) just means \(\operatorname{Unif}(V)=\delta_0\). Combining (6), the near-point-mass case, and the trivial bound above threshold proves (1). The case \(\delta=0\) is the exact theorem.

## 5. Prior work and limits of scope

The uniform width symmetry is already covered by the [chain-ring width commutation note](chain-ring-width-clock.md). For asymptotic rank laws of uniform products see [Van Peski, *Local limits in p-adic random matrix theory*, §1.2](https://arxiv.org/pdf/2310.12275v3). Asymptotic universality of random products with nonuniform entries is also different from the present finite converse; see [Nguyen and Van Peski](https://arxiv.org/abs/2209.14957) and their [growing-group moment work](https://arxiv.org/abs/2409.03099). The new result here is a finite, exact converse for the iid entry law, with the width-two intermediate class and one explicit stability estimate. All statements are over a field with the same law in all matrices. In a ring with zero divisors the outer-product identity (2) need not hold. The accompanying checks are finite forward examples and do not substitute for the general theorem.
