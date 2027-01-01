# Thirty-nine full pairs: total mate load nineteen forces 106 collisions

Zhang, Yongxian

At station rank 38 in a hypothetical SRG(99,14,1,2), consider an ordinary 016 star of 22 lines on 13 active tips with **39** distinct full pairs. If a pair of active mates has total load at least nineteen, then **P≥106**, where P is the sum of binomial(load,2) over full pairs. No palette assumptions are used. This is different from the [40-pair result](../2027-01-01-ordinary-saturated-mates-104/): here one does not need both loads to reach ten, and the remote labels need not be saturated.

## Two sources of low loads

Use the [ordinary four-tip block rules](../2026-12-28-rank38-ordinary-016-cap142/). Write x,y for the mates. Their block counts a,b obey a≥b≥1 after interchanging if necessary and 19≤a+b≤22. Write c,d for their numbers of full partners, r,t for private partners, and g=11−c−r, f=11−d−t for nonpartners.

On the eleven other tips let H be the graph of full pairs. It has h=39−c−d edges. Each x-block supplies two H-edges if nonprivate at x, three otherwise; no triple can recur. Thus precisely u=h−2a−r edges of H are unused by x-blocks and v=h−2b−t by y-blocks. Every tip in H has positive degree, since in any block it lies on at least two full pairs, at most one of which leads to x or y. So g>0 requires u>0 and f>0 requires v>0.

For a full partner i of x put nᵢ equal to the load of xi. Each such block needs a distinct H-edge at i. Set Dₓ=Σ max(0,3−nᵢ), over these c partners. Two **disjoint** contributions to this shortage are forced.

1. Of the t private partners of y, at least t−2v avoid every H-edge unused by y-blocks. Each of these vertices has H-degree two, from its unique y-block. It cannot be a private partner of x too: this would repeat the triple consisting of that partner and its two H-neighbors. After discarding at most g nonpartners of x, every remaining vertex in this class is full to x with load at most two. Thus this class costs at least max(0,t−2v−g).
2. The f nonpartners of y have total H-degree at most min(2v,v+binom(f,2)): all incident edges are among the v, and only internal ones can count twice. A full partner of x here has H-degree at least nᵢ, so has degree plus shortage at least three. Each other vertex has H-degree at least two: either it is private to x or it occurs in a block avoiding both mates. There are at most min(f,r+g) such vertices. This second class therefore costs at least max(0,3f−min(f,r+g)−min(2v,v+binom(f,2))).

Write D₀ for the sum of the two lower bounds. Put R(n)=binom(n,2)−2n+3. For positive integer n, this nonnegative cost is at least both 2−n and max(0,n−3). Since Σ nᵢ=3a−r, the excess on full pairs at x is at least

    max(0, 2c−3a+r, 3a−r−3c+D₀).

Use the reversed bound at y. The two edge sets are disjoint. The total excess on all edges is P−103, because full uses total 5·22.

## Closing the single small row

Loop over 2≤c,d≤11, a≥b≥1, 19≤a+b≤22, 2a,2b≤h, 0≤r≤min(11−c,a,h−2a), 0≤t≤min(11−d,b,h−2b), with the two positive-degree tests above. Of the 32,523 rows, just one has the sum of the two excess bounds below three:

    (a,b,c,d,r,t,g,f,u,v)=(10,9,10,8,1,2,0,1,0,1).

The unique nonpartner of y has degree one in H. Hence it is full to x with load one. On that pair R(1)=1 exceeds the linear lower bound 1−3 by three. Thus the two incident excesses together cost at least

    (3·10−1−3·10+3) + (3·9−2−3·8) = 3.

This proves P≥106. Run `python3 -IB verify.py` for the standard-library integer calculation. The row count is for an enlarged necessary domain, not for actual stars.
