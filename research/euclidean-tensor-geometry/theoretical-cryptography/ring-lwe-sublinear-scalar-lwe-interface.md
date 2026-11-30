# A search-preserving reduction from split Ring-LWE to sublinear-dimensional scalar torus-LWE

**Status, 2026-11-30.** Combine the [lossless normal-form filter](ring-lwe-lossless-subfactor-normal-form.md) with one coefficient of each reduced ring sample and a small amount of public Gaussian smoothing. For split-prime, power-of-two Ring-LWE with coefficient discrete-Gaussian width \(\sqrt{\log N}\ll\sigma\le(\log N)^A\), this gives a polynomial-time **search reduction** to ordinary scalar torus-LWE in dimension \(r=\Theta(N\log\log N/\log N)\), at the same modulus \(q=\operatorname{poly}(N)\) and with continuous Gaussian error width \(w/q=O(1/\sqrt{\log N\log\log N})\). The reduction preserves recovery of the entire original secret, not just its CRT projection. It does **not** provide a polynomial-time solver for the scalar LWE target.

## 1. An exactly uniform scalar public row

Use \(N=hr\), the split prime \(q\), \(\eta^h=-1\), and the publicly computed usable filter \(g_k\equiv c\eta^k\pmod q\) of the companion notes. First put the original uniform-secret Ring-LWE samples into short-secret normal form using a unit first multiplier. Later rows become

\[
\widetilde b_i=\widetilde a_i e_0+e_i\pmod q,
\qquad \widetilde a_i\leftarrow R_q\text{ uniformly and independently}. \tag{1}
\]

Project to \(Q_\eta=\mathbb F_q[X]/(X^r-\eta)\): write \(a_i'=\pi_\eta(\widetilde a_i)\), \(s'=T_g(e_0)\), and \(b_i'=T_g(\widetilde b_i)=a_i's'+e_i'\). Retain only coefficient zero. If \(a_i'=\sum_{j<r}a'_{ij}X^j\), define

\[
A_i=(a'_{i0},\,\eta a'_{i,r-1},\,\eta a'_{i,r-2},\ldots,\eta a'_{i1})\in\mathbb F_q^r.
\]

Constacyclic multiplication gives the **exact scalar equation**

