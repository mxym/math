# A protected-edge inequality on the entire rank-38 space, with explicit prices for 125 and 026 defects

Zhang, Yongxian

There are **no palette, Fano or native-123 absence assumptions** in the following incidence inequality at rank 38. Let D count the actual unoriented 016 lines, Zpair the number of physical pairs over the same original projective residue, P3 the number of ordinary absolute-three pairs, and O_j (j=1,2) the total number of sites of opposite signs when pairs of ordinary absolute inner product j are acutely oriented. A signed-unit acute difference contributes zero to O_j. Then
```
48D <= 15939 + (17/6) O_2 + (19/12) O_1 + (13/6) P3 + (2/5) Zpair.
```
Each angular-three pair outputs a distinct true 026, so P3 is at most the unoriented genuine 026 inventory. On the entire no-026 face, true 125s are still allowed: for V genuine positive-charge 125s one may use O_1<=2V and O_2<=U+E_ord+2 min(21L,V), where U counts genuine 123s and L counts physical Fanos. Do not apply those last two replacement bounds in a palette permitting 026 without an additional argument.

## Physical costs of an offending pair

Use the palette-free physical 016 angular exclusions (in particular [5](../2026-12-26-unrestricted-zero-edge-angular-five/README.md), [6](https://github.com/mxym/math/commit/8e5c77ac438d7e63e1415fdaba262452f091ddf0), and the preceding exclusions of 7 and 8 quoted in [the all-palette stock record](../2026-12-26-rank38-angle-five-global-prices/README.md)); distinct actual lines have absolute product at most 4. On a physical edge remove occurrences belonging to a nonunit acute angle-one or angle-two pair, or an angular-three pair, deleting at most one source per offending pair. For a fivefold path to be good require all ten pairs to have ordinary product +4 after orientation at its endpoints.

| ordinary absolute product | opposite sites k | maximum common physical edges | maximum common physical wedges |
|---|---:|---:|---:|
| 1 |1|1|0|
| 1 |2|3|1|
| 2 |1|2|1|
| 2 |2|5|4|
| 3 |0|2|1|

Only the displayed nonunit cases of 1 and 2 require payment. At angle j the agreeing set has size j+k. There cannot be two double coordinates of the same sign in w=f-g: orient at one positive double x; a second such site y is nonadjacent to x (same source shore), so Y=d_x-w has Y_y=-2. At j=1 this is forbidden by the [charge-two norm-24 exclusion/acute-one argument](https://github.com/mxym/math/commit/91da80ad627e1830916fd73d316167417da93b15), and at j=2 by the [charge-two floor in the tangent proof](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80), independent of whether any tricolour exists. Hence k<=2. Angular three has k=0 by the [universal angle-three theorem](https://github.com/mxym/math/commit/2d4a466954342d7a6515f76dd6a75c8745aa1794). A shared internal edge, or a common physical path, is either entirely agreements or entirely disagreements because signs alternate in both fields. Each sign cell has at most two sites by the three-common-positive charge-three square test of the fivefold-path proof. Thus two, three and four such agreements support at most one, two and four edges, respectively; their bipartite path maxima are zero, one and four. An additional pair of disagreements contributes at most one edge and no path. These give the whole table even if a counted edge/wedge is not used by a maximum family.

The original arguments on ordinary products and shape can now be applied **after these local deletions**, not by silently assuming the whole graph lacks 026 or 125. On an undeleted family oriented through its common edge the only possible products are 0,2,4: absolute one cannot share two sites if unit, angle three has been removed, and negative two/four cannot agree on both edge ends if the acute difference is unit. An extra common tip forces ordinary four by the shared positive-pair prohibition at zero and the unit angle-two overlap count. The [clean-edge finite F7 model](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174), the [tax arguments](https://github.com/mxym/math/commit/c3d180cb4106f946ecdc3f053bb08a78268a8d19), and the [regular-edge test](https://github.com/mxym/math/commit/11699bb15a23e41bf7dc3db49a7dbadec87b5c3f) use just these local physical facts and the original rank-38 square-determinant space. In particular each equal-residue pair paid for in a retained family has ordinary product two and its only common physical sites are the unique edge ends.

As before 8316 physical wedges carry 96D records, at most five per wedge (three-common-positive sites are impossible even before any deletion). A good path protects its five mutually clean sources on each of its edges during deletion. If G is the number of edges containing a good fivefold path, then the table yields
```
12G >= 96D-33264-2O_2-O_1/2-P3.
```
The [protected-edge proof](https://github.com/mxym/math/commit/aa31a68cd40c5cc9fe8e5a8fa33e6edfe78d7dcc) gives clean incidence total at most 10395-2G+(2/5)Zpair. The table bounds the total possible removed incidences by 5O_2/2+3O_1/2+2P3. Combining gives the displayed unconditional rank-38 price. P3<=true026 uses uniqueness of physical unoriented pair differences ([016 Sidon](../2026-12-24-all-016-sidon/README.md)); the no-026 bounds for O_1 and O_2 are precisely the angle-one and tangent receipts cited above. This necessary inequality does not by itself exclude rank 38.

Run `node verify.js` for the per-pair elementary bipartite cost table and coefficient check.