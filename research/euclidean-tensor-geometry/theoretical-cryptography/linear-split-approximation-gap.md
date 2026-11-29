# Exact versus approximate linear splitting of a supplied probability law

A change of linear coordinates can sometimes break a high-dimensional law into independent blocks. Exact splitting and nearest-to-independent splitting have different complexity even for fully specified, positive, nearly uniform mathematical laws. The separation below holds with one-bit first block, a single common weight, and a polynomial-length list of parity functions. It applies to actual mutual information and the distance to the **best** product in Hellinger distance, rather than fitting a pairwise correlation proxy.

The inputs are complete forward descriptions. There is no sample, unknown value, decoding problem, or implementation.

## 1. Model, statements and exact splitting

Use the uniform measure \(U\) on \(G=\mathbb F_2^n\), let \(n\ge2\), and identify its dual by \(\chi_a(x)=(-1)^{a\cdot x}\). Let \(S\subset G^*\setminus\{0\}\) be a nonempty set of \(M\) **distinct** supplied characters, given as binary column vectors. For rational \(0<t<1\) give \(P_t\) the density
\[
  \frac{dP_t}{dU}(x)=\frac{\prod_{a\in S}(1+t\chi_a(x))}
                                {\mathbb E_U\prod_{a\in S}(1+t\chi_a)} .
  \tag{1}
\]
The normalizer is not supplied; the factor list is the input. Write \(F=\sum_{a\in S}\chi_a\). A split \(\mathcal S=(L,H)\) in the dual with \(G^*=L\oplus H\) gives a pair of output blocks: choose bases for \(L,H\), and take the corresponding linear coordinates on \(G\). Outcomes from different choices of bases within a block differ by a bijection, which leaves each objective unchanged. Put
\[
 c_{\mathcal S}=|S\setminus(L\cup H)|.
\]
A *thin split* has \(\dim L=1\). Let \(I_{\mathcal S}(P_t)\) denote the mutual information of its two blocks, measured in nats. For probability laws \(P,Q\) use \(h^2(P,Q)=1-\sum_x\sqrt{P(x)Q(x)}\), and set
\[
 h_{\mathcal S}^2(P_t)=\inf_{Q_L,Q_H}h^2(P_t,Q_L\otimes Q_H).
\]

**Theorem.** For \(0<tM\le1/64\), for every split into two nonempty blocks,
\[
   \left|\frac{2 I_{\mathcal S}(P_t)}{t^2}-c_{\mathcal S}\right|
       \le256tM^2,\qquad
   \left|\frac{8 h^2_{\mathcal S}(P_t)}{t^2}-c_{\mathcal S}\right|
       \le256tM^2 .
   \tag{2}
\]
The constants are independent of the dimension, splitting, and dependence of the supplied characters. For (1), exact independence for any split is equivalent to \(c_{\mathcal S}=0\), for **every** \(0<t<1\).

Testing whether *some* thin split is exactly independent takes polynomial time. On the other hand fix \(t=1/[4096(M+1)^2]\) for every input of size \(M\). For either of the two normalized objectives on the left of (2), finding its minimum over thin splits to additive accuracy \(1/4\) is NP-hard under deterministic polynomial-time reductions. Equivalently, deciding whether that minimum is at most a given half-integer with a promised \(3/8\) gap is NP-hard and has a polynomial certificate on yes-instances. In unnormalized divergence units the required accuracy is inverse polynomial in the input length. The reduction uses no repetitions in \(S\).

If \(S\) instead consists of the edge-incidence columns of a supplied simple connected graph, with one coordinate deleted, a minimum edge cut gives a thin split attaining the smallest possible integer \(c_{\mathcal S}\). In this graph class it gives the normalized approximate minima in polynomial time for the same fixed choice of \(t\). An additional version of the hardness holds for convolutions of independently supplied atom/uniform-subspace laws, proved in §5.

To see the exact statement, let \(u=\operatorname{atanh}t\). Then \(\log(1+t\chi)=\text{constant}+u\chi\), so (1) is exactly proportional to \(e^{uF}\). A positive law is a product across the split if and only if its log density is a sum of two functions, one on each block; these are exactly the functions without mixed Fourier coefficients. Because each distinct \(\chi_a\) has coefficient \(u>0\), the criterion is \(c_{\mathcal S}=0\).

