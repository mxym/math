# A single 028 edge already decodes the whole angle-two source, without direction uniqueness

Zhang, Yongxian.

In the shared actual-dark-edge model of the preceding note (57c4c8c54b46df7f77472a0c93503fa3bf275b26), let J count unoriented source pairs and let W,V be their two distinct oriented true 028s, with uv their isolated positive edge, xy their isolated negative edge, and c the positive edge's negative cap. The extra no024-based unique-direction argument is not needed to recover xy from (W,uv).

Indeed the fourteen neighbors of c form seven disjoint edges, their mate pairs. The doubled old 121 centers P,R change sign along each of the six private axes outside uv. Three axes have matching P,R signs; each has one tip with common sign +1 and one with common sign −1. The other three axes have opposed P,R signs on both ends. On any private c-tip j the actual equation is W(j)=(P(j)+R(j))/2+[j adjacent to x]. By the active-to-dark rule, x has exactly two c-parents and both occur at common negative tips. They lie on distinct axes (each common negative tip lies on its own). Thus among the 7 matching edges of the c-neighborhood:
- uv has signs (+,+);
- one equal axis, not used by x, has signs (−,+), with the negative site a−;
- the two equal axes used by x each have signs (0,+), their zero tips being exactly the two c-parents of x;
- on the three opposite axes, neither endpoint is adjacent to x, so their signs are (0,0).

This multiset is exhaustive: the seven listed pairs use five positive, one negative and eight zero neighbors. Conversely, starting with only W and uv, take the unique cap c and inspect these seven pairs. If the profile is wrong there is no such origin for this key. The two zero ends of the (0,+) pairs lie on different axes and are therefore nonadjacent. They already share c, so their unique other common neighbor must be x. That site is on the W-negative isolated edge xy, so its sole negative neighbor determines y. Then V=D_uv−D_xy−W and the full reconstruction in the preceding note applies (c-private and two other active wings, followed by the disjoint sets of eligible c-parents for each of the eight exclusive darks). In particular (W,uv) has at most one source even if a physical edge can carry multiple centered 121 directions. Equally, one may supply only (W,c), since (++ ) is the unique positive edge at this cap.

For a directed true 028 W, let K(W) be the number of negative sites c with the displayed neighbor-pair profile, such that the unique ++ edge is isolated in the positive shore and the recovered x is on a negative isolated edge. This is an entirely physical statistic of W, requiring no separate choice of 121 directions. Different such caps have different ++ edges because each graph edge has just one cap. Consequently K(W)≤k+(W)≤7. Every source charges two such distinct incidences, one each for W,V, hence 
**2J ≤ Σ_W K(W) ≤ Σ_W k+(W) ≤ 7 U028**.
There is no assumption of uniformly many 028s per graph or a conclusion that the branch is itself empty.
Independent check: the seven mate-edge sign profiles exhaust all fourteen neighbors, the two 0,+ zero endpoints are on distinct mate axes and determine the second common neighbor uniquely, and distinct caps cannot share their positive edge.
