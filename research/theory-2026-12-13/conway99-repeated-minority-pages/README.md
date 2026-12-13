# A four-page support must meet the triple, and a split forbids a repeated minority page

Work in an SRG(99,14,1,2). A line is a triangle, a grid is an induced 3 by 3 rook graph, and a degree-four line K=xyz has exactly four grid **pages**, numbered 0,1,2,3. At a root t on K there are seven lines through t. Apart from K, four are the perpendiculars in the four pages and two are outside axes. An outside axis **supports** page i if the axis and that page's perpendicular at its root make a grid, called the satellite at that root.

**Theorem.** Suppose the outside axes U,V at x support 0,1,2 and 3 respectively. Let an outside axis Y at y support 3. In the crossing matching between groups x and y (defined below), at least one of the two sites of Y matches a site of U. If exactly one does, the two x-labelled children of the satellite T on Y and page 3 have **different** minority pages.

More explicitly, write U={u0,u1}, V={v0,v1}, Y={w0,w1} for the off-root signs. Full matching to V means the images of w0,w1 are v0,v1 in either order. A split means that for arbitrary a,b in {0,1} these images are u_a,v_b in either order. The unmatched labels are then u_(1−a),v_(1−b). The case where both Y signs match U is not treated. The statement allows further supports. It assumes neither a total grid count nor any symmetry. In the explicit registration of the [earlier packet theorem](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a), without requiring either z support, this rules out six of the 18 packets of T. The twelve different-minority packets are not excluded here. This does not exclude a B point or the graph.

## 1. Coordinates

