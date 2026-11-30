# When the actual dyadic trace-image decision prior already has a module hardness proof

The Peikert–Pepin relative-trace reduction uses **Module-LWE over the lower field**, at increased module rank and with the trace image of the prescribed upper error law. That image is generally not the lower-field Ring-LWE prior bearing the same name. For the LPR and PRSD shared-width priors, there is nevertheless a parameter range in which the **actual trace-image** decision law is covered by the published Langlois–Stehlé module hardness theorem. The useful comparison has the opposite direction to shrinking the trace-image prior back to the original shape: the published rank-\(r\) shape-two module law can be compared forward to the larger-shape trace image, exactly as a batch law. We give the scale and rank conditions. A separate note identifies precisely what can and cannot be read from the module GDP calculation of Boudgoust–Jeudy–Roux-Langlois–Wen.

These are statements about existing hardness reductions and explicitly supplied error distributions. No new decision, search, secret recovery, or parameter-attack method is proposed.

## 1. Two published interfaces, with their rank and prior conventions

Take \(F=\mathbb Q(\zeta_{2^b})\subset K=\mathbb Q(\zeta_{2^a})\), \(a>b\ge2\). Let \(n=[F:\mathbb Q]\), \(r=[K:F]=2^{a-b}\), and \(N=nr=[K:\mathbb Q]\). Work throughout with canonical real orthonormal coordinates, counting both conjugate embeddings. A scalar width \(w\) denotes a law with real density \(w^{-1}\exp(-\pi x^2/w^2)\); our Gamma formulas use **width squared**, not the ordinary variance \(w^2/(2\pi)\).

