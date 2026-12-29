# An actual 345 three-double inventory for every genuine 121

Zhang, Yongxian

Let g denote the number of genuine charge-one, squared-norm-21 fields of the hypothetical (99,14,1,2) graph (positive charge only). At every rank and without any absent-shell assumption there is a global injection into charge-three squared-norm-45 fields with three independent negative doubles. At rank 38 this gives the original station-coordinate tariff
~~~
g ≤ 98406 · 344 a1407 .
~~~
It is the all-field independent-triple flag, not 98406 copies of the number of all 345 fields. The right side may also count fields not in the image.

A true 121 Y has five positive and sixteen negative sites. Its positive shore is one edge pq and three isolated sites S, and its negative shore is independent, as in the [physical 121 edge/wing structure](../2026-12-21-orth121-independent024-price-one/README.md). Let P={p,q} union S. A negative site has exactly two positive neighbors by the charge-one field equation. A positive root has seven negative neighbors and an isolated positive has six. Every pair involving a root exhausts its common neighbors in the negative shore: that root's seven negative neighbors contribute the seven available common-neighbor slots (one for the edge, two for each isolated positive). Write r_ij for the number of common negative neighbors of the i-th and j-th isolated positives. Each isolated positive already has four negative neighbors shared with p or q. The remaining two thus give r_ij+r_ik=2 at each of the three isolated positives. All three r_ij=1, so each pair has exactly one **zero** common neighbor, its other common neighbor being negative.

With d_x=(3I−A)e_x and D_P=sum_P d_x, put F=D_P−2Y. This is integral of charge 3 and squared norm 45: D_P²=21·5+2·25−14=141, D_P·Y=5·(7+2)=45. It is +1 on S, zero on p,q and on all sixteen negatives, and −|N(v) intersect P| at all other sites. A zero site of Y seeing a root cannot also see any other positive, by the pair saturation above. A zero site seeing all three isolates would make F(v)=−3, so shifting up by d_v gives a charge-four field of norm 45+23+2(−21+6)=38, below the elementary mass minimum 44. Thus the three isolated-pair zero caps are distinct. They are precisely the three negative doubles of F. If two were adjacent, shifting up by both stations gives charge five and norm 45+2·23−10+4(−14+6)=49<55; hence they are independent. The full signed shape of F is three positive singles, thirty negative singles and three negative doubles.

F recovers S as its positive set. Reducing modulo two,
~~~
1_supp_odd(F) + (I+A)1_S = (I+A)1_{p,q}  (mod 2).
~~~
A pair of distinct edges cannot have equal right sides. Their symmetric difference has size two or four; any two distinct closed neighborhoods of size 15 meet in at most three sites. For k=2,4 the odd-cover weight of k distinct closed neighborhoods is at least 15k−6 binom(k,2)>0 by pointwise 1_{m odd}≥m−2 binom(m,2). Thus F recovers the physical edge, followed by Y=(D_P−F)/2. In particular distinct Y on the same edge are counted separately, with no factor of two lost. Conversely an integral 345 F of this shape passing this syndrome test for an edge pq with F=0 at the two endpoints, with S independent and blind to both ends, inverts: D_P·F=7·3+6·5=51, so ||(D_P−F)/2||²=(141+45−2·51)/4=21.

For rank 38 the physical independent triples are 98406 in number (the other three shapes occur 49896,8316,231 times). The canonical station T0 flag at (q,n;−2,−2,−2) is [−3,45,2,2,2], W atom 1407. There is no native atom for this norm and charge since 9·45−11·3² is not zero modulo seven. Its per-triple actual multiplicity is 344a1407. The image contributes exactly one unordered independent negative-double triple per original 121.

In particular if C is a fixed physical Hoffman 22-set and Y(C)=3, the three marked C positives must be one root p and two isolates s,t in the native dichotomy region. Then exactly s,t are positive for F on C; each of the three double caps sees at least one of s,t and is therefore outside C. One has F(C)=−5, since D_P(C)=3·3−4·2=1. Thus F restricts to two positive and seven negative singles on C. The [first-entrance J=1 price](https://github.com/mxym/math/commit/4906051cf6800225f8c4ff49c6d261b8f0aa8771) requires at least 153 **distinct** such marked 345 fields. This is not an exclusion of J=1.

Run python3 -IB verify.py for the local integers; to verify the original station atom also pass the public station.tar.gz from 2026-12-21-rank38-six-type-convex (or run from the usual repository checkout).
