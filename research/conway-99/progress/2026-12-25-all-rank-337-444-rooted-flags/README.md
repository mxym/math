# Every radius-25 337 exchange has nonadjacent positives and two negative hats

Zhang, Yongxian

There is **no rank or marker-absence assumption** in this note. In the [337/444 zero-defect matching and star-price theorem](https://github.com/mxym/math/commit/9485b13b3adef9ab7f758950156afe35e5f44691) the definition of E25 may count *all* co-positive physical 337 exchanges at radius 25, with no deletions. Its right side may count *all* actual pairs (b,Q) with P_b contained in the true 444 set Q and b·Q=−23. The two previously imposed conditions are automatic on both sides. Also, an adjacent positive pair has a distinct endpoint angle, −18 rather than −23, with an actual 333 transfer. This is not an existence statement and does not extend the seven-palette finite-angle codegree prices outside their stated palette.

The unconditional [unit 026–337 transport theorem](https://github.com/mxym/math/blob/4b1f979ce36bea1038c8a752f8a3e2d20eead2fc/research/conway-99/progress/2026-12-20-unit-26-37-transport.md) already rules out adjacent positive roots for every genuine 337, even when 026 is present. The adjacent −18 correspondence below is therefore a formal bijection of empty sets, not an available source of 333 flags. The new extension to all actual E25 edges is the exclusion of a zero common hat at radius 25 without assuming the absence of 026.

## All endpoints of an exchange

Let the common positive pair of true 337s b_1,b_2 be P={p,q}, and put a=A_pq (0 or 1). There are 2−a common neighbors, called hats. Each root has 12 **private** neighbors (neighbors other than the other root and the hats). Set c_i=the number of hats negative in b_i and t=the number negative in both. By Ab_i=−4b_i−6·1 there are 10+a negative neighbors at either positive root, hence 10+a−c_i negatives in either private wing. Negative intersections in the two private wings plus the hats imply

    35−r ≥ t + 2(8+2a−c_1−c_2),      t ≥ max(0,c_1+c_2−(2−a)).

For a=0, ordered as (0,0),(0,1),(0,2),(1,1),(1,2),(2,2), the resulting exchange ceilings are 19,21,23,23,24,25; the (1,1) ceiling is 22 if they share their negative hat. At a=1 the (0,0),(0,1),(1,1) ceilings are 15,17,18. Thus every radius-25 pair has a=0 and c_1=c_2=2. All its actual neighbors in a given 25-star are automatically in that same sector; a 337 outside the sector has 25-degree zero.

## All flags, including the adjacent flag transfer

Independently fix any actual b and any actual Q with A1_Q=8·1−4·1_Q, |Q|=44 and P contained in Q. Write D=3I−A and g=D1_P−Q−b. It is integral, (A+4I)g=−6·1, sum(g)=−33, and g_p=g_q=1−a. With t'=b·Q, one has

    (D1_P)²=50−14a,  (D1_P)·b=26,  (D1_P)·Q=−2,   g²=83−14a+2t'.

Partition hats into C (b negative) and Z (b zero); write N0 for its private zeros and F for its far negatives. The full exact identity, including missing negative hats, is

    t' + 23 − 5a = |Z| + |Q∩C| + 2|Q∩Z| + |Q∩N0| + |F outside Q|.

To see it, sum (g_x²+g_x)/2 off the two roots. At a C-hat g=−1−1_Q, at a Z-hat g=−2−1_Q, at a private zero g=−1−1_Q, and at a far negative g=1−1_Q. All remaining off-root coordinates contribute zero. The two root contributions total 2(1−a). In particular a=0 gives the earlier −23 equality only if both hats are negative. Then g is exactly the other 337 at radius 25; conversely every such edge gives its unique true Q in the matching theorem. If a=1, t'≥−18, so a rooted −23 flag cannot occur there at all.

In the adjacent case t'=−18 iff g=−1_K for an actual 333 shore K (a 33-set with A1_K=6·1−4·1_K). Indeed g²=33 and sum(g)=−33 force all coordinates 0 or −1, and K misses P since g vanishes there. The product b·g=26−t'−37=7 says exactly seven b-negatives lie in K. Conversely any actual such K missing the adjacent positive pair and meeting the negative set of b in seven sites yields the integer Q=D1_P−b+1_K. Since D1_P·(−1_K)=12 at these roots, Q²=36+37+33−52−24+14=44 and sum(Q)=44, forcing an indicator. Its linear equation is A1_Q=8·1−4·1_Q and its root values are one. Thus we have a literal bijection between these two types of physical flags at fixed b, not a product of two stocks.

The all-rank conclusion is about E25 and its graph stars. In particular it now holds even when genuine 026 is present; it does **not** say all 337s then have nonadjacent positive pairs or negative hats. Run `python3 -B verify.py`.
