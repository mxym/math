# A rank-moment bound for reversing centered Gaussian incidence sampling

The Gaussian-image and modular-incidence comparisons in [Albrecht–Felderhoff–Lai–Lapiha–Woo (AFLLW), Lemma 7.2](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) are different. A small ordinary error in a Gaussian image is not a negligible, common-sphere output for Lemma 7.1. Here we address the **other** comparison, H0 to H1: two orders of conditioning on \(AX=0\) for declared independent Gaussian vectors. A single averaged deficiency moment controls the entire joint law, including the shared matrix. For product coefficient Gaussians it gives a negligible-error regime at constant coefficient width for any integral modulus, including ramified and nonsquarefree moduli. It makes no claim about the other hybrids or the existence of a general Ring-LWE algorithm.

## 1. The complete experiments

Let \(R\) be a ring of integers of degree \(d\) with a fixed integral basis, \(q\ge2\) an integer, \(S=R/qR\), and \(M,n,k\ge1\). Write \(\bar X\) for the reduction of \(X\in R^{M\times k}\). Fix an ambient distribution \(\mu\) on \(X\) in which all scalar basis coordinates are independent integer discrete Gaussians:
\[
   \Pr[Z=z]\ \propto\ \exp(-\pi (z-a)^2/w^2),\qquad a\in\mathbb Z,\quad w>0 .
\]
The centers and widths may be different in every coordinate, fixed in advance, and are the same in both experiments. Write \(\mu_0\) for the corresponding law with all centers zero. These assumptions include two blocks with different spherical canonical widths over a power-of-two cyclotomic ring, because its power basis is orthogonal with a common squared canonical length \(d\).

* \(P\): First \(A\) uniform in \(S^{n\times M}\). Then take \(X\sim\mu\) conditioned on \(A\bar X=0\).
* \(Q\): First \(X\sim\mu\). Then take \(A\) uniform subject to \(A\bar X=0\).

The conditioning is defined for every first draw: \(X=0\) has positive ambient mass and \(A=0\) is always allowed. In \(P\), given the *same* \(A\), the columns are independent draws from their respective original Gaussian laws restricted to the corresponding congruence lattice. The compared objects include the full integer lifts, not only residues. Neither experiment conditions on the event that a previously unknown secret was recovered.

For the zero-center prior set
\[
   \Delta
   =\mathbb E_{X\sim\mu_0}\big[|\ker(\bar X:S^k\to S^M)|^n-1\big].
\]
Then, for the declared integer centers,
\[
                              \operatorname{TV}(P,Q)\le \min(1,\Delta).       \tag{1}
\]
In particular, this uses an \(n\)-th moment, not merely high-probability full rank, and it makes no separate smoothing or width-ceiling assumption.

**Proof.** Put \(B=|S|^{nk}\), let \(U\) be uniform on \(A\), and let \(L=B\,1_{A\bar X=0}\,U\otimes\mu\), a finite measure that need not have mass one. Write \(\alpha(A)=\Pr_\mu[A\bar X=0]\), \(\beta(X)=\Pr_U[A\bar X=0]\), and use \(\alpha_{0,j}\) for the centered hit probability of column \(j\) at fixed \(A\). The \(L^1\) differences are exactly
\[
 \|P-L\|_1=\mathbb E_U|1-B\alpha(A)|,\qquad
 \|Q-L\|_1=\mathbb E_\mu|1-B\beta(X)|.
\]
There are \(|S|^n\) additive characters on \(S^n\). On composing each character with the additive map \(v\mapsto Av\), its expectation under the centered product law is nonnegative real: for each scalar centered Gaussian the characteristic function is a positive periodized Gaussian by Poisson summation. An integer shift merely multiplies each coefficient by a unit phase. The trivial character contributes one. Consequently, with \(\alpha_j(A)\) the declared hit probability of column \(j\),
\[
 \big||S|^n\alpha_j(A)-1\big|\le a_j(A):=|S|^n\alpha_{0,j}(A)-1,\quad a_j(A)\ge0.
\]
Expanding the product shows \(|B\alpha(A)-1|\le\prod_j(1+a_j(A))-1=B\alpha_0(A)-1\). This step is for conditionally independent columns, not a marginal replacement of a shared-\(A\) batch.

