# Four unanimous signs: 243 tickets per genuine 018, with a sharp three-unit charge per exceptional key edge

Zhang, Yongxian

Write N for the number of genuine unoriented 018 lines; a7 and a8 count unordered pairs at the indicated absolute physical product. Orient a pair acutely. Let P count product-six pairs splitting their agreements 4:2 between the two shores, I the product-seven pairs splitting 5:2, and K the product-eight pairs splitting 5:3. At **every rank without genuine 016**,
~~~
3 P + a7 + 14 I  ≤  243 N + 6 a8 + 9 K .
~~~
In particular, if 020 is also absent, the right side is just **243 N**, replacing 378 N in the earlier [four-site bound](../2026-12-30-018-five-two-four-shore/README.md). The proof counts actual lines at actual keys; no fractional solution, original-chart normalization, or rank assumption is involved. This inequality alone does not exclude a whole graph or a support.

### Exactly 162 usable keys per line

Write d_x=(3I−A)e_x. An 018 has two independent nine-shores, with four opposite neighbors at every support site. Its nonzero values are ±1. Its norm is 18; a four-element subset D of either shore may be oriented positive. The independent support gives D_D²=116 for D_D=Σ_(x∈D)d_x, and D_D pairs to 28 with every mother positive on D. Call (f,D) **good** if every one of its nine negatives sees D. Each negative misses exactly five of the nine positive sites, so designates five four-subsets as bad. Two negatives have at most two common positive neighbors, and hence at most 9−4−4+2=3 common nonneighbors on that shore. Thus these bad keys do not repeat: exactly 126−9·5=81 good keys per shore, or **162 per unoriented line**.

For two mothers through the same D with product t, Q=D_D−f−g has charge four and norm 40+2t. At D it has four +1 entries. All integral fields of charge q have sum −11q, so the four entries already spend 8 of the budget ΣQ(x)(Q(x)+1)=Q²−44. This gives t≥6. Without 016 the [all-rank 018 support theorem](../2026-12-25-all-rank-018-slot-and-support/README.md) and the [angle-nine exclusion](../2026-12-24-018-A2-twelve-edge-excluded/README.md) leave t=6,7,8. Ten would give a genuine 016; at six, seven and eight the difference is signed-unit, hence there are no oppositions. At most five same-sign sites agree on one shore. Product eight would give a genuine 020.

At t=6 the budget is exhausted: outside D there are only zeros or −1. A mother-negative blind to D would give Q≥1 there, impossible; both keys are good. The pair cannot also agree at a fifth positive, as five positive agreements require t≥7 (use the same bound on five station columns). At t=7 exactly two units of budget remain. Each distinct blind negative consumes at least two; one common blind negative would give Q=2, spending six. Therefore **at most one of the two keys is bad**. If the pair agrees on a whole five-set C on one shore, the [five-key inverse](../2026-12-30-018-five-two-four-shore/README.md) proves that all its negatives on each mother see at least two elements of C. Removing any one point leaves a good four-key on both mothers.

### Local graph on the mothers of one key

Fix D; vertices are the mothers positive on it. Join a pair unless its product is eight. Call a joined edge special if the product is six or the pair agrees on five positives; assign weight 3 to special edges and weight 1 to other joined edges. The product-six edges in this graph are precisely 4:2 pairs and each has one such D. A 5:2 product-seven pair has five choices of D, always on its five-shore; a 4:3 pair has just one. With an underlying unoriented axis one always chooses its sign to be positive on D. Thus the sum of joined-edge weights over keys is exactly 3P+a7+14I.

We use only **within-clique** implications. Three mutually joined vertices have all three products seven: the charge-four field D_D−f−g−k has norm 2+2(t_fg+t_fk+t_gk)≤44, and mass at least 44. Equality forces the field to be 0/−1. A second common positive off D already gives value at most −2 (no oppositions); thus a special edge never belongs to a triangle. Every member of a triangle is good, since a blind negative cannot be canceled positively by another member. The [four-site proof](../2026-12-30-018-five-two-four-shore/README.md) excludes a clique of five using just these triple equalities: a station of D-degree two is impossible for five (some triple consists solely of users or solely of nonusers); every mother's nine negatives see D, summing to sixteen, giving 2x3+3x4=7, hence two triple and one four-neighbor, violating codegree two. These conclusions do not require product eight to be absent *outside* the clique.

Bad vertices form an independent set in the joined graph; every neighbor of a bad vertex is good, uses weight 1, and its neighbors there form an independent set (a triangle through it was excluded). If there are no exceptional product-eight pairs, every special edge is an isolated two-clique with two good vertices; an ordinary two-clique has at least one good vertex, and a three- or four-clique is all good. The joined weights are therefore at most 3/2 per good vertex. This yields the no-020 result.

### Charging product eight on the full domain

For one key let m be its number of vertices, g good and b=m−g bad; let x be the count of unjoined pairs. Add three to each joined-edge weight and assign zero to unjoined pairs, giving weights 6 or 4 on joined edges. It is enough to bound their new total by (3/2)m²−(3/2)b: subtracting 3(binomial(m,2)−x) then gives at most (3/2)g+3x in the original weights.

On any set of n vertices the new total is at most 3n²/2. More generally take nonnegative vertex masses summing to n, and weight each edge by the product of its ends' masses. For two positive-mass nonneighbors the expression is linear under transferring mass between them. Move all mass to a better one, repeating to a clique. A weight-six edge lies in no triangle, hence contributes at most 6n²/4 on a two-vertex clique. An ordinary clique of size at most four contributes at most 4(1−1/4)n²/2 by Cauchy. This proves the general bound and covers b=0.

For b>0 let d be the largest degree of a bad vertex. If 4d≤3g, the good-vertex bound plus all bad incidences gives at most 3g²/2+4bd≤3m²/2−3b/2, since b≥1. Otherwise choose a bad vertex attaining d, with its independent set of d good neighbors, and put r=g−d, so d>3r. The good-good weight is at most 6dr+3r²/2; mixed weight is at most 4bd. Twice the gap to the target is
~~~
3d²−6dr−2bd+6rb+3b²−3b
 ≥ (d−b)²+2b²−3b+6rb .
~~~
This is nonnegative if b≥2 or r≥1. For b=1,r=0 the original gap doubled is d(3d−2)≥0. This proves the required charge on every actual key, regardless of its population.

Finally each product-eight pair has exactly 4:4 or 5:3 agreements, since six on one shore is impossible. It is unjoined on respectively two or five keys. Consequently Σx=2a8+3K, proving the full inequality.

The unbounded-size graph estimate is analytic. Run `python3 -IB verify.py` for an independent small-graph check, and checks of the degree and local arithmetic.