We recall the facts used from the [four-page argument](https://github.com/mxym/math/commit/6994483e7935b6d02c9c8a2bcec2c08aa0c71f42) and the packet theorem. Adjacent points have one common neighbour, nonadjacent distinct points two. A point outside a grid sees it exactly once: its internal pairs already use all their common neighbours, and its 90 outgoing edges cover the 90 exterior points. A pair of axes specifies at most one grid, since the off-axis points are the forced second common neighbours of their parent pairs.

At each root t of K let V_t consist of its twelve neighbours off K. These three groups are disjoint and each consists of six adjacent pairs, called the signs of the six non-K axes. Between any two groups adjacency is a perfect matching: the two common neighbours of a site and the other root are its own root and precisely one site in the other group. The matching preserves each page's two-site visible pair, hence matches the four remaining hidden sites to the four hidden sites at the other root. Axis names can denote their two off-root sites.

The 60 sites D outside K and the three groups see two sites of each group, from distinct pairs. Their visible contacts consist of one site per page by projection, leaving exactly two hidden contacts. Write f(i) for the root group where a point sees page i.

In the satellite T on Y and 3, the four sites off the defining axes are its **children**. They lie in D by projection onto page 3. Conversely a point of D seeing one sign of Y and one visible sign of group y in page 3 is a child of T: its parents have only the root and this child as common neighbours. The same characterization holds in all satellites.

Each T child has one further hidden contact in either group x or z. These contacts are exactly the two x sites and two z sites not matched into Y, once each: each such site must project to a child, and each matched site already projects to its mate in Y. Thus the children labelled by these other sites split two and two. For an x-labelled child, its remaining group-x contact is visible in a single page i among 0,1,2, its **minority page**. The two other pages project to z. Define the minority page of a z-labelled child analogously. As in the packet theorem, for any i among 0,1,2 exactly two children have f(i)=x: the two visible sites at x on page i must project onto two different children. Therefore the two minority pages with multiplicity at x equal those at z.

If a T child also lies in a satellite at x on a different page i, the two opposite hidden signs match, and the diagonally opposite T child also has f(i)=x. Briefly the grids intersect only at the shared child: a second common child would give a common parent or, via both common neighbours, adjacent common children. The four nonneighbours of the common child on either grid match bijectively by projection. Roots match; the opposite visible signs cannot meet one another or a hidden sign, so must meet the opposite children on the other side, leaving the opposite hidden signs to match.

## 2. Four distinct places among six

If Y matches V completely, both x-labelled children use U. Each also lies in the U satellite on its minority page, so the opposite U sign would match Y. This contradicts full matching to V.

Now let Y meet U and V once each in the crossing matching. Denote the two x labels not matched to Y by u in U and v in V. Suppose that their two children have the same minority page i; let j,k be the other two pages among 0,1,2. The u child is also a U satellite child on i. Its opposite T child must project to x on i, hence is the v child, which we call c. Write w for the hidden Y parent of c. This is the opposite sign from the Y parent of the u child. Thus w matches the other U sign at x and **neither** V sign.

The two T-child neighbours of c are exactly the two z-labelled children. They project to group x in pages j,k, so see no hidden x site. Of the eight neighbours of c in D (degree 14 less the six group neighbours), two are these internal neighbours. Call the six others its exterior list. We now identify four different entries of this one list which cannot project to x in page 3.

* In each of the two satellites U on j and U on k, the point c is outside and sees no defining site. Indeed its group-x contacts are v and a visible sign on page i. It projects to a child in each satellite. These children are in D, and neither is an internal T neighbour since they see U. They are **different** because a common child would see U as well as both visible pairs j and k, exceeding two contacts in V_x. Each uses its two group-x places on U and the indicated page, so cannot project to group x in page 3.
* For each of the two V signs there is one neighbour of c in D seeing that sign. For v itself use the unique common neighbour of c,v: none in K or the three groups is common, since c sees neither the paired V sign nor any hidden sign matched to v. Here its only other hidden contact is w, matched to U, and visible sites cannot match hidden ones. For the opposite sign v* there are two common neighbours with c, of which exactly one, v, is outside D by the same argument. Both required D neighbours are on the exterior list because neither internal T neighbour sees V. They are different: v,v* are a pair with x already their unique common neighbour. Neither can be one of the preceding U children, which have no V contact.
* Neither of these last two points can project to x in page 3. Such a point would be a child of the V satellite on 3, but c lies outside that grid and already projects there to v. It cannot also be adjacent to a child of that grid.

This leaves at most two entries of the list projecting to group x in page 3. In fact exactly **three** must. The two visible signs of page 3 at x are both nonadjacent to c and yield four common-neighbour places. Among K and the three groups the only contribution is the page-3 neighbour of c at y, matched to one of the two signs. The remaining three common neighbours are distinct in D since the visible pair already has x as its unique common neighbour. Neither internal T neighbour contributes (both project on page 3 to y). This is the contradiction.

## 3. Fixed registration and direct site table

As in the previous chart, number the two hidden pairs at each root A=01,B=23. Use x-A=U, x-B=V, y-A=Y. The directed crossing matchings x to y, y to z, x to z in image order are 0213, 0123, 0231. The named supports at x are U on 012, V on 3; at y, A on 13 and B on 2; at z none required. In particular y-A matches x0 and x2, so the split hypothesis holds. No sign changes, page permutations or renumbering of z are made between the cases below.

A packet is a choice of the four child types of T. As in the [earlier packet argument](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a), consider all 6 choices of which two external labels use the first Y sign, and all 15 minority assignments (three repeated or twelve with two different pages, requiring equal multisets). Use the same sign-opposition and consistent diagonal tests and only the supports just listed. This gives 18 packets with the zero-based variable indices of the accompanying code. The x1 child is simultaneously a U satellite child and its opposite Y sign must match x0, hence its parent is y1. In every repeated case x3 is opposite, with parent y0. Word numbers encode f(0),...,f(3) with groups x,y,z as 0,1,2. The two x-labelled children both have the x word, and similarly for z. Each entry specifies hidden contacts, not adjacency.

| Packet | i | x word | u child | c | z word | z-labelled children |
|---:|---:|---|---|---|---|---|
|628|0|0221|x1 y1|x3 y0|2001|y0 z2, y1 z3|
|637|0|0221|x1 y1|x3 y0|2001|y1 z2, y0 z3|
|632|1|2021|x1 y1|x3 y0|0201|y0 z2, y1 z3|
|641|1|2021|x1 y1|x3 y0|0201|y1 z2, y0 z3|
|636|2|2201|x1 y1|x3 y0|0021|y0 z2, y1 z3|
|645|2|2201|x1 y1|x3 y0|0021|y1 z2, y0 z3|

Thus in 636 and 645 the c type is 383 in both. Its two internal neighbours have visible words 0021 in both cases and their hidden labels sum to one occurrence each of y0,y1,z2,z3. As satellite children they belong only to T among the named supports: they see two visible sites and no hidden at x, one hidden and the visible page 3 at y, and there is no named z support. They contribute one child per Y parent sign. So **all** their combined features in the following independent local check coincide, not only the two page counts used in the short proof.

## 4. Optional finite check, not a premise of the theorem

Use the same four.py and packets.py as in the earlier packet theorem. The local.py script uses no optimizer. As in the [exterior-list proof](https://github.com/mxym/math/commit/9d0c74e075554553e819caf0647aef7187d210e5), record on a D site its constant 1, twelve hidden contact indicators, twelve root-page projection indicators, and membership as a child in each named satellite. When c itself is such a child, also split the neighbour counts for that satellite by the two hidden parent signs.

If c has hidden bits X and projection bits P, the totals over its eight D neighbours are 8; 2−X_h−sum of X on the hidden neighbours of h for each hidden h; 3−P for each projection bit; and 1−X_l−X_r−P_ti+3C for a satellite at t on page i with parent signs l,r and child bit C. The first two contact families subtract common neighbours in the groups. The satellite family subtracts projected parents for an exterior site and gives two neighbouring children for an interior child, one with each hidden sign. Subtract the two actual internal T neighbours. This leaves the required list total Q for that c in that packet. The diagonal pairing of every T packet is fixed by the x1 child's page, as in Section 2. Grouping by equal (c,Q) reduces 72 occurrences to 66 tests.

An exterior neighbour sees neither defining axis of T because it projects to c. Consider every remote type with that property, excluding types sharing both hidden contacts with c (an adjacent pair has only one common neighbour), or sharing two named satellites as children with c (distinct-root satellites have at most one common child, and a child at one root already uses both contacts there). Exclude a type hitting any zero in Q. No two of the six exterior neighbours can see the same pair of hidden labels, since together with c this would give three common neighbours. The list therefore selects six distinct types.

Choose a positive residual row with the smallest excess of available columns over its target. Branch on the first selected available column of this row in the fixed order, removing earlier columns in this row and all types with its same hidden contacts. Decrement its rows and remove columns hitting a zero. A shortage is impossible; when six columns have been selected, check all residuals. Every actual list is covered by its first choice at each branch.

Of 66 tests, 57 yield one list satisfying these **local** quotas; the verifier checks each such list. Nine yield none, and their packets are exactly the six repeated-minority packets of Section 3 in union. Search used 3,552 nodes, stopping at the first local witness in positive cases. The script retains the 150-node cap except for the eight named tests with cap 2,000; a cap hit is recorded as limit and fails verification. There were no cap hits in this final replay. The local witnesses do not assert simultaneous consistency with other lists or existence of an embedding.

Run standard Python 3.10+ with assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S local.py > actual.out
    cmp actual.out local.out

Reproduction archive: `conway99-24-repeated-v2.tar.gz`, SHA-256 `76603f351ea6d37fb1c65fa7578b02e5b8f646f475b4965e2bda88a41e0f94ab`.
