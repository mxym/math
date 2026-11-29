# A signed Clifford Fourier normal form for arbitrary real circuits

The [protected diagonal pad](FactorDiagonalCliffordPad.md) gives small spectra around selected probes, but its approximate zero-shift reset is not a compiler for arbitrary BQP. There is a different exact universal construction: leave all physical fault positions exposed, and move every displayed CCZ into a **known local sign on a Fourier label**. The comparison circuit is Clifford on the logical data at every fixed mask. The ideal decision gap is preserved. The number of characters to sum is not controlled.

## 1. The compiler and the exact coefficient relation

Before each displayed CCZ on three data wires, add four independent classical flags. A flag is made by \(HH\) on a fresh zero: in a fixed mask its basis value is the first physical phase fault, and the second physical fault adds only an irrelevant phase. Three flags control the respective pairwise CZs on the triple, and the fourth controls \(Z\) on its first wire. The controlled CZ is the physical CCZ with the flag as a computational basis control; the controlled \(Z\) is a physical CZ. Flags are not used again. No hidden nonlinear fault primitive is introduced. At zero faults all four phases are identity.

Call the resulting circuit \(C\), and call \(C_0\) the circuit with the original displayed source CCZs deleted, retaining every flag and its gate. For a fixed mask, the logical data channel of \(C_0\) is an ordinary Clifford channel, since the flags are known classical controls. The same \(C\) realizes the original source circuit exactly at zero faults with polynomial overhead.

For each fully exposed physical character \(D\), let \(\widehat{\mathcal E}_D\) be the Fourier coefficient of the logical data channel of \(C\), and let \(\widehat{\mathcal E}^{(0)}_D\) be the same coefficient for \(C_0\). There is a directly computable sign \(\varepsilon(D)\in\{-1,1\}\), depending only on the four flags of each original CCZ, such that
\[
                     \widehat{\mathcal E}_D
                = \varepsilon(D)\widehat{\mathcal E}^{(0)}_D. \tag{1}
\]
This holds as a linear map on all input operators, not just for one ideal terminal scalar.

To see this, expand a logical density-matrix element in computational ket and bra paths. Let \(a,b\in\mathbb F_2^3\) be the displayed data bits at the relevant pad. Fourier averaging the three flags restricts surviving path contributions to the specified bits
\[
 k_{12}=a_1a_2+b_1b_2,\qquad
 k_{13}=a_1a_3+b_1b_3,\qquad
 k_{23}=a_2a_3+b_2b_3.
\]
The fourth restricts \(v=a_1+b_1\). All expressions are binary. On these survivors the CCZ phase difference \(\theta=a_1a_2a_3+b_1b_2b_3\) is determined by \((v,k)\). Indeed the pair-product vector of a basis string is \(000\) for weights zero and one, one of the three unit vectors at weight two, and \(111\) at weight three. If \(k\) has weight zero or one then \(\theta=0\); if \(k=111\) then \(\theta=1\). For a \(k\) of weight two there are only two types: a pair involving \(111\), with data difference a singleton, or two weight-two strings, with complementary data difference. Thus a fixed coordinate of the data difference distinguishes them. With pair labels in the displayed order and first-coordinate bit \(v\), the explicit formula on valid records is
\[
                 \theta={\bf1}_{k=111}
                   +v\,{\bf1}_{k=110}
                   +(1+v)\big({\bf1}_{k=101}+{\bf1}_{k=011}\big). \tag{2}
\]
Any impossible record has no surviving path; its sign can be arbitrary. The ignored second Hadamard on a flag has only the zero character. The remaining original gate phases or any input amplitudes do not change these identities on surviving paths. Pull out the factor \((-1)^\theta\) at every pad. This proves (1) directly, including zero coefficients and signs, for arbitrary depths.

In particular, if \(a_D\) is the terminal scalar coefficient and \(b_D\) its Clifford-at-fixed-mask comparison, then \(a_D=\varepsilon(D)b_D\). The desired noiseless number is the **signed sum** \(\sum_D\varepsilon(D)b_D\), not a fixed-mask stabilizer simulation or a sum of squared magnitudes.

## 2. Squared comparison with only three flags, at all shifts

With only the three quadratic flags (omit the linear flag), the following weaker result still holds for basis inputs: for every relative shift \(t\), the common-random-mask two-copy output on the logical data agrees exactly with that of the source-CCZ-deleted comparison. Thus their scalar squared coefficients agree, and so do the products of coefficients for any two terminal observables on the propagated data.

