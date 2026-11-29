# Near-smoothing Gaussian columns generate the whole declared module

A stock of discrete Gaussian vectors is sometimes used only for real spanning. The stronger question is when the same stock generates the supplied integer module, including at every prime ideal at once. We prove a bound just above the smoothing width of the **original** module, rather than smoothing separate congruence sublattices. There is no independence requirement among the coordinates of a column, no number-theoretic hypothesis, and no factorization of a modulus or ideal.

The inputs below are explicitly supplied number fields, modules and forward distributions. No noisy observations, unknown target, label, deployment, or decision oracle enter the calculation.

## 1. A width bound that is uniform over all proper sublattices

Let \(\Lambda\) be a full Euclidean lattice. Write
\[
 D_{\Lambda,S,c}(x)\ \propto\
        \exp[-\pi(x-c)^{\mathsf T}S^{-1}(x-c)],\qquad x\in\Lambda ,
\]
where \(S\) is the width-square matrix, not the probability covariance. Suppose a positive-definite matrix \(U\) satisfies
\[
         \sum_{\xi\in\Lambda^*\setminus\{0\}}
                    e^{-\pi\xi^{\mathsf T}U\xi}\le\epsilon<1.
\]
For \(S\succeq(1+\tau)U\), with \(\tau>0\), and **every** proper additive sublattice \(J\subsetneq\Lambda\) and \(a\in\Lambda\),
\[
 \Pr_{D_{\Lambda,S,c}}[X\in a+J]
 \ \le\
 \frac12\left(1+\frac{1+\epsilon}{1-\epsilon}
                   (\epsilon/2)^{\tau/9}\right).                 \tag{1}
\]
This is uniform in the center \(c\), the index, the rank of \(J\), and the ambient dimension. If the right hand side is bigger than 1 the bound is simply trivial. In particular the right hand side is less than \(2/3\) for
\[
 0<\epsilon\le1/8,\quad
 \tau\log(2/\epsilon)\ge9\log4 .                                 \tag{2}
\]
In the spherical reference case \(U=\eta_\epsilon(\Lambda)^2 I\), the least axis width needed by (2) is at most
\[
    \sqrt{1+9\log4/\log(2/\epsilon)}\,\eta_\epsilon(\Lambda).
\]
It is at most \(\sqrt2\,\eta_\epsilon(\Lambda)\) already for \(0<\epsilon\le 2^{-20}\). This is a sufficient bound; it does not claim the natural-width endpoint \(\tau=0\). The conditional distribution of every new draw may use a different, past-dependent center and matrix, provided the same bound holds given the complete past.

### Proof of (1)

Make the linear change of primal coordinates \(x\mapsto U^{-1/2}x\). The new dual is \(U^{1/2}\Lambda^*\); write it as \(L\) and keep \(\Lambda,J\) for the transformed primal lattices. We can now put \(U=I\) and \(\lambda=\lambda_1(L)\). The two shortest vectors of opposite signs alone give
\[
                              e^{-\pi\lambda^2}\le\epsilon/2.    \tag{3}
\]
For a proper full-rank \(J\), the dual quotient \(J^*/L\) is a nontrivial finite subgroup of the torus. Every nontrivial subgroup of this torus contains a class at distance at least \(\lambda/3\) from \(L\). To see this, take a nonzero class and a shortest representative \(v\). If \(\|v\|\ge\lambda/3\) it suffices. Otherwise let \(k\) be the first positive integer with \(k\|v\|\ge\lambda/3\). Then \(\lambda/3\le\|kv\|<2\lambda/3\); every nonzero point of \(L\) is at distance greater than \(\lambda/3\) from \(kv\), by the triangle inequality. The witness is the class of \(kv\). For a lower-rank \(J\), the rational annihilator of \(J\) contains a primitive character vector \(\xi\in L\), so \(J\) is contained in the proper full-rank subgroup \(\{x\in\Lambda:\langle\xi,x\rangle=0\bmod 2\}\). Taking the larger affine coset is legitimate. The constant \(1/3\) of the **torus geometry** cannot be improved uniformly: take \(L=\mathbb Z\) and its order-three subgroup. This does not establish sharpness of the probability bound.

