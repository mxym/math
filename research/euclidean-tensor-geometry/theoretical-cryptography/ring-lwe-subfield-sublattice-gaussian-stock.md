# Classical ideal Gaussian stock through a logarithmic-rank subfield sublattice

This note concerns a **fully given fractional ideal** and forward generation of its Gaussian sample stock. It gives a classical polynomial-bit interface at the same determinant-based radius even for some indecomposable ideals and fixed abstract modulus. It does not infer an unknown center or secret, make a Ring-LWE decision, or change the quantum or oracle portions of a hardness proof.

## 1. Joint certificate

Let \(K=\mathbb Q(\zeta_M)\), \(R=\mathbb Z[\zeta_M]\), \(n=[K:\mathbb Q]\), and let \(I\) be a full fractional \(R\)-ideal given by a rational basis. Use the canonical Euclidean norm with both members of each complex pair counted. For any full lattice \(A\), write \(D_A=(\det A)^{1/\operatorname{rank} A}\). Choose an integer \(q\ge2\), rational \(0<\varepsilon\le1/2\), and \(h=\lceil\log_2(4n/\varepsilon)\rceil\). Choose a positive rational \(D_2\ge D_I^2\) by upward rounding, and set
\[
                         R_0^2=8q^2hD_2 .                                    \tag{1}
\]
One may take \(D_2/D_I^2\le1+2^{-20}\). The known determinant smoothing bound gives \(R_0\ge\sqrt2q\eta_\varepsilon(I)\) [determinant bound, fixed proof](https://github.com/mxym/math/blob/129ccfb5c4964db96f9b6c5cffc539dde34f5126/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-stable-ideal-determinant-smoothing.md).

Take \(r\mid M/\operatorname{rad}(M)\), \(F=\mathbb Q(\zeta_M^r)\), \(R_F=\mathbb Z[\zeta_M^r]\), \(d=[F:\mathbb Q]=n/r\), \(J=I\cap F\), and \(L=JR\). Fix any constant \(C\). The following is a sufficient **computable** condition:
\[
                d\le C\log_2(2n),\qquad [I:L]\le q^n.                        \tag{2}
\]
Under (2), for every given center \(c\) and \(S=R_0^2\mathrm{Id}+TT^*\) with a given bit-computable factor \(T\), one can sample the lattice mass proportional to \(e^{-\pi(x-c)^*S^{-1}(x-c)}\) on \(I\) within TV \(2^{-P}\) in bounded classical randomized time polynomial in the input length and \(P\). The polynomial may depend on \(C\). The center can be rational in the given field coordinates, or supplied with a polynomial-bit approximation and magnitude bound. For \(T\), the same assumptions are made on entries and norms; for the particular stock below it is simply a factor on one specified canonical place. No algebraic factorization of the ideal is required. Neither the sampler precision \(P\) nor the cardinality of the index in (2), as opposed to its bit length, is a multiplier of the baseline in (1).

In particular the condition is not that \(I\) itself split as an orthogonal sum or be invariant under \(\operatorname{Gal}(K/F)\). The quotient in (2) can have exponentially many classes. At any fixed \(q\ge2\), the theorem includes infinitely many dyadic examples in which \(I\) is canonically indecomposable, its primitive rational-containment exponent grows polynomially with \(n\), no proper cyclotomic descent can apply, and both natural uniform-quotient and naive superideal rejection have to deal with indices exponential in \(n\) (§5).

## 2. Effective sublattice and small tasks

The degree formula gives \([K:F]=r\) because removing the factor \(r\) from \(M\) removes no prime divisor. In the relative monomial basis, \(R=\bigoplus_{j<r}\zeta_M^j R_F\); the powers \(\zeta_M^j\) form an \(F\)-basis by the degree. Relative trace is zero on \(\zeta_M^k\) for \(0<|k|<r\), since the conjugates of \(\zeta_M\) over \(F\) differ by all \(r\)-th roots of unity. Consequently
\[
                 L=\mathop{\perp}_{j<r} L_j,\qquad L_j=\zeta_M^j J,\qquad
                 \|\sigma_K(\zeta_M^j a)\|^2=r\|\sigma_F(a)\|^2 .
\]
The base ideal \(J\) has full rank \(d\), since \(I\) contains a positive rational multiple of \(R\), and \(L\subseteq I\) by the ideal property. Each block has determinant root \(D_L\), because they are isometric. From (2),
\[
                               D_L=[I:L]^{1/n}D_I\le q D_I.                  \tag{3}
\]
Rational linear algebra and integer kernels compute \(I\cap F\); Hermite or Smith normal form computes the containment matrix and index from the two bases. The log-sized data for \(I/L\), not an enumeration, suffice to propose a uniform residue with a lift into \(I\). For example Smith normal form gives one finite cyclic coordinate per diagonal, and a uniform integer in a binary-encoded interval is drawn with rejection probability below \(1/2\). One can also check all admissible \(r\) in polynomial time if none was declared: \(\varphi(M)^2\ge M/2\), by its prime-power product, so even enumerating divisors by trial division is polynomial in the explicit degree. A larger block rank is not inferred to be hard.

Put \(\delta=1/(16n)\). The determinant smoothing theorem also applies to \(J\) in the field \(F\) and its scalar isometry in \(L_j\). Thus \(R_0\ge\eta_\delta(L_j)\): indeed, \(R_0^2/D_L^2\ge8h\) from (3), while the squared sufficient ratio is \(4\lceil\log_2(4d/\delta)\rceil\le8h\), since \(64dn\le(4n/\varepsilon)^2\). For \(g_{R_0,k}(z)=R_0^{-k}e^{-\pi\|z\|^2/R_0^2}\) in dimension \(k\), Poisson summation yields, uniformly over all centers \(v\) in a block,
\[
                 1-\delta\le U_j(v):=\det(L_j)\sum_{x\in L_j}g_{R_0,d}(x-v)
                              \le 1+\delta.                                  \tag{4}
\]
This is used for runtime, not as a replacement for the actual coset mass.

A basis of one block with Gram–Schmidt lengths \(\beta_i\le2\sqrt d\,D_L\) can be constructed in \(2^{O(d)}\operatorname{poly}(\text{input length})\). Minkowski's convex body theorem on an enclosing orthogonal cube gives a nonzero vector of length at most \(\sqrt dD_L\). For the constructive step use the Euclidean exact SVP algorithm of [Micciancio–Voulgaris, Corollary 4.3](https://cseweb.ucsd.edu/~pvoulgar/files/voronoi_full.pdf) only inside the supplied rank-\(d\) base lattice. If needed, approximate the rational trace Gram by a rational Euclidean realization with squared-form ratio between \(1/2\) and \(2\); a rational Cholesky approximation of polynomial bit precision suffices by the determinant and eigenvalue bounds for an explicit rational positive definite matrix. The returned nonzero vector is at most twice the original minimum. With \(\xi=\zeta_M^r\), its \(d\) powers \(\xi^i\) times the vector are independent and all have the same norm. They belong to the true ideal block. Compute the upper triangular Hermite basis of the **whole block** in the rational coordinates of these independent vectors, not the basis of their generated sublattice. All positive Hermite diagonals are at most one since the coordinate lattice contains \(\mathbb Z^d\). The first \(i-1\) flags of the two bases coincide, so every Gram–Schmidt length is at most the length of the corresponding orbit vector. This is the ordinary cyclotomic short-orbit device of [LPR, discussion before §4.1](https://cims.nyu.edu/~regev/papers/ideal-lwe.pdf); no new generic lattice reduction claim is needed. All other block bases are isometric copies. Rank one uses its given basis.

## 3. Turning a tractable block into its own mass coin

Here \(s_i=R_0/\beta_i\), \(Z_s(\mu)=\sum_{m\in\mathbb Z}e^{-\pi(m-\mu)^2/s^2}\), and \(\Theta(s)=\sum_{m\in\mathbb Z}e^{-\pi s^2m^2}\). A backwards integer Gaussian (Klein) proposal in the above basis, at block center \(v\), proposes a lattice point \(x\) with probability
\[
                       \frac{e^{-\pi\|x-v\|^2/R_0^2}}
                             {\prod_i Z_{s_i}(\mu_i(x,v))}.
\]
Here \(\mu_i(x,v)\) is the scalar GS center given the later coordinates. The proposed weight's numerator factors exactly by orthogonality. Accept this raw trial with probability \(\prod_i Z_{s_i}(\mu_i)/Z_{s_i}(0)\). Poisson gives \(Z_s(\mu)\le Z_s(0)\). The accepted mass at \(x\) is precisely \(e^{-\pi\|x-v\|^2/R_0^2}/\prod_i Z_{s_i}(0)\). Thus a raw trial supplies a coin of mean
\[
                        p_j(v)=U_j(v)/B_j,\qquad B_j=\prod_i\Theta(s_i),
                                                                            \tag{5}
\]
since \(Z_s(0)=s\Theta(s)\) and \(\prod_i s_i=R_0^d/\det(L_j)\). Repeating until success also supplies the requested shifted block law; its success probability is at least \((1-\delta)/B_j\). These are exact identities of real probabilities. One may use independent repetitions for the two tasks.

By (1) and (3), \(s_i\ge\sqrt{2h/d}\). The comparison of the positive Gaussian sum with its integral gives \(\Theta(s)\le1+1/s\). Consequently \(1\le B_j\le B\), where
\[
                          B=(1+\lceil\sqrt{d/(2h)}\rceil)^d
\]
is an explicit integer bounded by a polynomial in \(n\) under (2). Computing \(B_j\) to any absolute \(2^{-P'}\) uses only one-dimensional positive theta approximations, each at \(s_i\) bounded below by a positive constant depending on \(C\). Accuracy costs polynomially many bit operations. The same is true for all \(Z_{s_i}(\mu_i)/Z_{s_i}(0)\), via shifted scalar Poisson sums after reducing \(\mu_i\bmod1\) rationally. The one-dimensional proposals themselves can be implemented to arbitrary TV error with bounded polynomial work. For clarity, choose an integer interval of radius \(\lceil s_i A_0+2\rceil\) around the nearest integer to \(\mu_i\), for \(A_0=O_C(\sqrt{P'+\log(d+2)+1})\) with a sufficiently large constant. Sample uniformly in the interval, then reject with the exact scalar Gaussian weight (or a dyadic approximation). The tail is uniformly bounded by \(O_C(e^{-cA_0^2})\) relative to \(Z_{s_i}(\mu_i)\). In fact for \(|\mu|\le1/2\), centered pairing gives \(Z_s(\mu)\ge e^{-\pi/(4s^2)}Z_s(0)\ge e^{-\pi/(4s^2)}s\); the same first inequality holds after reduction modulo one. Comparison of the tail with the Gaussian integral also bounds acceptance below by \(c_C/(A_0+2)\), requiring only a polynomial cap. An interval with exponentially many integers is sampled by its binary endpoints, not enumerated. Partial GS centers and sampled coordinate bounds have polynomial bit lengths by triangular substitution, and a sum of individual conditional TV errors bounds the probability of any mismatch. The number of raw attempts to implement a shifted block sample has a geometric tail by (4)–(5).

