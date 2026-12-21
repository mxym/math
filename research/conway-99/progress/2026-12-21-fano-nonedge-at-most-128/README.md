# A four-flag nonedge Gram bound: at most 128 Fano lines at every rank

Zhang, Yongxian

In a hypothetical strongly regular graph (99,14,1,2), let n count antipodal integral norm-14 eigenlines, counting a signed Fano field and its negative as one. **n≤128**, i.e. the number of oriented fields is at most 256. No symmetry, rank or shell-absence assumption. The bound does not exclude the graph.

We use only the two-shore Fano structure, its independent 15-point invisible set, the proved pair table and the [two common sites are adjacent theorem](../2026-12-21-fano-angle-two-share-edge.md), commit 3f633c15. Put S_i=support and W_i=invisible set, s_i,w_i their indicators. For two distinct lines write (k,t,u)=(absolute scalar product,|S_i∩S_j|,|S_i∩W_j|). As in [the intersections table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) the five cases are (0,4,0),(1,1,3),(2,2,2),(4,4,0),(4,4,2); the orthogonal (0,4,2) case was eliminated already (both Fanos extend in a common maximal space; their blind sets are disjoint and avoid the other support). Include (14,14,0) on the diagonal.

**The four flags.** Use the 4158 unordered nonedges as common coordinates. For each Fano let c,o,b,d indicate respectively nonedges whose two sites are on the same Fano shore, on opposite shores, both in W, or one in S and one in W. The four flag sets are disjoint and have 42,21,105,210 members. For two lines i,j, write H for their four-by-four ordinary flag Gram block before projection.

* Distinct crossing sets o_i,o_j are disjoint. In product-one there is only one common site. At product four, opposite shared vertices are adjacent on the square. At product two the two common sites are adjacent by 3f633c15. For an orthogonal pair the common +/+ and −/− sites are adjacent in either alignment, by the [rank-free orthogonal-pair lemma](../../unpublished-neighbor-sieve/shared-norm-18/rank36-four-orthogonal-cut.md). Thus off-diagonal H_oo=0, H_cc=2[k=4], H_co=H_oc=2[k=0]. For the last count, in the orthogonal 2-by-2 singleton cells there are two pairs same sign in i and opposite in j, automatically nonadjacent by independence of the i shores.
* Let s=(s_+,s_−) count S_i^±∩S_j, and v=(v_+,v_−) count S_i^±∩W_j. On the diagonal s=(7,7),v=(0,0); in product zero s=(2,2),v=0; in product one choose the shared sign positive so s=(1,0),v=(3,0) by the signed blind identity. In products 2 or 4, s=(k/2,k/2) and v=(u/2,u/2). The equations are symmetric on interchanging i,j, even when a global orientation choice is impossible.
* The blind overlap is w=|W_i∩W_j|=(3t+5u−12)/2: w_i=1+s_i−A s_i/2 by the one-contact-or-blind rule and A²=12I−A+2J; also s_i·A s_j=28+2t−2u. Hence H_bb=C(w,2), H_dd=tw+u², H_bd=wu, H_cb=C(v_+,2)+C(v_−,2), H_ob=v_+v_−, H_cd=s_+v_++s_−v_− and H_od=s_+v_−+s_−v_+. All indicated pairs are automatically nonadjacent because W is independent and anticomplete to its support. These formulas include the diagonal entries and have the same values after transposing i,j.

**Remove the vertex part.** The unsigned vertex-nonedge incidence B has BBᵀ=84I+Abar, with eigenvalues 168,87,80 on constants and the original −4,+3 eigenspaces. For a flag feature its B-image is a s_i+b w_i, where (a,b)=(6,0),(3,0),(0,14),(15,14) in the c,o,b,d order. On the two nonconstant eigenspaces the projection of w_i equals respectively 3 and −1/2 times the projection of s_i, directly by its formula. The normalized pairings p,q of the −4,+3 projections of s_i are the [published elementary expressions](../2026-12-20-norm14-universal-at-most-207/README.md):

    p=(9t+18u−56)/70,  q=(11/120)(t−196/99−(10/9)p).

For flag feature pairs with coefficients (a,b),(c,d), subtract from their ordinary H entry

    (14a+15b)(14c+15d)/(99·168)
     + (10/(9·87))(a+3b)(c+3d)p
     + (120/(11·80))(a−b/2)(c−d/2)q.

The resulting block K is exactly the Gram between feature vectors projected to ker B. For each real four-vector v, the scalar blocks vᵀK_ij v define a PSD kernel; the coefficient vectors may have either sign.

**Five small test vectors suffice.** verify.py uses (1,6,1,−1),(2,−6,−3,2),(2,−5,−3,2),(3,−3,−3,2),(5,6,−2,1). The five displayed rational weights in the checker are positive. Their sum of kernels has off-diagonal value −1 on EACH of the five pair types, and diagonal 1664115996/12914297−1. Summing over ordered pairs gives 0≤n·(1664115996/12914297−n). This proves n≤128. The checker uses only exact standard-library Fractions, and is independent of any station atlas, LP solver, external computation or unproved root histogram.
