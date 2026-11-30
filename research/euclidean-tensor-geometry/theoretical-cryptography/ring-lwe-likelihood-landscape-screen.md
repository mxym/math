# A direct periodic-likelihood screen for polynomial-time Ring-LWE recovery

**Status, 2026-11-30.** This tests whether many standard Ring-LWE samples make a simple, directly evaluable objective navigable by polynomial-time local optimization. The objective has a provably isolated global peak after polynomially many samples, but its mean is exactly flat at every wrong secret. A finite best-coordinate-ascent experiment finds only the one-coordinate basin. This is a negative screen of this particular local method, not a lower bound for all Ring-LWE algorithms.

## 1. Model and candidate objective

Let \(R_q=\mathbb F_q[X]/(X^N+1)\), where \(N\) is a power of two and \(q\) an odd prime. Given independent samples

\[
a_i\leftarrow R_q,\qquad b_i=a_i s+e_i\pmod q,\qquad 1\le i\le m,
\]

the secret \(s\in R_q\) is arbitrary and fixed, and the error coefficients \(e_{ik}\) are independent with the same symmetric integer distribution. Define the polynomial-time evaluable score

\[
F(t)=\sum_{i=1}^m\sum_{k=0}^{N-1}
\cos\!\left(\frac{2\pi}{q}[b_i-a_i t]_k\right),\qquad t\in R_q.
\tag{1}
\]

This is the first Fourier harmonic of the periodic coefficient-error likelihood. Write \(\mu=\mathbb E\cos(2\pi e_{ik}/q)\). For a discrete Gaussian of coefficient width \(\sigma\), \(\mu>0\) by the theta/Poisson identity; when \(\sigma\ll q\), it is close to \(\exp(-2\pi^2\sigma^2/q^2)\).

## 2. Exact mean-flatness away from the secret

For the true candidate, \(\mathbb E F(s)=mN\mu\). For **every** \(t\ne s\), each individual residual coefficient \([b_i-a_i t]_k\) is uniform in \(\mathbb F_q\), so

\[
\mathbb E F(t)=0. \tag{2}
\]

Indeed, put \(\Delta=s-t\ne0\) and choose a nonzero coefficient \(\Delta_j\). As a linear function of the uniform public polynomial \(a_i\), the coefficient \([a_i\Delta]_k\) is nonzero: the input monomial \(X^{(k-j)\bmod N}\) is sent to \(\pm\Delta_j\) at coefficient \(k\) under negacyclic rotation. Every nonzero linear functional from \(\mathbb F_q^N\) onto \(\mathbb F_q\) is uniform. Adding the independent error preserves uniformity. This proof does not need \(q\) to split in the cyclotomic ring. It applies to any score that is a sum of mean-zero functions of single residual coefficients, not only the cosine in (1).

The flatness is only an **expectation over the random public labels**. It does not say that realized scores are equal or that no algorithm can exploit joint fluctuations, several coefficients at once, or nonlocal operations.

## 3. A polynomial-sample global peak, without a known search method

Let \(\mu>0\). At \(s\), the \(mN\) summands in (1) are independent and lie in \([-1,1]\). At a fixed wrong \(t\), sums over different samples are independent, mean zero, and each lies in \([-N,N]\); within one sample the coefficients may be dependent. Hoeffding and a union bound give

\[
\Pr\!\left[F(s)\le\frac{mN\mu}{2}\ \text{or}\
\exists t\ne s:F(t)\ge\frac{mN\mu}{2}\right]
\le e^{-mN\mu^2/8}+q^N e^{-m\mu^2/8}.
\tag{3}
\]

Thus \(m\ge(8/\mu^2)(N\log q+\log(2/\delta))\) suffices for the true secret to be the unique candidate above the threshold with probability at least \(1-\delta\). This proves a strong **verification** gap using polynomially many samples when \(q=\operatorname{poly}(N)\) and \(\mu\ge1/\operatorname{poly}(N)\). It does not furnish a polynomial-time way to maximize \(F\) over its \(q^N\) candidates.

## 4. Finite best-coordinate-ascent screen

The script `ring_lwe_likelihood_landscape.py` samples uniform \(a_i,s\), uses an 8\(\sigma\)-truncated coefficientwise discrete Gaussian, checks the negacyclic multiplication against an independent scalar implementation, and evaluates **all** \(q\) changes of **all** \(N\) coordinates at each step. It takes the globally best improving one-coordinate move and stops at a local maximum. Each step costs polynomial time in \(N,q,m\). The noise truncation and small \(N\) make the table an experiment, not an asymptotic claim.

| \(N,q,m,\sigma\) | seeds | random starts recovered | one wrong recovered | two wrong recovered |
|---|---:|---:|---:|---:|
| \(8,97,128,2.0\) | 10 | 0/20 | 10/10 | 0/10 |
| \(8,97,512,2.0\) | 10 | 0/20 | 10/10 | 0/10 |
| \(16,97,256,2.8\) | 10 | 0/20 | 10/10 | 0/10 |
| \(16,97,1024,2.8\) | 5 | 0/10 | 5/5 | 0/5 |

At \((N,q,m,\sigma)=(32,193,512,3.5)\), seed 17, the true score was \(16278.76\); two random starts ended near \(321\)–\(341\), the one-error start recovered exactly, and the two-error start did not. Even a large polynomial increase in \(m\) made the global peak more prominent but did not expand the tested local basin.

Reproduce representative runs with:

```sh
python ring_lwe_likelihood_landscape.py --n 8 --q 97 --m 128 --sigma 2.0 --seed 17
python ring_lwe_likelihood_landscape.py --n 16 --q 97 --m 1024 --sigma 2.8 --seed 29
python ring_lwe_likelihood_landscape.py --n 32 --q 193 --m 512 --sigma 3.5 --seed 17 --restarts 2
```

## 5. Why a sparse Fourier transform of the score is already the input data

For \(0\le j,k<N\), put \(v_{ik,j}=[a_iX^j]_k\), so \([a_i t]_k=\langle v_{ik},t\rangle\). With \(\omega=e^{2\pi i/q}\), the score has the exact sparse Fourier representation

\[
F(t)=\operatorname{Re}\sum_{i,k}\omega^{b_{ik}}\omega^{-\langle v_{ik},t\rangle}. \tag{4}
\]

For any fixed \(k\), \(v_{ik}\) is a signed permutation of the coefficient vector of \(a_i\), so these vectors are uniform and independent across \(i\). Moreover \(b_{ik}=\langle v_{ik},s\rangle+e_{ik}\pmod q\). Thus each fixed-\(k\) slice of (4) is exactly a list of ordinary scalar-LWE examples; the only extra information is the negacyclic coupling among the \(N\) slices from the same ring row. When the polynomially many frequencies \(v_{ik}\) are distinct **up to sign**, the Fourier magnitudes of (4) are all the same; their phases are precisely the given noisy labels. A sparse Fourier transform merely restates the input and does not locate \(s\). A useful spectral method must exploit the cross-slice orbit coupling or another nonlinear statistic.

## 6. Constructive implication

The missing operation is not evaluating or certifying a candidate: both are polynomial. It is finding the narrow peak using correlations across many residual coefficients or an algebraic transformation that creates a useful search direction far from the secret. Any proposed polynomial algorithm based on (1) needs a provable nonlocal move or relaxation whose rounding reaches \(s\) from a generic starting point. This screen does not restrict such methods.
