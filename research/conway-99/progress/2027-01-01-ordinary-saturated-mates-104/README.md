# Two heavy tips at saturation cost at least 104 collisions

Zhang, Yongxian

Consider ordinary 016 lines through one vertex of a hypothetical SRG(99,14,1,2) at station rank 38. Let m=22 lines use k=13 active tips and s=40 full pairs. Suppose two mated active tips x,y occur **each** in at least ten blocks. Then the collision count P on full pairs satisfies **P≥104**, rather than just 100. This is a conditional local bound on any palette. A mate pair of total load nineteen is not assumed to meet the two separate thresholds.

## Two competing sets of blocks

Use the [full/private decomposition](../2026-12-28-rank38-ordinary-016-cap142/). Each block has four nonmate tips. Five pairs are full, one is private and appears nowhere else. No triple repeats. Orient each line positively at the vertex. The s+2m=84 positive remote labels exhaust all nonmate pairs in the link. For a tip whose mate is active, the label joining it to the unused tip must be supplied by one of its private occurrences, as in the [saturation argument](../2027-01-01-ordinary-saturated-thirteen-121/). Thus each of x,y must have at least one private partner.

Write (a,c,r) for the number of blocks using x, its full degree, and its private degree; use (b,d,t) at y. Since no block includes both, 10≤a,b≤12 and a+b≤22. On the eleven other active tips form H, the graph of full pairs, with h=40−c−d edges. As in the [mate-pair count](../2027-01-01-ordinary-mate-nineteen/),

    2≤c≤10,    1≤r≤min(a,11−c),    3a−2r≤binom(c,2)−max(0,c−6).
    u=h−2a−r ≥ 0,     v=h−2b−t ≥ 0.

The same degree bounds hold on the other side. In fact each x-block uses three pairs among full partners if nonprivate at x and one if private there. These pairs cannot repeat, and the partners lie in at most six mate groups. The x-blocks use exactly 2a+r distinct edges of H (two if nonprivate at x, three otherwise). Every vertex of H has positive degree since any block containing it has at least two full edges there and at most one to x or y. Hence if u=0 then c+r=11. If v=0 then d+t=11.

## Excess over the best uniform load

For a full pair of load n≥1, set R(n)=binom(n,2)−2n+3. This is nonnegative and at least n−3. The forty full pairs have total load 110, so ΣR=P−100. The full pairs at x have total load 3a−r. As x and y are not full partners we can add the two bounds:

    P−100 ≥ max(0,3a−r−3c)+max(0,3b−t−3d).

Suppose P≤103. The preceding integer conditions leave only the following cases up to swapping x,y. Indeed c=10 would give h=30−d≥20+r≥21. At d=9 this forces t=1 and v=0 despite d+t<11. At d=8 it forces t≤2, giving 3b−t−3d≥4, and at d≤7 already t≤11−d gives at least five. Thus both full degrees are at most nine. Each side then contributes at least one, and degree at most eight would contribute at least three by itself. Therefore c=d=9, a=b=10 and (r,t) is (1,2) or (2,2).

* **(1,2).** Here u=1 and v=0. The one nonpartner of x has H-degree exactly one since all but one H-edge occur in x-blocks. It has to occur with y. It cannot be private to y because that would require two H-edges there. Its full pair with y occurs just once since each such block needs a different incident H-edge. Now R(1)=1 exceeds the estimate 1−3 by three, improving the displayed lower bound of three to six.
* **(2,2).** Here u=v=0. Each private partner of x has H-degree exactly two: both its incident edges are in its unique x-block. It cannot be private to y or occur in a block avoiding x,y, since either would repeat the triple consisting of that partner and its two H-neighbors. It can occur at most twice with y by its degree and triple uniqueness. The same applies with the roles reversed. The two private-partner sets are therefore disjoint. Remove their four vertices from H. At least 22−8=14 full edges remain on the seven other vertices. The 22 blocks use 22 distinct private pairs, four involving x,y. Among the remaining eighteen at most eight meet the deleted vertices, since each deleted vertex can occur in at most two blocks other than its own private block. So at least ten further, nonfull pairs must fit on those same seven vertices. This would require 24 pairs where only 21 exist.

Run `python3 -IB verify.py` for the separate small-integer enumeration and final inequalities. The incidence and triple-uniqueness arguments above do not require a solver.
