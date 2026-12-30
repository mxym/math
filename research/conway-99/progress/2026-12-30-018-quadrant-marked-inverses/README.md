# Two actual 018 lines: four sign quadrants spend genuine marked populations

Zhang, Yongxian

Take genuine 018 lines, whose representatives have independent shores of size nine. Let M be the largest absolute product of distinct lines in the family under study. The following results apply to a single family, and the right-hand shelves count actual fields, not pairs of shells. Write G_qn for the total genuine charge-q norm-n population; E_qn counts its positive physical edges, summed over these fields. No identification of these marks with unrelated raw theta coefficients is needed.

Choose the relative orientation such that f·g=j≥0; when j=0 either choice works for the four-cell sum. Let a,b,c,d be the sizes of (++),(+−),(−+),(−−). Write D=∑binom(v,2) over these four sizes, and Dopp=binom(b,2)+binom(c,2). Then

* for M≤8, ∑_{j=0} D ≤ 6G230−E230, and ∑_{j=1} Dopp ≤3G228−E228;
* for M≤7, ∑_{j=2} Dopp ≤G226−E226;
* for M≤8, ∑_{j=3} [binom(a,3)+binom(d,3)] ≤ G339, restricted if desired to independent positive triples.

The sums count unordered line pairs with specified unordered sites; the angular shelves in this statement are not yet known to give a numerical contradiction for any full palette.

**Reconstructing the signed sum.** For a k-subset I of one quadrant, uniquely orient the two lines positive at I. The oriented product is τ=+j on the aligned quadrants, −j on the opposite quadrants. Put T=f+g in this orientation and X=D_I−T, with d_x=(3I−A)e_x. Independence and d_x·f=7f(x) give T²=36+2τ, X²=36+2τ+2k²−7k, charge k, X=+1 on I. A fixed signed T with T²>4M has at most one unordered signed splitting: two splittings on four different lines bound T² by summing their four cross products; if a line coincides, equality of its signed summand gives the same splitting, and opposite signs would yield a summand of norm 18 whose double is the difference of two other norm-18 fields (strict convexity gives the same lines). Hence the key (X,I) recovers the original pair including the marked quadrant; j=0 requires no division by two or multiplication by two.

For k=2 and τ=0,−1,−2, the squared costs of X are 30,28,26 and its two marked +1 sites are nonadjacent. X is unit. A positive double shifted down gives charge one of squared cost ≤30+23−36=17, below the minimum 21 (larger heights only improve the contradiction). A negative double shifted up gives charge three of cost ≤30+23−20=33; at equality the shifted pivot is +1, contrary to the all-nonpositive mass equality at 33. A pivot of height at most −3 gives cost strictly below 33. Thus the respective positive shore sizes are 4,3,2, and the exact number of available unordered nonedge keys per target is binom(p,2) minus its positive edges. The respective splitting thresholds are T²=36,34,32. For k=3 and τ=3, X has cost 39, with defect 39−33=6. Its three designated +1 sites exhaust the defect ∑X(x)(X(x)+1); all remaining sites have values 0 or −1. Its positive shore is I, so no marked-site factor is needed, and T²=42>4M.

**Independent demand.** Each line contains 72 same-sign pairs on the graph's 4,158 physical nonedges. If r_xy lines have one sign on x,y, a pair of those lines contributes once to D, irrespective of their individual orientations. Thus ∑D=∑binom(r_xy,2)≥β(72N,4158), with the exact integer convex envelope β. To isolate the angle-zero part, all other absolute-angle-j pairs individually satisfy
~~~
j        0 1 2 3 4 5 6  7  8
max D ≤  4 3 3 4 6 6 7 11 16 .
~~~
Indeed, for a quadrant of size v put any i=1,...,v of its sites in I and orient positive there. X takes +1 on I and −2 on the remaining v−i sites, whence 36+2τ+2i²−18i ≥2v by the mass defect. Use r+s≤9 on each row and column of the four-cell table; at j≥6 the short neutral difference has cost ≤24 so cannot have a double (its station shift would have charge one cost ≤19). The tiny table is the exhaustive upper relaxation of these necessary conditions. Consequently subtracting the other rows from the convex lower bound gives an independent lower bound on the angle-zero D, possibly zero; a count of angle-zero pairs by itself does not force a repeated quadrant.

**One fixed Hoffman set.** If in addition every line used is perpendicular to the Hoffman coclique C, distinguish just the same-sign pins I={x,y}⊂C. In the same orientation X·1_C=6, and H=X−1_C is an actual charge-four field of cost 40+2τ, equal to zero at I with ∑_C H=−16. In particular τ≥2. For τ=2, H is an all-nonpositive 444 unit, with exactly six zeros in C; thus at most 15 such pinned pair receipts per H (M≤8). More generally, z=#zeros of H on C satisfies z≤6+(τ−2): writing z=6−∑_{H>0,H∈C}(1+H)+∑_{H<−1,H∈C}(−1−H), the final sum is at most half the total defect H²−44. This gives respectively at most 21,28,55 receipts per raw H of cost 46,48,54 when τ=3,4,7. All counts here fix the same C; they are not claimed simultaneously across different C. These conditional charges impose no raw-026 absence and no vanishing of G444.

Run `python3 -IB verify.py`. For the ambient setup see [the physical path tariff](../2026-12-30-018-path-five-agreement-matching/) and [the native-frame prices](../2026-12-30-first-native-018-span42/).