For fixed \(X\), each uniform row of \(A\) maps uniformly onto \(\operatorname{im}(\bar X^{\mathsf T})\), so \(\beta=|\operatorname{im}(\bar X^{\mathsf T})|^{-n}\). The quotient \(S\) is a product of finite chain rings. Smith elimination there, choosing a nonzero entry of least valuation at each pivot, gives equal image cardinalities for \(\bar X\) and \(\bar X^{\mathsf T}\). Hence \(B\beta=|\ker\bar X|^n\ge1\). Applying Fubini to the zero-center version of \(L\) gives \(\mathbb E_U(B\alpha_0-1)=\Delta\). For the declared centers, \(\mathbb E_\mu(B\beta-1)=\mathbb E_U(B\alpha-1)\le\Delta\) by the same calculation and the column bound. Divide the resulting \(L^1\) triangle inequality by two. \(\square\)

**Declared nonzero incidence and failure conventions.** The same bound holds for any fixed \(V\in S^{n\times k}\) when conditioning on \(A\bar X=V\), if an impossible conditional draw returns a tagged failure that retains the first-drawn object. In the common measure use \(1_{A\bar X=V}\); its \(L^1\) comparisons now include the missing-row or missing-column mass, still exactly \(\mathbb E|1-B\alpha|\) and \(\mathbb E|1-B\beta|\). The column Fourier calculation only gains known character phases. For fixed \(X\), either the congruence is solvable and \(B\beta=|\ker\bar X|^n\), or it is unsolvable. In the latter case \(\bar X^{\mathsf T}\) is not onto and \(|\ker\bar X|\ge2\), so \(1\le|\ker\bar X|^n-1\). Thus the second \(L^1\) comparison is bounded by the *homogeneous* shifted-prior deficiency moment, which is at most \(\Delta\) as above. No experiment with a zero denominator is silently normalized.

## 2. An explicit finite-width bound for every \(q\)

Let the actual scalar widths be at least \(w_0\ge1\), and set
\[
 b_w(h)=\frac{\sum_{z\in\mathbb Z}e^{-\pi h^2z^2/w^2}}
                 {\sum_{z\in\mathbb Z}e^{-\pi z^2/w^2}}\quad(h\mid q),\qquad b_w(1)=1.
\]
Let \(\gamma>0\) be any certified exponent with \(b_w(h)\le h^{-\gamma}\) for each \(h\mid q\) and every declared width \(w\). Let \(Q_i\) be the residue-field sizes of the local chain rings of \(S\), \(1\le i\le L_0\). Set \(x_i=2Q_i^{\,n+k-\gamma M}\). If all \(x_i<1\), then
\[
                         \Delta\ \le\ \prod_{i=1}^{L_0}(1-x_i)^{-1}-1.     \tag{2}
\]
In particular, for \(0<\delta\le1\), the wholly public inequality
\[
                     \gamma M\ge n+k+\log_2(8d\log_2(q)/\delta)             \tag{3}
\]
suffices for joint TV at most \(\delta\). No computation of a Gaussian kernel or of the prime decomposition is required to *use the bound*. For instance one may always use
\[
\gamma=\tfrac1{100}\min\{1,\log(1+w_0)/\log q\}.                            \tag{4}
\]
With fixed \(q\) and \(\gamma M-n-k=\omega(\log d)\), this gives a negligible error in \(d\), even at \(w_0=1\). More precisely targeting error \(\delta\) costs only the stated \(\log(1/\delta)\) surplus in \(\gamma M\). For arbitrary growing \(q\), the sufficient oversampling is (3) with (4); no claim of an optimal window is made for the nonuniform prior.

