# Deterministic retrieval from sparse mixed winding data without a width promise

The [mixed Clifford-winding representation](FactorCliffordWinding.md) has an exact polynomial-time evaluator for each supplied Clifford flag point. It also has an exact evaluator for each supplied Fourier coefficient, but an efficient way to **find** the desired indices was a separate question. A promised polynomial bound on the number of effective characters does suffice for deterministic total retrieval, even without the [grouped cut-width hypothesis](FactorWindingGroupedPrefixMass.md). We give explicit nonadaptive point queries and polynomial bit bounds. No claim is made that the promised sparsity can be arranged for arbitrary BQP.

## 1. Guarantee and relation to sparse Fourier algorithms

Let \(G=(\mathbb Z/2)^h\times(\mathbb Z/4)^m\), with \(n=h+m\). Write \(b:G\to\mathbb Q(i)\) for the Clifford comparator available at exact point queries, and use the normalized Fourier coefficients \(b_\alpha\). All \(b(g)\) in this application belong to \(\{0,\pm1\}\). Thus the general bit model below, in which exact Gaussian rational query values have polynomial bit length, applies.

* Given a true bound \(|\operatorname{supp}\widehat b|\le K\), one can recover the **full exact Fourier support and coefficients** in deterministic bit time polynomial in the circuit size and \(K\), with only nonadaptive evaluations of \(b\) if desired. There is no lower bound on any nonzero magnitude.
* Suppose some set of at most \(K\) coefficients has complement of total absolute mass at most \(\Delta\le1\). Given \(0<\eta\le1\), one can recover an explicit set of exact coefficients leaving total absolute omitted mass at most \(\Delta+\eta\), in deterministic \(\operatorname{poly}(L,K,1/\eta)\) time, where \(L\) is the circuit size. In this second statement we use the winding normal form's exact evaluator **at the found frequency indices**.

These are retrieval results for an already sparse or sparse-tail comparator. The Fourier phase relation \(a_\alpha=b_\alpha\zeta^{s(\alpha)}\) preserves the absolute coefficient magnitudes, so the spectrum can be summed at actual quantum normalization: exactly in the first case, and with additive error at most \(\Delta+\eta\) in the second. For the usual constant decision gap choose \(\Delta+\eta<1/3\). The support bound is a promise; the method need not certify sparsity for a general input. Assume \(n,K\ge1\) below, since the one-element group or \(K=0\) case is direct.

