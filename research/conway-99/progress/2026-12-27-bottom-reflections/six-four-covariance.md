# Four common positives and six equal isolated-root receipts: the joint covariance

Zhang, Yongxian

Let Y,V be distinct signed-unit 125 fields of an SRG(99,14,1,2). Suppose they share exactly four positives S and six [isolated-negative stars with the same two positive neighbors](https://github.com/mxym/math/commit/80fd6797d19270676a11b4aef7adac916893458f). Denote six such centers by R. The following covariance is rank and palette free. It does not assert existence or count the same-star pairs for an entire graph.

Let A,B be the respective three private positive sites, K the common negatives outside R, m=|K|. Let e count edges A--B, and o count opposite-sign sites. For s in S write d_s for its actual number of R neighbors and put H=sum binom(d_s,2). Define t11 to count points of K with exactly one neighbor in A and one in B. Then
```
4m - t11 >= H + 7e - 10o,    H>=12,    ||Y-V||²=30+2o-2m.               (1)
```
In particular when no opposite signs occur, at any rank e>=2 is impossible; if also no genuine 018, the only remaining (e,squared distance) are (0,20),(0,22),(0,24),(1,20). In the distance-24 case every d_s=3 and t11=0. In the (1,20) case every d_s=3, and among the five K sites the degrees (A,B) consist of two (2,1), two (1,2), and one (1,1).

**Triple saturation.** Each private positive in A needs at least six Y-negative neighbors, none from R. The other twelve Y-negatives are exactly the union of these three neighborhoods: the union size is at least 18−3·2=12. Equality says all three positives have no positive neighbor (hence also no S neighbor), each of their pairs shares exactly two Y-negatives, and no site sees all three A. Each non-R Y-negative sees one or two A, and no site outside the negative shore sees more than one. Likewise for B,V. Consequently the graph A--B has degrees at most two. A private A point is V-negative exactly when it sees two B: necessity follows from the V equation, as it misses S. Write x for this number, y symmetrically, o=x+y. The six chosen R are isolated and each sees two S; thus sum d_s=12, H>=12.

**Signed covariance.** Put O outside the union of the two supports. At a site write r,a,b for its number of neighbors in R,A,B, respectively. On O we have a,b in {0,1}. Write g_A=sum a over supp(V) outside supp(Y), g_B symmetrically, and g_AB=sum ab over the union of the supports. The SRG intersections and the actual inside contributions give
```
sum_O binom(r,2)=30−H;   sum_O a=24−g_A;       sum_O b=24−g_B;
sum_O r(a+b)=72;         sum_O ab=18−e−g_AB.
```
Indeed on the core r is supported only on S (every receipt is simultaneously isolated). The three private positives have exactly 18 incident negative neighbors in each own field. On the core r(a+b) vanishes because R sees only S there and S misses A,B. The term 18−e counts common neighbors of the nine A,B pairs, including the unique neighbor of each adjacent pair. Summing the integer nonnegative binom(r−a−b,2), valid also at negative integers, now yields e+g_A+g_B+g_AB<=24−H.

Let P_A=sum a over all V-negative points. The field equation on A gives P_A=6+e−4x, and P_B=6+e−4y. Put A_K=sum_K a, B_K=sum_K b. Apart from K and R, the only V-negatives already in supp(Y) are the x A-points, where a=0. Of B's e contacts with A, 2y are at Y-negative B. Hence
```
g_A=e−2y+P_A−A_K,   g_B=e−2x+P_B−B_K.
```
Every V-exclusive negative outside the Y support has b>=1, so contributes ab>=a there, and the analogous Y-exclusive negatives contribute ab>=b. Thus g_AB>=P_A+P_B−A_K−B_K+sum_K ab. In K each of a,b is 1 or 2, so 2a+2b−ab=4−[a=b=1]. Substitution proves (1). Squared distance follows by expanding Y·V.

**No crossing.** For o=0 the difference is signed-unit. For e>=2, (1) gives squared distance <=16. Norm below14 is impossible, and norm14/16 with three private positives has respectively [at most two](https://github.com/mxym/math/commit/5f7b2739de2be6fb02cd50c6b195b894c07077da) or [at most five](https://github.com/mxym/math/commit/a622a43e0f88dbecc677c733e1e539627d2ab51c) common blind negatives/clean centers. For e=0 or 1 the upper distance is 24 or 20. This gives the asserted list when 018 is absent. Equality at distance 24 has m=3, so H=12 and t11=0.

**Extra actual 020 geometry.** Its two shores have ten points each. Write w for the number of exterior sites with height 0 (the height is the common neighbor count into either shore), j=10, and p for their common internal edge count. The [height second moment](https://github.com/mxym/math/commit/80fd6797d19270676a11b4aef7adac916893458f) gives w<=9−5p. All six R are blind, so p=0: this physical 020 is bipartite, 4-regular on its two shores, I,J. Now
```
w + sum_{exterior h>=3} binom(h−1,2)=9.
```
On an exterior site of height h the 14−2h exterior neighbors have total height 20−5h by G²1_I=12·1_I−G1_I+20. Hence at least 3h−6 of them are blind. A point of K with h>=3 would see at least three blind sites, none from R, although w−6<=2 because this K point itself spends a height defect. Thus every K has h<=2.

A is a triple on I, B a triple on J. The Y-negative neighbors of each A consist of its four 020 core neighbors other than its B contacts, plus K neighbors (none in R). It therefore sees 2+deg_B K. Consequently sum_K a=sum_K b=6+e. At distance 20 there are five K, each of which sees A and B once or twice. If e=1, each triple has exactly two K double-hits, whence t11>=1. From (1), t11<=20−12−7=1. Equality yields the asserted five exact types and balanced d_s.

These are restrictions on genuine fields, not all formal plates having these local statistics; the physical inventories of the 020,022,024 cases are still to be bounded.

Run `python3 -IB six-four-covariance.py` for the exact scalar and finite-profile check.
