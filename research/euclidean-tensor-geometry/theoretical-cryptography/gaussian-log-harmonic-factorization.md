# Exact block factorization of forward discrete-Gaussian sums

**Scope.** All group elements, maps and widths are specified. This proves exact comparisons and analytic bounds for forward distributions, not inference from samples, recovery of unknown maps, or any cryptographic attack. In particular the inputs are independent one-dimensional centered integer Gaussians, not arbitrary Gaussian proposals or implicitly correlated coefficients.

Let \(G=\prod_{j=1}^bG_j\) be a finite abelian group in a supplied block decomposition. Let \(x_i\in G\) and \(s_i>0\) be given, with \(Z_i\) independent and
\[
 \Pr(Z_i=k)=\frac{e^{-\alpha_i k^2}}{\sum_{\ell\in\mathbb Z}e^{-\alpha_i\ell^2}},
 \qquad \alpha_i=\pi/s_i^2.
\]
Let \(\mu\) be the law of \(\sum_i Z_i x_i\); deterministic translations do not affect the independence assertions. The group \(G\) need not be a vector space, and the forward map need not be an isomorphism, surjective, or square. For example, \(G\) can be the additive group of a supplied direct ring decomposition.

**Theorems.**

1. The output blocks of \(\mu\) are mutually independent **if and only if every specified column \(x_i\) is nonzero in at most one block**, with no requirement that the widths agree. The finest independent partition of a given coordinate list is therefore the component partition of the hypergraph of column supports.
2. The obstruction has a quantitative form with absolute constants, in the Wiener norm of the *real logarithms* of the Fourier values. If \(\nu=\bigotimes_{j=1}^b\mu_j\) is the product of marginals and \(k_i\) is the number of blocks in which \(x_i\) is nonzero, then
   \[
   \frac23\sum_{i:k_i\ge2}\frac{2k_i}{\sinh\alpha_i}
   \ \le\
   \|\log\widehat\mu-\log\widehat\nu\|_{\rm W}
   \ \le\
   \frac{\pi^2}{6}\sum_{i:k_i\ge2}\frac{2k_i}{\sinh\alpha_i}.
   \tag{1}
   \]
   Here \(\|f\|_{\rm W}\) is the \(\ell^1\) norm of the signed inverse Fourier coefficient vector for \(f\) on \(\widehat G\). This is not a lower bound in ordinary total variation without further input.
3. At a fixed **common width** (the same for both given lists), two forward laws are exactly equal if and only if their known deterministic shifts match and their nonzero columns have the same multiset up to columnwise sign. Hence the identity test and the block test are bit-polynomial in explicit list and invariant-factor input size, without enumerating \(G\), its characters, or evaluating any transcendental equality. Equality at several different, unrelated widths is not characterized without the common-width hypothesis.

The mechanism is that Jacobi's product makes the first harmonic of the logarithm dominate the sum of all remaining absolute harmonics. For block independence, the first-harmonic defects of different columns have common signs and cannot cancel, even at heterogeneous widths.

## 1. Logarithmic harmonic expansion on any finite abelian group

For \(t\in\mathbb R/\mathbb Z\), put
\[
 \varphi_\alpha(t)=\frac{\sum_{\ell\in\mathbb Z}e^{-\alpha\ell^2}e^{2\pi i\ell t}}
                              {\sum_{\ell\in\mathbb Z}e^{-\alpha\ell^2}}.
\]
With \(q=e^{-\alpha}\), Jacobi's triple product gives
\[
 \varphi_\alpha(t)=
 \prod_{j\ge1}\left|\frac{1+q^{2j-1}e^{2\pi i t}}{1+q^{2j-1}}\right|^2>0.
\]
The product is strictly positive by absolute convergence and nonzero factors. Expanding the analytic logarithms in the disks \(|q^{2j-1}|<1\), adding conjugates, and summing the geometric series yields
\[
 \log\varphi_\alpha(t)
 =\sum_{n\ge1}\frac{(-1)^{n+1}}{n\sinh(n\alpha)}
                      \big(\cos(2\pi nt)-1\big).
 \tag{2}
\]
For each fixed \(\alpha>0\) the series converge absolutely and uniformly in \(t\), since the absolute coefficient sum is finite. The normalization subtracts the value at 0, so the formula uses the unambiguous real logarithm.

Define \(S_x=(\delta_x+\delta_{-x})/2-\delta_0\), and let \(D_n\) be pushforward by multiplication by the integer \(n\) on \(G\). This is always an \(\ell^1\) contraction on signed measures, including when \(n\) is not invertible on \(G\). For \(\chi(x)=e^{2\pi i t}\) we have \(\widehat {D_nS_x}(\chi)=\cos(2\pi nt)-1\). By (2), as a signed measure on \(G\),
\[
 \mathcal F^{-1}\log\widehat\mu
 =\sum_i\sum_{n\ge1}(-1)^{n+1} a_n(\alpha_i)\,D_nS_{x_i},
 \qquad a_n(\alpha)=\frac{1}{n\sinh(n\alpha)}.
 \tag{3}
\]
We use the Fourier convention \(\widehat{\lambda}(\chi)=\sum_x\lambda(x)\chi(x)\); its inverse is normalized by \(1/|G|\). In particular (3) is a formula for a real signed inverse measure, not for a positive measure.

