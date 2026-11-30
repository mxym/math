# A categorical degree-two SOS screen for small Ring-LWE instances

**Status, 2026-11-30.** This is a finite, reproducible screen of the low-degree SOS route toward a polynomial-time Ring-LWE solver. The stable degree-two experiment has a large integrality gap even when each modular quotient is represented by an exact category and all equations share the same secret moments. It does **not** rule out degree four, global SOS coupling, a different recovery statistic, or standard Ring-LWE. The tested secret is restricted to \(\{\pm1\}^N\), the fixed width is \(\sigma=1.5\), and \(q=31\) at \(N=8\) is not a split prime.

## 1. Relaxation and distribution

Generate \(m\) rank-one samples \(b_i=a_is+e_i\pmod q\) in \(\mathbb Z_q[X]/(X^N+1)\), with uniformly sampled public \(a_i\), uniformly sampled \(s\in\{\pm1\}^N\), and independent integer discrete-Gaussian coefficient errors of mass proportional to \(\exp(-x^2/(2\sigma^2))\). The sampler truncates at \(12\sigma\) before normalization; its omitted mass is below \(10^{-30}\) at the tested width.

For each coefficient equation \((i,\ell)\), write \(e_{i\ell}=b_{i\ell}-(A_is)_\ell-qk_{i\ell}\). A symmetric category range \(-K\le k\le K\) is chosen large enough to contain the nearest quotient for **every** \(\{\pm1\}^N\) candidate. Let \(x_j=(s_j+1)/2\in\{0,1\}\). The degree-two relaxation has one shared Boolean secret moment sequence \(M\) and, for each equation and category \(k\), a positive semidefinite order-one moment matrix \(M_{i\ell k}\) of \(1,x_1,\ldots,x_N\). Category matrices sum to \(M\), and the objective sums their expected squared residuals. The diagonal relation \(x_j^2=x_j\) is imposed in each category. The exact integer optimum is enumerated over all \(2^N\) secrets and all allowed quotients.

This is stronger than a binary quotient encoding that only imposes Boolean relations at the same degree, but still **local**: separate coefficient equations have independent category matrices coupled only through the shared degree-two secret moments. No global joint quotient moment matrix is present.

## 2. Stable finite results

The following use `categorical_sos_ring_lwe.py --degree 2 --solver CLARABEL --error-law discrete` with tolerance \(10^{-6}\). The secret-moment matrix has size 9 at \(N=8\). Small negative reported objectives are numerical zero; the exact squared-residual objective is nonnegative.

| \(N,q,m\) | seed | exact integer optimum | SDP objective | secret-moment rank | rounded secret correct? |
|---|---:|---:|---:|---:|---|
| \(8,31,8\) | 17 | 191 | \(\approx0\) | 9 | no |
| \(8,31,16\) | 17 | 385 | \(\approx0\) | 9 | no |
| \(8,31,8\) | 29 | 172 | \(\approx0\) | 9 | no |
| \(8,31,16\) | 29 | 285 | \(\approx0\) | 9 | no |
| \(8,31,8\) | 43 | 187 | \(\approx0\) | 9 | no |
| \(8,31,16\) | 43 | 296 | \(\approx0\) | 9 | no |

All six SDP runs returned `optimal`; all six true secrets were exact maximum-likelihood minimizers. At \(N=8,q=31,m=16\), seed 17, additionally fixing the shared secret moments to those of independent uniform Boolean variables still gives SDP objective \(0.3503\) versus exact optimum \(385\), with moment rank 9. Thus the local relaxation can absorb the extra equations through their separate quotient categories while its shared secret remains uninformative. This is a numerical observation, not an exact rational SOS certificate.

As a small positive control, \(N=4,q=31,m=2\), degree four with the same categorical implementation returns objective \(11.0038\) versus exact optimum \(11\), a rank-one secret moment matrix, and the correct secret. The discrepancy is within solver tolerance. At \(N=8\), degree-four SCS runs returned `optimal_inaccurate`, and one \(m=4\) objective even exceeded the known integer feasible value; those outputs cannot support a degree-four conclusion. CLARABEL's degree-four \(N=8\) formulation exceeded available memory.

## 3. Algorithmic implication

Increasing the sample count alone does not repair the tested **degree-two local** formulation. The next meaningful SOS test must couple quotient variables across equations, use stronger degree-four constraints with a reliable solver, or move to the Gaussian short-secret law obtained by a valid Ring-LWE normal form. Any proposed polynomial-time algorithm also needs a proof that rounding recovers the secret with high probability as \(N\) grows; this finite screen supplies no such proof.