**Proof.** As a finite counting identity,
\[
 \Delta=\sum_{\substack{T\in S^{n\times k}\\T\ne0}}\Pr_{\mu_0}[\bar X T^{\mathsf T}=0]. \tag{5}
\]
Fix \(T\). A row of \(X\) must lie in the pullback \(\Gamma\subseteq\mathbb Z^{dk}\) of \(\ker T\). This lattice has index \(|\operatorname{im}T|\) and contains \(q\mathbb Z^{dk}\). Choose upper triangular column Hermite normal form. Its pivots \(h_j\) divide \(q\): when writing \(q e_j\) in this basis, coefficients of the columns indexed greater than \(j\) vanish, and the \(j\)-th coefficient is \(q/h_j\). From the last coordinate to the first, membership requires one residue modulo \(h_j\) at each step when the later coordinates are admissible. The largest mass of any residue modulo \(h\) for a scalar centered Gaussian of width \(w\) is \(b_w(h)\), by Poisson summation on \(h\mathbb Z\). Independence of scalar coordinates thus bounds the row event by \(\prod_j h_j^{-\gamma}=|\operatorname{im}T|^{-\gamma}\), even when the widths differ. We did not separate the residue components of a Gaussian row as independent. Independence **between** Gaussian rows now bounds the term of (5) by \(|\operatorname{im}T|^{-\gamma M}\).

In one local ring with residue size \(Q\) and chain length \(e\), write \(t=\log_Q|\operatorname{im}T|\). A module type of size \(Q^t\) is a partition of \(t\) into lengths at most \(e\). For a fixed type, with abstract module \(F=\bigoplus_j S/(\pi^{h_j})\) in this local notation, the number of possible image submodules of \(S^n\) is at most \(|\operatorname{Hom}_S(F,S^n)|=Q^{nt}\). Indeed each occurs as the image of an injective map, and a length-\(h\) generator may map to any element killed by \(\pi^h\), of which there are \(Q^h\) in one free coordinate. Once an image is given there are at most \(Q^{kt}\) ways to select its \(k\) defining columns. The number of types for \(t\ge1\) is at most the number \(2^{t-1}\) of ordered compositions. For \(t=0\) there is just the zero matrix. Matrices over different local rings are in exact bijection by CRT, so the upper bounds sum as
\[
 1+\Delta\le\prod_i\left(1+\sum_{t\ge1}(2Q_i^{\,n+k-\gamma M})^t\right).
\]
This proves (2). Since \(L_0\le d\log_2 q\), assumption (3) ensures \(x_i\le\delta/(4L_0)\). Then \(-\sum_i\log(1-x_i)\le\delta/2\), and \(\exp(\delta/2)-1\le\delta\).

To check (4), \(b_w(h)\le b_w(2)\) for \(h\ge2\) by comparing \(hz\) to \(2z\) term by term. Averaging the two shifts \(2z\pm1\) shows that the mass of odd integers is at least \(e^{-\pi/w^2}\) times that of even integers, and hence \(b_w(h)\le(1+e^{-\pi})^{-1}\). Separately, comparing the monotone half-line sum to its integral gives the numerator at most \(1+w/h\), while the denominator is at least \(w\) by Poisson summation. Thus \(b_w(h)\le 2/\min(w,h)\). If \(\min(w,h)\ge4\), the latter bound gives \(-\log b_w(h)\ge \tfrac12\log\min(w,h)\ge\tfrac14\log\min(1+w,h)\). If \(\min(w,h)<4\), the first bound gives \(-\log b_w(h)\ge\log(1+e^{-\pi})>\log(5)/100\), which suffices there. Therefore \(-\log b_w(h)\ge\log\min(1+w_0,h)/100\). Dividing by \(\log h\le\log q\) gives (4). \(\square\)

## 3. A dimensional check with the exact uniform finite prior

