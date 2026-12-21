# One sign shore determines a signed-unit neutral field through norm thirty

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2). For 7≤n≤15, any neutral signed-unit field u=1_P−1_N with |P|=|N|=n and Au=−4u is uniquely determined by P. No rank, symmetry, independence or absence hypotheses are imposed. For **all** unit 026 fields, distinct positive 13-shores share at most eleven vertices. Hence each 12-set lies in at most one oriented 026 positive shore. More locally, at a fixed eleven-set J, the two-site completions among all such shores are pairwise disjoint, giving at most floor(|E(J)|/2), where E(J) contains the permitted one-site completions to such shores. In the independent subpopulation one may take E(J) to be the sites anticomplete to J, and U026(independent)≤I_12/13 for the count I_12 of independent 12-sets. These are packing inequalities, not lower-rank exclusions.

## Exact common-shore budget

P and N have the same internal edge count e: count the cross edges using degree 4+internal degree at each signed vertex. Write Q_P=Σ_{p∈P}d_P(p)^2 and similarly Q_N. For exterior-to-P h(x)=|N(x)∩P|, the sum is 14n−2e and the square sum is 12n−2e+2n²−Q_P, by A²=12I−A+2J. Therefore
```
 Σ_{x outside P}(h(x)−1)(h(x)−2)=2n²−32n+198+4e−Q_P.
```
The integer summands are nonnegative. Every negative lies in the candidate set H={x:h(x)≥4}, and every H-site spends at least six of this budget. An actual negative of internal degree d has h=4+d, paying exactly 6+5d+d². Its excess aggregated over N is 10e+Q_N. Thus
```
 6|H| ≤ 2n²−32n+198−6e−Q_P−Q_N ≤ 2n²−32n+198−10e .
```
For n=13 the first right side is also 120−10e−2s_P−2s_N by the known path/edge shape, where s_P,s_N count three-site paths. If e≥1 this gives |H|≤18.

Two distinct N,N' would change r sites each way and their neutral unit difference would have squared norm 2r, so r≥7. Also r≤|H|−n. For n=7,…,12, the bounds on |H| at e=0 are respectively 12,11,12,13,14,17, already giving r≤5. For larger e the bound only improves. For n=13,e=0, |H|≤20 forces r=7; for e≥1 the preceding stronger bound excludes it.

For n=13,14,15 the remaining analysis uses the following shared-shore height sum. For any p∈P, its counts into the two exclusive negative sets are equal (both original negatives have 4+d_P(p) neighbors at p); call this its difference-height. Their aggregate over P is
```
 4n+2e − Σ_{z∈N∩N'}(4+d_N(z)) ≥ 4r .
```
Here a common negative has the same internal negative degree in both markings, since its positive neighbors in P are fixed; the sum of its degrees is no more than 2e.

At r=7 a norm-14 difference has independent Fano shores and every outside site sees at most one per sign. Indeed the seven negatives with at least four positive neighbors exhaust the 42 positive-pair slots, proving both independence and the exterior height limit by symmetry. Thus n=13 at r7 is impossible, since the aggregate over P would be ≤13 rather than at least 28. Equivalently each of P's thirteen vertices would require at least three common negatives among the six shared negatives, which each see only four positives.

For n=14 the pool gives r≤9 and for n=15 it gives r≤13. For r8 the norm-16 profile proved below has height at most two, already too small for 4r. For r9 the standard exterior identity Aη=18−4·1_support−5η bounds the height by three. Its standard budget gives H0+H3≤9. Each height-three exterior site sees six signed vertices and has eight other neighbors with heights summing to at most three; it therefore sees at least five zero-height sites. If there were four height-three sites, there would be at most five zeros, yielding two high vertices with five common neighbors. Thus H3≤3 and the aggregate over P is at most 2n+3<36.

In the additional n=15 possibilities r=10,11,12,13, use the ordinary unit difference budget Σ_ext binom(h−1,2)≤r²−19r+99 (obtained from the two sign pair counts; internal edges and wedges only subtract). Its total high surplus Σ_{h≥3}(h−2) is no larger. The required surplus over baseline two on P is at least 4r−30, which at r=10,11,12,13 is respectively 10,14,18,22, whereas the all-exterior budget is only 9,11,15,21. Contradiction. This proves the half-shore uniqueness. Prior project references located cover uniqueness from the *whole unsigned support* (using half-sum and half-difference), not the positive half considered here.

