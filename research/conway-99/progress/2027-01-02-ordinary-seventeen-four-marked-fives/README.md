# Exactly four marked five-sites in every (5,23) coherent seventeen

Zhang, Yongxian

Let seventeen ordinary 016 axes in a hypothetical SRG(99,14,1,2) admit orientations with all mutual products +2. Use a coherent sign completion with (L,K)=(5,23). **Exactly four sites have load 5, positive sign and opposite degree 10.** They are mutually nonadjacent. Between three and six of the seventeen labels occur twice on these four sites; none occurs three times. The theorem does not count possible five-sites of degree 11. It imposes no rank or palette restriction, and does not exclude the full cut or the 17+17 case.

## The marked set

Use the physical sign-cut notation of [the seventeen-site calculation](../2027-01-02-ordinary-seventeen-site-load/) and the [marked-site ledger](../2027-01-02-ordinary-seventeen-triply-covered/). Let A be adjacency, e the completed signs, m the site loads, d the opposite degrees, and S the sum of the seventeen oriented fields. Thus S=em entrywise. Set
~~~
δ = S + (A−2I)e/2 = e(m+6−d).
~~~
As in [the cut-center calculation](../2027-01-02-ordinary-seventeen-peak-pair/), the general identities before fixing L and K give
~~~
Σδ=6L=30,   Σδ²=75+(L²−5K)/2=30,   Σeδ=K−25=−2,
Aδ=L·1−3δ+(3−m)e.
~~~
In particular δ is the indicator of a set C with 14 positive and 16 negative sites, where positive and negative refer to e. Also δ is perpendicular to each signed field: its products from S and (A−2I)e/2 are 48 and −48. Therefore each field label occurs equally often on C of either sign. Write k for their common *total* incidence count on each side.

The exact single-site removals in the marked-site ledger allow only loads 0,1,2,5 on the positive side of C. Call the load-five sites there roots and write a for their number. Each root has d=10, and has **no neighbor in C** by the Aδ identity.

On each whole shore Σm=136 and Σm²=408, because each label covers eight sites, and any two labels meet once per shore. The total of c(m)=(m−2)(m−3)/2 on the positive and negative shores (sizes 52,47) is respectively 20 and 5. Thus 3a≤20. The 31 negative sites outside C carry at most 31·3+5=98 incidences since m−3≤c(m). This yields
~~~
38 ≤ k ≤ 5a+2(14−a)=28+3a.
~~~
Hence 4≤a≤6.

## Repeated labels and a one-unit contradiction

For a given label, each of its positive sites has four neighbors on its negative shore. If it occurs at three roots, the union of those three four-sets has size at least 12−3·2=6 by the graph codegrees. All are outside C. But at least three further negative sites of the label must lie inside C, violating its shore size eight. If a label occurs at two roots, the same argument gives at least six negative sites outside C and at least two inside. Both counts are exact. In particular it occurs on **no other positive site of C**, and the two roots have both common neighbors in that negative shore outside C.

Let u be the number of labels repeated at the roots and let b_i be their counts at the a roots. Then
~~~
5a−17 ≤ u ≤ binom(a,2),       Σ b_i = 2u.
~~~
The upper bound holds because each pair of roots shares at most one label. For each of the 38 positive sites outside C, let r count its repeated labels. Every repeated label occurs six times there, and every pair of repeated labels meets exactly once on the entire positive shore. Thus
~~~
Σr = 6u,       Σ binom(r,2) = binom(u,2) − Σ binom(b_i,2).
~~~
Apply r≤1+binom(r,2) and balance the b_i for the smallest possible pair loss. The test for a=5 or 6 is tiny:

|a|u|6u|Upper bound for 38 + Σ binom(r,2)|
|---:|---:|---:|---:|
|5|8|48|48|
|5|9|54|50|
|5|10|60|53|
|6|13|78|72|
|6|14|84|77|
|6|15|90|83|

Only (5,8) remains and forces equality, so all 38 sites have r=1 or 2, exactly ten of them with r=2. For each label the total load at its eight positive sites is 8+16=24. A repeated label spends ten at the roots, leaving fourteen. Summing over the eight repeated labels outside C gives the contradiction
~~~
112 = Σ rm ≥ (136−k)+2·10 ≥ 136−43+20 = 113.
~~~
This proves a=4.

## The remaining mass

Now 38≤k≤40. If z and p count loads zero and one among the positive sites in C, then 2z+p=40−k. On the negative side the exact defect is
~~~
Σ_{inside C, e<0} c(m) + Σ_{outside C, e<0} (m−3)(m−4)/2 = k−38.
~~~
Thus the two shore defects together cost exactly **two**. For instance at k=38 the negative part of C consists of ten two-sites and six three-sites, while the negative sites outside C consist of 26 three-sites and five four-sites. No assertion that these distributions are realizable is made.

Run `python3 -IB verify.py` (standard library, using the published sibling marked-site ledger, or pass its directory). It regenerates the single-site removals for this cut from the hashed geometry and integer prices, and checks the incidence bounds and exceptional case without an optimizer.
