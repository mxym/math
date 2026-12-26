# The old 26 sign coordinates bound four-edge unit splits by six, or three red-free

Zhang, Yongxian

At every rank, a genuine signed-unit 026 field with four same-shore edges on each shore has at most **six** genuine 018 splittings. Every red-free subfamily has at most **three**, even if true 016s occur elsewhere. Previous limits on these actual bins were ten and six. This result does not impose restrictions on other same-shore edge counts.

Fix one oriented unit field q. Use the [published four-edge shape](../2026-12-25-all-rank-026-four-edge-split-cap/README.md): if any split exists, each 13-point shore consists internally of four disjoint edges and five isolated sites. Every split shares the same height-three exterior site p, a leaf on the three-point side of a K(2,3) minus one edge. Write q=(q+w)/2+(q−w)/2 and orient each w by w(p)=+2. Then on its five exterior double sites w has three positive and two negative values; on the 26 old sites its entries form a word s of signs. Since w is neutral and perpendicular to q, each 13-coordinate shore of s has sign sum −1, hence six plus entries. At p's three old neighbors on each shore, s=−1 for every split, by independence of like-sign 018 shores. Likewise the two old endpoints of each monochromatic q edge have opposite s signs.

Fix a family of n such splits and sum their words, obtaining S. On a shore let a of the three fixed negative sites be on its four matching edges: no two can be mates. Their a mates have fixed positive signs. Each remaining matching-edge pair has opposite entries. The 2+a remaining isolated sites have sum of S coordinates exactly (2−a)n, since the matched pairs sum to zero and the 3−a fixed negative isolated sites contribute −(3−a)n. Hence on this shore
     
    ||S_shore||² ≥ (3+a)n² + (2−a)²n²/(2+a) ≥ 13n²/3.

For two distinct rows oriented at p, the squared 018 sum calculation in the published four-edge theorem gives w_i·w_j=6 (blue) or 14 (red). Since both have a +2 at p, the small field (w_i−w_j)/2 of cost 20 or 16 is unit. There are no exterior overlaps of opposite signs, and at least one overlap of equal signs. Thus s_i·s_j≤2 in blue and ≤10 in red. With R red pairs,
     
    26n²/3 ≤ ||S||² ≤ 26n + 2n(n−1) + 16R.

For R=0 this gives n≤3. In a family of seven, all word sums are odd. Each remaining matching edge pair contributes at least two, and the remaining isolated entries are odd integers adding to (2−a)·7. Minimizing the sum of their squares gives per-shore lower bounds 253,221,253,309 for a=0,1,2,3 respectively (or larger if a choice is not physically possible). Thus ||S||²≥442, forcing R≥11. But the red graph on these specifically oriented actual 018 endpoints (q+w_i)/2 is C4-free, hence sum binom(deg,2)≤binom(7,2). An 11-edge graph on seven vertices already has at least 24 length-two paths by balancing its degrees, contradiction. Any family of size ≥7 would contain such a seven-subfamily, proving the absolute claim. No assumption of an actual realization at six is made.

For rank 38 the usual unrestricted true-unit cap of 48 and red-free 22 yield a5≤48T−42T4+12g, or in the absence of 016 a5≤22T−19T4+6g, where T4 counts the four-edge true lines, T all true lines and g=G121. The nonunit populations use the [empty-two-double result](https://github.com/mxym/math/commit/63f34dc82c3e136d7de84d5a64dd6732f8a08ec6). Earlier exact true edge-stock inequalities for T4 remain valid. Run `python3 -I verify.py` for the underlying integer minima.

Independent exact replay PASS, seven-split shore costs 253/221/253/309 and red graph path-count contradiction.
