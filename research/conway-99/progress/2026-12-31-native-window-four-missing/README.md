# Missing 020, 125, 226 and 230 forces both 337 and 127

Zhang, Yongxian

**Theorem.** In station rank 38, suppose all four genuine marker families **020, 125, 226 and 230** are absent. Both of the following actual populations are then necessary:

|Number J of native Hoffman 22-sets|Genuine 337 fields|Genuine 127 fields|
|---|---:|---:|
|0 through 18|at least 375|at least 1,099|
|19 or more|at least 962|at least 8,887|

In particular neither 337 nor 127 can be absent, without any assumptions on 016, 018, 024, 026, 121 or 228. This strengthens one instance of the [five-marker disjunction](https://github.com/mxym/math/commit/d309ab58b4c3ad9879979a19516f58100c93a060): on removing 127 from the list of absent markers, it yields *quantitative* lower bounds on 127 and also forces 337. In the mixed 018/026 entrance it additionally excludes the exact five-family support {018,026,016,024,127}. It does not assert that any other support is realizable, or that the mixed entrance is closed.

**Proof.** Let B be the original genuine 337 count and let A127=344 U127 be the genuine 127 count, without any assumption that all raw 127 fields are unit. Neither count is postulated positive. If J≤18 the full 44-dimensional real 018 kernel gives the first two exact 221-coordinate prices after adding the inequality 18−J≥0.

If instead J≥19, the native centered span has real dimension at least 15, by the [18-set span theorem](https://github.com/mxym/math/commit/4ac82c54e9e8db3ca4e82f2ed6b2f9878a8f6d2f). As in the [preceding full-palette proof](https://github.com/mxym/math/commit/d309ab58b4c3ad9879979a19516f58100c93a060), the missing genuine 226 forces every 018 to pair to zero with every native 22-set. The 018 real frame thus embeds into dimension 29, also for an empty family. Three Fanos would give J≤18 by the [three-Fano bound](https://github.com/mxym/math/commit/52b57535c0f57c65657dede07cbcde856fa1ab6a); use F≤2, not F≤1. With these changes and J−19≥0 the other two prices establish the second row. For the 125 absence only 344U125 is set to zero, never the raw flags when ordinary 016 can occur. Genuine 127 is allowed throughout. The original source is the unrestricted one: no inactive or positive 018, 026, 337, or any other allowed-family condition is used, and no no-337 source is executed.

Run `python3 -IBu verify.py` in the complete checkout or with the [same six source paths](https://github.com/mxym/math/commit/d309ab58b4c3ad9879979a19516f58100c93a060). Standard library exact replay checks 127, 164, 130 and 128 nonzero rational multipliers respectively, all coordinates, signs and integer ceilings. The two integer J ranges cover every possibility.
