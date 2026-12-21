# A blind positive root forces independent small 337 exchange shores; a blind pair at radius eleven forces height three

Zhang, Yongxian

Let true 337 fields b,b'=b+f have common nonadjacent positive roots p,q. Write f=1_S−1_R, |S|=|R|=r, take b negative on S, and let m=e(S)=e(R). The height h(x) off S∪R is its common neighbor count on each shore. Assume one root p is blind, h(p)=0. For the symmetric field c=b−A1_S+3 1_R+1, charge(c)=r−6, c²=2r²−21r+70−14m, and c(p)=2. Hence with D_x=(3I−A)e_x and D_x·c=7c(x)+2charge(c),
```
 r=10:   c−D_p has charge 3 and cost 39−14m;
 r=11:   c−D_p has charge 4 and cost 56−14m.
```
In either case the absolute coordinate-sum lower bound (33 or 44) proves **m=0**. This needs neither 026 nor absences of 228/230. Consequently the conditional independent-shore assumption in any radius-10 or radius-11 low-contact result is automatic once there is a blind positive root.

Now take r=11 and **both** roots blind, and assume both common root-neighbors are negative (in particular no unit026 suffices). Then w=c−D_p−D_q has charge 3 and cost 81+50−2(28+20)=35. Its defect Σw(w+1)=2. A −2 at x would give w+D_x of charge four and cost 35+23+2(−14+6)=42<44. Therefore it is a genuine 335: w=1_a−1_T, |T|=34, a its single positive point. Both roots are negative, and w vanishes on S∪R by their independence and blindness. Away from P,S,R its coordinates are w=b+1−h+η, η=|N(x)∩P|. On a far zero of f this gives h≤2. On a private neighbor of one root h≤3, with equality only when b=0 and w=−1. On the two common neighbors we use b=−1, so w=2−h and again h≤3 with w=−1 at equality. Similarly the positive a has h(a)≤1; this uses b=−1 at any common neighbor.

For every x∈S, w(x)=0, so the field equation says |N(x)∩T|=6+[x~a]. Summing over S gives
```
                       ∑_(t∈T) h(t) = 66+h(a).
```
The two roots in T have height zero; the other 32 members have height at most three. Thus there must be at least **2+h(a) height-three points**. They are all in N(p)∪N(q), all w-negative. Writing k for their total, the exterior height census of f is (n0,n1,n2,n3)=(11−k,22+3k,44−3k,k): ∑h=110 and ∑binom(h,2)=2binom(11,2)−11binom(4,2)=44. In particular a no-height-three radius-11 difference cannot occur at two blind positive roots, in contrast to [the radius-10 case](2026-12-21-blind-root-337-per-020-at-most-three.md), where such an exchange requires height at most two.

There is a further intrinsic placement rule for a. Let C be the 24 negatives shared by b,b'. Summing negative contacts from S gives ∑_C h=22 (the blind root condition and independence give two common-negative neighbors at each S-site). On C we have h=η−w, and ∑_C η=20, since all ten negative neighbors of each root are common. Therefore
```
                  |C∩T|=2+[a∈C].
```
The fields b,w satisfy b·w=0: indeed b·c=4+2r=26 by the midpoint identity and b·(D_p+D_q)=26. Thus y=−b−w−1 (also using b' in place of b) has charge three and cost 39. If a∈C, the two y's are signed unit, with the **same three positives C∩T** and norm-22 difference. If a∉C then a is a shared zero of both inputs (not in the roots or f-support), y(a)=−2, and the two positives of y are C∩T. At each old root y=−1. Now y+D_a has charge four and cost 46, so its +1 at a consumes its entire defect and no negative neighbor of a in y is possible. Both roots therefore miss a. In this case **a is a far blind shared zero** (the coordinate identity for w yields h(a)=0), not a private zero; both positives C∩T neighbor a by the same defect calculation. Thus the three admissible situations for a are: far shared zero of height 0; private common negative of height 0; common root neighbor of height 1. This is a necessity result, not an existence assertion for any of the three.



## A fixed 335 output gives a matching, with distinct difference lines

No missing-shell hypothesis is required in this section. In a two-blind-root radius-eleven exchange the calculation of w and its genuine 335 shape above did not use the common-cap assumption; that assumption was only used in the subsequent height and placement conclusions. Fix a 335 output w=1_a−1_T. The graph on actual 337 markings in which an edge records a two-blind-root radius-eleven exchange producing w is a matching, and its edges have distinct unoriented difference lines.

Fix an endpoint b with its intrinsic nonadjacent positive pair P. Suppose two different partners b_i=b+1_{S_i}−1_{R_i} give the same w, with b negative on S_i. Put x=1_{S_1}−1_{S_2}, y=1_{R_1}−1_{R_2}, s=|S_1\\S_2|, t=|R_1\\R_2|. The S_i are drawn from the far-negative set F of b, and the R_i from its far zeros, so x,y have disjoint supports. The two ten-point negative neighborhoods of the positive roots overlap on at most two vertices, hence |F|≤17; equality requires both common neighbors to be negative. In particular s≤6. Equality of the symmetric midpoint fields c_i=b−A1_{S_i}+3·1_{R_i}+1=w+D_p+D_q gives Ax=3y. Since x−y is a bottom eigenvector, Ay=4x−y. Then 3||y||²=〈Ax,y〉=〈x,Ay〉=4||x||², so 3t=4s. Either (s,t)=(3,4) or (6,8).

The first is impossible in any such common-midpoint relation, blind or not: at each of the four sites of y=+1, Ax=3 requires all three sites x=+1 as neighbors. Two distinct such sites would have three common neighbors. This argument also proves: at *any* two-blind-root exchange radius 12≤r≤17 and any graph rank, a fixed 337 endpoint and a fixed symmetric midpoint determine the other 337, since s≤17−r≤5 excludes all remaining choices. This latter assertion does not need independent shores, or a short-shell assumption on the midpoint itself.

For (s,t)=(6,8), S_1∪S_2 contains seventeen vertices, so it equals F, and both common caps are negative. The two S_i are independent by the single-blind radius-eleven lemma. On S_1\\S_2 the equation Ax=3y=0 now forbids all edges to S_2\\S_1, since there are none to S_1\\S_2. Thus F would be independent. Let K consist of the two common negative caps and the four private zeros near each root. No independence of these private zeros is needed. The physical charge-one field b−D_p−D_q is 1_K−1_F−2·1_P. Its eigenfield equation on F gives d_K=2+d_F, and on K gives d_F=6+d_K−2η. The total root incidence on K is 12; summing the same cut in both directions gives 34+2e(F)=60+2e(K)−24, or e(F)=e(K)+1≥1. This contradicts independence and proves the matching claim. This is also a short direct derivation of the [paired-forest far-edge identity](2026-12-20-conway-337-colored-paths/README.md), without its no-unit-026 assumption.

Finally fix an unoriented difference line ±f. Its two shores, common exterior height h, and zero-height exterior set Z are intrinsic. In any preimage, T∩Z=P: both roots belong to this intersection, while at every other zero-height exterior site, w=b+1+η≥0. Thus w and ±f recover P. Choose the orientation of f, with S the negative sites of b switched upward: then b=w+D_p+D_q+A1_S−3·1_R−1 is unique, and the other orientation gives the opposite endpoint. This proves the distinct-line assertion. It is not injectivity from w alone to an edge.