The key universal estimate is
\[
 \frac{a_n(\alpha)}{a_1(\alpha)}
 =\frac{\sinh\alpha}{n\sinh(n\alpha)}\le\frac1{n^2}.
 \tag{4}
\]
Indeed \(\sinh u/u\) is increasing on \(u>0\). The sum of the normalized absolute coefficients for \(n\ge2\) is at most \(\pi^2/6-1<1\).

## 2. Complete comparison at one common width

For a list \(x\) define the signed list measure \(S(x)=\sum_i S_{x_i}\). For two lists \(x,y\) at the same \(\alpha\), put \(W=S(x)-S(y)\). By (3) the signed inverse Fourier log difference is
\[
 a_1(\alpha)T_\alpha W,\qquad
 T_\alpha=I+\sum_{n\ge2}(-1)^{n+1}\frac{a_n(\alpha)}{a_1(\alpha)}D_n.
\]
The triangle and reverse triangle inequalities using (4) give
\[
 (2-\pi^2/6)a_1(\alpha)\|W\|_1
 \ \le\ \|\log\widehat\mu_x-\log\widehat\mu_y\|_{\rm W}
 \ \le\ (\pi^2/6)a_1(\alpha)\|W\|_1 .
 \tag{5}
\]
Equivalently the normalized logarithmic operator is boundedly invertible with dimension-free bounds; no inverse procedure is needed by the comparison test. Equality of the centered laws is equivalent to \(W=0\). Off zero the mass on each sign orbit is its total multiplicity in the corresponding list, so \(W=0\) is exactly equality of nonzero columns up to sign and permutation. At a self-inverse element \(x=-x\) the two half masses add to one, as required. Zero columns contribute \(S_0=0\) and are immaterial. Multiplication of the Fourier values by a deterministic phase \(\chi(a)\) for an offset \(a\) is completely separated from the positive modulus. Equality with offsets therefore additionally requires equality of shifts, since all characters separate points of \(G\).

Thus two explicit lists at the same width can be compared by sorting representatives of each sign orbit in invariant-factor coordinates and comparing counts and shifts. The proof and the exact criterion compare known laws; neither requires computing the Fourier tables, having observed samples, or assuming numerical access to \(\alpha\).

## 3. Mixed columns and arbitrary heterogeneous widths

Write \(\pi_j\) for projection onto its block followed by the natural embedding into \(G\). The product of marginals is the law obtained by using independent replicas of each \(Z_i\) in its different projections \(\pi_jx_i\). Consequently its signed inverse-log difference from the given joint law follows from (3) by replacing \(S_x\) with
\[
  K(x)=S_x-\sum_{j=1}^b S_{\pi_jx}.
\]
For a column with \(k\ge2\) nonzero blocks, \(K(x)\) has positive mass \(1\) on the mixed orbit \(\{x,-x\}\), negative mass \(-1\) on each of its \(k\) nonzero pure-block sign orbits, and positive mass \(k-1\) at zero. These three kinds of locations are disjoint, so \(\|K(x)\|_1=2k\). For \(k=0,1\) the discrepancy is identically zero, including in groups with 2-torsion.

Take the fixed sign test \(\sigma(z)=1\) at zero or on mixed elements, and \(\sigma(z)=-1\) on nonzero pure elements. It has absolute value 1, and
\[
 \langle\sigma,D_nK(x)\rangle=\|K(nx)\|_1
\]
because \(D_nK(x)=K(nx)\). Let \(B_x(n)=\|K(nx)\|_1\). If \(n\) divides \(n'\), then \(B_x(n')\le B_x(n)\), since integer dilation can drop nonzero components but cannot create them. The upper bound in (1) follows at once by the triangle inequality and (4).

To prove the lower bound, apply \(\sigma\) to (3) for this log difference. For any column group the terms by the odd part \(m\) of \(n\). The first term at \(n=m\) is positive, and all terms at \(n=2^\ell m,\ \ell\ge1\), are negative. But
\[
 \frac{a_{2n}(\alpha)}{a_n(\alpha)}=\frac{1}{4\cosh(n\alpha)}\le\frac14,
 \qquad B_x(2n)\le B_x(n).
\]
Therefore the sum for each odd \(m\) is at least
\[
 a_m(\alpha)B_x(m)\left(1-\sum_{\ell\ge1}4^{-\ell}\right)
 =\tfrac23 a_m(\alpha)B_x(m).
\]
Keep the \(m=1\) contribution, and sum over columns. This lower bound for the signed test is also a lower bound for the Wiener norm. The original and product-of-marginals Fourier values are strictly positive, so equality of their logarithms is equivalent to equality of their laws. This proves (1) and the independence criterion for all specified widths. Hypergraph connectivity then determines the finest permissible partition: every edge must lie inside a factorization block, and the component partition meets that condition.

