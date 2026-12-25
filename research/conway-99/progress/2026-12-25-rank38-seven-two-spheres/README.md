# The two actual spheres around a root on the last seven-family support

Zhang, Yongxian

Assume rank 38 and the residual **exactly seven** genuine types 016,020,121,125,127,226,337. No ordinary signed-unit 018,024,026,228 or 230 is allowed. The [previous whole-field ledger](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a) proves S=C123−99 is 0 or 1, and E=0. We preserve both S possibilities.

On the [previous physical occupancy domain](https://github.com/mxym/math/commit/55f1113625d4ef020ae7369ead223f7705954c4e), the following new real graph constraints reduce 371 possible whole-field histograms and 13,799 rooted signatures to **369 histograms and 10,839 signatures**. The two additionally deleted histogram keys, in their ordered color bins, are ((2,34),(1,24,71,2,1)) and ((3,51),(0,3,31,63,0,2)). These are two histogram alternatives, not the full shells. The reductions are rigorous necessary conditions, not a search reporting zero hits.

### Matching among the fourteen ordinary neighbors

Fix a value histogram x of one physical field. An actual vertex of color i has u_j neighbors of each color j. The fourteen neighbors of a vertex form seven disjoint pairs joined by edges: each incident edge has exactly one triangle cap. For any color subcollection A the number of matched edges from A to its complement at this vertex lies between the parity of m=Σ_(a in A) u_a and min(m,14−m). For any two disjoint classes of colors B,C (not necessarily exhaustive), their matched connections are at most min(Σ_B u_b,Σ_C u_c). Summing within the histogram ties these integer bounds to unordered triangle populations, multiplying each triangle by the usual factorials for coinciding color positions. The paired endpoints lie in disjoint color subsets, so these crossing counts have no extra factor two.

These inequalities give 324 exact upper bounds below one for integer site counts in 112 histograms. Together with the old exact station transports, 13,473 rooted signatures survive this stage.

### A two-distance bijection, not independent neighbor samples

Now fix the root signature (x,i,u). Each unordered pair of distinct neighbors that are *not* mates is a nonedge. Besides their common root they have exactly one other common vertex, which cannot be another neighbor since the root neighborhood is a matching. Conversely each far vertex has two common neighbors with the root, and these cannot be mates (an adjacent pair only has the root as a common neighbor). This identifies the 84 far vertices with the 91 pairs minus seven mates.

Let y_(a,b,w) count near points of color a, mate color b, having their own full near-color signature w. Let z_(a,b,c) count far points of color c attached to the unordered near colors {a,b}. All numbers are nonnegative integers. In the relaxed linear obstruction we use bounded nonnegative variables; strict inequalities remain valid for integer graphs. Directed y counts match in opposite directions off diagonal, and count both endpoints on diagonal. Thus the y mass of (a,b) plus (1+[a=b]) times the all-c far mass on {a,b} equals u_a (u_b−[a=b]). Far color c has exactly x_c−u_c−[i=c] slots. The 12 far neighbors of a near point contribute w_c−[c=i]−[c=b] edges to class c; summing by its color a must equal the actual incidences of color a in the parent pairs of the far c-sites. A far type is possible only if it can reserve both parents in its own neighbor signature and have the prescribed root as a nonneighbor.

Two rounds of exact local impossibilities and transport give
```
371 / 13,473 -> 371 / 11,182 -> 371 / 11,167.
```
A stronger version keeps z_(a,b,c,w), with its actual local signature w, and links the whole-field site counts to exactly one root plus these near and far occurrences. All previously proved SRG edge/wedge/triangle conditions, matching parities, and finite populations are now enforced for that **same** field, not separately relaxed for the root. For instance, its remaining twelve neighbors must fit in the far color bins excluding the far site itself. In two further rounds one obtains
```
371 / 11,167 -> 370 / 10,882 -> 369 / 10,839.
```
There are 2,288 and 15 elementary sphere receipts, then 259 and 37 joint-field/sphere receipts. With the matching stage and station transports this removes exactly 2,960 rooted signatures from the starting 13,799. No fixed-order vertex labeling, sample of graphs, or mathematical claim about a larger palette is involved.

### Exact inventories

A separate set of 221-coordinate prices uses the local matching inequalities in the global whole-field moment method. We do **not** attribute every numerical improvement to the two additionally excluded histograms. L022=G022/2 is the ordinary count by unoriented physical lines. The total original/native neutral square-28 line count C028/2 is **at most 467**, including nonunits. This is not a replacement for the older 466 bound on the *unit* subset alone. Other unconditional bounds: L022≤337, G121≤684 (genuine 121s pair, integer price <686), and G020/2≥6,176.

The positive-charge ordinary stock G232 lies at most 23,801, and its signed-unit part is between **19,833 and 23,801**. Explicitly, the possible nonunit histogram has a single −2 site p; adding d_p maps it to a charge-3 square-35 signed-unit field with unique positive site p. Subtracting d_p at that site is the inverse, hence the unit count really is G232−G335. The (2,32) mass is 344 times the whole W-sector edge-flag mass summed over both endpoint colors (anisotropic shell), with the identical calculation checked against G335 at (3,35). This is a stock interval, not a bound on one flagged use per field.

### Checking the arguments

The checker rebuilds each linear system (not a stored matrix). A forbidden solution Ax=b, Cx≤h with 0≤x≤u has a supplied signed integer row m, nonpositive on the latter inequalities, satisfying m(b,h)>Σ_j max(0,[m(A,C)]_j) u_j. This is an actual strict contradiction, even after clearing all denominators. The separate site-cap witnesses and 221-coordinate ledger are likewise tested exactly. No numerical optimizer runs during replay.

Use the [earlier seven-stock verifier](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4), its three pinned inputs and the [public whole-field domain](https://github.com/mxym/math/commit/55f1113625d4ef020ae7369ead223f7705954c4e), plus the optional final offline python-flint import directory:
```
python -I verify.py ATLAS_DIR BASE_PY SIX_TYPE_SCALAR_ARCHIVE SEVEN_STOCK_VERIFY_PY WHOLE_FIELD_DIR
```

### Split the physical inventories before counting exchange-25 supports

The strengthened conditional original-coordinate bounds are:

| Nonliteral native 123 stock S | Actual 337 G337 | Actual L022 | Genuine native U028 | Genuine G121 |
|---:|---:|---:|---:|---:|
| 0 | 96,326–98,753 | ≤337 | ≤466 | ≤684 |
| 1 | 96,968–98,399 | ≤227 | ≤452 | ≤570 |

For S=1 also G020/2≥6,212. The older genuine U≤466 remains stronger than the new **raw** C028/2≤467 when S=0. All six nonunit native 028 lines exist if S=1; they are not included in its 452. Both G121 upper bounds use the actual buddy involution to round to an even number. The unrestricted 337 interval from the two cases is **96,326–98,753**. The lower 221-prices for B in the two cases are respectively strictly between 96325.33 and 96325.34, and between 96967.65 and 96967.66. Their upper prices are strictly between 98753.95 and 98753.97, and between 98399.96 and 98399.97. The complete fractions are printed by the verifier. As a consequence of the earlier Q≥2B−162162 inequality, Q≥30,490; if S=1, Q≥31,774.

Using the [parallel 022 edge audit](https://github.com/mxym/math/commit/183ed6c693cf9a22ea223be4a5f0aa630addf76f), insert the actual upper pair (L022,U028)=(337,466) or (227,452), **not counts taken from different branches**. For S=0 the product-eight nonunit edge allowance is zero; for S=1 it remains at most floor(3m/2) per m-line finite residue class. The same proved twentyfold negative-pair inverse is valid. New upper bounds for usable 022 pairs E* (distinct from the native positive-edge count E=0 above) are 16,118 or 11,526. The actual signing-triple inventories on all exchange-25 supports with four or five positive pairs are therefore ≤21,490 or ≤15,368. Each such support with s signing lines has at most 10s true 337 incidences and consumes binom(s,3) from one global budget.

| S | Distinct 337s **not** on any such support with ≥5 signing lines | With ≥6 | With ≥7 | With 8 |
|---:|---:|---:|---:|---:|
| 0 | no positive conclusion | ≥31,886 | ≥53,346 | ≥65,686 |
| 1 | **≥20,168** | ≥50,888 | ≥66,238 | ≥75,048 |

Each column excludes only the indicated repeated-support subclass for those fields. It does not exclude an entire 337 field, rank, or graph. There is no identification of one physical use with one underlying graph field when a field occurs more than once. Replay this last integer reduction with `python -I paircounts.py`. The package replays fifteen full-coordinate prices in the main checker.