If \(S\) does not span \(G^*\), take a hyperplane containing \(S\) and any complementary line. If \(S\) spans \(G^*\), a thin exact split must put one supplied character \(v\) on the line and all others on its complementary hyperplane. This is possible precisely when some \(v\) is not in the span of the other marks, a condition testable by ordinary Gaussian elimination. This exact-index result is the line case of the supplied-weight factorization principle [positive-group-weight-factorization.md](positive-group-weight-factorization.md).

## 2. Uniform entropy expansion

Consider any density \(W=1+\delta\) on a product of two finite probability spaces, with \(\mathbb E_U\delta=0\). Conditional expectation is an orthogonal projection in \(L^2(U)\) and does not increase \(L^\infty\) norm. If \(F_A\) and \(F_B\) are the two projections of \(F\) onto functions of the individual blocks, set \(F_\times=F-F_A-F_B\). The zero-mean spaces of both blocks and the interaction space are mutually orthogonal. Here \(\|F\|_2^2=M\), \(\|F\|_\infty\le M\), and
\[
                          \|F_\times\|_2^2=c_{\mathcal S}.
                          \tag{3}
\]

For (1), write \(u=\operatorname{atanh}t\); with \(tM\le1/64\) we have \(u\le 2t\), \(|u-t|\le2t^3\), and \(uM\le 1/32\). Put \(R=e^{uF}-1-uF\). Taylor's bound \(|R|\le u^2F^2\) and positivity give \(0\le \mathbb E R\le u^2M\) and \(\|R\|_2\le u^2 M^{3/2}\). Since \(\mathbb E e^{uF}=1+\mathbb E R\),
\[
 \|W-1-uF\|_2
  \le \|R\|_2+\mathbb E R+u\|F\|_2\,\mathbb E R
  \le 3u^2 M^{3/2}.
\]
Also \(\|W-1\|_\infty\le e^{2uM}-1\le3uM\). In particular,
\[
 \|\delta-tF\|_2\le14t^2 M^{3/2},\qquad
 \|\delta\|_\infty\le6tM,\qquad \|\delta\|_2\le 1.5t\sqrt M .
 \tag{4}
\]
The same bounds hold with \(\delta,F\) replaced by their projected versions.

For \(|s|\le3/8\), \(|(1+s)\log(1+s)-s-s^2/2|\le |s|^3\), by bounding the third derivative. For each of the whole law and the two marginals, (4) therefore bounds its relative entropy from uniform minus \(t^2\|F_{\rm corresponding}\|_2^2/2\) by
\[
 \frac12\big(\|\delta_{\rm corresponding}\|_2+t\|F_{\rm corresponding}\|_2\big)
   \|\delta_{\rm corresponding}-tF_{\rm corresponding}\|_2
   +\|\delta_{\rm corresponding}\|_\infty
           \|\delta_{\rm corresponding}\|_2^2
 \ \le\ 31 t^3 M^2 .
\]
The mutual information is the whole-law relative entropy from the uniform product minus the two marginal relative entropies from uniform. Using (3) gives the first bound of (2), with \(186\) in place of \(256\).

## 3. Uniform best-product Hellinger expansion

View \(K=\sqrt W\) as a real two-block tensor, equipped with the \(L^2(U)\) Hilbert norm. Its norm is \(1\). Its largest singular value \(\sigma_1\) is the maximal affinity with a product law: the affinity with \(Q_L\otimes Q_H\) is the inner product of \(K\) with the tensor \(\sqrt{dQ_L/dU_L}\otimes\sqrt{dQ_H/dU_H}\). As \(K\) is pointwise nonnegative, replacing the optimizing unit vectors by their absolute values cannot decrease the maximum, and nonnegative unit vectors parametrize exactly the product laws. Thus \(h^2_{\mathcal S}=1-\sigma_1\).

