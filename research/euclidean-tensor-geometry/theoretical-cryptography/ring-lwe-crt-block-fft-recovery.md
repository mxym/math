# CRT block Fourier recovery: a conditional polynomial Ring-LWE algorithm

**Status, 2026-11-30.** This note gives an exact finite-parameter algorithm and a checkable success condition. The companion [constant-support mixing theorem](ring-lwe-crt-constant-support-mixing.md) now proves that the required inverse-polynomial bias is impossible for fixed block size, polynomial split prime modulus, and coefficient Gaussian width $\sigma=\omega(\sqrt{\log N})$. The finite experiment uses coefficientwise discrete Gaussian errors. Transferring its parameters to a canonical/dual-ideal Ring-LWE specification requires the corresponding width and ideal normalization.

## 1. Model and character identity

Let $N$ be a power of two, $q$ an odd prime with $q\equiv1\pmod{2N}$, and $R_q=\mathbb F_q[X]/(X^N+1)$. Choose a primitive $2N$-th root $\zeta\in\mathbb F_q$ and write the CRT roots as $\rho_j=\zeta^{2j+1}$, $0\le j<N$. A rank-one sample is $b_i=a_i s+e_i\pmod q$, where $a_i$ is uniform in $R_q$, the secret $s$ is shared, and each error coefficient is independently drawn with mass proportional to $\exp(-x^2/(2\sigma^2))$ on $\mathbb Z$. Rows are independent.

The one-coefficient error character is positive by Poisson summation:

$$
\varphi_\sigma(z)
=\frac{\sum_{x\in\mathbb Z}e^{-x^2/(2\sigma^2)}e^{2\pi i zx/q}}
       {\sum_{x\in\mathbb Z}e^{-x^2/(2\sigma^2)}}
=\frac{\sum_{\ell\in\mathbb Z}e^{-2\pi^2\sigma^2(\ell-z/q)^2}}
       {\sum_{\ell\in\mathbb Z}e^{-2\pi^2\sigma^2\ell^2}}>0. \tag{1}
$$

Uniform $a_i$ has independent uniform CRT coordinates. The error coordinates are correlated, and their joint characters are the resource examined here.

## 2. Exact block cancellation and recovery theorem

Fix a power of two $r\mid N$. For $0\le j<N/r$ let $S_j=\{j+hN/r:0\le h<r\}$. Their roots are $\rho_{j,h}=\rho_j\omega^h$ with $\omega=\zeta^{2N/r}$ of order $r$. Character orthogonality yields

$$
\sum_{h=0}^{r-1}e_i(\rho_{j,h})
=r\sum_{\ell=0}^{N/r-1} e_{i,r\ell}\rho_j^{r\ell}\pmod q. \tag{2}
$$

The $r$-slot sum observes only $N/r$ original error coefficients. For nonzero $t\in\mathbb F_q$, its real positive character bias is

$$
\mu_{r,t}
=\mathbb E\exp\!\left(\frac{2\pi i t}{q}\sum_{h<r}e_i(\rho_{j,h})\right)
=\prod_{\ell=0}^{N/r-1}\varphi_\sigma(rt\rho_j^{r\ell})>0. \tag{3}
$$

The product is independent of $j$: each $\rho_j^r$ generates the same order-$2N/r$ subgroup, and $\varphi_\sigma(z)=\varphi_\sigma(-z)$. Scan $t\ne0$ and put $\mu_r=\max_t\mu_{r,t}$.

For a candidate block secret $z=(z_h)_{h<r}\in\mathbb F_q^r$, define

$$
C_j(z)=\operatorname{Re}\frac1m\sum_{i=1}^m
\exp\!\left(\frac{2\pi i t}{q}
\sum_{h<r}[b_i(\rho_{j,h})-a_i(\rho_{j,h})z_h]\right). \tag{4}
$$

At the true block secret, $\mathbb E C_j=\mu_r$. At every wrong candidate, at least one nonzero multiplier of an independent uniform $a_i(\rho_{j,h})$ remains, hence $\mathbb E C_j=0$. Hoeffding's inequality and a union bound imply simultaneous recovery of all blocks with probability at least $1-\delta$ whenever

$$
m\ge\frac{8}{\mu_r^2}
\log\frac{2(N/r)q^r}{\delta}. \tag{5}
$$

To evaluate all $q^r$ candidates at once, bin each sample at $u_i=t(a_i(\rho_{j,h}))_{h<r}$ with complex weight $\exp(2\pi i t\sum_h b_i(\rho_{j,h})/q)$, then take an $r$-dimensional FFT of the weighted histogram. This costs $O(mN+Nq^r\log q)$ arithmetic operations and $O(q^r)$ working memory per block. For constant module rank $d$, replace $q^r$ by $q^{dr}$.

