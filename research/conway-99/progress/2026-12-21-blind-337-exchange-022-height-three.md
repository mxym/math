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

Assume no unit 026. Fix a signed-unit 335 output w=1_a−1_T. Form the graph whose vertices are actual 337 markings and join two when they realize w by the radius-eleven, two-blind-root construction above. At every 337 vertex the degree is at most one, and the edges have distinct unoriented difference lines.

First fix a vertex b. Its positive pair P is intrinsic. Suppose two different partners b_i=b+1_{S_i}−1_{R_i} give the same w, i=1,2, where b is negative on S_i. Put x=1_{S_1}−1_{S_2}, y=1_{R_1}−1_{R_2}, s=|S_1\\S_2|, t=|R_1\\R_2|. Both S_i are drawn from the 17 negative vertices F of b far from P; both R_i consist of far zeros. Therefore x and y have disjoint supports, s≤6, t≤11. Equality of the symmetric midpoint fields c_i=b−A1_{S_i}+3·1_{R_i}+1=w+D_p+D_q gives Ax=3y. Since x−y=b_1−b_2 is a bottom eigenvector, Ay=4x−y. Taking inner products, 3||y||²=〈Ax,y〉=〈x,Ay〉=4||x||², so 3t=4s. The only nonzero possibilities are (s,t)=(3,4),(6,8).

In the former case b_1,b_2 are actual 337s with common pair P and exchange radius seven, since their difference x−y has s+t=7 entries on each sign. Their difference is blind at p,q: all sites in S_i,R_i miss P. For this new pair form its own symmetric midpoint c_*=b_1−A1_{S_*}+3·1_{R_*}+1 (orient the exchanged sites S_* as the negatives of b_1). It has charge one, cost 21−14m_* for m_*=e(S_*)≥0 and c_*(p)=2. Thus c_*−D_p is neutral, is −1 at p, and has squared norm 21−14m_*+23−2(14+2)=12−14m_*<14, below the nonzero neutral minimum.

In the latter case S_1∪S_2=F, since 11+6=17. Each S_i is independent by the one-blind result proved above. For a site in S_1\\S_2, Ax=3y=0, and it has no neighbors in S_1\\S_2; hence it has none in S_2\\S_1. Thus all of F is independent. But in a 337 without unit 026 the positive companion K consists of the two common negative caps and the two four-site private zero sets, and the far-edge identity [paired path forests, opening and integer edge counts](2026-12-20-conway-337-colored-paths/README.md) gives e(F)=e(K)+1≥1. This rules out the second possibility and proves the matching assertion.

Finally fix an unoriented difference line ±f. Its two shores, common exterior height h, and zero-height exterior set Z are intrinsic. In any preimage, T∩Z=P: both roots belong to this intersection, while at every other zero-height exterior site, w=b+1+η≥0. Thus w and ±f recover P. Choose the orientation of f, with S the negative sites of b switched upward: then b=w+D_p+D_q+A1_S−3·1_R−1 is unique, and the other orientation gives the opposite endpoint. This proves the distinct-line assertion. It is not injectivity from w alone to an edge.
