# A native 123 reserves a second real 028 for each terminal (8,7) axis hitting its six positive sites

Zhang, Yongxian

On the rank-38 seven-family face, suppose that a nonstation native 123 exists. Use its unique mass −11 orientation z, with six independent positive sites and seventeen negative sites. Let U_z count **all genuine unoriented original-native 028s admitting f·z=−7**, orienting each once by this condition. This number is at most the [actual native signed-unit stock, 452 on the one-123 branch](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a). Among these, count those which participate in an actual terminal four-edge 337 exchange, with eight positive-shore isolates, seven negative-shore isolates and seven edges between the isolates. Their [full-isolate transfer](https://github.com/mxym/math/commit/b3eba2ff2c5900cf509a6a367ddc71546a8833ce) equals z, because it has mass −11, squared norm 23, is native, and cannot be a station. We count a physical axis once, not each 337 using it. Divide such axes according as the positive f-shore intersects the six positive z-sites (N_hit) or not (N_miss). Then

    2 N_hit + N_miss ≤ U_z ≤ 452 .

The extra line is real, not another isomorphism type or a choice of a root pair.

## A sign-sensitive involution on the entire native angle class

For each positive z-site p put g_p=d_p−z, with d_p=(3I−A)1_p. The [native short classification](https://github.com/mxym/math/commit/b0a7f2b92ee24f0840d5cd2fcc61dc675b88387a) identifies all nonunit nonzero original-native neutral cost-28 lines: up to sign these are precisely g_q at the six positive sites q. We have g_p²=28, z·d_p=9 and g_p·f=7(f_p+1). If f_p=1, put f'=g_p−f. This native neutral vector has cost 28, f'_p=1 and f'·z=−7. It too is signed-unit. If f'=g_q then f=d_p−d_q, of cost 42 when q≠p (the six positive sites are independent, so d_p·d_q=2); when q=p, f=0. If f'=−g_q then f=d_p+d_q−2z, which has entry −2 on any of the six positive sites distinct from p and q. Neither is possible.

At a positive z-site q≠p we have f'_q=−1−f_q since q and p are nonadjacent. Signed unitality proves f_q∈{−1,0}: thus p is the unique positive z-site on the positive shore of **both** f and f'. The negative z-positive incidences on the two axes partition the five remaining positive sites. The transformation preserves the angle orientation, is an involution, and has no fixed point: 2f=g_p is impossible because g_p is odd at a different positive site. The six possible involutions on physical axes have disjoint domains, so no second copy is spent on another p. Also, an f-positive-shore neighbor of p must be z-negative (a z-zero such neighbor would give f'=-2), and every z-negative site on the f-negative shore must neighbor p (else f'=2).

## Why the other member cannot occupy the same corner

Take a terminal (8,7) axis in the stated orientation, and let X,Y be those isolate sets. Its field z=D(1_X−1_Y)−4f restricts on the seven T-nonisolates to 4−d_X (T is the f-negative shore). The total there is 28−(4·8−7)=3. As z is signed-unit, at least three positive z-sites are on T. Hence if f is a hit axis then at most 5−3=2 such sites can be on the negative shore of f'. It fails this necessary terminal condition. Distinct hit axes give distinct reserved partners and no partner is itself a hit or miss terminal axis with that orientation. This proves the displayed inventory price without assuming a one-time use of the 123.

For a miss axis the eight X-isolate entries are d_Y−1 and none is positive. As their degrees sum to seven, exactly one is z-negative and the other seven are zero. On the other six S-sites, z=d_Y−4 and the sum is 4·7−7−4·6=−3, so there are exactly three negative and three zero sites. The miss cases are not excluded here. No conclusion about all other terminal sizes, nonnative axes, or the whole graph is asserted.

Run `python3 -B verify.py` for the arithmetic and the exact six-site complement test.
