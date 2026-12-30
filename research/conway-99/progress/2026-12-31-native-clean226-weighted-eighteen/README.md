# Nineteen native dimensions and a genuine-226 inventory from the weighted 018 frame

Zhang, Yongxian

For a hypothetical rank-38 Conway graph with **no genuine 020, 125, 127 or 230**, there are **at least 312 genuine 226s**, **at least 25 original-native Hoffman 22-sets**, and **their centered real span has dimension at least 19**. No absence of 018, 026 or 337 is assumed. This is not an exclusion of the whole face.

Use the [preceding unrestricted four-absence result](https://github.com/mxym/math/commit/48f0f8b17429a1d528803024698d516e833863f8): J≥22; G≤1244 for the positive-charge 226 count; 2725≤N≤3347 for the unoriented 018 count; S₀≤15, hence no empty native octad and each 22 native sets span at least 18 centered dimensions. Nonzero contacts (native 22-set, 018 axis) have total multiplicity at most 2G. The 028 pair refund is Q≤G/2. All these facts use physical fields. We may use F≤2 when J≥22 and F≤1 when J≥23 as in the preceding paper.

**A variable exceptional-mass price.** Select an 18-dimensional subspace V spanned by actual centered native sets. Let T be the sum of normalized 018 rank-one projectors, and τ the trace of T in V. If at most cG axes are nonorthogonal then τ≤cG (an axis contributes at most one). For d=26 and s=18 the blockwise second-moment bound is
```
(d−1)M ≥ −2Nτ +(44/s)τ²,
M=[d tr(T²)−N²]/(d−1).
```
For a selected rational t≥0 with z=(44/s)t≤L=2725, use τ²≥2tτ−t² and N−z≥0. With H=3347, K=1244, either one of the following is a valid corrective term to add to (d−1)M:
```
2c(H−z)G + zt,
2c(L−z)G + 2cK(N−L) + zt.
```
The upper envelopes use NG≤HG and NG≤LG+K(N−L); no substitution treating the unknown G as a constant is needed. The verifier also allows the preceding paper's constant-k correction when 44k≤Ls.

**Choosing a low-cost basis.** From j available native sets, give each the number w_i of actual 018 axes contacting it. Sort by cost and greedily take independent vectors until eighteen are selected. The prefix of length i has rank at least
```
ρ(i)=max(0, i if i≤5 else 0, min(12,i−1), min(15,i−3), min(18,i−4)).
```
For ≤5 the centered Gram scaled by nine has diagonal 154 and off-diagonal −35 or 28; it is strictly diagonally dominant. The [selected-thirteen bound](https://github.com/mxym/math/commit/eefb562950a688bd37224c041e77a0679755c84f) gives the next term. The [selected-eighteen theorem](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) and selected-22 rank bound give the last two by deleting columns, or by adding more sets once the threshold is reached. For j=24 and 25 direct rational arithmetic for 0≤i≤j gives 18−ρ(i)≤(18/j)(j−i). For a threshold u≥0 let i count the w_i≤u; at most 18−ρ(i) chosen costs exceed the threshold, because the chosen prefix is independent and attains the smaller of eighteen and the actual prefix rank. Integrate these integer step functions over u: the selected cost is at most (18/j)Σw_i≤(36/j)G. Every axis that sees the resulting subspace is counted in that cost. The argument does not presume a symmetry of the native sets or a lower bound for a smallest Gram eigenvalue.

**Five exact prices.** (1) Take any eighteen independent directions from 22 sets and use c=2; obtain J≥24. (2) Apply the greedy selection to 24 sets with c=3/2; obtain J≥25. (3) At j=25 use c=36/25; obtain G≥312. (4) Suppose now the *whole* native span has dimension exactly 18. A nonorthogonal 018 is perpendicular to at most 21 native sets: any 22 would already span the whole space. Consequently for a known J≥j≥22 one may take c=2/(j−21). The intentionally weaker floor j=23 gives J≥26. (5) At j=26 take c=2/5; a strictly positive rational contradiction excludes that dimension. The rank is ≥19. When the dimension exceeds 18 the price in (4)–(5) is **not** asserted.

Run `python3 -IBu verify.py` in a full checkout, or give it the same six source files as in the [preceding replay](https://github.com/mxym/math/commit/48f0f8b17429a1d528803024698d516e833863f8). All five sets of rational multipliers (129, 144, 126, 128, 178) are checked in the full original 221 coordinates; no optimization package is used.
