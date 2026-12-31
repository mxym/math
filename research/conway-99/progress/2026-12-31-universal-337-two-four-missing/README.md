# Absence of 226, 228 and 230: quantitative 337 prices if 020 or 024 is missing

Zhang, Yongxian

**Theorem.** At station 7-rank 38 suppose genuine 226, 228 and 230 are all absent. If genuine 024 is absent, then **G337 ≥ 3966**. If genuine 020 is absent, then **G337 ≥ 16707**. These are separate implications. Neither requires 018, 026 or any other family to have positive count. In both cases ordinary 016 and genuine 121,125,127 are allowed. In particular, in the entire 337-free face missing 226/228/230, both 020 and 024 must occur. This closes the mixed no-337 adgku seven-family hull, as well as recovering the previous adglu closure without the mixed-entrance hypotheses. It does not close the case allowing both 020 and 024.

We directly certify the original G337 coordinate, not a relaxation in which 337 atoms were set to zero. The parser uses the unrestricted branch of the [published source](../2026-12-31-mixed-seven-cgkuv-projectors/) with absence equations exactly ckvw or clvw. No positive-family, no-337 complement or mixed-only inequality appears. Let J be the number of native Hoffman 22-sets. In the absence of genuine 226 their centered indicators are orthogonal to all true 018s by the [native incidence theorem](https://github.com/mxym/math/commit/41fed9119d68a6cb2a8567e3aff821b2f4c925db). The harmonic rows are therefore positive in real dimension 44−d whenever the centered native span has dimension at least d, including the empty 018 sphere. See the [selected-family span ladder](../2026-12-31-native-span-24-27-31/) and its sharpening for 25 selected native sets to dimension 20. The only selected ranks needed here are 8→7, 10→9, 12→11, 15→13, 17→15, 18→16, 20→17, 22→18, 24→19, 25→20 and 31→21. The bound F≤2 for J≥16 and F≤1 for J≥23 uses the published [three-Fano](https://github.com/mxym/math/commit/14c5dad2f56432f64409267f8350bdfc780985b6) and [two-Fano](https://github.com/mxym/math/commit/8be40e767dc79ce0cee1bde060c5d12846276032) bounds.

**Actual extra rows.** For a genuine 026 owner let n be its true 018 splits, b their red pairs, and write T, a5, R, Q for the respective totals of 1,n,b,binom(n,2). By [genuine angle-five purity](https://github.com/mxym/math/commit/57fc6cf06ec17515ad3cf1c3b2c071cc56e03244), Q=R+Y+2V in the original box coordinates R=(16,26,30), Y=(22,24,26), V=(20,26,26). The tangent rows are sums of (n−i)(n−i−1)/2. When 024 is absent, n≤8 and b>0 forces n≤6 by [the no-024 red-pair theorem](../2026-12-31-neutral026-no024-with-red-pair/); b≤n by the actual red-graph bound. This yields two further nonnegative local quantities, 7n−2binom(n,2)−2b and 3(n−7)(n−8)−b, checked over the complete integer intervals. No bounded-016 substitution is needed. At 030 we use the [general matching price](../2026-12-31-neutral030-032-exceptional-pairs/) and, since genuine 230 is absent, its [five-good-split sharpening](../2026-12-31-no230-neutral030-good-five/): for V30=(20,22,30), 2V30≤4a3+7R. The unrestricted [native-137 double-mark row](https://github.com/mxym/math/commit/60404b334f8ce5bf249eb75c9935ec612eafdcad), when used, is built again from the original station coordinates.

**Exhaustive certified intervals.** Each row below is one exact identity on 221 coordinates. The coefficients on J−lo and hi−J are removed from the nonnegative sum and evaluated exactly as an affine function on the entire stated J interval, not assumed nonnegative when outside their discovery cuts. In the last interval the affine slope must be nonnegative. Dashes indicate no upper cutoff.

|Also absent|J|d|G337 at least|
|---|---:|---:|---:|
|024|0–9|0|4746|
|024|10–16|9|4224|
|024|17–21|15|4686|
|024|22–26|18|4232|
|024|27–30|20|3966|
|024|31–|21|4505|
|020|0–7|0|17332|
|020|8–12|7|16936|
|020|13–14|11|18086|
|020|15–16|13|17081|
|020|17–18|15|17358|
|020|19|16|17571|
|020|20–21|17|16946|
|020|22–23|18|16776|
|020|24–25|19|16800|
|020|26–|20|16707|

Reproduce with `python3 -IB verify.py` in a complete checkout; optionally supply the seven source/atlas/base/stock/upper/station/flags paths as in the cited source. The code checks every equality/inequality multiplier, all 221 coordinates, the absence list, dimensions, interval coverage and all sixteen integer ceilings. There are 1047+1317=2364 nonzero terms. No numerical solver is needed.
