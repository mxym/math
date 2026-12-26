# A dense corner forces at least 111 physical matching octads

Zhang, Yongxian

This is conditional on rank 38, no true 018, 026 or 125, and **no** clean true original 028 with matching shores and at most one edge per shore (`X=0`). This is not a contradiction, nor a proof that either remaining support is impossible. All charges, colors and prices are as in the upstream [dense-corner proof](https://github.com/mxym/math/commit/d56283a688617e15f36e00ccde1bfaff0a3a9fcb). That proof gives N=0, so **every** true native 028 is clean, all raw native 028 are unit, and every such axis has at least two edges on each shore: e=0,1 necessarily have matching shores. The two shores have the same e. Count both sign choices jointly for edge flags, once per unoriented axis for U or O.

## Physical counting

Let R count both shores' edges on all these axes, ZA their zero-capped edges, and V=2I+Q0 bound the number of axes where either shore is not a matching (the published three-return bad-axis bound). There are at most (R-4U)/2 axes with e>=3. Hence at least U-(R-4U)/2-V axes have exactly two matched edges on each shore.

On such an axis w, fix a positive edge E. Its common-neighbor cap cannot be w-positive because the shore is a matching. If it is negative, F=D_E-w is an actual true native 236: its only possible negative double would be at the cap if the cap were zero, and its only other possible doubles would be at an additional adjacent positive of w, absent. It has both endpoints positive; the other five positives are exactly the w-negative vertices anticomplete to E. If F is saturated (its positive graph is three disjoint edges plus one isolate), the other two disjoint positive edges are therefore precisely the two edges on the negative shore of w. In particular E is anticomplete to both of them.

If **both** positive edges of w yield such a saturated true 236, the four edges across the shores form an induced 4K2. Write s=1 on their four positive endpoints, -1 on their four negative endpoints, and zero elsewhere. Then ||D_s||^2=112 and w.D_s=56, giving D_s=2w. The eight-point set is a matching octad: exterior adjacency count is even; in fact the 104 outward edge ends and exactly 52 exterior common-neighbor pairs force only 0/2 contacts. Its 2+2 division gives the original w. The same proof applies to -w independently. This neither assumes the 236 fold was literal nor merely counts abstract matched edges.

Consequently an e=2 matching w without an octad division must have a failed edge on **each** shore. Each failure is either a zero cap (at most ZA for the graph), or injects as an (F,E) into the positive edges of a nonsaturated true native 236 (from F,E the oriented w is uniquely recovered). Let B be their total genuine population and M their total positive-edge counts, as in the dense-corner proof. In N=0 every positive graph is a matching, no true 236 with three positive edges may be nonsaturated, and each nonsaturated 236 therefore has at most two positive edges. Their number is at most 3B-M. Thus the number of failed axes in this stage is at most ZA/2+3B-M.

An octad has precisely three possible 2+2 divisions up to global sign, giving distinct determined 028 axes. Hence for the true number O of eight-point sets,
```
3O >= U-(R-4U)/2-(2I+Q0)-ZA/2-(3B-M).
```
The exact 221-coordinate price on the right divided by 3 is 8187364/74235>110. Therefore **O>=111**. These give at least 444 different literal-fold saturated native 236 fields; the exact four-per-octad bijection and its inverse are in the published 2026-12-21 native236 reciprocal bad caps, literal-octad-double-grid note. No assumption that all saturated 236s are literal.

## Interface with actual 016 edge line sets

For a physical 016 u nonzero on both endpoints of one octad edge, those signs must be opposite (each shore of a true 016 is independent). For every one of the three 028 grid fields w, u and w therefore meet with both sign choices, so u.w=0 by the no125 native-028 angle sign theorem [39ed33f26e](https://github.com/mxym/math/commit/39ed33f26e2254a8bd51f19eaa8596ea7e44284e). Write c_i for the sum of the two values of u on octad edge i. Since w=D_s/2, u.w=0 says the c_i have equal sums on each 2+2 division. All four c_i are equal, hence all vanish. Every such true 016 must be either zero at both endpoints or take opposite signs at each of the other three edges.

## Reproduce

Same four pinned original inputs and H0 directory as in the dense-corner checker:
`python verify.py source.zip base.py replay.tar.gz joint.b64 H0-directory`.
The verifier cold-checks all seven prerequisite prices, then the new octad price over 221 original coordinates by exact fractions; no LP or optional package required.
Independent cold replay: all four original H0 prices, all seven dense-corner prices and the new octad price (46 positive / 37 signed rows, exact 221 columns) PASS. Exit status 0.