**Conditional algorithmic consequence.** If $r=O(1)$, $q=\operatorname{poly}(N)$, and $\mu_r^{-1}=\operatorname{poly}(N)$, this is a polynomial-time, polynomial-sample recovery algorithm for the specified Ring-LWE law. The companion theorem rules out that bias condition at the target coefficient width. A growing-support method would need to control the $q^r$ search and exploit correlations across many slots.

## 3. An information test for arbitrary block postprocessing

For any CRT slot set $S$, let $P_S$ be its error-vector law and $U_S$ uniform on $\mathbb F_q^{|S|}$. Finite Fourier Parseval gives

$$
\chi^2(P_S\Vert U_S)
=\sum_{t\in\mathbb F_q^{|S|}\setminus\{0\}}
\left|\prod_{k=0}^{N-1}
\varphi_\sigma\!\left(\sum_{j\in S}t_j\rho_j^k\right)\right|^2,
\qquad
\operatorname{TV}(P_S,U_S)\le\tfrac12\sqrt{\chi^2(P_S\Vert U_S)}. \tag{6}
$$

When this TV is negligible, every statistic of only that block has negligible secret information for a polynomial row count by a batch hybrid and data processing, including nonlinear processing of classical block samples. The companion theorem proves asymptotic negligibility uniformly for *every fixed-size slot set*, not only the equal-weight statistic; the numerical values below remain finite diagnostics.

## 4. Finite tests

The character values use the positive Poisson series in (1). The simulator samples the discrete Gaussian with a tail cutoff beyond twelve standard deviations; omitted mass is below its observed sampling error. These fixed widths do not constitute $\omega(\sqrt{\log N})$.

| $N,q,\sigma$ | block slots $r$ | $\log_{10}\mu_r$ | candidate count |
|---|---:|---:|---:|
| $8,97,1.5$ | 1 | $-8.153$ | $97$ |
| $8,97,1.5$ | 2 | $-2.585$ | $97^2$ |
| $8,97,1.5$ | 4 | $-0.199$ | $97^4$ |
| $16,257,1.5$ | 2 | $-6.114$ | $257^2$ |
| $32,641,1.5$ | 2 | $-15.952$ | $641^2$ |
| $256,12289,3$ | 2 | $-671.763$ | $12289^2$ |

At $N=8,q=97,\sigma=1.5,r=2,t=4$, $\mu_2=0.00259988728$. A two-dimensional FFT recovered all eight CRT secret coordinates using three million samples in each of five seeded trials (17, 29, 43, 71, 97). This empirical success does not replace (5).

Numerical evaluations of the exact upper-bound expression (6) for an opposite slot pair are:

| $N,q$ | $\operatorname{TV}$ bound, $\sigma=1.5$ | bound, $\sigma=3$ |
|---|---:|---:|
| $8,97$ | $6.50\cdot10^{-3}$ | $9.26\cdot10^{-11}$ |
| $16,257$ | $2.17\cdot10^{-6}$ | $1.29\cdot10^{-25}$ |
| $32,641$ | $4.46\cdot10^{-16}$ | $4.07\cdot10^{-65}$ |

Exhaustive support/weight search at $N=8,q=17,\sigma=1.5$ found non-subgroup two- and three-slot characters with larger bias than equal-weight blocks. At $N=16,q=257$, the best two-slot character was an opposite pair. The companion theorem shows that no *fixed* support size retains inverse-polynomial bias at the target coefficient width, despite these finite improvements.

## 5. Other algorithm screens and the open step

The fixed-block framework cannot solve the target coefficient-error family: the companion theorem bounds *every* fixed-size CRT projection by negligible total variation from uniform. A global method using a growing number of slots remains open. A generic sparse-FFT claim is insufficient: when $m\ll q^r$, the desired coefficient has roughly $m\mu_r^2/q^r$ of total Fourier energy. Standard heavy-coefficient promises do not follow.

An independent route-3 screen used sparse degree-four Boolean SOS with a $\{\pm1\}$ coefficient secret, two samples, and a three-bit quotient. At $N=4,q=31,\sigma=1.5$, its bound matched the exact maximum-likelihood objective $22$ and the secret moment matrix had rank one. At $N=8,q=31$, the exact objective was $66$, while the bound was approximately zero and secret moment rank $37$. Coupling each adjacent pair of error coordinates in one clique still yielded approximately zero and rank $37$. This is a finite negative result for that **short-secret sparse relaxation**, not for full SOS or uniform-secret Ring-LWE.

Reproduction: split_crt_bias.py, joint_crt_bias.py, block_crt_bias.py, paired_crt_chi2.py, paired_crt_fft_attack.py, sparse_sos_ring_lwe.py, and check_quotient_sos.py. The FFT simulator is a finite-parameter recovery experiment, not evidence of polynomial behavior as $N$ grows.

