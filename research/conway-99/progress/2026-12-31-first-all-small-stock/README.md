# A joint four-shelf lower bound in the whole first entrance

Zhang, Yongxian

Consider a hypothetical rank-38 Conway graph with at least one signed-unit 018 and no signed-unit 026. Let (d,x,y) count *unoriented* actual 016,020,024 axes, S=d+x+y, and let G be the actual number of positive-charge genuine 226 fields. Then
~~~
S≤7 forces G≥40; if d≤5 it forces G≥96, and if d≤3 it forces G≥237.
In particular 2S+G≥16 without any other marker or native-Hoffman hypothesis.
~~~
At S≤7, d=6,x=1 the stronger bound is G≥47; at (8,0,0) it is G≥19. Thus lack of genuine 226 requires at least eight actual undirected short axes, and not eight all-016 axes. These are joint inventory exclusions, not a closure of a whole positive-marker support.

The original221 target is H=2S+G. Each row below is separate; the first two already cover the entire S≤7 slab. An upper endpoint also applies if the corresponding inventory is smaller.
~~~
S limit    d       x      y        H≥     nonzero multipliers
7          0..5    0..7   0..7     110    135
7          6..7    0..1   0..1      54    130
7          0..3    0..7   0..7     251    128
7          6       1      0         61    112
8          8       0      0         35    125
~~~

**026-free is not raw-026-free.** We use the [six short pair transfers](https://github.com/mxym/math/commit/5309c0cd665f686d59258d4491bca275d3978b79) to remove angle five between two genuine 018 lines. All boxes below are physical unordered triples counted once; a pair of given short axes determines at most one such box by the [all-rank linearity theorem](https://github.com/mxym/math/commit/994bc88fd9117bbe41bf00b6dd406fec150b8537). Let V=(20,22,30), T=(20,24,28), B=(20,20,32), P=(16,20,36), X=(16,24,32), W=(16,22,34) denote their counts. A box with two equal lengths contributes twice on that short shelf.

**The finite 020 table survives an ordinary 016.** At a fixed genuine 020, splitting midpoints have squared norm 13. A pair with real midpoint absolute product 2 or 5 gives respectively V or P; these have the *same* signed F7 alternatives ±2. Finite product ±3 counts B, ±1 counts T. These exhaust the possibilities by the short-pair shelf. After removing T pairs the [275-pivot 020 table](../2026-12-29-020-local-polytope/README.md) therefore applies to the merged V+P category without assuming d=0. In particular if x≤7 and y=0, its lower bound of seven finite-±3 incidences on eleven splits contradicts B≤x−1 per root, so each genuine 020 has at most ten splits. For the general bin write u=max{k:l_k≤max(0,x_hi−1)} using that table's lower ledger, and write b,e for the incident B,T counts at one root. Then b≤x_hi−1 and e≤y_hi by physical linearity. If m are its splits, Turán gives e≥β(m,u); after removal of at most e split vertices we can select exactly n=max(0,m−e) splits with no T-pair. Thus l_n≤b≤h_n+binom(m,2)−binom(n,2)−e. Summing the four counts recovers (a8,2B,T,V+P). The code uses all integer rows of this relaxation, not simulated graphs.

At a fixed 024 the other exceptional products are precisely X and T, with at most min(d_hi+x_hi,S_max−y_lo) such pairs: each uses its own short axis. A completely orthogonal family has size at most 5 (the [stronger four bound](https://github.com/mxym/math/commit/896174beed4b0b5aea588df9fee41da669723779) is not needed). Every nonexceptional pair yields two further different 024 axes and neither can repeat, so 2(binom(m,2)−e)≤y_hi−1. These prove all 024 local tariffs. Globally P≤dx, 2B≤x(x−1), T≤xy. Fano pairs pay 020 or 024 (the 026 alternative is unavailable), hence F(F−1)≤2(x+y). The code uses only upper bounds for products, and integer tangent lines for the quadratic price.

**Ordinary 016.** At a fixed 016 the at-most-[nine crossing-eleven splits](https://github.com/mxym/math/commit/5ba15cb7b455acc1514dd0987d9c7ac1da0a603e) use eight native half masks, at most twice each. There is at most one crossing-twelve split without a true 026. If n is the total and r is the number of repeated crossing-eleven masks, n≤10, n−r≤9, 0≤r≤min(4,floor(n/2),x_hi). Indeed a repeated mask costs a P box and a different actual 020 at this root, but not every P box is assumed to come from a repeated mask. For x_hi≤1 the only extra split beyond nine needs a P box; W+Z counts only orthogonal and (16,22,34) pairs, where Z counts all (16,28,28). If n=10 there are at most 44 such pairs (one costs P); if n≤9 at most 36. This proves the stated 016 count prices in the verifier.

For the sharper orthogonal-pair prices let z count the orthogonal pairs at this root (summing to Z over all ordinary 016). By the [five-orthogonal theorem](../2026-12-29-016-orthogonal-five-all-palettes/README.md), either there is no orthogonal five or there is a five with crossing-twelve and exactly one of two *disjoint* sets of four eleven-masks. With no five, z is bounded by the balanced four-partite Turán graph. Deduct one when at least three parts have size two or larger: equality would give an induced complete tripartite 2+2+2. Its six vectors reduce mod seven to a nonsingular Gram with three off-diagonal 2-by-2 blocks (squares 14=0, each nonorthogonal real product has absolute value at most six). They belong to the dimension-five perpendicular of the nonisotropic ordinary 016, contradiction. In the other case fix a five. The other n−5 splits lack a crossing-twelve member and induce at most Turán(n−5,4) orthogonal pairs. A vertex outside linked to four of the five must replace the *same mask* in that family: if the unique crossing-twelve is omitted the new five has no crossing-twelve; the other mask pattern shares only the crossing-twelve. At most r outside vertices can do that. Hence the crossing contribution is at most min(4(n−5),3(n−5)+r). Take the larger of the two cases, denoted Zmax(n,r). Our integer inequalities have nonnegative a,b, and sum
~~~
2z ≤ max(2 Zmax−a n−b r) + a n + b P_f
~~~
over actual roots f. All bounds are on real boxes, not mere residue pairs.

**Other actual inventories.** At each 022 root the exceptional pairs are V and W, at most min(d_hi+x_hi,S_max−y_lo) by linearity. Apply the [all-016 overlap theorem](https://github.com/mxym/math/commit/31f59b78a1efd74fe700cccdab6cb4dd1a68fd05) with its corresponding error coefficient min(26,15+min(d_hi+x_hi,S_max−y_lo)). The total binomial at this root type counts 2(U0+U1)+V+W. For native 028, use its [seven-split tariffs](https://github.com/mxym/math/commit/199d148415e476f1c2a79ff9d242a65b8163565c). Also m≤3+3b+E at each such axis by deleting the nonorthogonal E pairs (b marks a nonunit native 028); their aggregate E counts T0+z0 with both possible end incidences of (16,28,28) included. The native nonunit population is at most 6S0−E0 by the cited 123 transfer. Only the actual marked quantities are used, not the vanishing of some raw high shell. The remaining local 137,236,339,446 atom/neighbor prices are the [full-palette original221 construction](../2026-12-30-first-short-marker-alternatives/README.md); the same exact finite shape checks are replayed for each used price. When x or y vanishes, only its corresponding actual pair/small-neutral absence conditions are used.

Run `python3 -IB verify.py` in the checkout (or supply the six upstream paths as in the linked original221 proof). Five independent rational identities reconstruct all 630 nonzero multipliers, with sign checks and integer ceilings. The last step exhausts the nonnegative integral bins with S≤7.
