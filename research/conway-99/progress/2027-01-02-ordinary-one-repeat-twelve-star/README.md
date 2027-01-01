# A twelve-axis ordinary star with exactly one repeated square

Zhang, Yongxian

In a rank-38 SRG(99,14,1,2), select twelve ordinary 016 axes through a vertex x, and orient them positive at x. Suppose that through x exactly one alternating square is used twice, and every other square is used at most once. No restriction is made on the remainder of the graph or on additional axes, and no shell is assumed absent. There are 40 necessary wing diagrams. This is not a realizability statement.

A tip is one of the fourteen neighbors of x. The unique square repeated at x is x,p,z,q. On its two incident edges the loads (the numbers of the twelve underlying axes using the edge) are always **(3,4) or (4,4)**. Of the forty diagrams, 37 have every tip of load three or four; three have exactly one load-two tip. In the latter diagrams that tip is never p or q. Thus if the four vertices of a repeated physical square all have the stipulated local multiplicity in the same selected global family, all four edge loads are three or four and the load-three edges on its boundary form a matching.

## Completeness of the small diagram

The [rank-38 same-shore rule and signed 016 nucleus](../2026-12-28-rank38-ordinary-016-cap142/README.md) apply here. The 14 tips form seven mate pairs. Each field selects four negative tips (its block), no two mates. Two nonmate tips have exactly one common neighbor other than x. This is their unique label and is a nonneighbor of x: equivalently the 84 nonneighbors of x are indexed by the unordered pairs of nonmate tips, by their two neighbors on the star. Two blocks can contain the same pair only if both fields use the corresponding actual square. Thus the pair {p,q} occurs twice and every other pair at most once. Of the 84 nonneighbors, z is positive on both marked fields, exactly one other label u is positive on none of the fields, and the other 82 are positive once. Indeed any repetition in a positive field slot with x forces the full square in the two fields; the twelve fields have 84 positive slots away from x.

Write r_i for the load of tip i. Its unused nonmate pairs have degree 3(4-r_i)+[i=p or i=q], hence r_i≤4. The deficits 4-r_i sum to eight. If any load were at most one then at most six tips would have deficient load, and even including the two marked tips at most eight tips could have positive leave degree. Its leave degree of at least nine is impossible. With s tips of load two, the number of deficient tips is 8-s; a load-two tip needs at least six distinct leave neighbors, so s≤3. The only preliminary profiles are therefore s twos, 8−2s threes and 6+s fours for s=0,1,2,3. Put two markers on different nonmate tips; forget only permutations/reversals of whole mate pairs and the order of the two markers. This gives 360 arrangements. Choose an unmarked load-four tip as tip 0 with mate 1. Its four incident blocks partition the other twelve tips into four triples, none containing mates. For *every* arrangement all 4,960 such partitions are enumerated without symmetry pruning.

Complete the other eight blocks by their residual tip loads, prohibiting a repeated pair other than {p,q}, requiring {p,q} exactly twice, and requiring every nonmate pair incident to an unmarked load-four tip once. Branch on an unmet requirement with a smallest available candidate list; if a tip still needs multiple blocks, branch on its first selected candidate, not its only one. There is no search budget. This gives 2,416 labelled diagrams, themselves checked line by line. The verifier also checks that this whole set is exactly the union of the 40 declared full physical orbits, using only marked-load-preserving permutations/reversals of mate pairs. Classified by (s, marked loads), the numbers are (0,3/4):11, (0,4/4):26, (1,3/4):1, (1,4/4):2.

Join two blocks when disjoint. Their graph has 7−s edges: among 66 pairs of blocks the sum of the sizes of their intersections is 60+s, exactly one pair agreeing in two tips. Its maximum degree is two in 34 diagrams and three in the other six. Precisely two diagrams have a triangle of disjoint blocks, one triangle each.

## Actual remote signs and the charge-four field

For each nonneighbor y with label {i,j}, let p_y,n_y be the positive and negative multiplicities on our twelve fields. Then **n_y≤2 everywhere**, including at the uncovered label and the doubled label. The two fields at a doubled negative site must have disjoint blocks and no other common negative site. In fact if they shared another negative site, their two actual common neighbors would be shared positive sites by the same-shore rule. For every pair other than the marked pair only x is shared positive, and even for the marked pair the only possibilities are x and z, whereas the remote site is not adjacent to x. In particular, different twice-negative remote sites give different disjoint block pairs.

For the claimed cap two, the sum of the positive neighbor counts at y across the twelve fields equals 12+[y~z]−[y~u], since y has twelve remote neighbors. The sum of the negative neighbor counts therefore exceeds this by 4(p_y−n_y). The tips i,j already give r_i+r_j such negative neighbor incidences. Also every field positive at y needs four negative neighbors of its own, of which at most two are tips. Thus

    4 n_y ≤ 12+[y~z]−[y~u]−r_i−r_j+2p_y.

The generated load profiles give r_i+r_j≥5 everywhere and ≥7 at the doubled label. For the three cases p_y=0,1,2 this gives n_y≤2. Let k count the twice-negative remote sites: 0≤k≤7−s.

There is a stronger local restriction if n_u=2. It requires s=1, the label u on the load-two and a load-three tip, and adjacency u~z. The total negative neighbor count across all fields at u must then equal five, all supplied by its two tips. Thus no remote neighbor of u occurs negatively, in particular n_z=0.

The actual field Y=4d_x−Σf, with d_x=(3I−A)e_x, has charge four. At x it is zero, at a tip it equals r_i−4, and at a remote site it equals n_y−p_y. Its squared norm is exactly

    46 + 2(s+k+n_u−n_z).

Indeed the squared tip values sum to 8+2s. At remote sites Σn²=48+2k, Σp²=86 and Σpn=48+n_z−n_u. The only possible positive double is at u when n_u=2. If that happens, Y has exactly two negative doubles: the load-two tip and z. They are mutually nonadjacent and both adjacent to u. Otherwise its negative doubles, if any, can still only be the load-two tip and/or z. In particular no coordinate has magnitude greater than two; these are restrictions on actual Y, not on every charge-four field. The analogous [unrepeated-star diagrams](../2027-01-02-ordinary-unrepeated-twelve-star/README.md) are a separate case.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler. The program takes no external data beyond the declared 40 representatives in cores.txt.