We need an arbitrarily precise, bounded-time coin of mean \(U_j(v)/(1+2\delta)\), without approximating any multidimensional mass by deterministic summation. Let \(a=B_j/(1+2\delta)\). Generate \(m\) independent raw trial bits of mean \(p=p_j(v)\), let \(\widehat p\) be their mean, and toss with probability \(\min(1,a\widehat p)\). The untruncated random quantity \(a\widehat p\) has **exact** expectation \(ap\). Also \(ap\le(1+\delta)/(1+2\delta)\le1-\delta/2\). If \(a>1\), exceeding one requires \(\widehat p-p\ge\delta/(2a)\ge\delta/(2B)\). By Hoeffding's inequality the bias due to clipping is bounded by
\[
                         0\le ap-\mathbb E \min(1,a\widehat p)
                                  \le B e^{-m\delta^2/(2B^2)}.               \tag{6}
\]
If \(a\le1\) there is no clipping. Thus \(m=O(B^2\delta^{-2}(P'+\log(2B)))\) suffices for absolute \(2^{-P'}\) error. Approximate \(a\) absolutely to a slightly smaller error, since the clipped function is 1-Lipschitz in \(a\), and each raw bit within the requested error divided by a fixed multiple of \(m\). This is not estimating \(p\) itself to exponentially high accuracy; the merely exponentially rare clipped region is what is bounded. For comparison, [Nacu–Peres §6](https://arxiv.org/pdf/math/0309222) gives a bounded-coin exponentially accurate approximate linear amplifier for slope two. Formula (6) is the elementary one-batch form for the potentially growing slope used here. Nothing relies on an expected-time Bernoulli factory with uncontrolled tail.

## 4. Exact identity for the whole law and finite precision

In an ideal mathematical trial, draw a uniform \(a_0\in I/L\) and its lift. Independently draw \(V=TG\) with \(G\) a width-one real normal vector. For each block use the conditional center \(v_j=\operatorname{proj}_j(c+V-a_0)\); toss independent coins of mean \(U_j(v_j)/(1+2\delta)\). On all successes, draw independent shifted block points and add \(a_0\); otherwise reject the **whole** trial. For every fixed proposed coset and center, the chance of passing all block coins is at least
\[
                  ((1-\delta)/(1+2\delta))^r\ge1-3r\delta\ge13/16.
\]
There is no per-index acceptance penalty. Given \(V\), the unconditional accepted mass at \(x\in I\) is
\[
                \frac{\det L}{[I:L](1+2\delta)^r}\,
                           g_{R_0,n}(x-c-V)
                  =\frac{\det I}{(1+2\delta)^r}g_{R_0,n}(x-c-V),             \tag{7}
\]
because \(x\) specifies exactly one coset, and the independent block conditional normalizers cancel against the block coins. Averaging \(V\) convolves with the known normal distribution of width-square \(TT^*\); this includes degenerate \(T\). Conditioning on acceptance therefore gives the exact known target centered at \(c\) with width-square \(S\). The exact mathematical proof uses the actual mass coin; (6) then substitutes a finite approximation with controlled TV. The same construction at \(T=0\) samples the spherical law.

Here are details for continuous inputs in finite arithmetic. For the exact accepted subprobability (7) plus the failure outcome, compare centers separated by \(w\). A directional derivative and \(t e^{-\pi t^2/2}=O(1)\) give
\[
             |\partial_w g_{R_0,n}(z)|
                     \le O(2^{n/2})\frac{\|w\|}{R_0}g_{\sqrt2 R_0,n}(z).
\]
By Poisson and (1), \(\det I\sum_{x\in I}g_{\sqrt2 R_0,n}(x-u)\le1+\varepsilon\) uniformly in \(u\). Summing this derivative and integrating along the line segment bounds TV of the full single-trial outcome by \(O(2^{n/2})\|w\|/R_0\). Thus only \(O(n+P'\!+\text{input length})\) bits of coordinate accuracy (plus a polynomial bound for change of basis) are needed for \(c+V\). A standard normal can, for example, be approximated on a finite rational grid after a Gaussian-tail cutoff, using a uniform grid proposal with Gaussian rejection. The mass induced by rounding a continuous normal to grid cells differs from the grid-point-density law by at most a constant times the mesh, apart from the cutoff tail: bound the unnormalized discrepancy by the mesh times the integral of the absolute derivative of the density and then normalize. The grid length is binary encoded and never enumerated. The cutoff tail and rejection-cap error can be made exponentially small in the selected precision. Form an approximate factor product using the given bounds on \(T\). The resulting coordinate errors may be treated by the derivative estimate on the whole subprobability, not by a closeness assertion for each tiny individual scalar probability.

Cap the outer independent trials at \(O(P+1)\). Implement each primitive to a split accuracy so their accumulated TV per outer trial and the capped repetition total are at most \(2^{-P-1}\); the probability that every exact trial fails is at most \(2^{-P-1}\). All counts and needed bit precisions are polynomial in input and \(P\), including all caps for the raw trials and interval sampling. On an artificial exhausted branch, output any fixed lattice point. A finite stock of \(k\) independent calls can be generated with total TV at most \(2^{-P}\) by requesting \(P+\lceil\log_2 k\rceil\) per call. No precision is purchased by increasing \(R_0\).

## 5. Natural small-modulus cases and distinction from prior scope

For a (possibly fractional) ideal \(I\), write \(a_{\mathfrak P}=v_{\mathfrak P}(I)\). At each prime \(\mathfrak p\) of \(F\), let \(e_{\mathfrak p}\) be its relative ramification index. The exponent of \(J=I\cap F\) is \(\max_{\mathfrak P\mid\mathfrak p}\lceil a_{\mathfrak P}/e_{\mathfrak p}\rceil\), by intersecting the displayed valuation inequalities on elements of \(F\). After extension the deficit in exponent at \(\mathfrak P\) is therefore
\[
              e_{\mathfrak p}\max_{\mathfrak Q\mid\mathfrak p}
                         \lceil a_{\mathfrak Q}/e_{\mathfrak p}\rceil
                  -a_{\mathfrak P}\ \ge0 .
\]
The index \([I:L]\) is the product of absolute prime-ideal norms to these powers. This characterization explains the coverage but is not a factoring step in the computation.

For example, on the dyadic tower the unique ramified prime over 2 contributes at most \(2^{r-1}\) to the index, even at arbitrary positive or negative depth, while every odd factor descending from \(F\) contributes one. If an odd \(\ell\) splits completely in \(K\) and \(I=\mathfrak P\) is one ideal above \(\ell\), then \(J\) is its contracted prime, \([I:L]=\ell^{r-1}\), and (2) holds whenever \(d\ge\log_q\ell\). More generally selecting any set of distinct completely split primes over \(\ell\) adds the factor \(\ell^{b}\), where \(b\) is the number of previously unselected primes in the union of the relative fibers meeting the set. Descended factors cancel, irrespective of their exponents. The standard cyclotomic decomposition law is used here; see [Neukirch, Algebraic Number Theory, Chapter I](https://link.springer.com/book/10.1007/978-3-662-03983-0).

Take dyadic degree \(n\to\infty\), and choose a completely split \(\ell\le O(n^A)\), as ensured by [Linnik's theorem, e.g. Xylouris](https://arxiv.org/abs/0906.2749) in the progression \(1\bmod 2n\). This is an existence example, not a prime search in the algorithm. Necessarily \(\ell\ge2n+1\). A dyadic \(d=\Theta(\log n)\) chosen at least \(\log_2\ell\) makes (2) apply for every \(q\ge2\), including a fixed odd \(q\) coprime to \(\ell\). The ideal \(\mathfrak P\) is primitive under rational scaling: its valuations over \(\ell\) are 1 at just one prime and 0 at the others. Its additive containment exponent is \(\ell\), not a bounded \(q\). No proper tower-relative group fixes \(\mathfrak P\), since complete splitting gives a free Galois action over each contracted prime. It is also canonically indecomposable for \(n>2\). Indeed, the [orthogonal-block normal form](https://github.com/mxym/math/blob/5a6403cd846e849a7dd24b09dba06d527d314351/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-cyclotomic-ideal-orthogonal-decomposition.md) would give \(I=bJ'R\) with \(b\bar b\) in a proper cyclotomic subfield \(F'\), hence \(I\bar I\) extended from \(F'\). If \(F'=\mathbb Q\), just two out of \(n>2\) completely split primes in \(\mathfrak P\bar{\mathfrak P}\) cannot be a full fiber. Otherwise the dyadic \(F'\) is CM, so the two primes contract to distinct conjugate primes, and neither contains its full fiber. This contradiction explains why sampling the given lattice only through its own orthogonal decomposition would not have shown the result.

There are examples where simple rejection from a descended superideal also has no polynomial index. Keep the same completely split \(\ell\) and \(d=\Theta(\log n)\) with \(d\ge\log_2\ell\) and \(2\le d<n\). In one fiber over \(F\) choose exactly one prime from each pair exchanged by the involution \(\tau:\zeta_{2n}\mapsto\zeta_{2n}^{1+n}\); none of the other fibers is selected. The selected set \(E\) has size \(r/2\); put \(I=\prod_{\mathfrak P\in E}\mathfrak P\). Now
\[
                         [R:I]=[I:L]=\ell^{r/2}=\exp(\Theta(n)),
\]
yet (2) holds since \(\ell^{1/(2d)}\le2\). Every proper dyadic cyclotomic subfield is inside \(\mathbb Q(\zeta_n)\), so a superideal of \(I\) invariant under a proper descent group must be invariant under \(\tau\). Each selected prime is paired with an unselected one, hence its exponent in such a superideal is at most zero: the smallest invariant superideal is \(R\). Also \(E\cup\bar E\) is not \(\tau\)-invariant, since complex conjugation moves the selected fiber to a distinct one and \(\tau\) preserves each fiber. Thus \(I\bar I\) cannot descend to any proper dyadic cyclotomic subfield, and the same orthogonal-block argument proves indecomposability. Any proper cyclotomic-descended subideal must include the τ-partner in its support whenever it includes a selected prime, so it too has index at least ℓ^(r/2) inside I. The method does not assume a short full basis or a polynomial-index containment by a proper cyclotomic-descended ideal; it enumerates neither of these exponentially large quotients.

[Espitau–Wallet–Yu, §4.1 Corollary 8](https://opencryptology.org/2023/1654/versions/20260428T172000Z.pdf) already gives finite-index domain extension by uniform quotient and shifted Gaussian on the sublattice, with error controlled by the smoothing quality at the supplied width. [Liu–Liang–Ding, Theorem 2 and §1.2](https://opencryptology.org/2026/2028.pdf) factors individual cosets and leaves their mass-weighted global choice separate. This note uses those known normal-form ideas; its increment is eliminating the residual smoothing-quality error **at a fixed width** using bounded-time positive mass reweighting, and an explicit cyclotomic logarithmic-rank index criterion. The proof neither evaluates nor enumerates the full theta series, and unlike repeated-root recursions it does not require a particular code structure on the quotient or the ideal itself to be invariant. When a genuinely broad full-dimensional basis is already known, the [earlier same-radius certificate](https://github.com/mxym/math/blob/e4789b482c1cdbb18de587e62ae51b6ae42e8cf7/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-determinant-compatible-gaussian-stock.md) is an alternative.

For [PRSD, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), the prescribed widths increase a known canonical place relative to a spherical baseline, exactly a special case of \(S\succeq R_0^2\mathrm{Id}\). Thus the whole Gaussian stock at a sufficient common radius is supplied for every ideal satisfying (2); select a negligible encoded smoothing budget when using the paper's negligible-error convention. Even with this stock the classical step needs its stated decision oracle; the narrowing iteration also imposes its own hypotheses and uses the outer quantum step. This does not reach the optimal smoothing radius, cover arbitrary ideals at small \(q\), or provide an algorithm to solve standard Ring-LWE samples.

The companion finite verifier checks the clipped-mean binomial identity and bound on exact rational instances, the normalized whole-coset subprobability on synthetic finite product measures, and the prime-splitting contraction index and constants on abstract cyclotomic fixtures. It is not a Gaussian sampler or a replacement for the proofs.
