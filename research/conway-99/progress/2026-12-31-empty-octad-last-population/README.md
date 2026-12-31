# Only one site population survives an empty native octad

Zhang, Yongxian

At rank 38, suppose eight distinct original-native Hoffman 22-labels have even total indicator and all their pair intersections have size eight. **Exactly 39,36,22,0,2 sites belong to respectively 0,2,4,6,8 labels. The 22 four-sites contain between three and nine complementary pairs.** These are necessary conditions, not a construction. No marker is required present or absent. In particular this result does **not** require missing 127 or 226.

Use the [published 22 lower bound and the prohibition of eleven complementary pairs at b=22](../2026-12-31-empty-octad-four-sites-22/) and the [companion fourteen-pair check at b=28](../2026-12-31-empty-octad-active-components/). The latter check is entirely about physical intersections, neighbors and codegrees; only the companion's 018-codimension conclusion uses missing marker assumptions.

Let b,s,h count sites in four, six, eight labels. We have b=34−3s−6h and 22≤b≤34. Complementary four-marks are paired on actual edges; all other four-sites are nonadjacent. Write k for the number of edges and u=b−2k. For the site on mark M put z_M=χ_M−1/2·1 in the eight-label space. Before imposing **any** orthogonality to 018, the Schur residual of the real station Gram on all four-sites after removing the eight labels is (9/2)(6I−2A−ZZᵀ), with z_M as the rows of Z. This follows just by inverting the centered label Gram 18I+4J; see the [Gram formula](https://github.com/mxym/math/commit/f4b12e8d33e69d3a7bfec46389a2eed71ab229fd). It is PSD. The positive definite first part 6I−2A acts by 8 on each paired difference and 6 on every unmatched site. Each pair has opposite mark rows and its sum has mark row zero. Whitening therefore gives
~~~
 P = (1/6) Σ_unmatched z_M z_Mᵀ + (1/4) Σ_pairs z_M z_Mᵀ ≤ I
~~~
on the seven-dimensional zero-sum space. The pair sum here chooses either side once. Each z_M has norm squared two. Taking trace gives u/3+k/2≤7, or **k≥2b−42**. For b≥31 this exceeds b/2. At b=28 it forces every four-site into the already excluded fourteen-pair case.

For b=22 or 25, suppose there is a six-site. Its two missing labels i,j have four-mark symmetric difference δ=28−2s−4h, by the [physical octad population](https://github.com/mxym/math/commit/7b37b027c94b308e53a6388173d49a2573383890). Let D count matched partitions separating i and j, and U count unmatched marks doing so. Then 2D+U=δ. The **same** operator evaluated at e_i−e_j gives D/4+U/6≤2, since each separating z_M pairs to ±1. Substituting yields D≥2δ−24. For b=22 we have δ=20 and D≥16>11, impossible. For b=25 we have δ=22 and D≥20>12, also impossible. Thus s=0. The population congruence b=34−6h eliminates 25 and forces h=2 at b=22. The 176 total incidences and 99 sites give n2=36, n0=39.

Finally k≥2 by the trace. At k=2 the trace equals seven so P must be the identity on the zero-sum space. Applying the same pair test to arbitrary i,j gives 3D+2U=24. Every pair of labels is consequently separated by an even number of the two paired partitions. This says their two masks coincide up to complement, contrary to distinctness. Thus k≥3. The 22/21 paper excludes k=10,11, giving k≤9.

Run python3 -IB verify.py; the companion proofs supply the two finite endpoint exclusions. The verifier performs the remaining population and integrality checks in exact arithmetic.
