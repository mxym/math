# The ordinary light graph is triangle-free and has local degree at most two at every station

Zhang, Yongxian

Assume rank 38, with arbitrary palette. Join two distinct ordinary 016 axes when they share an actual alternating square and have absolute product two. This graph contains **no triangle**. For any actual station x, retain only ordinary axes nonzero at x: the resulting induced light graph has maximum degree **at most two**. These statements count both near and far light pairs, not all ordinary pairs of absolute product two.

## Exact domains

Use the [physical 016 host](../2027-01-01-ordinary-light-degree-four/README.md): fix its signed sixteen-site core, enumerate all 1,820 physical outside hosts (163 orbits), and orient each light partner to positive product two with the fixed root. It then agrees on its shared square, has one opposite intersection of each sign and no other common site. A slot specifies all these six named sites and their signs. Two different light partners cannot occupy an identical slot: they would have at least three agreements in one shore, contrary to the [same-shore rule](../2026-12-28-rank38-ordinary-016-cap142/README.md). The two opposed points are physically adjacent for 48 slots (near), nonadjacent for the other 32 (far).

The [far matching](../2027-01-01-ordinary-far-matching-662/README.md) says that no two far edges of the light graph meet. Thus a three-cycle would contain a root with two near partners. The signed host search tries all near singletons and their compatible unordered pairs in every host. Its necessary tests require ten further physical sites per partner, the signed reverse-host boards and the true 123s of each near edge, as in the linked host source. Only physical stabilizers of an entire host are used; unknowns are retained. For every surviving pair require the two satellites themselves to be light: their (++ , -- , -+ , +-) intersection counts must be (2,2,1,1) **or** (1,1,2,2). Neither their product sign nor the common square is fixed by the root. The final search is the ordinary-edge, full six-plus-four height-two-neighbourhood search; the cycle test is precisely the two extra lines in cycle.cpp relative to three.cpp. No surviving case or unresolved search is accepted as an exclusion.

For the station assertion, any counterexample consists of a root and three light partners all nonzero at one site. At most one partner is far, and the [one-far/two-near exclusion](../2027-01-01-ordinary-one-far-endpoint/README.md) rules out exactly one. Thus use three near partners. For each host generate all triples for which the three necessary pair keys survived, and whose three six-site intersection masks on the root have nonempty intersection. The common station may lie on a square or be one of the two opposed points, independently for each incident pair. Apply the simultaneous signed and companion tests and final exact height-two rows. No mutual product, square coincidence, or fourth outside axis is assumed.

Run `python3 -IBu verify.py` with standard Python and g++/C++17 (no network, data download, external solver or precomputed survivors). The driver checks whole-domain orbit coverage at each stage. When a branch limit is hit it retains the case; the final two empty survivor assertions are necessary for success.

## Local consequences on a physical edge

Fix an actual edge e=ab. Let r be the number of ordinary axes through e, oriented + at a and - at b. Let h, l count unordered heavy and light pairs whose shared square contains e; let n count near light pairs with opposed edge e. A common physical edge for two ordinary axes is either all agreement or all opposition in the positive-product orientation. Consequently the light graph on these r lines has l+n edges. It has maximum degree two and is triangle-free, whence l+n <= r.

Besides b and the unique common neighbour of a,b there are twelve neighbours x of a. For each, the other common neighbour y of x,b determines the unique square a-x-y-b; these twelve squares are distinct. Each of the r ordinary axes uses three of the twelve x. If two axes choose the same x, then with the agreement at b the same-shore rule forces the whole square on both axes. Conversely each heavy/light pair with its square containing ab uses exactly one common x. Let beta(M,k) be the minimum sum of binomial(t_i,2) at k nonnegative integer populations of total M (balanced sizes). Therefore
~~~
h+l >= beta(3r,12),       h >= beta(3r,12) - r + n .
~~~
More precisely, suppose p of the r axes have *two* full core squares on e and the remaining axes have three (the two edge types of the ordinary core). For each of the former, the third selected x is a singleton position that can participate in no full occupied square on e: any other axis choosing it forces a full square on the original axis as well. These p different slots are therefore unavailable to the full squares, whose occupancy sum is 3r-p. This proves h+l >= beta(3r-p,12-p); if p=12 the only permitted residual total is zero. Globally, summing p over physical edges gives 16D, since each ordinary C8 core has sixteen such two-square edges (and sixteen three-square edges).