In paired coordinates \((a,d)=(x,x+y)\), \(d\) is classical before the pad: a shared uniform fault dephases the new difference after each Hadamard; affine and diagonal gates preserve this conditional form. In the triple, let \(B\) be the random alternating pair polar matrix and \(B_\tau\) the relative change in its three flags. The paired pad phase is the sum of a scalar, \(Bd\cdot a\), and the known possibly nonzero quadratic \(Q_{B_\tau}(a+d)\). For \(d\ne0\) the vectors \(Bd\) as \(B\) ranges over all alternating \(3\times3\) matrices are uniform on \(d^\perp\). Averaging them deletes precisely the matrix elements whose difference in the triple is neither zero nor \(d\), regardless of the prior base density. The relative quadratic is diagonal and preserves this restriction. The paired CCZ phase \(F(a)+F(a+d)\), \(F(a)=a_1a_2a_3\), is periodic under \(d\), so it has no effect on any surviving matrix element. For \(d=0\) the paired CCZ phase is identically zero without any twirl. Thus each original CCZ can be deleted immediately after its pad in the two-copy channel, for **all** relative shifts, even with entanglement outside the triple. The common-mask autocorrelation identity now proves the statement about squared coefficients.

For this **all conditional states and all differences** version, fewer than three independent quadratic flags cannot implement the same deletion via a span of alternating polars. For nonzero \(d\), the cubic difference quadratic has rank two and radical exactly \(\langle d\rangle\). A pad leaving any triple coherence direction outside that radical cannot erase its action on all input matrix elements. Thus \(\{Bd\}\) from the pad span must have rank two for every \(d\ne0\). A zero span already fails. If the span has one or two dimensions, take a nonzero member \(B\), choose a nonzero \(d\) in its radical, and the evaluation map on the span at \(d\) has rank at most one. Constant and linear phase flags do not enlarge this dephasing span.

## 3. Four flags and degree four are sharp for pointwise local signs

Here a quadratic phase flag may be *any* degree-at-most-two Boolean function \(q_j\) on the triple, yielding a path label \(q_j(a)+q_j(b)\). No degree-at-most-three Boolean polynomial in these labels agrees with the cubic phase difference on all pairs. In particular three flag bits with an arbitrary decoder cannot suffice. Formula (2) supplies both four bits and degree four.

For the lower bound, sum a claimed polynomial identity over the 28 unordered distinct basis pairs, modulo two. Each monomial of at most three difference labels has even sum. For a monomial using \(j\in\{1,2,3\}\) labels, let \(\nu(v)\) be the parity of the number of individual basis strings with feature word \(v\in\mathbb F_2^j\). Its total parity and all single-coordinate moments are zero, since a degree-at-most-two function on three bits has even truth-table parity. The ANF of \(\nu\) consequently has no terms of degree \(j\) or \(j-1\) (read these coefficients from those parity sums). Thus it is zero for \(j=1\), constant for \(j=2\), and affine for \(j=3\). The number of unordered pairs where all selected difference labels equal one is, modulo two,
\[
                  \sum_{v:\,v_1=0}\nu(v)\nu(v+\mathbf 1).
\]
It is zero in the first two cases. In the third, an affine function is either unchanged by complementing all coordinates, in which case the restriction to the two remaining coordinates sums to zero, or toggled, in which case every product vanishes. The constant monomial also sums to zero since 28 is even. But the target cubic sign exponent is one on seven of the pairs, since exactly one of their strings must be \(111\). This proves the impossibility.

## 4. Shared-flag bounds for many independent cubic blocks

One can ask whether different gates can share a short exact *linear sketch* of these local path labels, rather than decoding each sign separately. For \(m\) independent triples, any such sketch using combinations of within-triple linear and quadratic difference flags requires at least \(4m\) bits even to decode **only the sum** of the local signs, on all independent basis pairs.

For one block let \(\psi(a)=(a,a_1a_2,a_1a_3,a_2a_3)\) and \(D=\{\psi(a)+\psi(b)\}\subset\mathbb F_2^6\). Each of the 28 unordered distinct pairs gives a different nonzero label: its first three bits give a nonzero \(d\), and the last three determine the base up to adding \(d\), since their linear variation for fixed \(d\) has kernel \(\langle d\rangle\). Also the XOR of all eight lifted points is zero by even phase parities. Hence no two, four, or six distinct lifted points sum to zero: the four case is pair uniqueness and the six case complements two.

