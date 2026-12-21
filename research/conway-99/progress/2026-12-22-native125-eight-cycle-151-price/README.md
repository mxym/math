# Real 125 eight-cycles spend native 151 with two whole cubic negative components

Zhang, Yongxian

Scope: terminal rank-38 six-family face. The fields are actual charge-one norm-25 unit fields, not raw inventory. We use the [published square-window lemma and its eight-cycle conclusion](../2026-12-22-native125-reflection-windows/README.md): in cyclic order E0,...,E7 the two parity groups of four rungs give two induced, disjoint, anticomplete connected cubic eight-vertex graphs U,V, each the cube or the twisted four-rung ladder (eight-cycle with its four diameters). Each group is a cyclic square-matching lift with its opposite rungs anticomplete, and D_U=D_V. The lemma also shows that a fixed ordered sequence of these physical labels admits at most one actual lift. Indices below are modulo 8.

## An exact eight-phase inequality

For an exterior vertex write x_i=a_i(v) and d_i=|E_i intersect N(v)|. Then x_i+x_(i+1)=-d_i. Both parity sums of the d_i equal m, because D_U=D_V, and each is at most eight. Write p=#{i:x_i=1} and
    t=sum_{i even} d_i(d_(i+3)+d_(i+5)).
For every sign string x in {-1,0,1}^8 whose resulting d_i lie in {0,1,2}, the following finite arithmetic inequality holds:
    t-p <= m(m-1).
It is strict at every m>=3. In increasing m=0..8 the maxima of the left side are 0,0,2,5,8,13,18,24,32. In an equality case:
    m=0: (p,number of indices d_i=2,t) = (0,0,0);
    m=1: (0,0,0) or (1,0,1);
    m=2: (0,0,2), (1,0,3), or (2,1,4).
All entries and all equality cases are checked by the accompanying standard-library enumeration of 3^8=6561 strings.

Each of eight phases has four positive end entries among the sixteen labels and no other positive end (direct station recurrence). Thus the sum of p across exterior vertices is 8*(7-4)=24. The eight distinct far-index rung pairs (separations 3 or 5, fixing the even member first) are anticomplete and every pair of their endpoints has two common neighbors, all exterior, giving sum t=8*4*2=64. Within a single cubic eight-block, its 28 pairs have total 2*28-12 common-neighbor slots; internal common neighbors use 8*C(3,2)=24, so sum_v C(m,2)=20 outside. Vertices of the opposite block contribute zero. Thus 64-24=2*20 forces equality at every exterior station. In particular m<=2. Since sum m=8*(14-3)=88, there are 20,48,15 exterior sites with m=2,1,0 respectively, and all fifteen blind sites are zero in all eight original fields. All eight rung caps are distinct; each has m=2, exactly one double-contact rung, and t=4. In particular each cap of E_i sees one site in each of E_(i+3), E_(i+5): t=4 forbids any nearer opposite-parity contact and the equality case forbids a second double-contact rung.

## Native 151 source and exact finite inverse price

Let g=-1-D_U=-1-D_V. Its charge is one (the constant -1 has charge 9). The station norm is D_U^2=21*8+2*8^2-14*12=128, and the constant product 1·D_U=-88, so g^2=51. Values on each of U,V are -1, and on an exterior site g=m-1. Thus g is an actual native unit 151 with twenty positives and thirty-one negatives. Neither eight-block has edges to the other or to the remaining fifteen blind negatives. Each is consequently an entire connected component of the negative induced graph of g.

A fixed such g has at most three candidate eight-components. We bound the number of real cycles from one fixed unordered pair of components. A legal rung factor partitions an eight-block into four matched edges whose quotient is a four-cycle with double ties, i.e. two adjacent rungs face a perfect matching and two opposite rungs are anticomplete. The cube has exactly three such factors, its three coordinate axes; the twisted ladder has exactly one. The check lists all perfect matchings in the two eight-vertex graphs and filters the four-rung law. Once both factors are fixed, there is at most one interleaving: fix a cyclic direction and start in U; the caps of successive E0,E2 read the two sets {E3,E5} and {E5,E7} of opposite-factor labels. Their common member and their two differences identify three odd labels, hence the fourth. Reversing or rotating the U order does not change the resulting unoriented cycle.

If the opposite block V is a cube, its factor actually follows from the U factor. At each of the four specified U-rung caps, the two V contacts must be adjacent or antipodal vertices of the cube: vertices at distance two have two internal common neighbors already. Antipodes belong to *opposite* rungs for every cube-axis factor, whereas the forced V rungs at offsets 3 and 5 are consecutive on their four-rung quotient. Hence these two contacts form a V edge, and it cannot belong to the V rung factor. As the U rungs go around, the four V edges traverse the four edges of the quotient square, using its two coordinate axes twice each. The unique unused coordinate axis is the V rung axis. Thus two cubes contribute at most three cycles (one per U factor); a pair with at least one twisted ladder contributes at most one (start at its unique factor). Each fixed physical 151 supports at most 3*3=9 cycles. More sharply if its negative components have q cubes and m twisted ladders, q+m<=3 and its price is at most 3*C(q,2)+q*m+C(m,2).

It follows that C8 <= 9 times the number of actual native unit 151s containing two such cubic negative components. This is a genuine inverse count, not a claim that the 151 stock is small or that eight-cycles are excluded. The first two root/cap results require neither theta=0 nor the absence of a rare 341-wedge stock. Combined with [the separate six-cycle price](../2026-12-22-native125-six-cycle-price/README.md), this gives an exact necessary population outside 6/8 cycles; no unverified bound on 151 or the global G337 endpoints is used.
