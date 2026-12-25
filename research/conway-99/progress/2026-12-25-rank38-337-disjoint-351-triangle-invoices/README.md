# Two disjoint, unmarked 351 populations forced by actual 337s, even with no zero prisms

Zhang, Yongxian

Let B be the number of true charge-three norm-37 fields on a hypothetical SRG(99,14,1,2), and let Θ=sum_b t_b count all-negative physical triangles of these fields with field multiplicity. Assume there is no true unit 026, as on the rank-38 no-raw-016/026 face. Work on the original graph, with actual integral charge-three norm-51 vectors denoted raw351 (these are not required to be signed units). No zero prism, no negative triangle, and no special residual direction is assumed to exist.

## A second family whose field alone decodes its source

For a 337 b choose a graph triangle F with two negative sites and one zero site z, and set y=−1−b−D_F, D_F=(3I−A)1_F. In the centered notation x=b+1/3, a_F=D_F+1/3, one has x·a_F=−7, so y+1/3=−x−a_F has square 26+28−14=40; thus y has charge three and raw square 51. On F its values are −2 at z and −1 at the other two points. Outside F,

    y(i)=d_F(i)−1−b(i),       d_F(i)∈{0,1}.

It has no positive double; the possible further negative doubles are precisely the old positive roots missing F. Conversely a physical raw351 y with an (unordered) triangle whose values are −2,−1,−1 recovers b=−1−y−D_F. The centered product of y+1/3 with a_F is 7(1−4)=−21, so the new norm is 40+28−42=26. It is an actual integral charge-three field of cost 37, hence a true signed-unit 337. On F it has the required signs.

There cannot be two such triangles in any y. Use one to reverse to b. At the original z, any other triangle with two −1 sites in y lies entirely outside F except for z, since each edge has a unique triangle. Its two ends see F via z, so the reverse b has +1 at both ends, impossible because the two positives of a 337 are nonadjacent. At any additional negative double p, p is an old root blind to F. Every y=−1 neighbor of p is then an old b-zero: old negative neighbors give y≥0 outside F and the other positive is not adjacent to p. But the four b-zero neighbors of p are independent in the absence of unit026. Thus there is no such triangle at another double either. This establishes an **unmarked bijection**, not merely a bound by the number of negative doubles.

Each b has 45 negative edges; six have a positive cap, because each positive link has three negative-negative mate pairs and four mixed pairs. Three edges for each negative triangle have a negative cap; the remaining 39−3t_b have a zero cap and correspond one-to-one to the chosen F. The new unmarked family therefore has exactly 39B−3Θ members.

## Why these 351s are disjoint from the negative-path family

The [induced negative-path inverse](../2026-12-22-337-raw351-blind-path-stock.md) gives exactly 77B−3Θ *different* raw351s with an induced (−2,−1,−2) marked path, also unmarked-injective. Indeed the negative degrees are 2,3,4 on 17,16,2 sites, giving 77 length-two walks with unordered ends per b, of which 3t_b have adjacent ends.

No new triangle output can contain such a path. Its negative doubles are z and the blind old roots, all pairwise nonadjacent. A common neighbor of z and a blind root is outside F, reaches F, and cannot be old positive (the roots are nonadjacent); its y-value is ≥0. A common neighbor of two blind roots is old negative by the no-unit026 hypothesis and lies outside F; its y-value is again ≥0. Thus no available pair of negative doubles has a negative middle site. This proves the entirely actual stock constraint

    G351 ≥ (39B−3Θ)+(77B−3Θ) = 116B−6Θ.

For t_b=0, each individual field needs 116 distinct outputs; they cannot coincide with the outputs of any other source in either family. This includes J_b empty. If Θ=0 and B≥12406 the necessary number is ≥1,439,096.

A separate exact, disjoint supply comes from a pivot at value −3. For such a y the field f=y+d_i has charge four and cost 51+23+2(−21+6)=44. Its sum is −44, hence every entry of f is 0 or −1, and f_i=0. All other entries of y=f−d_i are at least −1. Conversely each of the 55 zero sites of any raw444 f yields such a unique y, so one may **add 55G444** to the right side. Neither of the two former families has an entry below −2. This auxiliary price is not needed for the entry benchmark.

## Original rank-38 coordinates and the limitation of the total shell

Raw351 is nonnative since 9·51−11·9=360 is not 0 modulo 7; its unrestricted W average is multiplied by 344 (not the native C multiplier). In the [public station-chart convention](../2026-12-22-337-raw351-blind-path-stock.md#rank-38-atlas-normalization), the new three-station orbit is atom3957, canonical [T3,W,(−3,37,0,1,1)], with 693=3·231 physical choices for the distinguished zero cap in the original triangle. The old path orbit is atom3488, canonical [T2,W,(−3,37,1,1,1)], with 8316 physical choices for the center and its unordered nonadjacent ends. They obey

    344·693·atom3957 = 39B−3Θ,
    344·8316·atom3488 = 77B−3Θ.

The novelty is disjointness **on forgetting all marks**, which permits adding these incidence counts against the number of physical 351s. Those site equalities in isolation must not be counted again as new evidence against existence.

To recover G351 itself, average over one nonedge and sum the two labelled site values. Valid values run from −3 through +2: +3 (or more) shifts to charge two below its floor 22, −4 (or less) shifts to charge four below its floor 44. A −3 can neither coexist with a second −3 nor with a +2, by the 444 pivot above. With indices in order −3,−2,−1,0,1,2, sum the W atoms in the following symmetric table over **all ordered pairs of entries**, ignoring dashes, then multiply by 344. There is *no* factor 4158 in this total-shell formula, since every original field is seen at every nonedge. The table is equivalently the sum of six single-site W sectors.

    --- 324 349 250 251 ---
    324 350 375 279 281 282
    349 375 388 309 310 311
    250 279 309 211 212 213
    251 281 310 212 214 215
    --- 282 311 213 215 216

**Scale check, not a bound on realized graphs.** A numerical LP probe using the public 138-coordinate necessary station inequalities, conditional no-026 rows, raw016=raw026=0, Θ=0 and B≥12406 gives an admissible total-shell range roughly 365 to 443 **million**. A separate 221-coordinate upper-side probe also remains around 439 million. These floating-point relaxation values are not claimed as exact mathematical extrema or graph-construction evidence. They show why the 1.44-million price must not be reported as a contradiction. Finer double and path structure or another actual scarce recipient is needed.

Replay: `python -I verify.py`. Optionally pass the published station-atlas tar.gz (containing atom-index.json.gz) to recompute and cross-check every orbit in the table exactly. No numerical solver is used in the verifier.

