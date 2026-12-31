# Each aligned Fano pair of product four spends its own 230 label

Zhang, Yongxian

In every SRG(99,14,1,2), with no rank or palette restriction, let m4 count unordered pairs of distinct unoriented Fano axes of absolute scalar product four. Let G0,G1 count true charge-two, norm-30 unit labels having respectively zero or one edge among their four positive sites. Then
~~~
                              2 m4 ≤ G0+G1.
~~~
More precisely the two positive-product sign choices for every such pair give two different labels, and all these labels are globally distinct. The earlier [rank-free transport](../../unpublished-neighbor-sieve/shared-norm-18/rank36-four-fano-palette-cut.md) supplies the map and the weaker 2m4≤6G230, by retaining a pair of marked sites. The new point is that the mark itself is recoverable.

**Forward map and all four positive sites.** Write f,g for one aligned sign choice and s=f+g. Their common four roots are an alternating square, with negative diagonal I={u,v}, positive diagonal of size two, and no other common sites or sign conflicts. Write d_i=3e_i−Ae_i, D_I=d_u+d_v and Y=s+D_I. Since I is a nonedge, D_I²=50 and D_I·s=−28, so Y²=36+50−56=30 and Y has charge two. On I, s has value −2 at each site and D_I has value 3, so both become positive. On the common positives s=2 and D_I=−2. On each arm's five residual positives, four touch exactly one member of I, and the remaining private positive touches neither; hence only that private site stays positive. No other site can become positive. The old transport (or this coordinate description and the fact that the two common positives exhaust the common neighbors of u,v) also proves Y is unit. Its four positives consist of I and the two private positives, one from each arm. No edge among the four is incident to I, since I itself is independent and the privates avoid it. Thus there is at most one positive edge. If it exists, its endpoints are the two unmarked sites and I is the complementary pair.

**The edgeless case.** Suppose Y comes from two candidate markings I,J. If I=J then s=Y−D_I is fixed. Its product with either parent is 18, while with any Fano axis other than the two parents the absolute product is at most eight. Thus the unordered pair and its alignment are determined. It remains to rule out two different markings when the four positives are independent.

On a charge-two field at a positive site, d_i·Y=7Y_i+4=11; equivalently, directly from Y=s+D_I at either positive endpoint of a proposed marking the two terms are −14 and 25. Consequently each proposed marking has D_I·Y=D_J·Y=22. Put t=Y−D_J. On nonedges d_i·d_j=2 for distinct sites and d_i²=23. Hence
~~~
                        s·t = D_I·D_J−14
                             = 15 if |I intersect J|=1,
                             = −6 if I and J are disjoint.
~~~

* If the markings intersect in one site, the sums s and t cannot have four distinct parent lines: the four cross products are signed integers in {±1,±2,±4} (even allowing zero would not affect this step). Their sum is 16 when all four are 4, and otherwise is at most 14; it cannot be 15. If exactly one parent line is shared, write s=f+g, t=εf+h, with f·g=(εf)·h=4. Then s·t=22ε+g·h has absolute value at least 18. If both lines are shared, t=±s and the absolute value is 36. No case gives 15.
* If the markings are disjoint, they partition all four positives. Both parents of s equal −1 on both points of I; s is −2 on I. The two points of J are its residual private positives, one contributed as +1 by each parent. Conversely both parents of t are −1 on J and each contributes +1 on a different I point. Thus every s-parent and every t-parent have at least two opposite-sign overlaps, one in I and one in J. Distinct Fano lines with absolute product one meet in just one site by the [all-rank support theorem](../2026-12-21-fano-angle-one-026-price/README.md). Distinct lines of product zero are [impossible](../2026-12-24-no-orthogonal-fano/README.md). At absolute product two or four, the positively aligned difference is unit (norm 24 or 20; translation at a double would give charge-one cost at most 19). Hence positively aligned lines cannot have even one opposite-sign overlap. It follows that each of the four cross products here is at most −2, including the possible value −14 for oppositely oriented copies of the same axis. Their sum is at most −8, not −6.

This proves the unmarked inverse globally. Reversing f,g together changes the designated negative diagonal, so the two aligned choices of the original pair are distinct preimages and hence have different Y. Counting them proves the inequality. A heavy pair in the [two-bank classification](https://github.com/mxym/math/commit/2c9a1a4a8ecf9faa51cebcf322c382a3a8694e58) has its two private positives blind to the opposite arm, so **2d≤G0** for the heavy-pair count d. The total bank need not be exhausted.

**Check:** `python3 -IBu verify.py` reproduces the signed product alternatives, mark cases, and both disjoint sign certificates. Only integer arithmetic and Python's standard library are used.
