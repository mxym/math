# At least six clean low-edge directions; eleven units of edge deficit

Zhang, Yongxian

Both rank-38 fourth-branch supports without true 125 (also no true 018 and no true 026) are in scope. Let X be the number of genuine unoriented native 028s with no extreme true native 123 and at most one edge per shore; X0 counts those with no edges. At this edge count the shores are automatically matchings. Let N be the true native 123 count (0..11). Write R for the true sum of both shores' edges.

**Both supports force X>=6 and X+X0>=11.** In particular, if there are no independent-shore clean axes then there must be at least eleven distinct one-edge clean axes. This is not an unconditional existence proof for edgeless shores, nor a contradiction for either support.

At N=0 all axes are clean and all raw native 028s genuine. An axis with 0,1,2 or more edges per shore has shortfall from four total edges at most 4,2,0, respectively. Thus R>=4U-2(X+X0). The published [saturated return inequality](https://github.com/mxym/math/commit/e0cd3e6b1ddc5c55f9221db4499265425ed914ae) gives R<=ZA+2W+T_u/10+S; the true saturated count S satisfies M>=3S, with M the positive-edge inventory of genuine 236s. Consequently in the [disjoint-holes certificate](https://github.com/mxym/math/commit/2993a24f0fff78b5f88cddfbfef0a2fdfaa159ba), the two X=0-only rows that are actually used by the holes price, no0R and sat3cap, have possible deficits at most 2(X+X0) and 6(X+X0), respectively. All other positive/signed rows of that price are already valid on N=0: Ylo counts actual isolates, oldedge bounds raw 236 edges, E=0 since N=0. The published baseline and all exact identities are unchanged. Four times the no0R price plus twelve times the sat3cap price equals 35672/323. So

    27720 >= 64D+28G014 >= (9143544−17836(X+X0))/323,
    X+X0 >= ceil(47496/4459) = 11.

For N>=1 the previous [clean split](https://github.com/mxym/math/commit/1d8bbfa0fb42244f047872693d4ba536eab38bf5) already proves X>=10 but at N=1 that alone does not imply X+X0>=11. For the exact same edge-deficit reason, over at most b=binom(N,2) dirty directions, XA+ZA >=4(U−b)−2(X+X0). Substituting the deficit into the published unrestricted first-stage t/no0 price (8918/963759) gives

    X+X0 >= ceil((963759 N−799688)/17836) +10N−2b.

This is at least 20 for N=1..11. Hence X+X0>=11 in all cases, and X>=6 by X0<=X. The 11 units are weighted deficit units; they need not represent 11 different axes when independent-shore axes are present.

The attached standard-library checker takes the published disjoint-holes certificate file, authenticates the entries via exact rationals already independently checked on all 221 original coordinates, verifies the nonzero exceptional row list, derives the slack coefficient, and checks the integer thresholds. To repeat the underlying linear identities, first replay the original disjoint-holes package.
Independent exact slack replay PASS: N=0 threshold 47496/4459, ceiling11; N≥1 thresholds [20,82,142,200,256,310,362,412,460,506,550]. Exit status 0.
