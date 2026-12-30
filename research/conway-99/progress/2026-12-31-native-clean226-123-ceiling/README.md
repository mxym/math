# No high native-123 stock on the clean-226 face

Zhang, Yongxian

At station rank 38 suppose the four genuine families **020, 125, 127 and 230** are absent. Do not assume anything about the presence of 018, 026, 226 or 337. Write J for the number of native Hoffman 22-sets, S₀=C123−99 for the number of original-native 123 fields apart from the literal stations, G for the number of genuine positive-charge 226 fields, and N for the number of unoriented genuine 018 axes. Then
```
S₀ ≤ 15,   J ≥ 22,   G ≤ 1244,   2725 ≤ N ≤ 3347.
```
There are no empty native binary octads; the centered span of *every* 22 native sets has dimension at least eighteen. This imposes necessary conditions; it does not eliminate the whole marker face.

**Physical counts valid here.** The missing genuine 127 already excludes all ordinary 016 axes by the [all-rank injection](../../unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127). Further, *every* genuine 226 has nonadjacent positive pair, no common negative neighbor and exactly one negative-negative mate at each hub. This is the unrestricted [positive-pair theorem](../../unpublished-neighbor-sieve/shared-norm-18/u226-positive-pair.md), not a specialization assuming the absence of 026. In the original table this gives 8316·344 a2857=0 and 693·172 a3808=G; the additional cap G≤2772 is the [active-square theorem](../../unpublished-neighbor-sieve/shared-norm-18/active-square-eight-all.md). Neither 121 nor 228 has been set to zero.

Use the [two-owner true-226/018 theorem](https://github.com/mxym/math/commit/41fed9119d68a6cb2a8567e3aff821b2f4c925db). Each incidence where an 018 is not perpendicular to a native 22-set costs a contact at one true 226. As no 226 here has two common negative neighbors, there are at most 2G contacts. The number Q of true 018 splits of the reserved native 028 axes from intersection-eight pairs satisfies 2Q≤G, not merely Q≤G. Indeed the sum of binomial(r,2) on 226s is 2Q, with each contact multiplicity r≤2. The theorem's 3/6 unit/nonunit refund inequalities apply because ordinary 016 and genuine 020 are absent. Here the verifier uses a ≤ 3(H−q)+3h+G/2 and 2U−2j a+j(j+1)(H−q)+jG ≥0, in that paper's notation. For each real u, q≥[5(2u+1)−27]J/18−5u(u+1)/18 when u is an integer: the 99 site multiplicities with sum 22J and squared sum 22J+J(J−1)+14q give q≥(5J²−27J)/18 by Cauchy, and J²≥(2u+1)J−u(u+1).

**High-stock branch.** The unrestricted original 221 coordinates give J≥22. The all-palette [three-Fano bound](https://github.com/mxym/math/commit/52b57535c0f57c65657dede07cbcde856fa1ab6a) implies F≤2. If S₀≥16, three exact prices force J≥28, N≥3125 and G≤308. Now F≤1 by the all-palette [two-Fano bound](https://github.com/mxym/math/commit/8be40e767dc79ce0cee1bde060c5d12846276032). The [hereditary 24-label theorem](https://github.com/mxym/math/commit/ac45d91d4adca9a3b9e23a92fc7943f719d893e0) guarantees sixteen native dimensions.

* If the whole native span has dimension exactly 16, any 018 that contacts this span is perpendicular to at most 23 native sets: any 24 would already span all sixteen dimensions. Thus every such axis costs at least J−23≥5 of the at most 616 contacts. At most 123 axes fail to be perpendicular.
* If the native dimension is ≥17, select any 17-dimensional subspace spanned by native sets. At most 616 axes have a nonzero projection there. There is no claim that this span equals the entire native span.

**Soft second moment, including the exceptional axes.** Write s=16 or 17, d=44−s, and let P be the orthogonal projection onto the selected s-dimensional native span. Form the frame T=Σ(b/√18)(b/√18)ᵀ of all genuine 018 axes, so tr T=N. Its projected trace τ=tr(PT) is nonnegative and at most the number k of exceptional axes, with k=123 or 616. Squaring the Frobenius norm blockwise and applying Cauchy separately to the two diagonal blocks gives
```
tr(T²) ≥ (N−τ)²/d + τ²/s .
```
The right-hand side decreases on [0,k] here, since 44k≤3125s≤Ns. Put τ=k for a necessary inequality. Equivalently the normalized degree-two scalar row is
```
[d·tr(T²)−N²+2kN−(44/s)k²]/(d−1) ≥ 0,
tr(T²)=(324N+2Σ j²a_j)/324.
```
There is no individual-orthogonality assumption on the exceptional 018s. The two original-coordinate contradiction certificates use just this soft scalar row (no higher-dimensional harmonics), have positive rational margins, and cover both possible dimensions. Therefore S₀≤15. Three further unrestricted original-coordinate prices on the surviving branch give G≤1244 and 2725≤N≤3347.

Finally [an empty native octad would force at least sixteen native 123s](https://github.com/mxym/math/commit/7b37b027c94b308e53a6388173d49a2573383890). In its absence the [hereditary 22-label corollary](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd) uses only rank 38 and the no-empty-octad hypothesis. It must not be confused with that article's *empty*-octad theorem, whose effective-dimension proof assumes no genuine 226 and is not used here.

**Replay.** Run `python3 -IBu verify.py` in a complete checkout or supply the same six inputs as in the [preceding unrestricted original-coordinate replay](https://github.com/mxym/math/commit/ccc0f221905f09094ed0defcbe2df1034fb2b568). The nine rational certificate files are 131,145,100,143,179,152,149,99,133 terms (the two low-N/low-G lines may print in a different order); 1,231 signed multipliers in all. Each original identity verifies all 221 coordinates. No optimizer is imported.
