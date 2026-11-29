# Exact low-moment blindness of a local spectral cutoff

This is a companion limitation to [the vanishing-variance spectral threshold](FactorLowVarianceSpectralThresholdBQP.md). It concerns the information content of moments and bounded-precision characteristic-function probes, not the computational hardness of reading an explicit Hamiltonian.

**Theorem.** There are pairs of positive rational \(4\)-local qubit Hamiltonians \(H_+,H_-\) with at most a fixed number of terms incident on any site, and a common all-zero computational input \(u\), such that for \(N\) total qubits:

* the variances are equal and \(\Theta(N^{-4})\);
* the spectral probability below one common cutoff (at distance \(\Theta(N^{-2})\) from both spectra) differs by more than \(3/10\);
* yet the first \(\Omega(N)\) spectral moments agree **exactly**. In fact the physical vectors \(H_+^j u=H_-^j u\) agree through a linear number of powers.

The cutoff family still realizes the preceding BQP reduction. In particular no estimator based only on these initial moments (or those corresponding initial Krylov vectors) can uniformly resolve the cutoff to additive error below \(3/20\). There is an analogous bounded-precision obstruction for return amplitudes at times \(o(N^2)\), made precise below. None of these statements is a lower bound on an algorithm using the full local input or an exact return-amplitude oracle.

## 1. Add vacuum buffers to the smooth clock

Use the cyclic weak product clock of the preceding theorem, with \(M=\Theta(N)\) clock sites, an active consecutive block of \(s+1\) sites containing only internal work-gate edges, and an idle block \(0,\ldots,r-1\), where \(r=M-s-1\). Allow larger perfect-square idle padding if convenient, so \(s+1\le M/100\). For \(B=\lfloor M/200\rfloor\), insert both a zero buffer of width \(B\) and a smooth taper of width \(B\) at each idle boundary. Precisely, use
\[
       q_i = g((i-B)/B)\,g((r-1-B-i)/B)
                     \quad(0\le i<r)
\]
and zero on the active interval, with the cubic ramp \(g\) of the companion construction. The plateau has \(r-4B\ge 97M/100\) sites. The resulting weak stereographic product has all its nonzero occupation amplitudes in a set \(S_0\) at cyclic distance at least \(B+2\) from the active block. The clock phases are still zero on active work edges, and the same first- and second-difference bounds hold for the smooth angles. Thus the exact source cancellation formula, \(\Theta(M^{-4})\) variance, and the spectral isolation at \(3/M^2\) are unchanged. The per-site rational rotation to the all-zero input is common when comparing work gate lists with the same clock layout.

Take two work lists with the same layout, one with accept probability one, one zero. This can be as simple as a work gate \(X\) versus an identity before the reflection and the respective inverse afterwards, with the same padding. The active block may be fixed-size while the idle padding grows. They can also be instances of the amplified circuit reduction with common padding and layout. By the exact weight formula of the companion theorem the spectral cutoff separation for the explicit pair is
\[
   \omega_0\,\frac{(\sum_i c_i)^2}{M}
        > (97/100)^2/3 > 3/10 .
\tag{1}
\]
No near-equality correction of the initial state is required.

## 2. Exact early Krylov equality, even sector by sector

Work first in the unrotated clock coordinates. Let \(V_j\) be the linear span of all occupation configurations in which **every** occupied clock site is within cyclic distance \(j\) of \(S_0\), with arbitrary work states. The weak product starts in \(V_0\); this is true in every clock-occupation sector separately. The only nondiagonal clock action is one edge hop, hence either Hamiltonian maps \(V_j\) into \(V_{j+1}\). Their difference is supported on the internal active edges and can act only when at least one of their clock sites is occupied. It therefore annihilates \(V_j\) for \(j\le B\). Induction gives
\[
                   H_+^j u=H_-^j u\qquad(0\le j\le B)
\tag{2}
\]
and the same for each component of \(u\) of fixed clock count \(N_{\rm c}=m\), since both Hamiltonians preserve this count. Conjugating both instances by the common local rotations gives (2) on the all-zero state without changing the claim.

