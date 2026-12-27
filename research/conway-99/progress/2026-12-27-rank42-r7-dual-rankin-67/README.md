# A dual six-dimensional section forces the whole high-transfer branch out

Zhang, Yongxian

**Conclusion.** On the selected determinant-49 rank-42, no-Fano, N333=412, (M,S)=(0,1), E=C212, u=35, one extra site and real defect rank seven face, the primitive native Gram determinant satisfies **D≥240,412,276**. In the final inertia (two positive, five negative, det L=−33,614), the integral transfer B can have neither rank six nor rank seven. Together with the [cubic exclusion](https://github.com/mxym/math/commit/1e7da1f6ea1810cf32b44363bed1195debe77959), its remaining possible ranks are **four and five**, not known realizable or both excluded. This is not a complete exclusion of E212, rank 42, or the Conway graph.

### Dual plane through a shortest primal vector

Let Λ be the integral primitive seven-dimensional native lattice with positive Gram determinant D, and let μ be its squared minimum. In this note **every lattice determinant is the determinant of a Gram matrix, the square of the covolume**. By [Sawatani, Watanabe and Okuda, *A note on the Hermite–Rankin constant*, Corollary 3.1, pp. 214–215](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.712.pdf#page=7), the exact rank-two Hermite–Rankin constant in dimension six is γ_(6,2)=3^(2/3): every rank-six lattice of Gram determinant E has a rank-two sublattice of Gram determinant ≤3^(2/3) E^(1/3). Taking its saturation does not increase the determinant. The authors explicitly define det as the square of the basis determinant. No conjectural dimension-seven Rankin constant is used.

Choose a shortest vector u of Λ, necessarily primitive. In **the dual lattice** form the primitive hyperplane Γ={y∈Λ*: (y,u)=0}. Its Gram determinant is E=μ/D (primitive hyperplane determinant formula, or complete u to a primitive basis and take complementary inverse minors). Take a primitive rank-two sublattice S of Γ with determinant ≤3^(2/3)(μ/D)^(1/3). Since Γ is primitive in Λ*, so is S. Its orthogonal integral kernel V in **the primal Λ** is a primitive rank-five section with
```
det V = D det S,         (det V)³ ≤ 9 μ D².
```
For the equality, extend an integral basis of S to one of Λ* and take the complementary principal minor in the dual basis. The section V is still on at most the same 36 graph sites.

### Two possibilities for the primal minimum

The [whole 36-site primitive section bound](https://github.com/mxym/math/commit/9b382455230627bd33ffb797745927639b919e5c) gives det V≥2,253,510 for all such five-sections, including those with zero graph rows. If μ=22 this already implies D≥240,412,276 by the display above and integer rounding.

Otherwise μ≥26 (the Gram is even and square 24 is absent). Suppose for contradiction D≤240,412,275. The exact ordinary Hermite constant γ₇⁷=64 then gives μ⁷≤64D<30⁷, so μ≤28. Every vector of V still has square ≥26. Reuse exactly the 36-site projected-shortest Gram enumeration from the preceding theorem with the new cap 2,442,144 and first diagonal at least 26. All numeric outer boxes were justified through 3,200,000 and the same 36-site shell tests apply. It gives **49 ternary prefixes, 12 quaternary prefixes, zero completed five-dimensional Grams**. This enumeration uses no LP or assumptions on the transfer spectrum. Therefore det V≥2,442,145, but 2,442,145³>9·28·240,412,275². In both minimum cases the claimed D floor follows.

### Both high transfer ranks

As in the [integer inertial theorem](https://github.com/mxym/math/commit/145161c3fbc2ec2180d053f87dad42553fbb465d), there are two large transfer roots (magnitude >7), with the other five small, squared sum σ. The determinant cap is
```
33614 D ≤ (49−σ/5)^5 ((457−σ)/2)^2.
```
For r=rank B, the product b_r of the nonzero absolute roots is at least 7^(r−2) det J for the primitive zero-kernel Gram J. If r=6, the one-dimensional even J has minimum ≥4, hence b₆≥4·7⁴. The two large roots have product at most 555/2 and the four nonzero small ones have product ≤(σ/4)². Evaluating at σ=47/2 makes the product strictly smaller than 4·7⁴, so σ>47/2. If r=7 instead, b₇≥7⁵ and the small product is ≤(σ/5)^(5/2); squaring the exact inequality at σ=25 shows σ>25. Plugging these lower cutoffs into the decreasing determinant cap contradicts the new floor in both cases. No spectral enumeration or assertion that equality on a small-root bound is attained is needed.

Run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py /path/to/9b38245/gram36.py` (Python and NumPy). The upstream file is the immutable public 36-site verifier from the linked commit; the current stage uses only its prefix enumerators.