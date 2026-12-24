# A 333 population bound with both Fano shores fixed, but all fifteen free seats shared

Zhang, Yongxian

Consider the rank-42 support contained in `{026,228,230}`, with a true Fano. Fix its sign once: its two shores are P and N, and W is the fifteen-point independent set missing both. A positive 333 is (t=-1_T), with every vertex of T having two neighbors in T, every vertex outside having six. Let U=T∩P, D=T∩N, k=|U|=|D|, w=|T∩W|, and let e count the Fano edges between U and D. The [actual 29-site footprint theorem](https://github.com/mxym/math/commit/d897513a9e1552fd0faa70df6fbd5d9febd16869) gives (k,w)=(2,3) or (3,9) and e≤5. All bounds below count different true T with **only the two shore subsets fixed**. Their W subsets and their 70 remote coordinates can differ freely.

1. No low mark can have e=4.
2. For a fixed low shore pattern with e=3, at most **three** true marks can occur. For the two e=2 shore patterns the caps are 34 and 33 respectively.
3. For high marks, a fixed e=5 shore pattern has at most **one** true mark (across *all* W choices). The three e=4 patterns have caps **5, 6, 6**. There are consequently at most 168 e=5 high marks and at most 504 e=3 low marks in total, for this Fano. We do not bound all e=1 low marks or e=3 high marks by this argument. In particular these are not an exclusion of the selected palette or of rank 42.

## One actual short field rules out the low square

Write (d_x=3e_x-1_{N(x)}), a true charge-one field. Its norm is 23; the distinct off-diagonal products are −5 on an edge and 2 on a nonedge. For the mark t, (t·d_x=-1) on T and 6 off T. In a low square let α be +1 on the three selected W points and −1 on the ten unselected shore points, zero elsewhere. The unselected shores induce exactly 16 Fano edges: 28−16+4. The W points have no induced edges to the shores or among themselves. Thus (S=Σα_xd_x) has squared norm (21·13−14·16+2·49=147), charge −7, and (t·S=-63). Now 2t+S is an actual charge −1 vector of squared norm 27. Up to sign this is a forbidden **raw** 127 on this face, not a short unit-column inference. See the [raw absences and 333 distance spectrum](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd).

## Upper bound for the total squared physical occupancy

Take any m distinct T in the same shore class, and let (a_x) be the number that contain x. Then (Σ_x a_x^2=33m+2Σ_{i<j}|T_i∩T_j|). Every distinct intersection is at most 20. In the native anisotropic plane each 333 has an actual label c of squared norm 5 over F7. The same [distance theorem](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd) gives (j≡3c·d+4 (mod 7)). The eight labels with squared norm 5 have their potentially 20 pairs on one simple eight-cycle (also checked directly in the certificate). Thus all actual intersection-20 pairs go between the two sides of a single bipartition, even with repeated labels. There are at most floor(m²/4) such pairs; every other pair costs at most 19. Consequently
```
  Σ_x a_x^2 ≤ 19m²+14m+2⌊m²/4⌋.
```

## Lower bound using the actual 49 endpoint pools

Each remote vertex has one neighbor on P and one on N. Label the seven points on each shore by the seven nonzero binary triples. Adjacency between p and n is (b_{pn}=p·n (mod 2)). The pool with endpoint labels (p,n) has exactly (z_{pn}=2-b_{pn}) actual vertices: it comprises all common neighbors of p and n, none of which belongs to a shore or W.

On P and N the total squared occupancy is exactly (2km²). On W the occupancies sum to wm: writing (wm=15q+h), their squared sum is at least ((15-h)q²+h(q+1)²). For the remote pools exact row and column occupancy sums are m times
```
 R_p= (2 if p∈U else 6)-Σ_{n∈D}b_{pn}, 
 C_n= (2 if n∈D else 6)-Σ_{p∈U}b_{pn}.
```
This counts actual edges into T from each of the fourteen fixed vertices. For any integer row and column prices (s_p,t_n) (of either sign), the remote part of the squared total is at least
```
 m(Σ_ps_pR_p+Σ_nt_nC_n)
 +Σ_{p,n} z_{pn}min_{0≤v≤m, v∈Z}{v²-(s_p+t_n)v}.
```
Indeed apply the single-site bound separately to the integer (a_x) of *every actual remote vertex*. No claim about optimality of the prices is required.

| U | D | k | e | labelled choices | tested m | lower | upper |
|---|---|---:|---:|---:|---:|---:|---:|
| 1,2 | 1,2 | 2 | 2 | 84 | 35 | 24,379 | 24,377 |
| 1,2 | 1,3 | 2 | 3 | 168 | 4 | 370 | 368 |
| 1,2 | 1,5 | 2 | 2 | 84 | 34 | 23,032 | 23,018 |
| 1,2,3 | 1,2,4 | 3 | 4 | 168 | 6 | 792 | 786 |
| 1,2,3 | 1,4,5 | 3 | 4 | 21 | 7 | 1,055 | 1,053 |
| 1,2,4 | 1,2,5 | 3 | 4 | 168 | 7 | 1,061 | 1,053 |
| 1,2,4 | 1,3,6 | 3 | 5 | 168 | 2 | 108 | 106 |

Each line is a strict contradiction already for that many T, so any larger number is also impossible by taking a subset. An e=5 pattern with a selected shore vertex of induced degree 3 is impossible for a true 333; all the other e=5 choices are in the final orbit. The accompanying standard-library certificate lists all integer prices and covers all 441 low and 1,225 high pairs of shore choices using ordinary Fano-plane relabellings and a shore swap. No automorphism of the unknown graph is assumed.

Run `python -I verify.py`. The graph problem and the other shore types remain open.
