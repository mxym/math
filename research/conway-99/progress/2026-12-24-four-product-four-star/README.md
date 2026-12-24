# At most four mutual product-four neighbors, and at most 22 angle-ten neighbors altogether

Zhang, Yongxian. For any true 018 x in any SRG(99,14,1,2), orient its true angle-ten neighbors y so that x·y=10. **At most four can have pairwise product 4. There are at most 22 neighbors in total, without any angle condition on pairs of neighbors.** In particular, for the entire unoriented 018 population N and its angle-ten edge count E10, E10≤11N. These are rank-independent physical restrictions; we do not assert that four or 22 is attained, or that they by themselves exclude all graphs.

### A fourth true field fixes the intersection
For each neighbor put q_i=x−y_i. For two mutually product-four neighbors we have q_i·q_j=2, q_i·x=q_j·x=8, so g=x−q_i−q_j is an actual neutral field of cost 18+16+16+4−32=22. The short-shell theorem makes this a signed unit field. It follows immediately that the q_i,q_j stations of equal nonzero sign cannot lie off x. On x both signs have to agree with x. If there are j opposite-sign common stations then their physical halves inside x intersect in exactly j+2 stations. By the [complete one-double exclusion and two-double bound](https://github.com/mxym/math/commit/82ff05b8c6c7b959a34f64da38ad79ec68888b34) j is 0 or 2, with opposite signs of the doubles in the latter case. Thus the usable half-intersections are exactly among 2 and 4, not 0,1,3. A four-intersection forces exactly one off-x site of each ordered opposite polarity. A two-intersection forces no off-x shared support. This new restriction removes many abstract cliques before the station price.

### Complete roots and physical station columns
Use the previous paper's exhaustive independent, opposite-regular 9+9 x-support census and real 4+4 halves of crossing 11 or 12. Under the necessary pair intersection 2 or 4, the complete census across the 26 possible x boards gives
```
size:          1     2     3    4   5  6
cliques:     306  1035  1018  277  26  1
```
These are relaxed named sets before source reconstruction. It suffices to exclude all 26 five-sets. The unique six-set is also checked separately.

Fix one set of halves. Each of the 81 outside stations v selects its actual neighbors S among the 18 sites of x. There are h in each sign of x, with 0≤h≤3. Two x stations i,j used by S must still have positive common-neighbor budget L_ij=2−A_ij−Σ_{u∈supp x} A_iu A_uj. Let z_i=q_i(v). For each selected half (P_i,N_i), set u_i=|S∩P_i|, v_i=|S∩N_i|. If z_i=0, then u_i,v_i≤2 by the exterior height of 016. If z_i=+1 then u_i=0 and v_i=h, because q_i and x−q_i cannot see another site of their own sign; if z_i=−1 then u_i=h and v_i=0. Enumerate all such (S,z), permitting even a blind S when z_i≠0 in this relaxation. Any two nonzero z_i,z_j must have opposite signs and their halves intersect in four; otherwise their price is inadmissible by g. No unknown exterior adjacencies or integer solver are assumed.

The price lives on actual station-population equalities. The names below correspond exactly to the adjacent dependency-free verifier.
* `plus i`, `minus i`: occurrences of z_i of the indicated sign equal four each: q_i uses four sites per sign on x and four more outside.
* `o i,j,s`: if the two halves meet in four, exactly one station has z_i=s,z_j=−s.
* `w i,p`: Σ_{outside v adjacent p} z_i(v)=−4q_i(p)−Σ_{u∈supp x}A_pu q_i(u), the true neutral eigen-equation at p.
* `p i,j`: Σ 1_{i,j∈S}=L_ij.

Run `node verify.cjs`. It constructs and checks all underlying 68→26 boards, all halves and all 27 tested clique sets. For every case the printed integer combination costs ≥0 at **every** eligible outside column but has a strictly negative right side. There are 18,455 tested columns over the 26 five-sets, plus 880 on the six-set. Negative totals range from −5 to −1. This directly rules out every five or more. The 277 four-sets are not established realizations.

### A per-root cap independent of native status
The complement of each selected half within the actual q_i support is its private eight-set off x. Any such private point sees a selected point: otherwise it has all four q_i neighbors in the complementary half, prohibited by the [no common 016/018 slot theorem in the previous step](https://github.com/mxym/math/commit/82ff05b8c6c7b959a34f64da38ad79ec68888b34). Thus the external x-neighbor signature is nonempty. More precisely the four private sites of either sign each have x-height at least one, with sum 16−e where e=11 or 12 is the selected crossing. This gives heights 1,1,1,2 at crossing eleven and 1,1,1,1 at crossing twelve.

If q_i,q_j use the **same** selected half on x, they cannot have opposite nonzero signs on any outside point: the positive contact of its nonempty x-signature would have to be both selected and unselected. Their dot product is therefore at least eight. The [two-step bound for actual axes](https://github.com/mxym/math/commit/67c8c1a98fc222639ef01d9afb6f4de0818de38a) gives q_i·q_j≤8; they are distinct. Hence their neighboring 018s have product ten with each other, forming a true angle-ten triangle. [Every edge of such a triangle is of crossing twelve](https://github.com/mxym/math/commit/90b90853414b8eacebf7b61d215bfb39829117a9). Thus a crossing-eleven selected half can occur at most once. Three neighbors with one crossing-twelve half would make a clique with x and so a forbidden angle-ten four-cycle; that half occurs at most twice. Across the 26 enumerated x supports, the maximum of (number of crossing-eleven halves)+2(number of crossing-twelve halves) is 22, proving the independent degree bound.

In rank 38 write c for native angle-ten edges, P for actual two-step pairs at their centers whose endpoint product is not four. The original Turán/Cauchy count now gives `2c≤4N` and `(P+E10−c)(4N−2c)≥2(E10−c)^2`. Any center with four native neighbors has no other neighbor. The correction term and the true tuple counts use the same physical graph; one cannot add the old cap or count repeated endpoints as independent supply.
