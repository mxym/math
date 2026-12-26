# The remaining fourth-no125 branch with a native Hoffman requires at least 414 actual 016 axes

Zhang, Yongxian

Assume rank 38, no genuine 018, 026 or 125, and exactly one original-native 22-point Hoffman coclique: H=C222=1. This is the whole no125 side of entry four, including both an exact eight-color +230 and an exact nine-color +228,+230 support. Do not set 228, 121 or the raw 026 shell to zero. Write D=G016/2 for the unoriented physical 016 axes, g=G121 for genuine 121 fields and L=C339−231−22H for the raw native 339 surplus (after the 231 triangle fields and the 22 double fields per Hoffman). Then

    D ≥ 414,    and if D ≤ 433, then g ≥ 2592, 0 ≤ L ≤ 16.

Most importantly the lower bound on D is before applying any small-Hoffman packing bound. In particular, any additional geometric argument that gives D≤413 on a specified subface rigorously excludes that subface; the [exact eight-color +230 upper bound](https://github.com/mxym/math/commit/6d221364980edba0c86f9e0797691e13026394bf) is D≤393, so **the entire exact-eight +230, H=1 subface is excluded**. The exact nine-color +228,+230 subface is not excluded by this argument because the transversal triple disjointness used for D≤393 is not guaranteed there. Neither H=0 nor the whole of entry four is excluded by these prices alone.

The identities verified with all 221 original coordinates have the following numerical objectives, respectively exact lower prices for D, g, −L:

* 4503309172485562440767066016491 / 10882236848809845241821424326 > 413;
* 73506191544616270859757883991 / 28362066972516177333920526 > 2591;
* −1759020744792118307952553768898694131 / 107145890273193737906866835881736009 > −17.

Each identity writes (target − its exact rational price) as a nonnegative sum of necessary inequalities plus a signed sum of exact identities. The numbers of nonzero inequality and signed terms are 48+54, 45+57, 39+54. Not a single discarded angular coordinate is required: all 221 residual coordinates, including the affine term, are exactly zero. No integer solver, tolerance assumption or numerical linear programming oracle is required by the checker. The only new equality is `Hone = C222−1`. The absence rows are `abs18, absT, no125`, where absT removes the actual unit 026 part, not the raw shell. All combined-family rows have the prefix `allfourth/`. No equality assuming missing 228 or 121, nor any cap D=418/393 or 121 lower-demand assumption, is used.

The other physical inputs are the [whole-fourth inventory prices](../2026-12-26-rank38-fourth-six-remaining-supports/README.md), the [three-stock native inverse](https://github.com/mxym/math/commit/adc28d16340c9c3376a7b8f84d014a2b37bb019b), and the [physical raw 339 classification and edge debit](https://github.com/mxym/math/commit/f16b4dad27fd566c492f6efc5c4e187b0bae9905). For clarity, none of H≤1, E≤20 or L≤74 is used as an inequality by these particular three exact identities. The second and third use the older D≤433 cap; they are asserted only where that cap is established. The D≥414 certificate does not use it. The row singles123 in the second cert just expresses at most one positive edge per true native 123. The unscaled row `339 edge inverse` is N+e−Θ−E, as explained in the [published three-cap proof](https://github.com/mxym/math/commit/f16b4dad27fd566c492f6efc5c4e187b0bae9905).

Place certificates.json next to verify_prices.py. Use the four existing pinned inputs:

    python3 -IB verify_prices.py rank38-four-families.zip \
        ../2026-12-24-rank38-global-small-shelf-prices/verify.py \
        ../2026-12-21-rank38-six-type-convex/replay.tar.gz \
        ../2026-12-26-rank38-fourth-angle-five/joint.b64

The printed legacy label 230 is just an input dispatch key. The whitelist and identically zero original residuals enforce the wider mathematical scope stated above.