For the resulting witness \(y+L\), choose the character \(x\mapsto e^{2\pi i\langle y,x\rangle}\), constant on \(a+J\). By the modulated Poisson formula, the magnitude of its expectation is at most
\[
    \frac{\sum_{u\in L+y}e^{-\pi u^{\mathsf T} S u}}
         {1-\epsilon}
 \ \le\
    \frac{e^{-\pi\tau\lambda^2/9}\sum_{u\in L+y}e^{-\pi\|u\|^2}}
         {1-\epsilon}
 \ \le\ \frac{1+\epsilon}{1-\epsilon}
                  (\epsilon/2)^{\tau/9}.                       \tag{4}
\]
For the first step, the common Fourier prefactor cancels. The denominator has its zero-frequency term 1 and all other terms together have absolute value at most \(\epsilon\); phases from the center do not change the magnitude of any numerator term. The sign of \(y\) is immaterial. For the last step shifted Gaussian mass has its maximum at zero on a lattice, because the unshifted Poisson coefficients are nonnegative. Finally an atom of mass \(p\) at a specified phase implies that the expectation of the unit complex phase has magnitude at least \(2p-1\). Equations (3)–(4) prove (1). For (2), the factor outside the exponential in (4) is at most \(9/7\), and the exponential at most \(1/4\), so their product is less than \(1/3\).

No character, shortest vector, or geometric witness is found in the algorithm below. The quotient may be very far from uniformly distributed; we only need that a single proper coset cannot carry almost all the mass.

## 2. From this cap to whole-module generation

Let \(K\) be any number field of degree \(d\), \(R=\mathcal O_K\), and \(M\subset K^r\), \(r\ge1\), a supplied full \(R\)-module, given by an additive basis. Make no assumption on the ideal class of \(M\) or on its being free over \(R\). Use the Euclidean canonical space of dimension \(N=dr\) and count both complex conjugate embeddings. We are given a sequence of draws in \(M\). Conditionally on the past, each is a specified discrete Gaussian on \(M\) meeting (2), or is within TV \(1/12\) of such a law and supported on \(M\). Thus every proper sublattice has conditional probability at most \(3/4\), even if the sublattice to be tested is selected from the past.

For \(0<\delta<1\), let \(h=\lceil\log_2(16/\delta)\rceil\). Draw at most \(m_0=8(r+h)\) columns for the first phase. Unless this fails to give \(K\)-rank \(r\), take \(r\) linearly independent columns \(v_1,\ldots,v_r\), chosen from this phase, and compute the **integer** index
\[
                        A=[M:R v_1+\cdots+R v_r].
\]
If \(A=1\), the output already generates \(M\). Otherwise set
\[
 L=\max\{1,\lceil\log_2 A\rceil\},\qquad
 m_1=8\bigl(r+h+\lceil\log_2 L\rceil\bigr) .                    \tag{5}
\]
After \(m_1\) further draws, the whole pool generates \(M\) with failure probability at most \(2\cdot 2^{-h}\), counting both phases. The claim remains true if the second phase stops early upon exact verification of generation. Conditioned on a successful and fixed first phase, its failure probability is at most \(2^{-h}\). In particular for \(r=1\), this produces generators of the entire given fractional ideal from \(O(1+\log\log(2A)+\log(1/\delta))\) total calls. Here \(A\) is the actual index of the first nonzero principal subideal picked by the first phase; it is not a rational modulus or a secret input.

**Rank increments.** During phase one, if the \(K\)-rank is \(<r\), the intersection of the current \(K\)-span with \(M\) is a proper lower-rank additive sublattice. The next column increases the rank with conditional probability at least \(1/4\). For any rank process of this kind, after it reaches \(r\) pad its increment indicators by ones. If \(Z_j\) are the indicators, then \(\mathbb E[2^{-Z_j}\mid\text{past}]\le7/8\). Iterated expectation and Markov's inequality give failure at most
\[
               \Pr\Big[\sum_{j=1}^m Z_j<r\Big]
                \le 2^r (7/8)^m.                             \tag{6}
\]
If the starting rank is nonzero it is harmless to demand \(r\) rather than the actual deficit in this bound. The inequality \((7/8)^8<1/2\) gives the stated bound for phase one.