If \(\rho(K)\) is the Euclidean distance to rank at most one, including zero, then \(\rho(K)^2=1-\sigma_1^2\), by projecting onto a best unit tensor line. The function \(\rho\) is 1-Lipschitz since it is a distance to a fixed set. With \(K_0=1+tF/2\), the scalar Taylor bound \(|\sqrt{1+s}-1-s/2|\le s^2\) for \(|s|\le3/8\) and (4) give
\[
                           \|K-K_0\|_2\le16t^2M^{3/2}.
\]
For the upper bound on \(\rho(K_0)\) use the rank-one tensor \((1+tF_A/2)(1+tF_B/2)\). Its error is at most \(t\sqrt{c_{\mathcal S}}/2+t^2M/4\), since the two pure-block \(L^2\) norms are at most \(\sqrt M\).

For the lower bound let \(T\) be a closest rank-at-most-one tensor to \(K_0\); one exists by optimizing a scalar coefficient and two unit vectors in finite dimension. Since \(1\) is a candidate, \(\|T-1\|_2\le2\|K_0-1\|_2=t\sqrt M\). Write \(T\) as the sum of its scalar, two pure zero-mean, and mixed parts. Its scalar part \(\beta\) has \(|\beta|\ge1/2\). For a rank-one tensor its mixed part equals the outer product of the two pure parts divided by \(\beta\), by expanding each factor around its mean. Its norm is at most \(2t^2M\). Comparing mixed parts gives the lower bound \(t\sqrt{c_{\mathcal S}}/2-2t^2 M\). Therefore
\[
          \left|\rho(K)-\frac t2\sqrt{c_{\mathcal S}}\right|
                \le18t^2 M^{3/2}.
\]
Its squared error from \(t^2 c_{\mathcal S}/4\) is at most \(24 t^3 M^2\), since \(tM\le1/64\) and \(\rho(K)\le t\sqrt M\). For \(0\le z\le1/2\), \(0\le1-\sqrt{1-z}-z/2\le z^2\). Use \(z=\rho(K)^2\) to bound the error in \(h^2_{\mathcal S}\) from \(t^2 c_{\mathcal S}/8\) by \(13t^3M^2\). This proves the second bound of (2). The argument used only (3)–(4) and their norm bounds, so also applies to a linear density \(1+tF\), and permits a noninteger energy \(\|F_\times\|_2^2\) with an upper bound \(M\) on both \(\|F\|_2^2\) and \(\|F\|_\infty\).

## 4. The exact optimization behind the gap

Write a thin split as \(H=\ker \ell\), \(L=\langle v\rangle\) with \(\ell(v)=1\), where \(\ell\) is a nonzero functional on \(G^*\). For this hyperplane the mixed count is
\[
             \big|\{a\in S:\ell(a)=1\}\big|-1_{\{v\in S\}} .
             \tag{5}
\]
If \(S\) spans, there is always a mark with \(\ell(a)=1\); for a fixed \(\ell\) use it for \(v\). The best count is then the minimum over \(\ell\ne0\) of the Hamming weight of its mark-incidence word, minus one. This is a binary linear code minimum-distance problem on a matrix with **distinct nonzero columns**.

For completeness reduce general code minimum distance to these distinct columns. Take a given generator matrix of a nonzero binary linear code, replace its rows by a row basis, and remove zero columns. Its \(N\ge1\) remaining columns \(a_j\) span their ambient field space; repetitions are allowed. Choose the smallest integer \(b\) with \(2^{b-1}>N\). In a new dummy space \(\mathbb F_2^b\), give repeated instances of each original column distinct labels \(z_j\) (labels can be reused across different original columns). Form the explicit set
\[
      S=\{(a_j,z_j):1\le j\le N\}
           \ \cup\ \{(0,z):z\ne0,\ z\in\mathbb F_2^b\}.
      \tag{6}
\]
All its columns are distinct and nonzero, it spans the enlarged space, and its size is \(O(N)\). If a nonzero \(\ell\) has nontrivial restriction to the dummy space, at least \(2^{b-1}>N\) pure dummy marks evaluate to one. Otherwise its mark weight is exactly the corresponding original codeword weight. So the least mark weight is exactly the given code's minimum distance. In particular the optimum \(c_*\) is this distance minus one.

