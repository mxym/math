# A graph-wide choice between actual 135 transfers and genuine nonliteral native 339s

Zhang, Yongxian

Work on the final rank-38 six-support face {016,020,125,127,226,337}. No assumption on negative triangles is made. Let H be the number of original-native 22-cocliques. Let F count the **distinct** genuine unit135s of the form b+1_K, where b is an actual true337 and the actual native 22-coclique K contains none of its two positives and twelve of its negatives. Let J count the **genuine unit** original-native 339s except the 231 literal triangle stations. Charge-positive fields are counted with their positive-charge sign. In particular positive doubles and negative doubles never count in J, regardless of their populations.

* For each actual native K let M be the number of its 337 sources above. Then
  **44647772629663 J + 400033663479 M ≥ 1165222761096028.**
  Thus M+111J≥2897 (111 times the ratio of the M to J coefficients is below 1), M=0 forces J≥27, J≤19 forces M≥793, and J=0 forces M≥2913.
* When H=0 the separate 138-coordinate row gives **J≥56859863320/2908474233**, hence **J≥20**.
* Without any hypothesis on H, **F+111J≥2220**. If F=0, J≥20. If J≤19 then H cannot vanish, and F≥793; if J=0 then F≥2913. Indeed M≤F for any single K by the injection b↦b+1_K; if H=0, F=0 by definition. No cross-block uniqueness is claimed. The previous raw extra339 stock L includes single-negative-double marks which cannot pay in these inequalities. This is an alternative between realized populations, not an exclusion of the six-support face. If every 337 is negative-triangle-free, every counted 135 target also is, since its negatives are a subset of those of its source.

## The unit count and a triangular atom

Write L=C339−231−22H, T=C123−99, E=693 atom770 (positive edges among the native nonstation true123s), Q=99 nonneg(C,(-4,46,-1)). Then **J=L−Q**, and the number of the J with three independent positives is exactly

    J − T − E + 693 atom3803.

Here is the full disjointness check. For charge three/cost39, the coordinate budget is Σg(g+1)=6. A +2 consumes it all, and these marks are precisely the 22H Hoffman shifts. A negative value at most −3 shifts up at the site to charge 4 of cost at most 32, impossible. Adding d_r at a −2 produces cost46 charge4 with +1 at r, consuming all its budget of 2. Thus there is only one negative double, both original positive sites are adjacent to it, and no positive-double mark has a negative double. Conversely a negative-double coordinate flag is one field; under this station shift its atlas label is exactly (-4,46,-1), hence Q. Literal triangles are units and distinct from these.

The nonliteral native raw339s with a positive edge are in bijection with true native123s bearing a negative edge; their count is T+E by the [positive edge transport](../2026-12-21-native028-positive-edge-high-shell-transport/README.md). In brief, subtract the two positive edge stations; in the reverse direction add them at the negative edge. Literal triangle inverses and single stations are omitted. A nonliteral true339 cannot have two positive edges: a triangle gives the literal station, and a positive induced three-vertex path gives a nonexistent native014 after subtracting the three path stations. So every counted positive edge is unique.

For a negative-double mark with an edge between its two positives, the edge and the −2 pivot form a triangle, by the preceding row of its +1-pivot charge4 shift. Conversely a triangle with specified coordinates (+1,+1,−2) selects just such a mark. On 1,386 ordered physical triangles each field appears twice, by swapping the positives. The triangular atom is therefore multiplied by 693. Its canonical atlas key is (T3,C,(-5,57,1,1,2)), index **3803**: starting from charge 3/cost 39 at (+1,+1,−2), reduce by the three station translations and a charge fold; compare under the six permutations and sign. Optional atom-index replay below independently checks this normal form. Removing these negative-double positive-edge cases from T+E proves the displayed expression for the edge-free genuine-unit population. Its nonnegativity, not any conjectured abundance of that subpopulation, is used.

## Joining the two cones, without assuming F=0

