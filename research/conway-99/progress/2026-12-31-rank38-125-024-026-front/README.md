# An unrestricted joint floor for genuine 125, 024 and 026

Zhang, Yongxian

At original station rank 38 write A for the population of genuine positive-charge 125 fields and X,T for the numbers of **unoriented genuine** neutral 024,026 axes. All three statements hold on every palette, regardless of 016,018,121,226,228,230,337 or native Hoffman populations:
~~~
            A+X ≥ 4125,       4(A+X)+T ≥ 75750,       A+X+T ≥ 19021.
~~~
In particular, with no actual 026 one needs at least 19021 genuine 125 and 024 combined. If 125 is absent, one needs both X≥4125 and X+T≥19021. These are not criteria for existence. Two individual sharper faces are
~~~
            no 024:                 A+T ≥ 20738;
            no 020 and no 024:      A+T ≥ 20801.
~~~
No restriction on whether 018 is present is used in these two either. Note in particular that 026 is *not* assumed absent if 024 is absent. The previous unrestricted two-shelf lower bound was 3917, from the [unrestricted prices](../2026-12-29-rank38-all-support-clauses/).

**Exact inputs.** The three legacy files are the decoded [original rank38 atlas](../2026-12-23-rank38-four-family-overlap-2986/), [small-shelf verifier](../2026-12-24-rank38-global-small-shelf-prices/) and [unrestricted original-stock replay](../2026-12-26-rank38-three-stock-whole-rank/). The base wrapper is the unrestricted 221-coordinate construction, not an old palette with the 018 or 026 rows left zero. The physical counts are A=344U125=G125−16D, where D counts ordinary 016, X=G024/2 and T=G026/2−4g with g=G121. Raw nonunit 026s are not counted. The no-024 and no-020 runs zero only the indicated true fields, all NN/DD contacts with that short difference, and physical boxes with an axis of that cost. Raw norms 20,24 are signed-unit by translating a double to charge one of norm at most 19.

The extra rows with nonzero multipliers have the following prior sources:
* In the [ordinary-square accounting](https://github.com/mxym/math/commit/fba36d6688b040e08349b2ea4b58e71c243765f6), 56D≤4158+E+6F+2b₄ and 92D≤8316+12F+4b₄+n₀, with b₄ the actual product-four pairs, F the number of genuine Fanos, E=693(344a769−343a770) the genuine 123 positive-edge count and n₀ the common-negative-cap-zero 226 inventory. The latter is *upper* bounded by G226 minus half its cap sum 8316·344a2857.
* Put I=2772−g−8D. The [physical ordinary-star table](https://github.com/mxym/math/commit/c4df2d6e0c677dd66f41cb052eec999fa8983476) and its [two exact hull rows](https://github.com/mxym/math/commit/dfaa9e3fa0219a1904cba537353373a7f4f2ff91) give 23I≥8D, 13I−8D+436≥0 and 2I−6D+730≥0. These count genuine markers even when every family is allowed.
* In the inherited base, the ordinary root cap 12 and its binomial-pair consequence (a₁₀≤12D and 2M₁₆≤11a₁₀), ordinary product 3,5,6,8 exclusions, the [native-028 splitting/box price](https://github.com/mxym/math/commit/199d148415e476f1c2a79ff9d242a65b8163565c) and the [unrestricted native/Fano/ordinary 221 baseline](../2026-12-29-rank38-all-support-clauses/) require no marker absence. The actual pairing and box counts in these rows are never raw counts.
* At a 026 let n be its number of NN splits, and let b,y,v count pairs with transverse costs (16,30),(22,24),(20,26). The [whole-palette 026 bound](../2026-12-31-neutral026-twelve-final/) gives n≤12 and T sums these owners, with Σn=a₅. The deliberately redundant rows named NNmax and NNredtur2/6 are then valid immediately: 63T≥a₅; B−ja₅+9j(j+1)T/2≥0 at j=2,6 by a₅≤12T and B≥0. DNNtan2 follows from b+y+v−2n+3=(n−2)(n−3)/2≥0. On summing, the (20,26,26) boxes count **twice**, one for each norm-26 axis, and the other two sorts count once; see the [026 pair correspondence](../2026-12-31-neutral026-thirteen-splits/). No new special-owner bound is required.

**Replay.** In the repository run `python3 -IBu verify.py`, or pass the decoded atlas.zip, the small-shelf verify.py and the three-stock check.py in that order. The atlas and both source verifiers are digest-checked. The five rational certificates have 118,42,135,89,104 nonzero terms. The checker verifies all original 220 variable coefficients exactly, the rational constant at coordinate 221 and nonnegativity of every inequality multiplier, then rounds up the single integer objective. No LP solver, floating-point arithmetic or assumed tight-point solution enters the proof.
