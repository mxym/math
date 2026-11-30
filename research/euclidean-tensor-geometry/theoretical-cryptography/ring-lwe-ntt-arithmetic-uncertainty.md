# An elementary arithmetic uncertainty bound for growing NTT projections

**Status, 2026-11-30.** This establishes an exact Euclidean lower bound for an integer lift whose split cyclotomic NTT has sparse support, then uses it to bound the Fourier bias and total variation of *growing-size* NTT error projections. It advances the search for a polynomial-time Ring-LWE algorithm by identifying how many NTT coordinates a correlation method must join before the standard coefficient-Gaussian error can leave a detectable signal. It is not a Ring-LWE solver or a general computational lower bound.

The earlier [constant-support mixing theorem](ring-lwe-crt-constant-support-mixing.md) gives a much stronger exponent for any **fixed** number of slots, using an incomplete exponential-sum theorem. The result here is elementary and allows the number of observed slots to grow with \(N\), under a width-dependent condition.

## 1. Exact arithmetic uncertainty theorem

Let \(N\ge2\) be a power of two, \(q\) a prime with \(q\equiv1\pmod{2N}\), and \(R_q=\mathbb F_q[X]/(X^N+1)\). For a nonzero integer coefficient vector \(v=(v_0,\ldots,v_{N-1})\), put \(f_v(X)=\sum_{k<N}v_kX^k\). Assume that the vector \((f_v(\rho))_{\rho^N=-1}\in\mathbb F_q^N\) has exactly \(r\ge1\) nonzero coordinates. Then

\[
\boxed{\ \|v\|_2\ge q^{1-r/N}.\ } \tag{1}
\]

The claim is meaningful for any integer lift; choosing centered representatives only minimizes the left side among lifts of a fixed residue vector.

**Proof.** Let \(M_v\) be the integer negacyclic multiplication matrix of \(f_v\). In the split CRT, its rank modulo \(q\) is exactly \(r\). The Smith normal form of an integer matrix then implies

\[
q^{N-r}\mid\det M_v. \tag{2}
\]

The determinant is nonzero: \(X^N+1=\Phi_{2N}(X)\) is irreducible over \(\mathbb Q\), and the nonzero polynomial \(f_v\) has degree less than \(N\). Every column of \(M_v\) is a signed cyclic shift of \(v\), so Hadamard's determinant inequality gives \(|\det M_v|\le\|v\|_2^N\). Combining this with (2) proves (1). \(\square\)

The bound is sharp at \(r=N/2\). Since a split prime is \(1\pmod4\), write \(q=c^2+d^2\). Then \(f=c+dX^{N/2}\) has coefficient norm \(\sqrt q\). At the CRT roots, \(X^{N/2}\) takes the two square-root values of \(-1\), and \(f\) vanishes at exactly half of them. Thus its support is \(N/2\) and (1) holds with equality. For example, \(N=4,q=17,f=4+X^2\).

This equality case is also an **explicit high-bias joint character**. Let \(t_\rho=N^{-1}f(\rho^{-1})\in\mathbb F_q\); its support \(S\) has size \(N/2\), and Fourier orthogonality gives \(\sum_{\rho\in S}t_\rho\rho^k=f_k\pmod q\). For one Ring-LWE row \(b_{\rm sam}=a_{\rm sam}s+e\), the scalar projection

\[
Y=\sum_{\rho\in S}t_\rho b_{\rm sam}(\rho)
=\sum_{\rho\in S}(t_\rho a_{\rm sam}(\rho))s(\rho)
  +c e_0+d e_{N/2}\pmod q \tag{3}
\]

is an ordinary scalar-LWE row of dimension \(N/2\): the public coordinates \(t_\rho a_{\rm sam}(\rho)\) are independent uniform field elements. Its error variance is \(q\) times the input coefficient variance; the error is a convolution of two scaled discrete Gaussians, not exactly a discrete Gaussian. Its first character has exact bias \(\psi_\sigma(c/q)\psi_\sigma(d/q)\). In the target-width regime \(\sigma^2=\omega(\log N)\), if also \(\sigma^2=o(q)\), its log bias is \(-\pi\sigma^2/q+o(\sigma^2/q)\), so the bias tends to 1. This is a constructive rank-halving **interface**. A polynomial-time algorithm for the resulting dimension-\(N/2\) LWE instance is still needed to turn it into Ring-LWE recovery.