The same comparison gives a computable criterion even when a nontrivial cut must cross columns. For a bipartition of the supplied coordinates, attach weight \(w_i=a_1(\alpha_i)\) to each column-support hyperedge, and find a minimum-weight nontrivial hypergraph cut. Its log-Wiener cost is at most \(\pi^2/4\) times the infimum among nontrivial bipartitions, by dividing the two constants in (1) (a crossed edge always has \(k_i=2\)). This assertion is about the log-Wiener cost, not about balanced partitions or minimization in TV. For explicitly supplied rational values \(q_i=e^{-\alpha_i}\), the weights \(2q_i/(1-q_i^2)\) are rational. The minimum cut is deterministic bit-polynomial: fix any ordered pair of opposite-shore terminals and for every hyperedge introduce a directed edge \(u_i\to v_i\) of capacity \(w_i\), edges from its incident coordinates to \(u_i\), and edges from \(v_i\) back to those coordinates, all with capacity larger than the total weight. A crossing hyperedge forces its weighted edge to cross in that direction, while a noncrossing one pays zero by placing both auxiliaries with its coordinates. Minimize over terminal pairs.

## 4. What the mechanism needs from the scalar noise

The separation proof applies to other **given** symmetric scalar laws whose everywhere-positive characteristic functions have an absolutely convergent real logarithm of the form
\[
 \sum_{n\ge1}(-1)^{n+1}a_n\big(\cos(2\pi nt)-1\big),
 \qquad a_n\ge0,\quad a_1>0,\quad a_{2n}\le\kappa a_n
\]
for some \(\kappa<1/2\). In the lower bound the factor \(2/3\) is then replaced by \(1-\sum_{\ell\ge1}\kappa^\ell=(1-2\kappa)/(1-\kappa)>0\), independently per column if the laws differ. No Gaussian integration is used in the support test itself. For example the difference of two independent Bernoulli variables with common parameter \(0<b<1/2\) has a characteristic function proportional to \(|1+r e^{2\pi it}|^2\) with \(r=b/(1-b)<1\). Its log coefficients have \(a_n=2r^n/n\), so the same exact separation test applies. The fair endpoint is not covered by this argument (its characteristic function can have zeros). Similarly the fixed-common-law identity proof needs only \(a_1>\sum_{n\ge2}|a_n|\), with no sign hypothesis on the other coefficients.

## 5. Relation to continuous covariance and to small statistical errors

For a continuous centered Gaussian, a known forward linear map is characterized distributionally by its resulting covariance. In the discrete setting that fails even before combining coordinates into several blocks. As a simple fully specified example, compare columns \((1,1,1,1)\) with \((2,0,0,0)\) in \(\mathbb Z/N\mathbb Z\) for \(N\ge2\). At a common input width their unreduced scalar sums have equal variance, but their sign-orbit multisets differ for every \(N\). Their reduced output laws thus differ at every finite positive width.

Conversely, the log-Wiener obstruction is not an ordinary statistical test with bounded sample complexity. For instance fix a finite group, let all widths tend to infinity, and assume the column list generates the group. The forward law tends to uniform: for every nontrivial character some column has a nontrivial character evaluation, and the corresponding one-dimensional Poisson Gaussian ratio tends to zero there. Its product of marginals tends to uniform as well, even if some given columns were mixed. Meanwhile \(a_1(\alpha_i)\) diverges as \(\alpha_i\to0\), so the log-Wiener bound can grow even as ordinary total variation tends to zero. The obstruction is to **exact** factorization and quantifies the structure of logarithmic Fourier values, not external distinguishability.

## Prior context

* [Salminen–Vignat, *Probabilistic aspects of Jacobi theta functions*](https://arxiv.org/abs/2303.05942) derives scalar Gaussian character formulas, theta identities, and independent Bernoulli representations. See especially Theorem 7.7. The triple product and scalar logarithm are classical; our use is to control all integer dilations simultaneously on finite groups and compare their signed defects.
* [Lindner–Pan–Sato, *On quasi-infinitely divisible distributions*](https://arxiv.org/abs/1701.02400) treats signed logarithmic characteristics and establishes a general Wiener–Lévy result for nonvanishing characteristic functions on the integers. The present calculation is more specific: it gives uniform *first-harmonic dominance* and a signed test aligned across different given widths.
* [Feldman, *The Skitovich–Darmois theorem for finite Abelian groups*](https://arxiv.org/abs/1106.4134) studies independence of linear forms under different hypotheses on the coefficients and the source laws. Here the source class is fixed, columns may vanish on some components, and the map need not be invertible. [Genise–Micciancio–Peikert–Walter](https://eprint.iacr.org/2020/337), Theorem 3.1, analyzes approximate Gaussian preservation under linear transforms; no inference on standard Ring-LWE follows from the present exact factorization result.
* The [independence-stability note for finite group mixing](finite-group-cyclic-independence-stability.md) uses entropy and automorphism cycles for arbitrary finite-group input laws, not the present noninvertible known Gaussian setting. The [finite progression identity note](finite-progression-fourier-boundaries.md) concerns different scalar sources and zeros in the characteristic function. Neither is needed here.