Use the [fixed-block angular cone](../2026-12-21-hoffman-fixed-native-n12-general-extra/README.md): 179 axes, 192 equalities and 476 inequalities, graph-wide (G) and original-native (C) normalizations with s=(-b(K)−4a)/7. A true337 with s=0 is precisely the required N12 source; the all-graph angular count is M. Use the [original 138-axis cone and unconditional native fields](../2026-12-21-native339-empty-Hoffman-four-six/README.md) with face-valid physical rows as in the [six-type archive](../2026-12-21-rank38-final-six-stock-bounds/README.md). Do not impose an L=0 equation, T=0 or E=0. In particular the D lower bound is the unconditional D−140I+2R≥0 for oriented *unit* 028 inputs against the full raw positive-single-edge inventory, as justified in the [no-K proof](../2026-12-21-no-native-hoffman-global-extra-and-135/README.md). The other named bounds used include G014≤4,G123≤805,I≥790 where selected. All multiplying signs are independently checked, and only C014 can have a positive residual among the angular scalar-basis coordinates (it is zero on the face).

On the direct sum of the 179+138 axes, impose 21 equality rows equating each original 21-axis scalar coordinate in the angular layer to its **same-named original-site vector**, not an extension average or a newly normalized count. Other 138 coordinates are unrestricted as variables in the replay: their final residual is zero identically, not merely nonnegative. The kernel is coupled through these physical counts, not by independently combining the two previous optimum values. After moving the M coefficient to the target the main proof uses 256 nonzero terms (140 angular equalities, 57 original-site equalities, 14 of the bridge equalities, six angular inequalities and 39 original-site inequalities). All 179 residuals on the angular side are nonnegative. The archived historical row label ae:192 has coefficient −400033663479/44647772629663 in the discovery array. The verifier **explicitly deletes it**, puts its opposite times M on the target, and verifies the identity with no hypothesis about whether M vanishes.

The H=0 branch uses 62 equality weights and 44 positive original-site rows; its exact identity is J+(1235734067/59356617)H≥56859863320/2908474233. Unlike a fixed-K proof it does not introduce a block H=0 could not possess.

## Verification

Run

    python3 verify.py PATH/TO/station-atlas.tar.gz PATH/TO/rank38-135040-transfer-reduced.json.gz

The first file is the published five-support-54 angular atlas (SHA256 106053d67cff76f826801be417bd8bd93917487cdc6b2d6438704e87d94995d5). The second is the published full 138-coordinate atlas (its decompressed JSON has SHA256 a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459 here). To audit every stored geometry recipe, append `--recipes` followed by the previous empty-Hoffman inventory's certificate.json and the final-six-stock archive's physical-rows.json.gz. See check_atom.py for the signed station normal form of atom3803, using the public original-site atom-index.json.gz. The optional second angle target, if supplied separately, uses `--ext dual-ext.json.gz` and applies only when L=0. All verification uses Python's standard library.

The [exact replay bundle](hoffman-unit339-or-135-replay.tar.gz) has SHA-256 `d1ae4b63df017b9d0acfb381c4966366be85eff5c9d483c46278d292104e486f`. Both branches, the 56 physical recipes, and the raw triangular atom normalization were independently replayed.

### An optional extreme-angle bound when L=0

For an actual fixed native block \(K\) with empty extra native339 stock, at most **8,502** true337s have both positives and no negatives in \(K\). This is the angle \(s=-2\); the exact upper endpoint is \(22381851127/2632329\). The optional mode adds the \(L=0\) equality and its already proved \(4\le H\le6\) bounds, without assuming triangle-free negative shores. Place [dual-ext.json.gz](dual-ext.json.gz) beside the verifier and pass `--ext dual-ext.json.gz` to replay the 259-term certificate. Its SHA-256 is `f70daf552cccc4355c1b1c585f98741217a1b52ef501a989c87f116237ac0129`. This optional bound does not restrict the general-L result above.