For comparison only, take \(S\) one finite chain ring with residue size \(Q_*\), and replace the prior by exact uniform \(X\in S^{M\times k}\). Let \(p(a,b)\) be the probability that a uniform \(a\times b\) matrix has full row rank in the residue field: it is zero if \(a>b\), otherwise \(\prod_{j=0}^{a-1}(1-Q_*^{j-b})\). A matrix is split-surjective or split-injective exactly when the corresponding residue-field rank is full, since the requisite minor is a unit.

On the event \(G\) that \(A\) is split-surjective and \(X\) split-injective, the two experiments have *identical mass at each pair*: both incidence normalizers equal \(|S|^{-nk}\). Under \(Q\), conditionally on split-injective \(X\), the annihilating rows of \(A\) are iid uniform on a free module of rank \(M-k\). This follows by completing \(X\) to an invertible change of coordinates over the local ring. Hence the good overlap is \(Q(G)=p(k,M)p(n,M-k)\). The overlap outside \(G\) is at most \(P[A\text{ not surjective}]+Q[X\text{ not injective}]\). Consequently
\[
\begin{split}
0\ \le\ &1-p(k,M)p(n,M-k)-\operatorname{TV}(P,Q)\\
\le\ & (1-p(n,M))+(1-p(k,M)).
\end{split}
\]
For fixed \(Q_*\), \(n,k\to\infty\) and \(M-n-k=t\) fixed, the TV limit is 1 when \(t<0\), and \(1-\prod_{j=t+1}^{\infty}(1-Q_*^{-j})\) when \(t\ge0\). This exact-uniform benchmark is separate from (2), which is an upper bound for the genuinely nonuniform Gaussian experiment.

## 4. Scope at the source interface

[Albrecht–Lai–Lapiha–Woo, Appendix A, Theorem 9](https://opencryptology.org/2025/367/versions/20250305T154939Z.pdf) already proves order reversal at declared syndromes, including nonzero syndromes, for the unramified-prime Gaussian setting with regularity and independence conditions. [AFLLW, Lemmas 2.14–2.16 and 7.2](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) imports the zero-syndrome case. [Düzlü–Gargava–Tairi, Lemma 6.5 and Theorem 6.8](https://opencryptology.org/2026/2180/versions/20261112T135305Z.pdf) separates the exact algebraic H2-to-H3 hybrid from the reverse-sampling comparison and retains the imported arithmetic window for the latter. We do not claim those hybrids as new. [Jin–Liu–Wang–Gu, §5.1](https://eprint.iacr.org/2024/1695.pdf) gives modular regularity by counting ideals in a collision bound for a pushed-forward distribution. The comparison here is instead between two jointly conditioned experiments (including the integer lifts), with a single *kernel-cardinality moment* and its image-type estimate. The condition (3) can cost more rows/coordinates than existing results in some prime-width regimes. No priority claim is made.

Equations (1)–(4) cover the H0-to-H1 comparison itself, and the stated failure-tag version at declared syndromes, when the source's prescribed prior has the stated product form and the new explicit accuracy budget holds. They do not replace an input Gaussian-image step, a retained-vector coupling, or the auxiliary norm, parameter and message conditions of any complete reduction. In particular the fixed-width result in [variance-calibrated-gaussian-image](variance-calibrated-gaussian-image.md) is ordinary TV to a label-dependent ellipsoid, not the negligible common-sphere H1-to-H2 premise. None of these statements gives a decision oracle, replaces an outer quantum step, or yields a search algorithm.

The bound is for exact underlying laws. If the unconditioned ambient sampling in \(Q\) is subsequently approximated within \(\epsilon\), applying the same conditional-row kernel to each draw adds at most \(\epsilon\) to joint TV by data processing. This observation does **not** license approximating an ambient law before rare-event conditioning in \(P\) without a separate conditional-accuracy bound. Likewise, the proof is about a declared, fixed batch prior, not conditionally dependent columns or a prior chosen after \(A\).

The attached verification covers only exact finite identities on small abstract rings and an arithmetic check of the geometric-series bound. It neither implements a lattice conditioning algorithm nor replaces the mathematical proof.