[Peikert–Pepin, Theorem 6.1 and Corollary 6.2](https://eprint.iacr.org/2019/878.pdf) use a known relative free integral basis and the extended ideal modulus. The dyadic tower has this basis, e.g. the first \(r\) powers of the upper root, and any integer modulus \(q\) is an extended modulus. For an upper rank-one problem, the lower rank is \(r\), so the total integer rank is still \(N\). More generally an upper module of rank \(k'\) goes to lower rank \(rk'\), at total integer rank \(Nk'\). Neither the ring label nor the number of scalar coordinates of one response is the total module rank.

The published scalar trace is unnormalized, and maps the upper codifferent to the lower codifferent. In canonical orthonormal complex blocks the trace adds the \(r\) upper complex coordinates above each lower complex place. Conditional on Gaussian widths, the lower squared widths are thus sums of upper squared widths. This statement uses the actual codifferent torus for the unnormalized trace, not an assumed torus automorphism from division by \(\sqrt r\). The error law is pushed forward exactly, as is the uniform null in that reduction. The fixed label is mapped by the relative coordinate chart and stays fixed throughout the batch; a uniform label stays uniform. When the width is drawn once for the entire input batch, the pushforward of that width prior is drawn once for the entire output batch. Conditional on the new width vector, row errors are iid, because their conditional law given the old vector depended on it only through the new one. PP writes the response in the \(q\)-scaled torus; dividing the response and its error by \(q\) gives the LS convention, and commutes with trace. These points apply the per-law theorem, rather than treating a mixture of error densities as fresh independent widths.

[Langlois–Stehlé (LS), §2, Definition 4.6 and Theorem 4.7](https://eprint.iacr.org/2012/090.pdf) distinguish a search oracle promised all \(\Psi_{\le\alpha_0}\) from their average decision oracle with one common width prior \(\Upsilon_{\alpha_0}\). At each complex place in their lower-field decision law the squared width is
\[
 \alpha_0^2+\alpha_0^2\sqrt n\,G,\qquad G\sim\Gamma(2,1).
\tag{1}
\]
These choices are independent across complex places and shared across rows. At lower module rank \(r\), the unchanged-modulus decision implication follows from the LS quantum worst-case reduction and its classical search-to-decision step when
\[
 \begin{gathered}
 0<\alpha_0<1,\qquad
 q \text{ prime},\quad q\equiv1\bmod 2^b,\quad q\le \operatorname{poly}(N),\\
 \alpha_0 q > 2\sqrt r\,\omega(\sqrt{\log n}).
 \end{gathered}
\tag{2}
\]
Use their negligible smoothing parameter \(\varepsilon(N)=N^{-\omega(1)}\) and Mod-GIVP approximation parameter
\(\sqrt{8Nr}\,\omega(\sqrt{\log n})/\alpha_0\). These are precisely the stated LS conditions with \(N=nr\); the comparison below does not remove them.

## 2. Which Gamma law can be enlarged to which?

Let \(X=A+B\,G_k\) and \(Y=A'+B'G_{k'}\), where \(A,A'\ge0,\ B,B'>0\), the Gamma variables have shape \(k,k'>0\) and unit scale, and the convention for shape zero in a difference law is the constant zero. There exists an independent \(V\ge0\) such that \(X+V\) has the law of \(Y\) if and only if
\[
 A'\ge A,\qquad k'\ge k,\qquad B'\ge B .
\tag{3}
\]

For necessity, essential lower endpoints under independence add, so \(\operatorname{ess\,inf}V=A'-A\ge0\). Subtracting both endpoints gives a ratio of Laplace transforms which must be at most one. At large Laplace parameter its power is \(k-k'\), requiring \(k'\ge k\). If \(B'<B\), the target has a finite moment generating function at \(1/B\), whereas \(X\) does not; adding a nonnegative variable cannot fix that. For sufficiency, at \(B'=B\) use the usual independent Gamma difference and add \(A'-A\). In general the Laplace ratio for the centered positive variables is
\[
 (1+B't)^{-(k'-k)}
 \exp\!\left[-k\int_0^\infty
       (1-e^{-tu})\frac{e^{-u/B'}-e^{-u/B}}{u}\,du\right].
\]
The first term is Gamma (or constant at equal shape); the second is the Laplace transform of a nonnegative compound Poisson variable because the integrand's Lévy measure is nonnegative and finite, of total mass \(k\log(B'/B)\). This follows directly by integrating the log identities for \(1+Bt\). This standard Gamma decomposition is included to make the precise parameter test independent of a stochastic order terminology.

For blockwise independent width priors, (3) applies independently per place. In the reverse direction, if two block-diagonal width priors differ in a way forbidding any such independent nonnegative addition even in one block, arbitrary independent additive padding does not get around that obstruction for exact equality at **all** batch lengths. Indeed the [wrapped batch theorem](https://github.com/mxym/math/blob/5e4190421f215ece7a1b7ef8c5c21c8f42823789/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-wrapped-gamma-batch-padding.md) identifies all-batch exactness with independent positive semidefinite addition at the covariance level. The actual width/covariance normalization here differs by a fixed positive factor and so has the same condition. If the sum is block scalar almost surely and the source already lies in that linear subspace, the added matrix lies there too; its individual block scalars are nonnegative. This necessity is for the independent all-batch interface only, not for every possible reduction or a fixed finite sample budget.

In the sufficient direction the mathematical equality is particularly simple. Conditional on both width vectors, sums of independent centered Gaussians add the squared widths row by row; the conditional product law depends only on their sum. Therefore the exact target is produced with its width drawn once for the entire batch. The uniform null remains the product Haar law under any independent additive translation, even a translation whose coordinates are correlated. The known coefficient and shift charts are unchanged by this distribution equality. It does not change secret rank, include any use of an unknown center, or posit access to the realized source width.

For these comparisons the maximal LS parameter available in the all-batch independent-addition class, for a target \(A_t+B_t\,\Gamma(k_t,1)\) with \(k_t\ge2\) and identical parameters across complex places, is
\[
 \alpha_*^2=\min\{A_t,\ B_t/\sqrt n\}.
\tag{4}
\]
There is no such parameter if \(k_t<2\). The LS parameter must of course satisfy its independent restriction \(\alpha_0<1\). The applications below have the second term in (4) as the minimum, so the shape difference is used at a common scale, with no compound Poisson term.

## 3. The actual trace images and direct LS implications

### 3.1. LPR prior in the upper field

In [LPR Definition 3.5](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf), with upper parameter \(\alpha_K\), the one-place squared width is \(\alpha_K^2+\alpha_K^2\sqrt{N}\,\Gamma(2,1)\). Accordingly the actual lower-field trace-image prior has parameters
\[
 A_t=r\alpha_K^2,\qquad B_t=\alpha_K^2\sqrt N,\qquad k_t=2r.
\]
The maximum (4) is \(\alpha_*=\alpha_K r^{1/4}\). At this parameter the additional independent law in each squared width is precisely
\[
 (r-\sqrt r)\alpha_K^2 + \alpha_K^2\sqrt N\,\Gamma(2r-2,1).
\]
In particular it needs no knowledge of the source realization. The direct unchanged-modulus implication using (2) requires \(\alpha_K r^{1/4}<1\), and its width-times-modulus condition is
\[
 \alpha_K q>2r^{1/4}\,\omega(\sqrt{\log n}).
\tag{5}
\]
Together with the lower-field split-prime and polynomial-size promises in (2), this covers the actual rank-\(r\) trace-image average decision model by the published LS worst-case theorem, at the approximation factor stated there with \(\alpha_0=\alpha_*\).

### 3.2. PRSD prior in the upper field

In [PRSD Definition 6.1](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), for a complex place, the sum of squares of two independently drawn \(D_{1/\sqrt2}\) real variables has law \(\Gamma(1,1/(2\pi))\) in width conventions. Multiplying by \(\alpha_K^2/2\) and adding the deterministic part gives the upper one-place law
\(\alpha_K^2 f(N)^2/2+(\alpha_K^2/(4\pi))\,\Gamma(1,1)\), where \(f(N)=\omega(\sqrt{\log N})\) is the public baseline function of PRSD. The actual trace-image law has
\[
 A_t=r\alpha_K^2 f(N)^2/2,\qquad
 B_t=\alpha_K^2/(4\pi),\qquad k_t=r.
\]
Since \(r\ge2\) and \(A_t\ge B_t/\sqrt n\) for sufficiently large \(N\) under the displayed baseline promise, (4) is
\[
 \alpha_*=\frac{\alpha_K}{2\sqrt{\pi}\,n^{1/4}}.
\]
The difference is a nonnegative deterministic offset plus an independent shape-\((r-2)\) Gamma with scale \(B_t\); at \(r=2\) that term is zero. In addition to the same split-prime and polynomial-sized \(q\) hypotheses, the LS condition is now
\[
 \alpha_K q>4\sqrt{\pi}\,n^{1/4}\sqrt r\,\omega(\sqrt{\log n}).
\tag{6}
\]
This is not the original PRSD any-modulus range. In both cases the retained hypothesis is an oracle for **rank-\(r\) average decision at the specified trace-image prior**, not a rank-one oracle over \(F\).

The exact distribution calculations are in the continuous conventions of the cited problems. In the matched-scale cases the Gamma increments have integer shape \(O(r)\). For polynomially many rows and efficiently approximable public scales they admit finite-bit approximations at negligible total error: use a coupling of the \(O(N)\) unit exponentials with finite-precision approximations truncated on an event of negligible probability, and approximate the public multipliers with guard bits. Since the final squared widths have lower bound \(\alpha_0^2\), uniform absolute errors \(O(\epsilon\alpha_0^2/(mn))\) in the widths give \(O(\epsilon)\) error for the \(m\)-row Gaussian batch by the scalar Gaussian comparison and a product hybrid; wrapping cannot increase it. Shared quantities are approximated once, not independently by row. This is only an accuracy check on the distribution comparison, not an implementation claim.

If attempting a non-split final modulus \(p\) through LS alone, their Theorem 4.8 is a **different** prerequisite, with an auxiliary split prime and a parameter loss \(n^{1/4}N^{1/2}\omega(\log^2 N)\max(1,q/p)\) from the auxiliary \(\alpha_0\) to the final shape-two width parameter. The final shape-two parameter would still have to fit (4). The direct match above makes no claim of avoiding that cost, that its conditions are necessary for all hardness proofs, or that the original PRSD bound with arbitrary modulus transfers unchanged to this lower-field rank.

## 4. A source-scope caveat for the alternate module GDP route

[Boudgoust–Jeudy–Roux-Langlois–Wen, Appendix B, Lemmas 12 and 17](https://cjeudy.github.io/assets/pub/BJRW20_Towards_Classical_Hardness_MLWE_Linear_Rank.pdf) are a natural alternate source for module hardness, but their local Gaussian calculation must not be identified with Definition 6.1 of PRSD merely by using the same symbol \(\Upsilon_\alpha\). In the fixed author-hosted version, §2.3 defines the complex-place shape-one prior. Lemma 17 instead displays the squared width
\[
 (w\Delta/q)^2+(w^2/q^2)\sum_{j=1}^{\ell}|\sigma_i(e_j)|^2
\]
at the baseline choice of DGS width \(w\), where the GDP vector has \(\ell\) independently sampled Gaussian entries of width \(g\). Each squared complex embedding is \(\Gamma(1,g^2/(2\pi))\) with the canonical coordinates counted in the above convention. Their sum is therefore
\[
 (w\Delta/q)^2+\frac{w^2g^2}{2\pi q^2}\,\Gamma(\ell,1).
\]
The sentence after Lemma 17 identifying this with the shape-one prior is not an exact equality for \(\ell>1\). For \(\ell=r\) the actual complex-place *shape* in the displayed formula is the PRSD **trace-image shape**, not the original lower-field PRSD shape. This observation concerns only the declared baseline width formula. It does not check the rest of that GDP reduction, prove its theorem with a substituted prior, or invalidate any result supported by an independent argument. In particular this note does not use Lemma 12 to claim a classical arbitrary-modulus implication for the trace image.

The positive conclusion in §3 uses only the separately stated LS theorem and the verified Gamma comparison. It gives an existing worst-case hardness route for the correct lower-field oracle promise when (2) holds together with (5) or (6), respectively. The quantum step of LS is retained, the result does not lower total rank, and it supplies no algorithm for standard Ring-LWE. The accompanying verifier checks the scale arithmetic, rank counts, and exact common-scale law identities on finite synthetic inputs only.
