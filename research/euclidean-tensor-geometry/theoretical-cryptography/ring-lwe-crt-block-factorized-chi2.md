# Exact chi-square factorization for cyclotomic CRT blocks

**Status, 2026-11-30.** This gives a polynomial-time numerical evaluation of the *full joint* Fourier chi-square divergence and its total-variation upper bound for an equally spaced block of $r=2,4,8,\ldots$ Galois-conjugate split NTT slots. It extends the earlier two-slot calculation without enumerating $q^r$ joint frequencies. The optimized equal-weight block character is in fact the **largest nontrivial joint Fourier character** for this block. These finite values do not give a polynomial-time Ring-LWE solver at the target asymptotic noise width.

## Exact factorization

Let $N$ and $r\mid N$ be powers of two, $q\equiv1\pmod{2N}$ prime, and $\rho$ a primitive $2N$-th root in $\mathbb F_q$. Put $\omega=\rho^{2N/r}$, which has order $r$, and choose the block of roots

\[
S=\{\rho\omega^h:0\le h<r\}.
\]

Let $e(X)=\sum_{k<N}e_kX^k$, with independent identically distributed integer coefficient errors. Split the coefficients into disjoint residue classes modulo $r$:

\[
Y_j=\sum_{\ell=0}^{N/r-1}e_{j+r\ell}\rho^{r\ell},
\qquad 0\le j<r. \tag{1}
\]

The $Y_j$ are independent and identically distributed over $\mathbb F_q$. The vector $E_h=e(\rho\omega^h)$ obeys

\[
E_h=\sum_{j=0}^{r-1}\rho^j\omega^{hj}Y_j. \tag{2}
\]

The matrix in (2) is an invertible $r$-point DFT times an invertible diagonal matrix. Therefore it preserves total variation and chi-square divergence relative to uniform. If $P_Y$ is the common scalar law, then

\[
\chi^2(P_{E_S}\Vert U_{q^r})
=\chi^2(P_Y^{\otimes r}\Vert U_q^{\otimes r})
=\bigl(1+\chi^2(P_Y\Vert U_q)\bigr)^r-1, \tag{3}
\]

and

\[
\operatorname{TV}(P_{E_S},U_{q^r})
\le\min\left\{1,\frac12
\sqrt{\bigl(1+\chi^2(P_Y\Vert U_q)\bigr)^r-1}\right\}. \tag{4}
\]

For centered coefficient discrete Gaussian of standard-deviation parameter $\sigma$, let $\varphi_\sigma(v)$ be its positive additive character, given by the Poisson theta formula in the companion CRT note. Then

\[
\widehat P_Y(t)=\prod_{\ell=0}^{N/r-1}
  \varphi_\sigma(t\rho^{r\ell}),\qquad
\chi^2(P_Y\Vert U_q)=\sum_{t\ne0}|\widehat P_Y(t)|^2. \tag{5}
\]

The right side takes $O(qN/r)$ scalar character evaluations after a table of $\varphi_\sigma$ has been made. Also $\sum_h E_h=rY_0$, so the best equal-weight block character bias is

\[
\mu_r=\max_{t\ne0}\mathbb E
  e^{2\pi i t\sum_h E_h/q}
=\max_{t\ne0}\widehat P_Y(t)
=\max_{w\in\mathbb F_q^r\setminus\{0\}}
  \left|\mathbb E e^{2\pi i\langle w,E_S\rangle/q}\right|. \tag{6}
\]

Multiplication by $r$ merely permutes the nonzero frequencies because $q$ is odd. Under the inverse DFT, every joint character factors as $\prod_j\widehat P_Y(t_j)$. Each factor lies in $[0,1]$, so the largest nontrivial product has exactly one nonzero $t_j$ and equals the best scalar bias; the equal-weight sum realizes the $j=0$ case. Different equally spaced blocks have the same listed scalar character spectrum: their base roots are primitive $2N$-th roots, and the symmetric $\varphi_\sigma$ is invariant under sign and generator permutation. Equations (3)–(6) are exact for the specified discrete-Gaussian law, apart from floating-point evaluation of the theta sums.

## Finite values

The table uses the same split primes as the prior opposite-pair screen. TV entries are the bound (4), capped at 1. A displayed 1 means this chi-square bound is uninformative, not that the actual TV equals 1.

| $N,q$ | $\sigma$ | $\mu_2$ | TV upper, $r=2$ | $\mu_4$ | TV upper, $r=4$ | $\mu_8$ | TV upper, $r=8$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $8,97$ | 1.5 | $2.600\,10^{-3}$ | $6.496\,10^{-3}$ | $0.63263$ | 1 | $0.99529$ | 1 |
| $8,97$ | 3 | $4.569\,10^{-11}$ | $9.257\,10^{-11}$ | $0.16018$ | $0.35083$ | $0.98130$ | 1 |
| $16,257$ | 1.5 | $7.686\,10^{-7}$ | $2.174\,10^{-6}$ | $0.052980$ | $0.15625$ | $0.84129$ | 1 |
| $16,257$ | 3 | $4.556\,10^{-26}$ | $1.289\,10^{-25}$ | $7.879\,10^{-6}$ | $2.228\,10^{-5}$ | $0.50095$ | 1 |
| $32,641$ | 1.5 | $1.116\,10^{-16}$ | $4.463\,10^{-16}$ | $1.430\,10^{-5}$ | $5.722\,10^{-5}$ | $0.13408$ | $0.90863$ |
| $32,641$ | 3 | $1.018\,10^{-65}$ | $4.073\,10^{-65}$ | $4.181\,10^{-20}$ | $1.673\,10^{-19}$ | $3.232\,10^{-4}$ | $0.001297$ |

For $r=2$, block_crt_chi2_factorized.py reproduces the earlier full-frequency paired_crt_chi2.py values to floating precision at all six $(N,q,\sigma)$ settings. The independent verify_block_crt_chi2_factorization.py directly enumerates all $17^4$ frequencies at $N=8,q=17,r=4,\sigma=1.5$ and obtains $\chi^2=0.08939084936999557$, versus $0.08939084936999539$ from (3).

The larger equal-weight biases demonstrate that joining more slots exposes error structure at these small parameters. The direct block-search implementation still has $q^r$ secret candidates per block, and the constant-support mixing theorem says that for every fixed $r$ the relevant signal vanishes negligibly fast at $\sigma=\omega(\sqrt{\log N})$. The factorization evaluates the *distributional bound* efficiently; it does not efficiently identify the secret.
