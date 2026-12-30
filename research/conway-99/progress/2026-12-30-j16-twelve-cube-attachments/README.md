# The complete four-attachment exclusion at the twelve-label cube core

Zhang, Yongxian

In the rank-38 sixteen-native, total-centered-span-at-most-thirteen problem, **the entire twelve-label core channel is impossible**. This is not the full sixteen-label theorem: fourteen-label cores and direct sixteen-label charts require separate tests.

The lone twelve-label singleton graph is the line graph of the ordinary cube, with twelve labels and centered real rank nine. First transplant only the first two steps of the [preceding fifteen-label attachment proof](https://github.com/mxym/math/commit/8bfce9a3750e7a728046192a9c27b2fcb0bfd907). In particular we do *not* reuse its rank-twelve screening of fifteen-set diagrams, nor its eventual exclusion of that domain. For the rank-nine base, the station rows agree exactly with the previous twelve-label screen. The additional rank-equality test for a station on three singleton-intersecting sets is not used at rank nine (it previously required rank twelve, and now requires rank thirteen). Each of the hundred earlier rooted prices, in its original order, is checked on the actual marks of the current cube. Their Schur/degree conditions concern the twelve named sets and one known station only. They leave exactly 52 possible station membership marks.

For a thirteenth set the rank must now increase from nine to ten: four new labels have to reach rank thirteen. This is the same first-step condition as the previous increase from nine to twelve in three steps. All 152 possible new angle rows are regenerated; permit both memberships at every surviving station mark and recheck the 142 excluded rows. These physical prices use only the Gram of the thirteen sets, never the total-span-twelve assumption. Ten possible angle rows remain. Take every unordered selection of **four with repetition** from these ten and every assignment of six mutual intersection bits, giving 45,760 complete charts. The rank and exact PSD test admits 23,178. Canonicalization forgets labels only after all four sets are present, leaving 753 full charts. The verified sixteen-label station test leaves 589.

**Hereditary cube marks.** Within each of the 589, enumerate every induced subset of twelve labels which is 4-regular, then every adjacency-preserving bijection from the *labeled* reference line graph of the cube onto such a subset. Degree four alone is not used as an isomorphism test. An actual station's sixteen-set mark must restrict, via **every** such labeling, to one of the 52 permitted twelve-site masks. This assertion does not postulate a graph automorphism: apply the fixed labeled twelve-set theorem separately to every embedding. A directly impossible mandatory mark or an empty domain closes the chart; otherwise the stored nonnegative integer prices test every retained column with the exact mark bounds and named-set marginals. All 589 charts close, with no time or search cutoff.

**Replay.** The synchronized sixteen-label front (commit 285eb849), its sixteen-label physical core verifier, the fifteen-label attachments (8bfce9a3) and the nine-word rooted-price verifier (105f4646) supply only documented exact routines and frozen integer data. Let W be the writable output from the sixteen-label core replay. Run:

```
python3 -IBu verify.py J16_FRONT J16_PHYS J15_ATTACH NINE W
```

Standard-library Python plus C++17; no optimization package is used. The extension uses the same signed 128-bit rank test already verified for the sixteen-label front. Each stored price is checked by arbitrary-precision integer accumulation on every eligible station class.
