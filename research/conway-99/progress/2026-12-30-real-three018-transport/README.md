# Transporting actual triples of 018s between nonunit 026 owners

Zhang, Yongxian

Assume rank 38, genuine 018 present, no genuine 026, and no ordinary 016 or genuine 020, 024, 226. In particular 121 is **allowed**. Use the established actual 018 angle list `0,1,2,3,4,7` in absolute value (the [angle-five theorem](../2026-12-29-018-angle5-zero-prices/README.md) and the [active cone](../2026-12-29-121-native-028-refund-prices/README.md)). This is an incidence bound, not an exclusion of the marker region. All fields below are signed, not just residues.

**Exact ownership.** Fix an oriented actual integral norm-26 neutral field T. It is nonunit here. After changing signs, at a double site x with T(x)=2, Y=d_x−T has charge one, norm 21 and positive x; it is a true 121. A larger coordinate would violate the charge-one minimum. Conversely a marked positive site in a true 121 gives this correction. Other positive sites of Y adjacent to x account for negative doubles. The positive graph of Y is one edge and three isolates. Consequently T has one or two double sites, in the latter case adjacent and of opposite signs. Include **both signed orientations** in any whole-graph sum. Put M(T)={signed genuine 018 a:a·T=11}. At every double x of sign s, a(x)=s: for Y=d_x−sT the field sa has Y-product 7s a(x)−11, but |Y·(sa)|≤9 by the charge-one minimum on Y±sa. Thus s a(x)=1.

Q=T−a has norm 22 and is unit: any entry of absolute size at least two would station-correct to charge-one norm ≤17. Conversely any signed 018 a and represented 022 Q with a·Q=−7 give T=a+Q in this shell and a belongs to M(T). For any unordered genuine split Q=b+c one has b·c=−7, a·b+a·c=−7. There are no coincident lines: a=±b would give a·Q=±11, impossible. Thus the only cases are the unordered products (0,−7) and (−3,−4). Write P770(T),P743(T) for the unordered signed three-field decompositions of T in these two types. If m_Q counts its genuine unordered 018 splits, then
~~~
sum_(a in M(T)) m_(T−a) = 2 P770(T) + P743(T).
~~~
Indeed the products of T with the three 018s are (11,11,4) and (11,8,7) respectively. Conversely any orthogonal unordered pair a,b in M(T) gives c=T−a−b of norm 18, necessarily unit by station correction; both products with c are −7. For fixed T, c uniquely determines that pair: a·(a+b)=18, but products with two other noncoincident 018 axes sum to at most 14. Coincidence up to a minus sign cannot raise this to 18. This defines the edge graph on M(T).

**Transporting two edges at a center.** Fix two different neighbors b,c of a in this graph. Write h=T−a−b, k=T−a−c. Both are genuine 018. Since b·Q=c·Q=11, b·c and 11−b·c must each lie in the signed actual 018 list: b,c are distinct, and c=±h would give c·a=±7 rather than zero. Consequently b·c=4 or 7. In the former case put
~~~
R=T−b−c,     Q'=R−a,      delta=b−c .
~~~
R is another actual oriented nonunit norm-26 owner, T·R=4; Q' is a genuine 022 orthogonal to Q. The alternative triples on R are (a,−c,h) and (a,−b,k). Thus (T,a,{b,c})↔(R,a,{−b,−c}) is a fixed-point-free involution on the transported records. For fixed **ordered signed** (T,R), the unordered {b,c} is unique, since T−R=b+c and b·(b+c)=22>14 (the coincident-line case gives the same pair). Call the number of distinct intermediate a for this ordered pair m.

For each a, delta has the unordered split {k,−h}, in addition to {b,−c}. These splits are distinct: the two T-products in the base are +11,−11; those in each new split are +4,−4, distinguishing k, and then a=T−c−k. Thus m+1≤j_delta for the **same physical 028**. The doubled midpoint vectors of these splits are U=T−R=b+c and V_a=h+k=T+R−2a. By the [028 orthogonality theorem](../2026-12-29-028-orthogonal-quotient/README.md) all the splitting midpoints are mutually real orthogonal: nonorthogonality would force 016 or both 020 and 024. Hence V_a·V_d=4a·d−28=0 for distinct intermediate a,d. This step does not assume raw 026 is empty.

Four such a together with b would give five orthogonal vectors of norm 4 modulo seven, all with T-product 4. By the [rank-38 determinant theorem](../2026-12-20-rank38-337-seven-common-pair.md) the ambient nondegenerate six-space has square determinant; the orthogonal complement of these independent norm-4 vectors is a square one-space. But T minus their sum lies in it with norm 26−5×4 ≡6, a nonsquare. Therefore **m≤3**. The same argument shows the neighbors of a single a in M(T) contain no subset of four all of whose mutual products are 7 (use a itself as the fifth vector). When delta is nonnative, the cited 028 theorem gives j_delta≤3; when delta is unit the [unit-axis bound, with the hypotheses verified in the positive-123 account](../2026-12-29-121-native-028-refund-prices/README.md) gives the same. Thus **m≤2 unless delta is native and nonunit, and m=3 requires at least four actual splits on that specific exceptional axis**.

For example with beta(d,3) the sum of binomial(n_i,2) for the three balanced parts of d, write P(T) for the distinct R receiving a transport from T, and P*(T) for those whose base delta really is native nonunit with at least four splits. By Turan on the product-4 pairs of the neighbors, and then exact aggregation by destination,
~~~
sum_(a in M(T)) beta(deg(a),3) ≤ sum_(R in P(T)) m(T,R) ≤ 2|P(T)| + |P*(T)|.
~~~
In particular every degree d forces beta(d,3) transports, not that many different physical 028s. The earlier bound 6(C123−99)−E0 counts exceptional native axes, **not** exceptional (T,R) pairs.

**Independent real check.** At a double of T of sign s, a=b=c=s, h=k=0, R=0. At a double of R of sign t, a=−b=−c=t, h=k=0, T=0. This follows either by applying the double-site rule at both owners or by the unit 022s h+b, k+c, a+h, a+k, h−c and k−b. In particular every old/new pair of doubles is nonadjacent: a has equal signs there if s=t, and b has equal signs if s=−t; genuine 018 shores are independent. Let S=T+R. Then S²=60,U²=44,S·U=0, and a·S=22,a·U=0. Sum the centered station fields at the d doubles of T and e doubles of R with their respective signs to form D. Write st for the product of signed sums in the two groups (zero unless both have just one). Then
~~~
D²=(196(d+e)+112(d+e−2)+14st)/9,
D·S=14(d+e),   D·U=14(d−e),    a·D=7(d+e).
~~~
Here each centered station has norm 196/9; two nonedges have product 7/9, and the two opposite signs within a doubled group multiply the adjacent product −56/9 by −1. Project all a onto S,U,D. The common squared projection mu is 2627/309, 265/31, 40909/4659, 9 for (d,e,st)=(1,1,+1),(1,1,−1),(1,2,0),(2,2,0). Interchanging (d,e) changes nothing. With or without the direct 028 price the remaining vectors have nonnegative squared sum; using only candidate products 4,7 yields (mu−7)m²+6 times the number of product-4 pairs ≤11m. The resulting weaker real caps are 7,7,6,5.

Run `python3 -IB verify.py` for the signed site, Gram, projection and balanced-population arithmetic.
