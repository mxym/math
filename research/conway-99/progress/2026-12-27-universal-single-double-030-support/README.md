# The unmarked positive support determines every neutral 030 with just one doubled point

Zhang, Yongxian

Let v be any neutral integral field of norm 30 on a putative SRG(99,14,1,2) with exactly one entry of absolute value two and all others 0 or ±1. Orient the doubled entry positively and write S for the 13 positive sites, p∈S for the double, N for the 14 negative sites, and O for the other 72. **The set S alone determines v, including p and N.** No independence condition, rank or absent signature is required.

By the [complete one-double classification](https://github.com/mxym/math/commit/58b1b8a39cca4e90fee1c0d34a671b29f9e306c4), Y=d_p−v is a true signed-unit 125 with an isolated positive at p. In particular p is isolated in S, since every other positive of v is a Y-negative missing p. Conversely every isolated positive of a genuine 125 supplies such a v. We extend the previously proved independent positive-support case.

## Exact whole-host defect

Let r=e(S), j=Σ_{i∈S} C(deg_S(i),2), and t(x)=|N_graph(x)∩S|. Then
```
Σ_{x∈N} (t(x)−4)(t(x)−5)/2 +
Σ_{x∈O} (t(x)−1)(t(x)−2)/2 = 18−5r−j .
```
All terms on the left are nonnegative integers. Consequently r≤3. In particular an isolated positive of any genuine 125 misses both ends of at most three of its negative edges. When S consists of three disjoint edges and seven isolated points, the defect equals **three across all 86 sites outside S**, not three per site. In that case at most three sites can deviate from their two respective zero-cost neighbor counts (4,5 for N; 1,2 for O), and an individual cost exceeding three is impossible. This applies in particular when the 125 source has independent positives, three disjoint negative edges and an isolated positive p missing all six endpoints, as in the four double-cap-paying tight types. It does not by itself exclude such a source.

Indeed v=1_S+e_p−1_N, and A_graph v=−4v. Summing on S gives Σ_N t=56+2r: the double needs eight negative neighbors, and each of the other twelve sites needs four plus its degree in S. The total outside-S height is 182−2r, hence Σ_O t=126−4r. Every unordered pair in S has two common neighbors except for the r edges, which have one; the common witnesses inside S themselves account for j. Thus Σ_{N∪O} C(t,2)=156−r−j. The claimed equality follows by subtracting 4t−10 for each N site and t−1 for each O site. For Y=d_p−v, S consists of p and the twelve negatives missing it, so r counts exactly the negative edges it misses.

## Reconstruction

Suppose two such fields have the same S, with roots p,p′, negative sets N,N′, and m=|N∩N′|. At each exclusive site of N△N′ the sum of its two defect costs is exactly **2+(t−3)²**. The other sites contribute nonnegative amounts. Therefore
```
4(14−m) ≤ 2(18−5r−j).
```
Since both roots are inside S while the negative sets are outside S, the difference of fields is signed-unit (even when the roots differ) and neutral. For distinct fields its two shores each have k=14−m+[p≠p′] points. Any neutral nonzero signed-unit field has k≥7: each shore point sees at least four opposite points, whereas the opposite witnesses on all within-shore pairs total at most 2 C(k,2). Thus 6k≤k(k−1). At equality k=7, all opposite degrees are exactly four and each of the within-shore pairs spends both of its common neighbors on the other shore. In particular no two sites on a shore are adjacent and each exterior site touches at most one point on each shore.

If r≥2, the displayed defect estimate gives m≥10, whence k≤5, impossible. If r=1 then j=0 and m≥8. The only case with k≥7 has m=8 and p≠p′. There are twelve exclusive negative sites and k=7. They alone spend at least 24 of the two fields' total defect 26, so their Σ(t−3)² is at most two. Integrality gives Σt≥36−2=34 on the twelve sites. But these sites are the difference support apart from p,p′. The other eleven sites of S lie outside that support, each seeing at most one point of each shore. The two roots within the support see only four points each there. Summing incidences from S gives Σt≤22+8=30, a contradiction.

At r=0 the [previous independent-13 theorem](https://github.com/mxym/math/commit/58b1b8a39cca4e90fee1c0d34a671b29f9e306c4) applies directly. This exhausts all cases. As a result there are exactly 7A−2E **distinct unmarked positive 13-sets in this one-double image** (A true 125s with a total of E positive edges), not just 7A−2E fields with potentially repeated positive sets. This statement neither counts all 13-subsets with up to three edges nor gives a total 125 bound on its own.

Reproduce the integer identities and endpoint bounds with `python3 -IB verify.py`.