\[
B_i:=[b_i']_0=\langle A_i,s'\rangle+Z_i\pmod q,
\qquad Z_i=\sum_{k<h}g_k e_{i,kr}. \tag{2}
\]

The quotient map is surjective, so the coefficients of \(a_i'\) are independent uniform field elements. The map \(a_i'\mapsto A_i\) is a permutation with nonzero scale factors; hence the \(A_i\) are **independent uniform vectors in \(\mathbb F_q^r\)**. The \(Z_i\) are independent across rows and independent of the public vectors and short secret.

Choose a private uniform mask \(u\in\mathbb F_q^r\), add \(\langle A_i,u\rangle\) to each label, and retain \(u\) for the final decoding. The resulting secret \(s''=s'+u\) is uniform in \(\mathbb F_q^r\), independent of all \(A_i,Z_i\). Thus (2), after masking, already has the ordinary scalar-LWE public/secret interface. Its error \(Z_i\) is an integer-Gaussian convolution, so a distributional step remains.

## 2. A one-dimensional Gaussian smoothing lemma

Let \(X\) have the integer discrete-Gaussian law \(\Pr(X=k)=e^{-k^2/(2\sigma^2)}/Z_\sigma\), let \(H\sim\mathcal N(0,\tau^2)\) be independent, and set \(w_0^2=\sigma^2+\tau^2\) and \(v^2=\sigma^2\tau^2/(\sigma^2+\tau^2)\). Completing the square and applying Poisson summation give the **pointwise density ratio**

\[
\frac{f_{X+H}(y)}{\varphi_{w_0}(y)}
=\frac{\Theta_v\!\left(\frac{\sigma^2 y}{\sigma^2+\tau^2}\right)}{\Theta_\sigma(0)},
\quad
\Theta_t(z)=\sum_{\ell\in\mathbb Z}e^{-2\pi^2t^2\ell^2}e^{2\pi i\ell z}. \tag{3}
\]

Here \(\varphi_{w_0}\) is the centered real-Gaussian density of standard deviation \(w_0\). Since \(\sigma\ge v\), the numerator and denominator in (3) each differ from 1 by at most \(2\sum_{\ell\ge1}e^{-2\pi^2v^2\ell^2}\), and the denominator is at least 1. Integrating the resulting relative-density bound yields

\[
\operatorname{TV}\bigl(\mathcal L(X+H),\mathcal N(0,w_0^2)\bigr)
\le\frac{2e^{-2\pi^2v^2}}{1-e^{-2\pi^2v^2}}. \tag{4}
\]

This is a direct smoothing statement for the actual discrete coefficient Gaussian; it does not assert that \(X\) itself is continuous Gaussian.

Now publicly add \(G_i\sim\mathcal N(0,\tau^2\|g\|_2^2)\) to each scalar label \(B_i\) before reducing modulo \(q\). The law of \(Z_i+G_i\) equals the law of \(\sum_k g_k(X_{ik}+H_{ik})\), where all \(H_{ik}\) are independent \(\mathcal N(0,\tau^2)\). By (4), tensorization over the \(h\) terms, and data processing under the linear sum and modular reduction, each new error is within \(h\varepsilon_{\sigma,\tau}\) total variation of a wrapped continuous Gaussian with exact variance

\[
w^2=(\sigma^2+\tau^2)\|g\|_2^2. \tag{5}
\]

For \(m\) independent scalar rows, the whole transcript is within \(mh\varepsilon_{\sigma,\tau}\) of ordinary scalar torus-LWE. Choose, for example, \(\tau^2=\sqrt{\sigma^2\log N}\). Because \(\sigma^2/\log N\to\infty\), this gives \(\tau^2=\omega(\log N)\) and \(\tau^2=o(\sigma^2)\). Hence \(v^2=(1-o(1))\tau^2=\omega(\log N)\), so (4) makes the batch distance **negligible against every fixed polynomial row count**, while \(\tau/\sigma=o(1)\). A fixed choice \(\tau^2=K\log N\) would give only a chosen inverse-polynomial error bound, not cryptographic negligibility. The filter norm bound from the previous note gives

\[
\frac wq
\le\sqrt{\sigma^2+\tau^2}\,\sqrt h\left(q^{-1/h}+q^{-1}\right)
=O\!\left(\frac1{\sqrt{\log N\log\log N}}\right). \tag{6}
\]

All added noise widths are public and independent of the secret. Polynomial-precision sampling of the continuous Gaussian can make numerical approximation error negligible as well.

## 3. Search closure and exact scope

Give the masked, smoothed pairs \((A_i,B_i+\langle A_i,u\rangle+G_i\bmod q)\) to a hypothetical polynomial-time **search** algorithm for uniform-secret scalar torus-LWE with parameters \((r,q,w)\). If it returns \(s''\), subtract the known mask to obtain \(s'\). The [injective typical-error decoder](ring-lwe-lossless-subfactor-normal-form.md) recovers the first original error \(e_0\) from \(s'\) in polynomial time, except with a negligible Gaussian-tail probability. Finally recover the original secret as \(s=a_0^{-1}(b_0-e_0)\pmod q\).

The initial unit multiplier exists after an expected constant number of samples because \((1-1/q)^N>1/2\). The exact-SVP filter lives in dimension \(h=\Theta(\log N/\log\log N)\), so its construction, the inverse lookup table, the scalar-row conversion, and the noise sampling are polynomial time. A polynomial scalar-LWE solver with inverse-polynomial success would therefore give a polynomial solver for this split-prime Ring-LWE subclass, with only negligible statistical loss. The full objective remains open because such a scalar-LWE solver is not known here. This theorem covers the stated coefficient-Gaussian, polylogarithmic-width regime and the **continuous torus-LWE** target; it does not silently identify that target with a discrete-error LWE specification or all Ring-LWE moduli.

## 4. Finite interface check

The updated `verify_lossless_subfactor_normal_form.py` checks the scalar-row identity in (2) and the uniform-secret masking identity on forty random bounded-error toy instances, in addition to the exact short-error inversion. A separate direct numerical evaluation at \((\sigma,\tau)=(1,1/2)\) found a maximum density-ratio deviation \(0.03860\) on a dense grid, below the pointwise bound \(0.07871\) from the proof of (4). The finite checks are diagnostics; equations (3)--(6) give the all-parameter distributional statement.
