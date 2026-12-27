# True 444s pay universal low-cost triples and quartets of neutral sources

Zhang, Yongxian

Let P_i be the actual directed eligible record bank of size i=16,…,26 in the seven-family neutral ledger; M_i counts all mixed receipts whose larger extra has size i when the founder is chosen among minimum-size sources. G444 is the actual physical count of charge-four fields of squared norm 44 (one fixed charge sign, hence a count of 44-point sets). In appropriate single-founder ledgers, independently of rank,
```
 M26 + 2   Σ_(c≤53) R_(26,26,c) ≤ P26 + 44G444,
 M26 + 3/2 Σ_(c≤55) R_(26,26,c) ≤ P26 + 24G444.
```
One can count *all* source sizes with a single 444 budget, or all mixed receipts as well via the two physical edge thresholds below. The multiplicity bounds are on the actual rooted receipts, not just distinct W. No upper on a raw unmarked 444 coset is substituted for the true inventory.

## Equality on three or four actual sources

At a physical rooted slot (p,Q), all actual source fields f take +1 on p, −1 on the independent four tips Q, and zero on the rest of the link. Write n_x=||x||² and c_xy=||d_p−x−y||²=n_x+n_y+2x·y−5. For their sum F over k sources, the [exact physical-center bound](https://github.com/mxym/math/commit/800300b344fafa6faee896c0e96697d1cd99d865) gives F²≥96 for k=3 and ≥152 for k=4, without requiring equal n_x. In a triangle with every 2c_xy≤n_x+n_y+54, summing the three inequalities gives F²≤96. In a quartet with every 3c_xy≤2(n_x+n_y)+61, all six give F²≤152. Thus in either case every constituent edge is exactly tight. For k=3 the total of c is Σn_x+F²−15; for k=4 it is 2Σn_x+F²−30. In a tight quartet all n_x are 2 mod 3, hence each is 20 or 26; the formula covers both mixed and unmixed quartets.

Put D=3I−A, Y=F+D1_Q. Since Q is independent, ||D1_Q||²=116; each f·D1_Q=−28. For the tight triangle ||Y||²=96+116−168=44; for the quartet 152+116−224=44. Its sum is −44, so every one of its integral entries is 0 or −1 and H=−Y is an actual 44-set, not just a formal witness. In the triangle p belongs to H and its four H-neighbors are exactly the four mates of Q, recovering the entire slot from H,p. This generalizes the [known same-size 018 triple switch](https://github.com/mxym/math/commit/bba875d0f) to all the asserted triangles; the inverse sum of three need **not** recover its individual sources. At fixed p,Q and fixed two sources, different third sources give distinct actual H. Therefore for the triangle-threshold graph the common-neighbor count at any edge is at most q_s, where q_s counts the actual eligible H at that slot. Summing q_s over slots costs at most 44G444, because each p belongs to H and fixes Q uniquely.

For the quartet, F'=8h−F (h is the physical slot center) is integral neutral, has the same near values as F and the same squared norm 152, by orthogonality and k=4. Thus Y'=8h−F+D1_Q is another actual 444. For a fixed triangle of sources, all its different fourth choices pay **two distinct** actual 444s with no cross-reuse. Within either choice of sign the fourth field is recovered from the sum and the three given fields. An opposite-sign collision would entail F_w+F_v=8h, allowing even w=v. For a member x of the fixed triangle P, tightness gives x·F_w=38+(4n_x−Σ_{a∈P}n_a−n_w)/6. Also x·h=35/4. Equality would force 8n_x=2Σ_{a∈P}n_a+n_w+n_v−36 for all x∈P, so the three n_x are equal to n. This yields n_w+n_v=2n+36>52, impossible. In particular Y and Y' cannot be the same even within one quartet.

For both quartet images p lies outside H, and precisely four **full** link edges belong to H, with Q one of their 16 transversals. There are at most **six** possible such p for any physical H, at every rank, by the [saturated-zero theorem](https://github.com/mxym/math/commit/7abd805c); it uses exactly this eight-neighbor/four-full-edge property and has no native or absence assumption. Even without that refinement the elementary bound is eleven: every one of the 88 edges in the quartic H has a unique cap, and each of the 55 exterior p uses at least one H edge on its link, so four-full-edge p use three extra above this baseline. Thus the actual q_s for the quartet slots sum to ≤96G444 with the six-root theorem. A fixed triangle has at most q_s/2 common fourth neighbors. For reference the secondary pair Y,Y' is fixed from H,p and those four full edges, independently of the choice of transversal Q: their sum is −2·1−2d_p−D1_(Q∪mates(Q)), by the explicit center table. The two Hs have 20 common points, the eight tips and the twelve exterior EE labels. None of this claims unique Q among the sixteen.

## Why these upper prices use the *average* degree

For a simple graph on k vertices with e>0, write dbar=2e/k and T for its number of triangles. For every edge ij its common-neighbor count b_ij≥deg(i)+deg(j)−k; summing and applying Cauchy gives 3T/e≥2 dbar−k. If every edge has at most q_s common neighbors, then 2 dbar≤k+q_s.

For the quartet threshold let L be the number of four-cliques. If T=0, dbar≤k/2 already. Otherwise for a fixed triangle the sum of its three edge codegrees is at most k+2 times its three-way common-neighbor count: a vertex adjacent to j triangle points contributes binom(j,2)≤1+2·1_(j=3). Summing over triangles and applying Cauchy gives 9T²/e≤Σ_edge b_ij²≤kT+8L. With the previous inequality, 4L/T≥(9T/e−k)/2≥3 dbar−2k. Since every triangle's common fourths number at most q_s/2, it follows (3/2)dbar≤k+q_s/4.

Choose a minimum-degree source as the actual star founder, so its degree is at most this uniform mean. Applied to each minimum-size block and charging the larger extras once from their own banks, the two all-size alternatives are
```
 Σ_i M_i + 2 Σ_i Σ_(c≤i+27) R_(i,i,c) ≤ Σ_i P_i + 44G444,
 Σ_i M_i +(3/2)Σ_i Σ_(3c≤4i+61) R_(i,i,c) ≤ Σ_i P_i + 24G444.
```
The same physical H,p,Q is never charged across different i: every slot has just one minimum-size block. One may restrict to any set of i and pay the **same** upper correction once, yielding the headlines for i=26. Alternatively use a minimum-degree founder in the whole source set of each slot, without size priority. With P_all=ΣP_i the two threshold graphs above give
```
  2 R_{2c≤n_x+n_y+54} ≤ P_all+44G444,
  (3/2) R_{3c≤2(n_x+n_y)+61} ≤ P_all+24G444,
```
and now every eligible mixed edge is included in the indicated R. Do not combine two different choices by addition. A fixed convex combination of these weights and other *uniform-mean* bank weights works by minimizing the **one combined** degree and paying the convex combination of the corresponding local q_s corrections. The larger of two associated corrections is not a bill to be charged twice.

At rank 38, G444 is already an exact original 138-coordinate linear form (zero-pad the 83 new coordinates when using the 221-column triangular cone). Every charge-four cost-44 field is signed-unit all-negative, and 9·44−11·4²=220 is nonzero mod 7. Thus the [original incidence calibration](../unpublished-neighbor-sieve/shared-norm-18/original-site-populations.md) gives G444=344 W444, exactly the two like-named rows in the pinned atlas. The physical identities include 11G444=Σ_(true135)t(v)+Σ_(true234)t(u) from the [triangle switch](https://github.com/mxym/math/commit/63723422). In the whole-source alternative, substituting P_all=RN+O gives for example 2R_threshold−RN≤O+44G444 with O≤55440, in addition to RN≥15304−B (or ≥79877−B without 018). These do not prove the global contradiction: both the complementary receipts and the size of the actual 444 stock matter.