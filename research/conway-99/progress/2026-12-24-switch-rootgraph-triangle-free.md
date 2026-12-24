# The physical root-pair graph on each radius-13 to radius-17 double switch is triangle-free

Zhang, Yongxian

Fix an unoriented signed-unit neutral difference line δ with shores U,V of size r, 13<=r<=17. On its exterior blind points draw an edge {p,q} whenever an unordered pair of genuine 337 fields exchanges by δ, has positives {p,q}, and agrees on both full root slots. The [fixed-switch uniqueness theorem](https://github.com/mxym/math/commit/573a9c6d692bedb60bbb469426930c3aa2069796) shows that edges count physical source pairs exactly, not merely a quotient of the pairs. We prove that **this graph has no triangle**. No rank or family-absence assumption is used.

For every source edge P orient its first field b_P to be -1 on U, zero on V. Its remaining 35−r negatives are the set F_P outside the shores. Its partner is b_P+δ. All source roots are blind to δ. Put Z=U union V, m=e(U)=e(V), s2 the sum of squared internal degrees on both shores, and h the common shore-height on the exterior. From the moments of the preceding theorem,
```
Σh=10r−4m,         Σh(h−1)=2r(r−7)−14m−s2.
```
Sums here include all exterior sites; roots have h=0. Since (h−2)(h−3) is nonnegative on integers and contributes 6 on a blind site, the number K of blind vertices satisfies
```
6K <= 2r²−66r+594+2m−s2 <= 2r²−66r+594−2m .
```
We used s2>=4m. Thus K<=12,10,9,8,8 at the five successive radii. At r13, if m=1 the earlier blind-energy bound gives K<=8; m>=2 cannot support a double pair.

## Sign consistency for two edges at a blind vertex

Take distinct source edges P1={p,q}, P2={p,z}. The two roots of any one source are nonadjacent. Set e=1[q is adjacent to z] in the **original** 99-graph; n=1_{q in F2}+1_{z in F1}, and k=||b_1−b_2||²/2. The exchanged values at q,z are either zero or negative in the other field. Write
```
C_r=2r²−62r+530−14m−s2 .
```
The following two inequalities hold:
```
e=0:  8k <= C_r+10+30n ;     e=1: 8k <= C_r−12+34n .
```
Here are the details. On all vertices outside Z, including the roots, write t=1_F1+1_F2 and a=A(1_P1+1_P2), so the common root p is weighted twice. Both variables vanish on Z when taken as full vectors. We have Σt=70−2r, Σa=56, Σa²=104−2e (use A²=12I−A+2J), Σah=8r, Σth=4r−4m and Σat=72+2e−4n. For the last identity each root pair sees its own common negatives twenty times. Across the two fields, the cross counts come from (A+4I)1_Fj=6*1+(A+4I)1_Pj−(A+4I)1_U, evaluated at the other blind root pair, giving 12+e+4−4|P_i intersect F_j| each.

For u=h−a the pointwise identity
```
 (u−2)(u−3)+t(4u−2)−4*1[t=1]=(u+2t−2)(u+2t−3)>=0
```
is integral. The sum of its first two terms is C_r+20−10e+16n by the moments above. Retain, rather than drop, the right-hand residuals at the three roots. The common root contributes 6. At each other root, t is either 0 or 1, its a equals e, and the residual is 6 or 0 when e=0, 12 or 2 when e=1 (listed in increasing t order). Finally 2k=#(t=1)+2+2n by expanding the difference of the positive and negative indicators. Substitution gives the two claimed bounds.

If n=1, a secondary difference has a coordinate of absolute value two. Orient that coordinate positive and subtract its station column. The result has charge -1 and squared norm 2k−5; the signed charge-one lower bound 21 forces k>=13. But C_r<=62 and both inequalities give k<13. Hence **the two cross signs are always the same**. If both are zero, an adjacent q,z is also impossible by k>=7 and C_r<=62.

## The three-source moment

Suppose a candidate triangle has vertices p,q,z. These three are mutually nonadjacent in the original graph. There is one oriented field for each of the three edges. All three fields have the **same** value at the one omitted root: by the previous sign consistency, either all omissions are zero or all are negative. Let n=0 or 1 accordingly.

Outside Z and the three roots put t=sum of the three indicators 1_Fi and a=number of neighbors in {p,q,z}. Now t=0,..,3. Write T for the number of stations with t=1 or 2. We have
```
#stations=96−2r;    Σa=42, Σa²=54, Σah=6r;
Σt=3(35−r−n),    Σth=6r−6m,      Σat=78−12n.
```
The three roots have height zero and no contacts with one another. In one field the two positive roots see ten negatives each; its omitted root, having no positive neighbor, sees six negatives if zero and two if negative. None of these are on a switch shore or at another root. This proves the last identity.

For u=h−a the new integral identity is
```
 (u−2)(u−3)+2t(u−1)−2*1[t=1 or 2]=(u+t−2)(u+t−3)>=0.
```
Indeed t(3−t) equals twice the indicated bit. The height moments give
```
2T <= 2(r−15)²+24+30n−10m−s2.
```
Thus T<=16 if n=0 and T<=31 if n=1 throughout r=13,...,17. Let k_ij denote the half distance of two of the three oriented sources. At each of the T stations, two of their three squared coordinate differences are 1; the three omitted-root stations have values (1,1,−n). Hence Σk_ij=T+3(1+n)².

For n=0, each difference is a nonzero integral neutral, so Σk_ij>=21 whereas T+3<=19. For n=1 replace each source b_P simultaneously by b_P−d_p−d_q using **its own** two roots. In a pairwise difference the common root column cancels. At the two exclusive nonadjacent roots the old difference had +2 and −2, so subtracting the corresponding difference of station columns changes its norm by 42−56=−14. The result is nonzero (the old +2 becomes −1 there), integral, and neutral. Thus the three transformed half-distances are at least seven and sum to T+12−21<=22. They would be (7,7,7) or (7,7,8). Orient the two norm-14 differences from their shared vertex. Their inner product would then be 7 or 6, respectively. The distinct Fano lines have absolute pairing only 0,1,2 or 4 by the [rank-free Fano theorem](2026-12-20-norm14-all-intersect-orthogonal-ten.md). They cannot be the same unoriented line either, since the third norm is neither zero nor 56. This eliminates the last possibility and proves triangle-freeness.

By Mantel, the number of physical double pairs using the one unoriented switch is <=floor(K²/4). At radii 13,14,15,16,17 this is at most **36,25,20,16,16** respectively, or 16 for a usable r13 line with m=1. Hence D13<=18 N026 when N026 counts both orientations of actual signed-unit neutral fields, versus 105 N026/2 in the first fixed-root bound. The quotas concern full physical axes, not oriented source edges; no price for the same event is added twice. Large raw high-cost shells still need not be scarce, and this is not a global rank contradiction.