Deterministic sparse Fourier recovery is a developed subject. See [Cheraghchi–Indyk](https://arxiv.org/abs/1504.07648) for stronger bounds in the Boolean case; [Kapralov–Velingker–Zandieh](https://theory.epfl.ch/kapralov/papers/highdimSFFT.pdf) for dimension-independent exact sparse recovery; and [Cheraghchi–Lyu](https://arxiv.org/abs/2611.25334) for substantially better sampling with randomized nonadaptive recovery on general powers of two and a different tail guarantee. Here we use a simple polynomial-collision hash over a lifted binary field, suited to the **mixed** fixed-exponent group, with explicit cost for the Clifford-winding decision. No novelty claim is made for sparse Fourier transforms in general or for their best complexity bounds.

## 2. An isolating family of finite-ring hashes

Embed a binary frequency coordinate \(\alpha_j\) as \(2\alpha_j\in\mathbb Z/4\), and a cyclic one unchanged. Denote the resulting length-\(n\) frequency word by \(\bar\alpha\). Choose a power \(q=2^t\ge2\) and form
\[
        R=(\mathbb Z/4)[X]/(P(X)),
\]
where \(P\) is the monic zero-one lift of a binary irreducible polynomial of degree \(t\). As an additive group \(R\) has the coefficient basis \((\mathbb Z/4)^t\), and reduction modulo two gives the field \(\mathbb F_q\). Select one lift \(v\in R\) per element of \(\mathbb F_q\), for example its zero-one coefficient vector. Define the additive maps
\[
                   H_v(\alpha)=\sum_{j=0}^{n-1}\bar\alpha_j v^j\in R .
\]
For distinct \(\alpha,\beta\) there are at most \(n-1\) chosen \(v\)'s with \(H_v(\alpha)=H_v(\beta)\). The difference polynomial is nonzero modulo four. If one coefficient is odd, its reduction is a nonzero binary-field polynomial of degree at most \(n-1\) and a collision implies a root. If all coefficients are even, write the difference as \(2D\) with \(\bar D\ne0\) modulo two. The coefficient basis shows \(2D(v)=0\) if and only if \(\bar D(\bar v)=0\), giving the same bound. This step does not assume a field structure on \(R\).

For \(u\in(\mathbb Z/4)^t\), the character \(\alpha\mapsto i^{u\cdot H_v(\alpha)}\) is realized by some physical group point \(g_v(u)\in G\): its \(j\)-th coordinate is the dot product of \(u\) with the coefficient vector of \(v^j\), reduced modulo two or four as appropriate. Let \(e_j\) be a unit step in physical coordinate \(j\). At a bucket \(r\in R\) define
\[
 B_{v,r}=\mathbb E_u b(g_v(u))i^{-u\cdot r},\qquad
 B_{v,r,j}=\mathbb E_u b(g_v(u)+e_j)i^{-u\cdot r},
\]
where \(\mathbb E_u\) is uniform on the \(q^2\) coefficient words \(u\). Orthogonality gives
\[
        B_{v,r}=\sum_{H_v(\alpha)=r} b_\alpha,\qquad
        B_{v,r,j}=\sum_{H_v(\alpha)=r} b_\alpha\chi_\alpha(e_j).
                                                        \tag{1}
\]
These exact sums use the same \(q^2\) point queries per shift for every bucket. Collect all queries for all \(v\) and shifts \(0,e_0,\ldots,e_{n-1}\) before using any answer. The count is at most \((n+1)q^3\).

## 3. Full exact retrieval

Choose \(q>(K-1)(n-1)\), with \(q\ge2\). Each true nonzero frequency \(\alpha\) has at least one \(v\) isolating it from every other true nonzero: the union of forbidden \(v\)'s has size at most \((K-1)(n-1)\). In an isolated bucket \(B_{v,r}=b_\alpha\ne0\), and the two or four possible roots for the ratio \(B_{v,r,j}/B_{v,r}\) identify every coordinate exactly. For every nonzero bucket in every map, collect its guessed frequency if its ratios are valid roots for all coordinates and it hashes to that bucket. There are at most \(q^3\) guesses altogether. Collided buckets can give spurious guesses, but the set includes all the true labels. Evaluate their exact coefficients and discard zeros; the exact Gaussian evaluation of a specified winding character suffices.

For a value-only variant without these last frequency calls, plan a second family of the same hashes with field size \(q'>(q^3-1)(n-1)\), and query every unshifted \(g_v(u)\) for this family as well, still in advance. Once the candidate list is known, each candidate is isolated from **other candidates** by some \(v\) in the larger family, which can be checked on the explicit list by ring arithmetic. Since the list contains all true labels, its unshifted bucket at that \(v\) is exactly that candidate's coefficient, including exact zero for a spurious one. This avoids estimating tiny coefficients or inverting a numerically ill-conditioned sparse Fourier matrix.

## 4. Approximate sparsity adequate for an ordinary decision gap

Let \(S\) be a set of at most \(K\) labels with \(\sum_{\alpha\notin S}|b_\alpha|\le\Delta\). Use threshold \(\tau=\eta/K\) and pick \(q\ge 4n(K+16/\tau)\) (increasing to a power of two). For every \(\alpha\in S\) with \(|b_\alpha|\ge\tau\), the fraction of \(v\)'s colliding with another member of \(S\) is at most \((K-1)(n-1)/q\). The mean total absolute mass from the complement colliding with \(\alpha\) is at most \((n-1)\Delta/q\), by summing the pair collision bounds. The fraction of \(v\)'s for which that mass exceeds \(\tau/16\) is at most \(16(n-1)\Delta/(q\tau)\). The two fractions sum to less than one. Thus some bucket has no other head and total tail at most \(\tau/16\).

For that bucket its \(B_{v,r}\) and each \(B_{v,r,j}\) differ from \(b_\alpha\) and \(b_\alpha\chi_\alpha(e_j)\), respectively, by at most \(\tau/16\), by (1). The ratio is within \(2/15\) of the correct root, strictly less than half the minimum separation \(\sqrt2\) of the fourth roots. Hence construct guesses by the **nearest** allowed root in each nonzero bucket, using exact comparisons of \(|B_{v,r,j}-B_{v,r}\rho|^2\), with deterministic ties. Keep only those guessing the correct bucket and test all guesses by the exact winding coefficient evaluator. Retaining the coefficients of magnitude at least \(\tau\) loses at most \(K\tau=\eta\) from \(S\) and at most \(\Delta\) outside. Both the query and evaluation costs are polynomial.

A polynomial bound on spectral \(\ell_1\) alone, or a small \(\ell_2\) tail, is not the promise here. The [physical point-query obstruction](FactorWindingPhysicalQueryBound.md) has Fourier \(\ell_1=1\), exponentially many equal-magnitude nonzero coefficients and exponentially small total squared mass, yet its ideal readout has magnitude one. Its coherent sum cannot be approximated just by discarding individually tiny terms.

## 5. Bit bounds and remaining obstacle

A degree-\(t\) binary field representation can be found by testing all monic degree-\(t\) binary polynomials for irreducibility in \(\operatorname{poly}(q)\) bit operations. For example gcd tests against \(X^{2^j}-X\) for \(1\le j\le\lfloor t/2\rfloor\), computed by modular squaring, detect every proper factor of a reducible candidate. Both field-size parameters are polynomial in the declared retrieval budgets. Ring operations use vectors with coefficients modulo four; bucket computations use exact Gaussian rational sums with phase roots \(1,i,-1,-i\). Their bit size is polynomial even when a nonzero Fourier coefficient is tiny (common denominators, including the final \(q^2\), have polynomial bit length). Where used, the specified-character evaluator is the exact normalized Gaussian sum of the underlying circuit, not a costly inverse-precision approximation.

Thus the **total deterministic retrieval** issue is closed under a true polynomial sparsity or small absolute-tail hypothesis, without presupposing a supplied support, high-weight minimum, or tree width. The independent main gap remains proving a uniformly constructive compilation from arbitrary bounded-error circuits that preserves their decision gap *and* provides that sparsity (or another efficiently aggregatable form). This is not an oracle statement about BQP, a classical randomized simulation, or a proof of \(P=BQP\).

Run the companion verification in normal Python for exact field-lift collision, bucket and support checks.
