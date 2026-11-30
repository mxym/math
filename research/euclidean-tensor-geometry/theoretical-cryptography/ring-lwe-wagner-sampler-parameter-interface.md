# Gaussian-Wagner module sampling versus the polynomial Ring-LWE target

**Status, 2026-11-30.** This note translates a structured Wagner-style algorithm claim into the parameters of the current Ring-LWE project. The algebra below checks an interface; it does not verify the 2026 preprint's proofs and does not give a polynomial-time algorithm. The 2026 preprint is explicitly designated predominantly AI-generated on its first page, so its claimed theorems are research leads until independently checked. The underlying unstructured SIS Gaussian-Wagner sampler appeared at CRYPTO 2025, with a publisher correction in January 2026.

## 1. What is being compared

The 2026 preprint *Provable Subexponential Algorithms for Module-SIS and Module-LWE* states, for fixed module ranks \(k,\ell\), ring degree \(d\), and scalar secret dimension \(n=kd\), a claimed Module-LWE search algorithm with time and space

\[
2^{(1/(2(b-a))+\xi)n/\ln\ln n},
\quad
\ln(q/\sqrt n)=(\ln n)^{b+o(1)},
\quad
\ln(2+\sigma)=(\ln n)^{a+o(1)},\quad 0\le a<b.
\tag{1}
\]

For rank-one Ring-LWE, set \(k=1,d=N\). With a polynomial prime modulus \(q=N^{\kappa+o(1)}\), \(\kappa>1/2\), one has \(b=1\). With polylogarithmic coefficient error \(\sigma=(\ln N)^{r+o(1)}\), \(r>1/2\), one has \(a=0\). Thus (1) **claims** search from a constant number of ring samples in

\[
2^{(1/2+\xi)N/\ln\ln N},\tag{2}
\]

which is subexponential but superpolynomial. This is a different, dense-statistic route from finding one short public Ring-SIS relation. It is a potentially useful algorithmic starting point, not the requested polynomial solver. Equation (1) does not cover the whole stated target family: for \(\sigma=N^{\eta}\) with constant \(\eta>0\), both \(a\) and \(b\) equal one, violating \(a<b\); and the paper's main result assumes prime \(q\), not an arbitrary multimodulus chain.

## 2. Its Module-SIS guarantee does not close our one-character interface

For three ring samples, set \(k=1,\ell=2,d=N\), so the coefficient dimension of a relation is \(m=3N\). The preprint's separate Module-SIS theorem **claims** a relation with

\[
\|u\|_\infty\le\frac{q}{(\ln N)^c}
\quad\Longrightarrow\quad
Q(u)=\|u\|_2^2\le\frac{3Nq^2}{(\ln N)^{2c}}
\tag{3}
\]

for every fixed \(c>0\), in time (2). The implication on the right is only the norm conversion; the theorem may output a shorter vector, but does not guarantee it. Our explicit single-character test needs, for a chosen inverse-polynomial bias \(N^{-C}\), a bound of order

\[
Q(u)\le B_C=\frac{Cq^2\ln N}{2\pi^2\sigma^2},
\tag{4}
\]

up to the discrete-Gaussian theta correction. The ratio of the upper bound furnished by (3) to (4) is

\[
\frac{3Nq^2/(\ln N)^{2c}}{B_C}
=\frac{6\pi^2}{C}\frac{N\sigma^2}{(\ln N)^{2c+1}}.
\tag{5}
\]

For every fixed \(c,C\) and \(\sigma=\omega(\sqrt{\ln N})\), this ratio diverges faster than \(N/(\ln N)^{2c}\). Therefore the **stated guarantee** in (3) cannot be plugged into our short-relation criterion. This is a guarantee mismatch, not a proof that its actual output is always too long. Its direct Module-LWE algorithm instead aggregates a large Gaussian list of weak relations; it does not rely on a single character having inverse-polynomial bias.

## 3. A concrete polynomial-time target

The existing `ring-lwe-sparse-fourier-sis-equivalence.md` proves that an explicit polynomial-size Fourier list with polynomial total coefficient weight and an inverse-polynomial expectation gap already yields a short Ring-SIS relation. Therefore converting the dense Gaussian-Wagner test into polynomial time requires a genuinely new operation: evaluate or approximate its **implicit dense Fourier statistic** in polynomial time without first listing exponentially many relations, or find a short relation by a different structure-aware search. Merely replacing the preprint's infinity-norm target by (4), while retaining the same list construction, does not establish polynomial time.

The next experiment should specify an actual implicit representation of the Gaussian score for a random negacyclic public multiplier and measure both evaluation cost and distinguishing gap. A finite FFT identity for selected CRT slots is insufficient unless it controls the full joint score and its secret-dependent coupling.

Primary sources: Ducas–Engelberts–Loyer, *Wagner's Algorithm Provably Runs in Subexponential Time for SIS∞*, CRYPTO 2025, https://ir.cwi.nl/pub/35888/ ; publisher correction, https://link.springer.com/chapter/10.1007/978-3-032-01855-7_23 ; Youmans, *Provable Subexponential Algorithms for Module-SIS and Module-LWE*, ePrint 2026/2420, https://eprint.iacr.org/2026/2420 .