With the stated \(t\), both normalized objectives are within \(1/16\) of the integer \(c_{\mathcal S}\) for every split. The minima are accordingly within \(1/16\) of \(c_*\). Given a code minimum-distance threshold \(K\in\mathbb Z\), take the half-integer threshold \(K-1/2\). If the distance is at most \(K\), then \(c_*\le K-1\); otherwise \(c_*\ge K\). Both cases have the promised gap from the threshold. A candidate \((\ell,v)\) whose count is at most \(K-1\) is a polynomially checkable certificate; the proof of the gap needs no oracle for exact comparisons of logarithms or singular values. [Vardy's binary minimum-distance theorem](https://doi.org/10.1109/18.641542) establishes NP-hardness of the input decision. This theorem is a reduction from a complexity statement, not an algorithm for minimizing an arbitrary codeword.

For the graph special case of a connected simple graph, the deleted vertex coordinate may be set to zero when labeling the vertices by a binary \(\ell\). Then a nonzero \(\ell\) gives a nontrivial edge cut, and the number of marks evaluating to one is its cut size. Finding a minimum cut and a marked edge crossing it constructs a split minimizing (5). It returns a value within \(1/16\) of the normalized minima and a split whose normalized objective lies within \(1/8\) of the minimum (not a claim of exact optimality among ties for the nonlinear objectives).

## 5. The same gap for a compact convolution law

Keep the distinct mark set \(S\) with \(M\ge2\) and let the forward law now be
\[
   P=\mathop{*}_{a\in S}\big[\gamma\,\delta_0+(1-\gamma)U_{\ker a}\big],
       \qquad \gamma=2^{-(n+20)} .
   \tag{7}
\]
Here \(\ker a\subset G\) is the hyperplane that the character \(a\) annihilates; it is fully specified by the nonzero linear equation \(a\cdot x=0\). Formula (7) is a list of independently generated summands, not a mixture over entire product laws. All parameters are given. The transform of any one factor is \(1\) on \(0,a\) and \(\gamma\) elsewhere. Thus at each supplied mark the Fourier coefficient of \(P\) is \(t=\gamma^{M-1}\), and at each other nonzero character it is \(t\gamma\). Equivalently \(W=1+t(F+\gamma J)\) where \(J=\sum_{a\ne0,\,a\notin S}\chi_a\).

The norm bounds \(\|F+\gamma J\|_2^2,\|F+\gamma J\|_\infty\le M+1\) follow from \(\gamma2^n\le1\). Its mixed energy is \(c_{\mathcal S}\) plus a number at most \(\gamma^2 2^n\), by exact orthogonality. The expansions from §§2–3 apply with \(M+1\) as bound and no linearization error in \(W\). Since \(t(M+1)^2\le9\gamma\) for \(M\ge2,\gamma\le1/2\), the total normalized error is less than \(1/16\). The same reduction (6) gives hardness for (7). Here the unnormalized tolerance can be exponentially small, but its binary encoding and all input descriptions are polynomial, rather than a claim of inverse-polynomial tolerance for this version.

## 6. Source comparison

[Painsky, Rosset and Feder's finite-field linear ICA work](https://arxiv.org/abs/1809.05815) studies optimizing the sum of coordinate entropies over an invertible linear transformation. Its binary linear objective selects a full independent basis from the ordered one-dimensional entropies. Their [finite-alphabet ICA paper](https://arxiv.org/abs/1508.04934) also discusses optimization over **arbitrary bijections** on an explicitly tabulated alphabet, a different input representation and permissible map set. Here the two block sizes are \(1,n-1\), and all supplied laws have a polynomial-length common-parameter representation. The invariant used in the gap is the mixed spectral mass, which is controlled by a code's least nonzero weight, not by sorting a full coordinate basis or a distribution table. Vardy's theorem supplies the source complexity result; the reduction here adds the probability-law embeddings, uniform true-distance estimates and the distinct-mark gadget. The finite code interpretation concerns only given forward probability weights. We do not infer an unknown transform from data, perform decoding, or claim consequences for a cryptosystem.

The accompanying verifier checks the distinct-mark gadget, graph minimum cuts, and the true finite-distribution entropy and best Hellinger values on small cases. Numerical entropy/square-root checks are diagnostics only; all error guarantees are proved analytically above.
