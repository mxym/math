# Every triple on an exchange-25 support is a genuine 016 triangle and requires a genuine 026

Zhang, Yongxian

At any rank, with no fields assumed absent, three distinct positive pairs on an occupied unsigned 50-site support of co-positive radius-25 337 exchanges have **all three differences genuine signed-unit 016** on a common signing. In particular their six endpoint 337 fields include one with a positive/zero/zero triangle, and a genuine 026 exists. The [previous four-pair exclusion](https://github.com/mxym/math/commit/240547f71934ef0714eb3fa5b08f4dcc5841af48) therefore gives the four large entry ceilings **3/2/3/2** (018 and 026 both present, 018 only, 026 only, neither). Equivalently a genuine 026 is needed for any third positive pair, irrespective of 018. An unrestricted all-green triple is **not** excluded here.

By [the true exchange and Cartesian properties](https://github.com/mxym/math/commit/b75034cf507e2a372fe411aca49d301b9ad67a56), the six roots of any triple on a fixed signing are different and anticomplete. Its differences are genuine 016 (green) or 018 (red); a red triangle is impossible by the true angle-nine exclusion. For a mixed triple take a green anchor pair A,B and the further root pair D. D sees either one of A,B in green or neither. For the latter, both actual 018s b_A−b_D and b_B−b_D have inner product (18+18−16)/2=10. Their positive shores have **exactly five common vertices** and likewise their negative shores. This input and the physical independent 9+9 shores, four opposite neighbors per signed vertex and external height at most three are from the [all-rank signed 018 support theorem](../2026-12-25-all-rank-018-slot-and-support/README.md). For a green field the corresponding independent 8+8 deck has the same opposite degree four, and an external site meets either shore at most twice.

## Rooted traces and the unknown stationary sites

Regenerate the [rank-free anchor frames](https://github.com/mxym/math/commit/240547f71934ef0714eb3fa5b08f4dcc5841af48): the genuine 016 between A,B together with all four sites of C_A intersect C_B gives 20 named sites, including both entire ten-stationary sets C_A,C_B. All 48,504 labeled frames are reduced to 2,915 by full anchored deck transport with complete incidence keys. Name the two external D roots as sites 20,21; enumerate all pairs of traces including equal ones, respecting 016/018 hat and stationary intersections exactly as in the four-pair proof. Write W for the resulting 22 named sites. Write V=C_D intersect W for the union of the two traces, c=10−|V| for the number of unknown stationary sites and H_D intersect W for the trace intersection.

For each named v the source sum identity fixes its height n_U(v) from anchor A. Among the 27 remaining non-U sites its exact number of neighbors in C_D minus V is

    h(v)=6+d_D(v)+4(1_D(v)−1_V(v))−n_U(v)/2−d_V(v).

Intersect this with the site's residual zero-neighbor budget as in the four-pair proof. Classify the c missing sites by their nonempty incidence to the two D roots: the numbers of missing common hats, exclusive-neighbor sites of the first root and of the second root are respectively 2−|H_D intersect W|, 6−|trace1|−missing-hats, 6−|trace2|−missing-hats. For each named old-frame site admit all splittings of h(v) into these three classes consistent with their sizes and its residual common-neighbor bounds with either D root.

For each k in {A,B} orient the difference b_k−b_D. Its fully named negative shore is D together with C_k minus V; its positive shore is k together with V minus C_k **plus all c missing sites**. At a named positive point the opposite degree is therefore already known exactly (=4); at a negative point it is between its named count and that count plus c. At a zero point its named negative hits equal its total positive hits, lie between the corresponding lower/upper known counts, and do not exceed the true 016/018 height cap. Both named shores are independent. Apply also the exact common fives for two red fields. The direct counts of single-D trace pairs are:

| D's green links to A,B | basic traces | residual D-root codegree budgets | independent/degree-four shore tests | after common-fives test |
|---|---:|---:|---:|---:|
| none | 12,123 | 3,529 | 1,153 | 98 |
| A only | 4,311 | 3,619 | 1,976 | 1,976 |
| B only | 4,311 | 3,619 | 1,976 | 1,976 |

Every missing site is positive for both differences and must consequently miss both named positive shores and every other missing site. It sees one or two D roots by its type. If k of them are hit, its required hits in each private set C_A minus V, C_B minus V are exactly 4−k. Enumerate every mask on W obeying these conditions, equal counts on C_A and C_B (it misses A,B roots and is outside both stationary sets), and the true available degree, ordinary codegree and station capacities. Enumerate **all** multisets of c such columns in their three required types, allowing repeated traces of distinct sites, imposing each named site's h(v) exactly, known pair-codegree limits, and at most two common neighbors of any two new sites. Independence of the missing sites now makes all adjacencies on the enlarged frame determined. In each one-red orientation there are **no** compatible families. In the two-red case only 31 of the 98 trace pairs admit any: there are 226 labeled complete frames, all of size 27.

## Entire two-red boundary by exact exterior prices

All three stationary sets and all six roots are now in the 27-frame. For each exterior vertex z let T be its neighbor set in that frame and y indicate membership in U. The chosen 337 source sums give the same integer d=|T intersect P|−|T intersect C_P| for all three pairs and n_U(z)=12−4y+2d. If y=0, z sees no P root, since all P-neighbors off U are in C_P. If y=1 the genuine signed unit field on U gives n_U(z)≥4 (the opposite sign has four more neighbors than the same sign). In either case n_U(z)+|T|≤14. Enumerate all subsets T as cliques in the compatible-pair graph of unsaturated named pairs, including the empty set. Each may use only true available degrees of the indicated outside type. A named z' already has at most 2−1_(z' in T) common neighbors with z in the frame. These are necessary tests only; no assumed edges outside the named set enter them.

Each allowed exterior column (y,T) contributes one vertex of that type, one y-neighbor to each of its incident named sites and one common neighbor to each pair in T. The exact target rows are whole counts 22 outside both frame and U and 50 in U; residual outside-U and U degrees at all 27 sites; then the 351 residual common-neighbor counts in lexicographic pair order. A nonnegative multiplicity of every genuine exterior column would realize this entire vector. The listed sparse price on each frame has a strictly negative target product and nonnegative product on **every** allowed column. For 160 frames a single required row is empty; the other 66 use nontrivial integral combinations. Independent replay evaluates all 103,482 columns exactly and does not use a numerical LP. Thus this last mixed boundary is impossible as well.

## A single global tariff

A surviving triple must be all green. By [the matched-cube cleanliness exclusion](https://github.com/mxym/math/commit/3732b0d0a9d39e817c2461ea78ab00ca00763ccc) this requires a genuine dirty 337 endpoint, hence a genuine 026 via the marked-triangle transport. For **one fixed** surviving family with no co-positive half-distance ≤18, let m_delta be its number of complete positive-pair exchanges on the actual unsigned sign-line delta and n3 the number of such lines with three pairs. Then T=sum_delta (m_delta−2)_+=n3. With the notations and actual cross-line inverse prices of the [same-survivor-set ledger](https://github.com/mxym/math/commit/36755d6a3dd4b381ba9e309b3aede118e56c480a),

    3 n3 ≤ kappa N016,       n3 ≤ 4 D026 ≤ 16 N026.

Here kappa=20 (or 10 with separation ≥20); N016 and N026 include both signs, and D026 is the actual count of marked negative-edge/zero-cap occurrences on genuine oriented 026 fields. There is no raw 050 multiplier and no unconditional claim that n3>0. Cleanliness of the whole graph is not assumed in the enumeration.

Run `python3 -B verify.py` using a standard C++17 compiler. It regenerates all anchor frames, missing-site multisets, complete 27-frames and exterior columns; its independent Python stage checks the final integral prices. No solver, graph library, cached orbit data or network access is needed.
