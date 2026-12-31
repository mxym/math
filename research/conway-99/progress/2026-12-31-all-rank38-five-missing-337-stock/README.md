# Five missing families force at least 2,145 genuine 337 fields

Zhang, Yongxian

**Theorem.** Assume station 7-rank 38. If ordinary 016 and genuine 024,127,226,228 are absent, then the original inventory satisfies **G337 ≥ 2145**. There is no assumption on 018 or 026 (either or both may be absent); 020,121,125,230 are freely allowed. In particular this is not a statement conditioned on G337 already being positive. No new elimination among supports already known to require a positive 337 is implied simply by counting them again.

Let J be the number of original-native Hoffman 22-sets. Their centered directions are all perpendicular to every genuine 018, by absence of genuine 226; see the [genuine 226 / native 018 incidence theorem](https://github.com/mxym/math/commit/41fed9119d68a6cb2a8567e3aff821b2f4c925db). A certified lower bound d on their real span lets us use the signed 018 sphere kernels in dimension 44−d. If there are no 018 fields those sums are simply zero. Below order fourteen we use the [hereditary rank n−1 bound](https://github.com/mxym/math/commit/eefb562950a688bd37224c041e77a0679755c84f). At 14,15,16 we use [14→12](https://github.com/mxym/math/commit/15281181607e668a6744daea8d9070bd4a337573), [15→13](https://github.com/mxym/math/commit/ad10590e50e9b53e8696fe55cbf334ec798cee7d), [16→14](https://github.com/mxym/math/commit/e5a80ec267c595d87740d44156bc09d0ebc2e1d5), and thereafter the [unconditional selected-label ladder](../2026-12-31-native-global-small-span/).

**Fano input.** Different Fano lines cannot be orthogonal. Products one and two in absolute value require actual 024 fields, so that all mutual products here have absolute value four. The elementary six-line upper bound in this particular palette also follows as follows. In an unbalanced signed triangle orient its three fields to mutual product −4. Their sum has cost 18. Its product with any fourth Fano is ±12 or ±4, giving a neutral cost 8 or 24 in one orientation. Cost 8 cannot occur; cost 24 must be unit (a double shifts to charge-one cost at most 19) and is excluded. Thus for a family of size at least four every triangle is balanced, and we can switch to all +4. Seven such lines give the real Gram 10I+4J, invertible modulo seven, impossible in the six-dimensional station residue space. This proves F≤6 without relying on the physical all-palette monochromatic clique computation. For J≥16 the [three-Fano theorem](https://github.com/mxym/math/commit/14c5dad2f56432f64409267f8350bdfc780985b6) gives F≤2. No assumption about ordinary 016 is being used to infer absence of Fano product four.

Each of the twelve files is a signed identity on all 221 original coordinates, with nonnegative multipliers for all inequality rows. During discovery a price may have been sampled at an integer j unrelated to some of the J subsequently certified by it. This is not extrapolation of a numerical solution. In the identity itself read the two coefficients on J−lo and hi−J, and write their contributions **exactly** as an affine function, without assuming either expression to be nonnegative. Only the other inequalities are used with signs. As a result the guaranteed lower bound is the certificate constant plus this affine function throughout the range where the sphere dimension and Fano cap hold. The final price does not use an upper bound on J.

| J | d used | lower bound for G337 throughout the range |
|---|---:|---:|
|0–6|0|2507|
|7|5|2807|
|8–9|7|2695|
|10–11|9|2568|
|12–13|11|2364|
|14|12|2247|
|15|13|2165|
|16|14|2145|
|17|15|2475|
|18–19|16|2242|
|20–21|17|2660|
|22 and above|18|3911|

The verifier rebuilds the unrestricted branch of the [published source](../2026-12-31-mixed-seven-cgkuv-projectors/), including the signed finite-residue/harmonic Gram rows from the original 018 moment and three-stock data. It verifies every multiplier and all 221 coordinates, and checks that no absence-of-337, 018/026 positivity, zero-337 complement, or active-marker row has been used. The 026 pair count reconstructed when used is the actual signed-unit owner count by the [angle-five theorem](https://github.com/mxym/math/commit/57fc6cf06ec17515ad3cf1c3b2c071cc56e03244). Run `python3 -IB verify.py` in a complete checkout. Alternatively pass in order: the mixed-seven-cgkuv-projectors source.py, atlas ZIP, base-price verifier, original-stock verifier, mixed upper-envelope verifier, station archive, and complete-337 flag generator. The unrestricted path does not take its inequalities from the no-337 upper envelope. The replay is standard-library only, checking 1,938 nonzero terms.