## The norm-16 height profile, with proof and prior source

For a neutral signed-unit 8+8 field, either sign must be independent: adjacent same-sign sites would each have at least five opposite neighbors, at most one shared, exceeding the opposite size eight. The induced bipartite support is therefore 4-regular. On its positive shore define the symmetric nonnegative off-diagonal multigraph D by multiplicity two minus the common-negative count. Its weighted degree is 2 at every vertex; if B is the cross incidence matrix then BBᵀ=2J+2I−D. For each component of D of size s, the eight entries of Bᵀ1_S have sum 4s and squared norm 2s². Equality in Cauchy–Schwarz forces them all to equal s/2, so each component is even. An exterior height-three site would use three pair slots on the three chosen positive vertices of D, exhausting their degrees in an odd triangle component. Thus h≤2. The outside supplies exactly 2·binom(8,2)−8·binom(4,2)=8 positive-pair slots, hence H2=8. This is also the proof in the paragraph “For the general bound fix an oriented norm-16 difference” immediately preceding the construction at research/conway-99/unpublished-neighbor-sieve/shared-norm-18/exclusion.md#every-oriented-norm-16-vector-gives-a-different-unit-labeling-of-type-127.

For comparison, the universal neutral norm ≤24 unit bound follows by orienting a hypothetical double as ≤−2, then adding that site's mark to give charge one and cost at most 24+23−28=19, below the established 21 minimum. The exact source is research/conway-99/unpublished-neighbor-sieve/short-shell-moments.md#when-the-nonzero-labels-must-all-be-signed-units. The packing proof below does not need this bound because opposite-sign clashes are ruled out before taking the difference.

## No one-point change between any two 026 positive shores

Suppose two different 026s u,v share a positive 12-set C and have positives C∪{p},C∪{q}. Write e=e(C), a=d_C(p), b=d_C(q). By the sign path theorem a,b≤2. In either marking its unmatched positive cannot be negative in the other: its adjacency into that other's positives is at most 2+1=3, whereas a negative needs at least four. Thus no opposite-sign clashes occur, and the difference is signed-unit. If there are k common negatives, its half-support size is t=14−k.

Let h_C(z)=|N(z)∩C|. For the first negative shore N, its total h_C is 48+2e+a, since the positive degrees into N sum 52+2(e+a), and p individually sees 4+a negatives. For the second shore it is 48+2e+b. The sum of difference heights over the fixed positive C is
```
 48+2e+a+b− Σ_{z in N∩N'}h_C(z) ≥ 48−4k+|a−b| ≥ 4t−8.
```
Here each of the two expressions for the shared h_C sum separately gives an upper bound 4k+2(e+a) or 4k+2(e+b): discard the nonnegative counts of adjacencies to the unmatched positive and bound the shared negative internal degree sum by the full 2(e+a) or 2(e+b). All C-sites are outside the difference's support.

The t=7 case has height at most one, and t=8 at most two with only eight of height two, so cannot reach 4t−8 on twelve sites. At t9 the H3≤3 argument above gives at most 27<28. At t10, the exterior height identity bounds height by four. If a height-four site exists, its six outside neighbors are zeros because their height sum is zero; the standard budget H0+H3+3H4≤9 then permits only one height-four site and no height-three sites. Otherwise a height-three site needs at least three exterior zeros (height sum at most five on eight neighbors), so H3≤6. In either case total high surplus is at most six, giving height sum ≤30<32 on C. For t11 and t12 the elementary exterior budgets from above give total high surplus ≤11 and ≤15, while the required excess over baseline two on C is ≥12 and ≥16. Thus t≥13, i.e. k≤1.

Finally the C-exterior budget is exactly 102+4e−Q_C≤102+2e, by the common-shore calculation with n=12. Each 13-negative shore costs at least 62+8e+4a or 62+8e+4b in that budget, since (h−1)(h−2)≥4h−10 for integers and the h_C totals were computed above. A shared negative can save at most 20 because h_C≤4+d_N≤6. With k≤1, their union therefore spends at least 104+16e+4(a+b)>102+2e. Contradiction. This general proof supersedes the earlier independent-only packing.