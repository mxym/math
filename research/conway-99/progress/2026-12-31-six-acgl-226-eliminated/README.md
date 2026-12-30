# A six-family mixed support, including the optional 121 and 226, is impossible

Zhang, Yongxian

**Theorem.** At station rank 38, in the mixed entrance with both genuine 018 and 026 and without 337, the six-family allowance **018,026,125,226,121,020** is impossible. Among the monitored families 016,024,127,228,230 are absent; 125,226,121,020 are each optional, not assumed present. Thus the previously uneliminated five-family census entry `acl` (018,026,125,226,020) is eliminated as well as the six-family entry `acgl`. This does not exclude the whole mixed entrance. Unlike the four-family disjunction, the proof allows both 125 and 020.

Write J for the native 22-set count; N for the number of unoriented true 018 axes; G for the positive-charge true 226 count; and S₀=C123−99. Four original-coordinate prices give J≥28, N≥2983, S₀≤14, and G≤188, without a native-018 orthogonality assumption. In the absence of 127 each 226 is a clean active square of type c=0,m=1; the 226 positive-pair proof only uses the absence of 127 to infer this. It gives the two raw flag equalities and G≤2772; the smaller 188 above is an independent price. By the [all-palette two-owner theorem](https://github.com/mxym/math/commit/41fed9119d68a6cb2a8567e3aff821b2f4c925db) the total number of incidences of 018 axes with nonzero native pairing is ≤2G, and the total 018 splits on the reserved 028 axes of native intersect-eight pairs is ≤G/2. The latter refund applies because 016 and 024 are absent, even though true 020,121,026 are allowed.

The empty native binary octad costs at least 16 native 123s ([exact physical source](https://github.com/mxym/math/commit/7b37b027c94b308e53a6388173d49a2573383890)), impossible since S₀≤14. Hence every 22 selected native sets have centered span of dimension at least eighteen by the [no-empty selected-set theorem](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd). Pick 28 native sets. The [low-contact greedy basis argument](https://github.com/mxym/math/commit/b5204781f4d9a79cf2b276342bcb947015d1a3be) applied to these sets selects eighteen independent directions with at most cG incidences, c=36/28. The verifier checks the rank-deficit inequality on all 29 prefixes. This uses the general rank and weighted-basis lemmas, not the *quantitative hypotheses or conclusions on the different four-absence face* in that article.

Let T be the sum of normalized orthogonal projectors on the 018 lines. Let τ be its trace on the eighteen-dimensional span. Then 0≤τ≤cG, and in fact τ≤⌊c·188⌋=241 since the incidence count is integral. Write d=26, s=18, L=2983 and K=188. Two-block Cauchy gives
```
(d−1)M + 2Nτ−(44/s)τ² ≥ 0,
M=(d tr(T²)−N²)/(d−1).
```
For the first price take the constant correction at τ=241: the correction function is increasing up to 241 since 44·241≤sL. For the second take t=240, z=44t/s. Complete the square at τ=t and use τ≤cG, N−z≥0, and NG≤LG+K(N−L). The resulting upper correction is 2c(L−z)G+2cK(N−L)+zt. Both replacements keep the necessary inequality valid.

For completeness the two scalar native-028 tariffs in the final certificate are (notation as in the two-owner source) a≤3(H−q)+3h+G/2 and U≤3(H−q)+12h+G/2; respectively take the q lower tangents at 30 and 28 with q≥[(5(2u+1)−27)J−5u(u+1)]/18. These involve actual 028/018 split counts. They are not consequences of pretending 226 or 121 is absent.

**Exact replay.** The verifier regenerates the mixed no-337 source, reconstructs each extra row and verifies all 221 coordinates of four scalar certificates and one strictly positive contradiction, with no LP package. All positivity rows on the optional families are explicitly removed. In a full checkout run `python3 -IBu verify.py`; alternatively pass the six original inputs in the [previous native-frame replay](https://github.com/mxym/math/commit/b5204781f4d9a79cf2b276342bcb947015d1a3be).