For any \(d\le2B\) choose \(a,b\le B\) with \(a+b=d\). Hermiticity and (2) give equality of the moments
\(\langle u,H_\pm^d u\rangle=\langle H_\pm^a u,H_\pm^b u\rangle\).
The argument also holds with the same count-sector component in both slots. Thus every polynomial of degree at most \(2B\), even one chosen adaptively from the common moment data, has the same expectation in the pair's spectral measures. Their cutoff probabilities differ as in (1). This is exact matching of a growing list of moments; no numerical instability or finite coefficient resolution is used. It does not prevent an input-aware method from seeing the active block.

## 3. What bounded-duration return probes can distinguish

Write \(\chi_\pm(t)=\langle u,e^{itH_\pm}u\rangle\), and let \(\mu,v\) be the common mean and variance. From \(|e^{ix}-1-ix|\le x^2/2\) and the centered spectral measure,
\[
          |\chi_\pm(t)-e^{it\mu}|\le v t^2/2,\qquad
           |\chi_+(t)-\chi_-(t)|\le v t^2\le C t^2/M^4 .
\tag{3}
\]
In a model that only supplies characteristic values with adversarial additive accuracy \(\eta>0\), all times \(|t|\le c\sqrt\eta\,M^2\) can therefore have exactly the same answers for the two instances (use the pointwise midpoint). This makes indistinguishability at fixed accuracy explicit. It is not a time lower bound for general Hamiltonian algorithms, nor does it apply to an exact oracle or to independent random error that can be averaged arbitrarily.

One can also give a much sharper small-time bound than (3). For an integer \(K\ge1\) restrict to \(N_{\rm c}\le K\). In a clock count-\(m\) sector, each clock configuration has at most \(2m\) clock edges with exactly one endpoint occupied. Each such edge contributes a norm-one diagonal work block and a norm-one hopping block, and the \(\gamma N_{\rm c}\) field contributes at most \(m\). The matrix of block norms is symmetric, so the scalar Schur bound gives
\[
                         \|H_\pm|_{N_{\rm c}=m}\|\le5m .
\tag{4}
\]
This estimate does not depend on how the work gates repeat or on the size of the work register.

The product occupation law has \(\sum_i b_i^2\le1\), and hence
\[
           \Pr(N_{\rm c}>K)\le\mathbb E\binom{N_{\rm c}}{K+1}
                        \le 1/(K+1)! .
\tag{5}
\]
Below that count, the matching moments through \(2B\) let us subtract the Taylor polynomial of that degree from the two return amplitudes. With \(x=5K|t|\), the resulting bound is
\[
       |\chi_+(t)-\chi_-(t)|\le
                 \frac{2}{(K+1)!}
                      +2\sum_{j=2B+1}^{\infty} \frac{x^j}{j!}.
\tag{6}
\]
The first term uses the *probability* of the discarded sectors, not its square root, because their evolution is block diagonal and the return amplitude sums their spectral weights. If \(x\le(2B+1)/12\), the Taylor tail is at most a constant times \(4^{-(2B+1)}\), by \(j!\ge(j/e)^j\) and the ratio test (use \(e<3\)). For \(|t|\le M^\alpha\), any fixed \(0\le\alpha<1\), choose \(K\) of order \(M^{1-\alpha}\) with a sufficiently small fixed coefficient. The right side is then bounded by
\[
                e^{-c M}+e^{-c_\alpha M^{1-\alpha}\log M}
\tag{7}
\]
for all sufficiently large \(M\). This sharpens the small-time side of (3), while (3) covers the stable-probe obstruction at longer durations.

The exact support induction is the polynomial finite-propagation mechanism familiar in banded problems; compare the broader finite-speed results of [Lieb–Robinson, 1972](https://doi.org/10.1007/BF01645779). Moment-based spectral reconstruction is standard, for example in [Voter–Kress–Silver, 1995](https://doi.org/10.1103/PhysRevB.52.8766), and cyclic spectra in BQP reductions go back to [Janzing–Wocjan, arXiv:quant-ph/0606229](https://arxiv.org/abs/quant-ph/0606229). The point here is compatibility of this *exact long moment agreement* with the explicit, genuinely tiny-variance local cutoff separation, rather than any new general theory of moments or a separation of computation classes.

The companion normal-mode checks directly apply finite clock Hamiltonians to rational product vectors sector by sector, verify matched powers and moments until the buffer boundary, and check the count norm and high-count bound.
