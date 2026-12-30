# The joint 236/339 price rules out exactly 26 original-native Hoffman sets on kw

Zhang, Yongxian

At 7-rank 38 on exactly the four genuine markers 018, 024, 026 and 230, the original-native Hoffman-22 count satisfies **18≤J≤25**. The full J=26 layer is impossible; neither the support nor the whole mixed entrance is thereby excluded.

Let A join two native sets when their intersection has size one; otherwise it has size eight. For n=J=26 let q be the number of intersection-eight pairs, p=325−q, I the number of three-label subsets containing exactly one A-edge, and τ the number of triangles. With Z=C236−693−17S and L=C339−231−22J−S−E (S genuine native 123s, E those with a small-shore edge), the [one-edge charge-two receipt](https://github.com/mxym/math/commit/8e7b24914753e22ad53237ea36cf0a4386076c88) gives I≤Z+36. In the [triangle/pencil charge-three receipt](https://github.com/mxym/math/commit/76efad7d86d7a7e7649adc2c948662d47d03ee5d), X counts nonconcurrent triangles and r complete singleton pencils. One has X≤L+4, τ=X+4r and (n−20)r≤3X. Since n=26, **τ≤3X**. In particular I+2τ≤Z+6L+60. The 36 and 4 are independently safe excess bounds from disjoint binary six-words; no assumption of distinct fields across these two charges is needed.

Station multiplicities sum to 572. By integer convexity their total of second binomials is at least 99·10+55·5=1265, while it equals 325+7q. Thus q≥150. The [hereditary 24-set bound](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) and [kw true-018 span lower bound](https://github.com/mxym/math/commit/bf2fa124241d510fa548ae0a2a7ec833f2056ab5) give two possible native real dimensions D=16,17. The true 018 span is orthogonal to the native span in dimension 44 (no genuine 226). In the same original 221-coordinate system as the preceding 236 receipt we obtain the following *single* dual price in each case, not a sum of separately optimized source bounds:

| actual assumption | certified consequence | nonzero terms |
|---|---:|---:|
| q≥250; true-018 dimension ≤28 | J≤25 |171|
| q≥150; J=26; true-018 dimension ≤27 (D=17) | Z≤374 |165|
| q≥150; J=26; true-018 dimension ≤28 (D=16) | Z+6L≤719 |155|

The first price does not impose the equality J=26; the assumption supplies enough distinct unused genuine axes to apply the reserved-axis rows. All three use only quantities already defined in the two linked receipts. No independent no-H or no-026 conditional row is imported.

For clarity the opposite bounds are checked as follows. Let μ=2p/n, let ρ be the largest eigenvalue of A, and take m=n−1−D exact copies of eigenvalue two from the centered label Gram. After discarding these and ρ there are D remaining real eigenvalues with s₁=−ρ−2m and s₂=2p−ρ²−4m. We have μ≤ρ≤2+4n/9. For each of the 100 integer q from 150 through 249, exhaust the intervals of width 1/400 containing ρ. As in the preceding one-edge proof, interval arithmetic with an upward-rounded integer square root bounds the entire spectrum below by ℓ, and the upper endpoint b bounds it above. Apply Σ(λ−c)²(λ−ℓ)≥0 to the D residual eigenvalues to bound 6τ below; the additional trivial bound 6τ≥0 is retained. The all-ones test of (A−ℓI)(bI−A) bounds the squared-degree sum above by 2p(b+ℓ)−nbℓ. Then
~~~
I+kτ = np − sum_i degree(i)² + (3+k)τ .
~~~
Neither the interval bounds nor the trace and site counts require A to be regular. All endpoints and all price coefficients in the checker are rational.

* D=17, k=0: **I≥445**, from 107,162 intervals not ruled out by Cauchy, whereas I≤374+36=410.
* D=16, k=2: **I+2τ≥786**, from 93,948 intervals, whereas I+2τ≤719+60=779.

Run `python3 -IBu verify.py` in the published layout (or pass the same dependencies as the earlier 236 verifier). This replays all 491 original price terms and the full spectral coverage with the standard library.