In particular if genuine 024 is absent then h=0, since heavy ordinary pairs have a true 024 difference. At seven occupants beta(21,12)=9>7; seven cannot occur even as a selected subset. Hence **r<=6 on every edge**. At six, beta(18,12)=6 forces n=0 and l=6. A simple triangle-free graph with six edges, six vertices and maximum degree two is a single six-cycle. Each of the twelve slots is used once or twice; exactly six are used twice, all on the six distinct adjacent pairs of this cycle. This does not exclude that six-cycle.

## Simultaneous higher-load inequality

Write l(F,e) for the number of light partners of F whose shared square contains e. This is at most two by the common-station theorem. The number C_e of ordinary axes with l(F,e)=2 satisfies C_e>=2l-r by summing degrees. Put b4 for the global count of heavy pairs.

At a root F consider the at most three light partners, by the [unrestricted degree-three theorem](../2027-01-01-ordinary-light-degree-three/README.md). If their shared squares with F are distinct, each pair of squares has at most one common edge (two common opposite vertices determine the square by codegree two). If all three pairs shared an edge, the three intersection edges would be mutually vertex-disjoint, since a common vertex would be on all three partners and F. Each two of these three disjoint edges belong to one of the squares, thus the three positive ends and three negative ends of the intersection edges would form a K3,3, contradicting codegree two. Thus there are at most two relevant edges for F, and if there are two, they are opposite on one shared square. In fact the bound is max(0,deg(F)-1).

If F has two partners on the same square, no third partner can meet that square, by the station theorem. The repeated square then gives four edges. The two partners form a heavy pair, since they occupy the same square and light triangles are impossible. No two repeat-centres can charge the same heavy pair: it determines its square, and at four occupants the [four-/five-occupant square bounds](../2026-12-31-ordinary-fivefold-square-all-dark/README.md) allow at most two light edges on the entire square, while at five there are none. Two different repeat-centres would require four distinct light edges on this square. Thus the total excess over two edges per centre is at most 2b4. Exact combinatorial checks for the per-root assertions are in `python3 -IB corollary.py`.

As sum_e h_e=4b4, these observations imply the whole-palette rows
~~~
sum_e max(0,2 beta(3r_e-p_e,12-p_e)-2h_e-r_e) <= 2D+2b4,
sum_e max(0,2 beta(3r_e-p_e,12-p_e)-r_e)       <= 2D+10b4.
~~~
The second follows from the first by adding at most 2h_e per term. Dropping the correction p_e gives weaker necessary inequalities. An edge with h_e=0 and r_e=6 requires two *different* shared squares at each of its six axes: two light neighbours on the same square would have a heavy edge through e. Therefore at most two such edges pass through any ordinary axis, and if there are two they are opposite edges on a common shared square. There are at most floor(D/3) such actual edges overall, without a palette restriction.

A palette-free refinement uses Bn, the number of global far light pairs. Their 2Bn distinct endpoints have total light degree at most two, so without repeats they supply at most one relevant edge each. A repeated centre of degree two has excess three over this one; a repeated centre of degree three, excess two over its bound of two. Thus 2D+2b4 can optionally be replaced in the first convex row by 2D-2Bn+3b4. Or on just the heavy-free edges discard all repeated centres entirely: such a centre cannot supply a relevant heavy-free edge, since the two other occupants of its twice-used square are heavy and its third square is disjoint. This gives, simultaneously,
~~~
#{e:h_e=0,r_e=5} + 6 #{e:h_e=0,r_e=6} <= 2D-2Bn .
~~~
Indeed beta(15,12)=3, hence one two-light centre is required at five occupants, while six are required at six. A far endpoint can participate in at most one of these counts. This last row uses no separate debit for b4.