A shift by \(t\in D\) is unambiguous for the phase difference on the overlapping records: two labels differing by \(t\) correspond to a triangle of lifted edges (or to one label zero and the other \(t\)), since any odd-occurring vertices in a three-edge sum would give a forbidden zero sum of two, four or six lifts. The change is precisely the sign exponent on edge \(t\). By contrast, every \(t\notin D\) is a sum of four distinct lifts, uniquely up to taking the complementary four. Indeed the 35 complementary classes of four-sets have distinct sums outside \(D\), exactly the size of its complement. Each such four-set supplies two edge labels with difference \(t\). Using the complementary four toggles their total sign change since the cubic sign exponent on all vertices sums to one. So these shifts are ambiguous. In particular \(D+D\) is the whole six-dimensional space.

Every linear subspace contained in \(D\) has dimension at most two. Two distinct nonzero edge vectors whose sum is still in \(D\) must share a vertex. A pairwise-intersecting edge family of size at least four is a star: two intersecting edges force any edge avoiding their common vertex to be the closing edge of a triangle, after which no fourth edge intersects all of them. But a star with two distinct edges is not closed under taking their sum, which is the edge between the two outer vertices. Hence a subspace cannot have seven nonzero elements. Now the kernel of a successful global sketch projects into \(D\) on each block. Otherwise an ambiguous component could toggle the total sign while keeping the same kernel difference and selecting compatible pairs on the remaining blocks (possible because \(D+D\) is full). Each projection has dimension at most two, so the kernel dimension is at most \(2m\). This gives \(4m\) necessary bits; the local four-bit construction attains it.

Even allow quadratic flags with arbitrary **cross-block terms**. If \(k\) such flags with any decoder predict the sign on independent uniform path pairs with positive correlation \(\gamma\), then
\[
                            k\ge
          \frac m2\log_2(32/11)+2\log_2\gamma .                 \tag{3}
\]
For the proof write \(f(a)=(-1)^{\sum_j a_{3j-2}a_{3j-1}a_{3j}}\), \(q(a)\) for all \(k\) flags, and \(H\) for the decoder as a bounded real function. Expanding \(H\) in Walsh characters gives
\[
 \mathbb E_{a,b} f(a)f(b)H(q(a)+q(b))
   =\sum_\xi \widehat H(\xi)
             \big(\mathbb E_a f(a)(-1)^{\xi\cdot q(a)}\big)^2
   \le 2^{k/2}\|f\|_{U^3}^2.
\]
Here Parseval bounds \(\|\widehat H\|_1\) by \(2^{k/2}\); the elementary Gowers–Cauchy–Schwarz bound for correlation with a quadratic phase follows by applying Cauchy–Schwarz three times to the mean and noting that the quadratic third derivative vanishes (cf. [Gowers–Wolf](https://arxiv.org/abs/1002.2209)). The \(U^3\) norm is multiplicative on independent blocks. For one triple its eighth power is \(1-2(168/512)=11/32\): the alternating cubic polarization on three uniform directions is their determinant, which is one on exactly \(7\cdot6\cdot4=168\) ordered triples out of \(8^3\). Substitution gives (3). This is only a lower bound for a pointwise phase-label interface (or its specified uniform-pair approximation), not for computing a signed terminal sum by a non-sketch method.

## 5. Scope for the simulation question

This is a universal exact compilation and a deterministic **local** sign extractor. It does not reduce the scalar spectrum to polynomial size. On the double-identical-CCZ parity example, the two source cubics cancel for every mask, but the independent full pairwise pads add a uniform CZ on each pair. The absolute \(X\)-probe bias in a block is one iff its two incident pairwise coefficients sum to zero, an event of probability \(1/4\), and is zero otherwise. The ideal parity is \(+1\) while \(m\) disjoint blocks have total physical squared Fourier mass \(4^{-m}\). Selecting \(K\) terms with multipliers of magnitude at most one can retain at most \(\sqrt K\,2^{-m}\). This is a counterexample to automatic sparsification of the exact normal form, not to optimized source-specific rewrites.

A successful P proof would still need a uniform way to aggregate the signed coefficients in deterministic polynomial time, or a different compilation yielding a provably small identifiable character set and constant decision gap. Equation (1) alone, or the stabilizer simulation of one fixed comparison mask, does not do either.

Run `python3 verify_factor_signed_clifford_fourier.py` in ordinary mode for exact pad, sign and local/direct-sum checks.