The complementary choice \(f_-=c-dX^{N/2}\) has the opposite half of the CRT roots as its frequency support. Fourier inversion shows that the two scalar observations are simply

\[
Y_+=c\,b_{{\rm sam},0}+d\,b_{{\rm sam},N/2},\qquad
Y_-=c\,b_{{\rm sam},0}-d\,b_{{\rm sam},N/2}. \tag{3a}
\]

Their \(2\times2\) coefficient matrix has determinant \(-2cd\not\equiv0\pmod q\). Together, they are an invertible change of basis of the original two response coefficients. More specifically, \(\lambda Y_++\mu Y_-\) has error \(c(\lambda+\mu)e_0+d(\lambda-\mu)e_{N/2}\). If both \(\lambda\) and \(\mu\) are nonzero, the secret term has support on **all \(N\)** CRT slots because the two supports are disjoint. Setting \(\lambda=\pm\mu\) cancels one error term but retains all \(N\) secret slots; keeping only one view retains \(N/2\) slots and the \(q\)-fold error-variance increase. Hence combining these complementary scalar views alone does not close the polynomial-time recovery step.

## 2. Applying the bound to a joint error character

Let the error polynomial \(e=\sum_{k<N}e_kX^k\) have independent coefficient discrete Gaussians with mass proportional to \(\exp(-\pi z^2/\sigma^2)\). Choose a set \(S\) of CRT roots and a nonzero frequency vector \(t=(t_\rho)_{\rho\in S}\), with \(r=|\operatorname{supp}t|\). Its joint character has bias

\[
\Phi(t)=\mathbb E\exp\!\left(\frac{2\pi i}{q}\sum_{\rho\in S}t_\rho e(\rho)\right)
=\prod_{k<N}\psi_\sigma(V_k/q),\qquad
V_k=\sum_{\rho\in S}t_\rho\rho^k\pmod q, \tag{4}
\]

where \(\psi_\sigma(x)=\sum_{z\in\mathbb Z}e^{-\pi\sigma^2(z-x)^2}/\sum_{z\in\mathbb Z}e^{-\pi\sigma^2z^2}\). Represent each \(V_k\) by its centered integer lift \(v_k\). For every CRT root \(\eta=\rho^{-1}\), orthogonality gives \(f_v(\eta)=Nt_\rho\) if \(\rho\in\operatorname{supp}t\), and zero otherwise. Thus \(f_v\) has exactly \(r\) nonzero CRT values and (1) yields

\[
\sum_{k<N}\|V_k/q\|^2=\frac{\|v\|_2^2}{q^2}
\ge q^{-2r/N}. \tag{5}
\]

For completeness, a direct theta-series estimate gives the following uniform bound when \(\sigma\ge3\). Put \(d=\|x\|\in[0,1/2]\). If \(d\le1/4\), then

\[
\psi_\sigma(x)\le e^{-\pi\sigma^2d^2}
\bigl(1+3e^{-\pi\sigma^2/2}\bigr). \tag{6}
\]

Indeed, after factoring out the nearest Gaussian term, the remaining integer terms are bounded by \(2\sum_{j\ge1}e^{-\pi\sigma^2j/2}\le3e^{-\pi\sigma^2/2}\). If \(d\ge1/4\), bounding the two tails by geometric series gives \(\psi_\sigma(x)\le e^{-\pi\sigma^2/32}\) for \(\sigma\ge3\). In the latter case all other factors in (4) are at most 1. In the former case use (5), multiply (6), and apply \(\log(1+u)\le u\). Both cases imply the **finite-parameter bound**

\[
\boxed{\ |Φ(t)|\le
\min\!\left\{1,\exp\!\left[-\frac{\pi\sigma^2}{32}
q^{-2r/N}+3N e^{-\pi\sigma^2/2}\right]\right\}.\ } \tag{7}
\]

## 3. Uniformity for a growing number of NTT slots

Let \(S\) contain \(R\) CRT slots and let \(P_S\) be the law of \((e(\rho))_{\rho\in S}\). Since (7) is uniform over all nonzero frequencies supported in \(S\), finite Fourier Parseval gives

\[
\operatorname{TV}(P_S,U_{\mathbb F_q^R})
\le\frac12 q^{R/2}
\exp\!\left[-\frac{\pi\sigma^2}{32}q^{-2R/N}
               +3N e^{-\pi\sigma^2/2}\right]. \tag{8}
\]

