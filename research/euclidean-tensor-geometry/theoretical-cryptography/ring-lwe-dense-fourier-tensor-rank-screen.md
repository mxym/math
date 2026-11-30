# A finite tensor-rank screen for an implicit dense Ring-LWE statistic

**Status, 2026-11-30.** This tests one concrete route around explicit short Ring-SIS search: evaluate the full Gaussian Fourier likelihood through a low-rank tensor representation. The experiments give no polynomial-time Ring-LWE algorithm and no asymptotic tensor-rank lower bound. The companion script is `dense_fourier_tensor_rank_probe.py`.

## 1. Exact statistic after eliminating the secret

Take two samples over \(R_q=\mathbb F_q[X]/(X^N+1)\), with one public multiplier normalized to one:

\[
b_1=as+e_1,\qquad b_2=s+e_2.
\]

The residual \(r=b_1-ab_2=e_1-ae_2\pmod q\) is independent of the secret. Let \(A_a\) be the integer negacyclic multiplication matrix, reduced modulo \(q\). If all error coefficients are independent centered discrete Gaussians modulo \(q\), with scalar characteristic \(\varphi_\sigma(t)=\mathbb E\exp(2\pi i t e/q)\), then

\[
\widehat P_a(w)=\prod_{j=1}^N
\varphi_\sigma(w_j)\,
\varphi_\sigma((A_a^T w)_j),
\qquad w\in\mathbb F_q^N. \tag{1}
\]

Thus the dense Fourier statistic is explicitly specified without listing its \(q^N\) frequencies. Its nonconstant squared Fourier mass is exactly \(\chi^2(P_a\Vert U)=\sum_{w\ne0}|\widehat P_a(w)|^2\). A low tensor-train bond rank for \(\widehat P_a-\mathbf1_{w=0}\), uniformly in \(N\) and at the needed accuracy, would give one possible polynomial-size representation of the signal. This is only a sufficient candidate representation; failure of this representation would not rule out other implicit evaluators.

The script evaluates (1) using a discrete Gaussian truncated at \(12\sigma\), where the omitted mass is negligible at the tested widths. An independent \((N,q)=(2,5)\) direct enumeration of \(e_1-ae_2\), followed by inverse finite Fourier transform, agrees entrywise within \(10^{-12}\). The script conditions the random public multiplier on being a unit in \(R_q\).

## 2. Full \(N=4\) and sampled \(N=8\) cuts

Reshape the nonconstant Fourier tensor into a matrix across the balanced coefficient cut \(w=(w_L,w_R)\). The reported numerical rank uses singular values larger than \(10^{-10}\) times the largest. The 1% Frobenius rank is the smallest number of singular components giving relative Frobenius error at most 1%. Both are numerical diagnostics, not certified exact ranks.

At \(N=4,q=17\), every one of the \(17^4\) frequencies is evaluated, producing a \(289\times289\) matrix. The same random unit \(a=(12,13,1,8)\) is used at both widths. The monomial \(a=X\) is a positive control: multiplication is a signed coordinate permutation, so (1) factors over the coordinates and the nonconstant tensor has matrix rank at most two.

| \(N,q,\sigma\) | Public multiplier | Full \(\chi^2\) | Numerical cut rank | 1% Frobenius rank |
|---|---|---:|---:|---:|
| \(4,17,1.5\) | random unit, seed 0 | 0.0178383 | 250 / 289 | 63 / 289 |
| \(4,17,1.5\) | \(X\) | 25.1187 | 2 / 289 | 2 / 289 |
| \(4,17,3\) | same random unit | \(4.43672\cdot10^{-12}\) | 81 / 289 | 25 / 289 |
| \(4,17,3\) | \(X\) | 0.881402 | 2 / 289 | 2 / 289 |

The random-instance TV upper bounds from Cauchy–Schwarz are about 0.06678 at \(\sigma=1.5\) and \(1.053\cdot10^{-6}\) at \(\sigma=3\). The fall in approximate rank at higher noise coincides with a large loss of distinguishing signal on this instance.

At \(N=8,q=17,\sigma=1.5\), full enumeration would have \(17^8\) frequencies. Instead, select 200 coefficient-half vectors from \([-2,2]^4\) on each side and evaluate their \(200\times200\) submatrix. This submatrix can lower-bound an **exact** balanced-cut rank only if its own rank is certified; here ranks are numerical. The sampled Frobenius ranks are local to this selected submatrix and are not estimates of the full tensor's approximation rank.

| Random-unit seed | Numerical rank / 200 | 1% sampled Frobenius rank / 200 | Monomial-control rank / 200 |
|---:|---:|---:|---:|
| 0 | 200 | 42 | 2 |
| 1 | 190 | 61 | 2 |
| 2 | 200 | 94 | 2 |
| 3 | 200 | 87 | 2 |

For seed 0 at \(\sigma=3\), the sampled random-unit rank drops to 49, with 1% sampled Frobenius rank 6. No full \(\chi^2\) was computed at \(N=8\), so the usefulness of that compression for distinguishing is unknown.

## 3. What this does and does not test

The exact monomial factorization confirms that a low-rank implicit evaluator exists for a special public multiplier. The random-unit submatrices do not show the same strong factorization. These finite ranks do not prove exponential growth, and a polynomial-time evaluator need not have low rank across this particular cut. A viable algorithmic proposal must specify a polynomial-size representation, a polynomial-time way to construct it for random \(a\), and a signal approximation error below the inverse-polynomial distinguishing gap. Merely obtaining low rank after the signal has become negligible does not meet that requirement.

Reproduction under WSL Python with NumPy and SymPy:

```sh
python3 dense_fourier_tensor_rank_probe.py --N 4 --q 17 --sigma 1.5 --seed 0
python3 dense_fourier_tensor_rank_probe.py --N 4 --q 17 --sigma 3 --seed 0
python3 dense_fourier_tensor_rank_probe.py --N 8 --q 17 --sigma 1.5 --seed 0 --sampled-side 200
python3 dense_fourier_tensor_rank_probe.py --N 8 --q 17 --sigma 1.5 --seed 1 --sampled-side 200
python3 dense_fourier_tensor_rank_probe.py --N 8 --q 17 --sigma 1.5 --seed 2 --sampled-side 200
python3 dense_fourier_tensor_rank_probe.py --N 8 --q 17 --sigma 1.5 --seed 3 --sampled-side 200
```