**Only a few residue tests can still fail.** For every nonzero prime ideal \(\mathfrak p\), the residual module \(M/\mathfrak p M\) is an \(r\)-dimensional \(R/\mathfrak p\)-vector space: the localization \(M_{\mathfrak p}\) is a free rank-\(r\) module over the discrete valuation ring \(R_{\mathfrak p}\). A full-rank submodule \(N'\) equals \(M\) exactly when its image is onto in every such quotient. In fact, if \(M/N'\ne0\), choose a maximal proper submodule of that finite nonzero module. Its simple quotient is \(R/\mathfrak p\) for a maximal ideal \(\mathfrak p\), giving a residual quotient missed by \(N'\). The converse follows from equality.

Let \(N_0=\sum_i Rv_i\) be the chosen anchor span. Write \(\mathcal P\) for the primes at which \(N_0\) does not fill \(M/\mathfrak pM\). Distinct primes are comaximal, so the map
\[
                   M/N_0\ \longrightarrow\
              \bigoplus_{\mathfrak p\in\mathcal P'}
                           M/(N_0+\mathfrak pM)
\]
is onto for each finite subcollection \(\mathcal P'\) of \(\mathcal P\), by the ordinary module Chinese remainder identity. Each factor on the right has at least two elements. Therefore \(|\mathcal P|\le\log_2 A\); in particular the set is finite. No independence between these primes is used. At each \(\mathfrak p\in\mathcal P\), until the residual rank is full, the preimage of the current residual span is a proper additive sublattice of \(M\). The conditional escape bound applies to that preimage regardless of how large the residue field is. Use (6) *conditioned on the complete phase-one transcript*, then apply a union bound over at most \(L\) primes. With the choice (5) the probability is at most
\[
                 L\, 2^r (7/8)^{m_1}\le 2^{-h}.
\]
Only the proof uses prime ideals. The algorithm computes the anchor and all final spans by exact column Hermite normal form on integer coordinate columns consisting of the given integral basis elements of \(R\) times each supplied vector in the pool. Thus both the index and success are computed exactly without factorization, a principal generator, or class-group algorithms. The same proof for \(K=\mathbb Q\) gives generation over \(\mathbb Z\), not only real spanning by independent vectors.

## 3. Fixed time bounds with small forward sampling error

The preceding stopping rule is conditional on the observed integer \(A\) in a declared draw. There is also a deterministic upper bound on the number of calls with high-probability success, with no explicit index growth promise. Suppose the exact-Gaussian reference laws satisfy \(\|c\|\le C\) and \(\lambda_{\max}(S)\le s_{\max}^2\) with binary encoded bounds. The modulated Poisson bound also gives an ordinary moment bound: if \(W=\sqrt{2\pi}S^{-1/2}(X-c)\), completing the square and using the upper and lower shifted theta bounds gives
\[
                     \mathbb E e^{\langle t,W\rangle}
                  \le\frac{1+\epsilon}{1-\epsilon}
                              e^{\|t\|^2/2}.
\]
Integrating an independent standard normal test direction, then taking Markov's inequality with exponent \(\|W\|^2/4\), yields
\[
 \Pr[\|X\|>C+s_{\max}\sqrt{N+u}]
 \le \frac{1+\epsilon}{1-\epsilon}\,
         2^{N/2}e^{-\pi(N+u)/2}
 \le 2e^{-u},\qquad u\ge0.                                      \tag{7}
\]
This estimate is conditional on the past when the parameters vary. For example take \(T\ge C+s_{\max}\sqrt{N+\log(16m_0/\delta)}\) rounded up with a polynomial number of bits. A union bound applies to all phase-one draws.

Under this event all anchor columns have length at most \(T\). The \(K\)-linear map with those columns has determinant \(b\in K^\times\); its real determinant in canonical coordinates is \(|N_{K/\mathbb Q}(b)|\). Hadamard's inequality at each place and AM–GM across the \(d\) embeddings give
\[
  |N_{K/\mathbb Q}(b)|\le (T/\sqrt d)^{dr},\qquad
  A\ \le\
  \frac{|\Delta_K|^{r/2}(T/\sqrt d)^{dr}}{\det M}.               \tag{8}
\]
In detail, if \(a_{ij}\) is the Euclidean length of column \(j\) at embedding \(i\), then \(\sum_i a_{ij}^2\le T^2\), and \(\prod_i a_{ij}\le(T/\sqrt d)^d\). The covolume of \(R^r\) is \(|\Delta_K|^{r/2}\) with the specified canonical normalization. Use any upward dyadic bound \(2^B\ge\max(2,\text{right side of (8)})\). Such \(B\) has size polynomial in the standard binary description of the field/module and the encoded \(T\); it can be computed using exact squared determinants (or conservative dyadic bounds). Cap \(L\) in the algorithm by \(B\), reporting failure rather than continuing when the cap is violated. Let \(m_{\max}=m_0+8(r+h+\lceil\log_2 B\rceil)\), a bound on the total calls after capping. To bound all coordinate bit lengths, choose \(T_{\mathrm{all}}\ge C+s_{\max}\sqrt{N+\log(16m_{\max}/\delta)}\) rounded up. In the supplied lattice basis, cap each integer coordinate in absolute value by a dyadic upper bound on \(T_{\mathrm{all}}\) times the norm of the inverse basis matrix. Such bounds have polynomial bit length: the inverse norm is at most the \((N-1)\)-st power of a bound on the basis operator norm divided by the absolute determinant. The basis operator norm and determinant admit conservative binary bounds from the explicit embeddings, the ordinary root bound for a defining polynomial, and the rational additive-basis determinant relative to \(R^r\). The cap is an integer comparison, not an exact comparison of archimedean expressions. By (7) it fails on at most a further \(\delta/8\) of exact transcripts. The two rank failures cost at most \(2\cdot2^{-h}\le\delta/8\) and the first-phase radius bound costs at most \(\delta/8\), so the total exact-law failure is at most \(3\delta/8\). For a strict bit-time implementation with a bit-polynomial forward sampler, require conditional TV accuracy \(\delta/(4m_{\max})\) on every call. The whole transcript differs in TV by at most \(\delta/4\) by sequential coupling, including for adaptive specified parameters. The combined failure remains below \(\delta\). Only algebraic multiplications and normal forms of polynomial-bit matrices are performed. This is a complexity bound **in addition to** the assumed cost of generating given forward draws; it is not a way to generate those draws from nothing.

## 4. Comparison and exact source interfaces

* [Peikert–Regev–Stephens-Davidowitz, Definition 6.4 and Lemmas 6.5–6.8](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) assume spherical and widened ideal Gaussian stock at baseline \(r_{\rm width}\ge\sqrt2\,q\,\eta(I)\). At the corresponding small smoothing error this is well within (1)–(2): no additional width, independence within each draw, or new oracle is needed to extract a certified whole-ideal generating set **from that stock**. PRSD itself does not require the whole stock to generate the ideal; this is not a removal of PRSD's sampling assumption, its decision oracle, or its outer quantum procedure. Deterministic ideal-label clearing from an already supplied basis is a separate result.
* [Albrecht–Felderhoff–Lai–Lapiha–Woo, Theorems 3.5 and 3.8 and Corollary 3.9 in §3 of the linked 59-page version](https://perso.jfelderhoff.fr/work/papers/AFLLW25.pdf) use whole-module generation as an explicit hypothesis in their later image-of-Gaussian analysis. Their general quantitative surjectivity result has a discriminant factor in the width and assumes GRH. The argument here handles arbitrary supplied full modules, correlated Gaussian entries and near-smoothing widths, unconditionally, with an \(O(r+\log B+\log(1/\delta))\) rather than sharp near-square number of columns. It is a replacement of the **generation check** on these declared laws only. It says nothing about the smoothing of the random kernel, a different condition in their §4 and later arguments. It does not strengthen their leading-probability or sample-count asymptotic wherever those are sharper.
* [de Boer–Pellet-Mary–Wesolowski, §18.2–18.3, Proposition 18.2 and Lemma 18.4](https://arxiv.org/pdf/2512.01588) already give a general generation argument from a uniform proper-sublattice cap and a Gaussian cap under a width measured by the generating radius in their Definition 2.2. The elementary Poisson maximum and the general idea of proving such a cap are not new. Here the stipulated width is just above the ordinary smoothing parameter, the bound covers affine cosets and a positive-definite reference shape, and a separate residue-rank phase after one finite-index anchor gives logarithmic dependence on the bit bound for the index. [Regev, Lemma 3.15 and Corollary 3.16](https://cims.nyu.edu/~regev/papers/qcrypto.pdf) concern an escape/real-span step; real spanning does not certify the residual ranks used here.
* The earlier [one-surplus-column note](cyclotomic-gaussian-module-generation.md) and [dyadic coefficient Gaussian note](ring-lwe-dyadic-gaussian-stock-generation.md) study stronger limiting probabilities in narrower free-product ensembles. The present statements deliberately replace those asymptotics by a uniform arbitrary-module, arbitrary-center bound and need not imply them.

The accompanying finite checker tests the character geometry, exact rank-probability constants and finite residual criteria. One fixture is \(I=(2,1+\sqrt{-5})\) in \(\mathcal O_{\mathbb Q(\sqrt{-5})}=\mathbb Z[\sqrt{-5}]\): its norm is 2, but an integral generator would give a solution of \(a^2+5b^2=2\), which does not exist. It does not replace the analytic Poisson or number-field proofs.