This holds for every set \(S\) of that size; no multiplicative-subgroup exponential-sum theorem is used.

In particular, suppose \(q\le N^C\), \(\sigma^2=\omega(\log N)\), and for a fixed \(A>0\) the growing slot count satisfies

\[
R\le A\frac{N}{\log q},\qquad R\log q=o(\sigma^2). \tag{9}
\]

Then \(q^{-2R/N}\ge e^{-2A}\), \(Ne^{-\pi\sigma^2/2}=o(1)\), and (8) is negligible in \(N\). The target width \(\sigma=\omega(\sqrt{\log N})\) always permits some \(R=R(N)\to\infty\) satisfying (9), because \(\sigma^2/\log q\to\infty\). Thus **a growing number of NTT slots per row can still be statistically uniform**. If a polynomial-sample algorithm chooses at most such an \(S\) independently of that row's error, the same bound times the row count applies to its entire observed transcript. This conclusion does not cover combining multiple views of one row whose union exceeds \(R\), or using dense functions of all \(N\) slots.

Equation (7) also says that every *individual* joint Fourier character on at most \(A N/\log q\) slots has superpolynomially small population bias at the target width, even though (8) only proves full-projection uniformity for the smaller range (9). Finding a polynomial-time solver therefore requires a dense global statistic, a growing-support feature beyond these bounds, or a different input transformation. It does not follow that such methods are impossible.

### Short-secret normal form does not supply a local CRT prior

The standard [Ring-LWE normal-form transformation](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) makes the secret coefficientwise short but does not change the conclusion for a small CRT view. Assume the original secret \(s\) is uniform, and use a first sample \((a_0,b_0=a_0s+e_0)\) with \(a_0\) a unit; in the split ring this has probability \((1-1/q)^N\). For every later row set \(\widetilde a_i=-a_i a_0^{-1}\) and \(\widetilde b_i=b_i-a_i a_0^{-1}b_0\). Then exactly

\[
\widetilde b_i=\widetilde a_i e_0+e_i\pmod q.
\]

Conditional on the first public row and response, \(e_0\) retains its product-Gaussian prior because \(a_0s\) is uniform and independent of \(e_0\); the later \(\widetilde a_i\) are fresh uniform public rows. Hence the new secret has exactly the same coefficient law as an error polynomial. Bound (8) applies directly to its prior on any \(R\)-slot CRT view satisfying (9): that view is statistically close to uniform even though the **full** short secret is highly structured. A solver can still exploit the full prior or data-dependent posterior; the normal-form step alone provides no low-order CRT initialization.

The companion [short-subfactor filter construction](ring-lwe-short-subfactor-filter.md) explicitly reaches a larger, sublinear CRT support with polynomial-time preprocessing and maps samples to a lower-degree twisted quotient. Its error remains narrower than the modulus for a polylogarithmic-width subclass, but the quotient still has growing dimension and needs a recovery algorithm.

## 4. Exhaustive finite verification

Run `python verify_ntt_arithmetic_uncertainty.py`. The script builds all indicated sparse CRT frequency vectors, converts them to centered integer coefficient lifts, checks (1) without floating point, and independently checks determinant divisibility and Hadamard's bound on representative vectors. It also checks the Gaussian character bound (7) for all 83,520 nonzero frequency vectors at \(N=4,q=17,\sigma=3\), and checks the rank-halving identity (3) and complementary identity (3a) at \((N,q,c,d)=(4,17,4,1)\) and \((8,97,9,4)\).

| \(N,q\) | NTT support \(r\) | vectors checked | least observed \(\|v\|_2^2\) | lower bound from (1) |
|---|---:|---:|---:|---:|
| \(4,17\) | 1 | 64 | 85 | \(17^{3/2}\approx70.1\) |
| \(4,17\) | 2 | 1,536 | 17 | 17 |
| \(4,17\) | 3 | 16,384 | 5 | \(\sqrt{17}\approx4.12\) |
| \(4,17\) | 4 | 65,536 | 1 | 1 |
| \(8,97\) | 1 | 768 | 3,977 | \(97^{7/4}\approx3,000\) |
| \(8,97\) | 2 | 258,048 | 1,261 | \(97^{3/2}\approx955\) |

These finite checks are sanity tests. The determinant argument proves the theorem for all stated \(N,q\).
