# Actual short exchanges in the last seven-family support: at least 30,142 weight, hence at least 15,071 pairs

Zhang, Yongxian

Assume rank 38 and **no genuine 026**. At any nonedge P let m be the number of genuine 337 fields whose positive pair is P. For each unordered pair in this fiber write r for the number of removed negative sites (distance 2r). Define its short-exchange weight to be ceil((19−r)/7) if r<19, zero otherwise; Q_P is the sum. We prove **Q_P ≥ 2m−39 for every m**, with no cap on m. Summing over the 4,158 nonedges gives a physical bound Q≥2B−162,162 with B=G337. In the residual last-seven support where [B≥96,152](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4), Q≥30,142. Since any distinct source fields differ by a nonzero neutral field of cost 2r≥14, an exchange contributes at most two. Consequently at least **15,071 distinct unordered source pairs** have r≤18. P is intrinsic to each pair counted, so this summation has no hidden multiple positive roots. These are not necessarily 15,071 distinct difference axes or 15,071 native 028s; a short exchange need not have r=14, nor need its difference be native.

## Four physical site populations

On P's square both opposite corners are negative in every field. Outside the square each has negative populations (e,16−e,8−e,9+e) on the four edge caps, the 20 sites adjacent only to P, the 20 adjacent only to its opposite pair, and the remaining 51, respectively. This follows by summing the neighbor equations at the four corners; it concerns the individual 337 and does not require that the opposite diagonal carries a 337. See [the opposite-square fiber lemma](../2026-12-21-opposite-square-337-overlap-matching.md). Let C(n,s)=n binom(q,2)+tq for s=nq+t, 0≤t<n. It is the minimum sum of degree binomials for n sites of total degree s. A field has 35 negatives. A pair shares two on the square and 33−r outside. Summing on the four exterior blocks gives
```
L := sum_{i<j}(r_ij−19)
  ≤ L(m) := 14 binom(m,2) − min_{0≤t≤4m}
      [C(4,t)+C(20,16m−t)+C(20,8m−t)+C(51,9m+t)].
```
For m=22,23,24,25,26,27 the respective upper bounds are 21,12,1,−8,−11,−25.

## Native weight

Use the [established rank-six native Gram and orthogonal anchor proof](../2026-12-21-rank38-no-nineteen-long-exchanges.md): vectors have norm five mod 7 in the square-determinant space. The edge weight w in {0,…,6} congruent to r−19 mod 7 is minus their product. Write W for the sum over distinct pairs. Always W≤L+7Q_P (for r≥26 the reduction of a positive weight modulo seven may subtract a multiple of seven, which only helps). Let k≤6 be the maximum number of mutually orthogonal vectors.
* For k≤4, W≥C(4,m) by Turán's bound. For k=5 the lower bound is 2(m−5)+C(5,m−5).
* For k=6 take six orthogonal anchors; n=m−6 remaining vectors include z which are not copies of an anchor. The weight to the anchors is at least 2n+2z. Within the remaining vectors the ordinary unweighted bound gives C(6,n); independently the n−z copies have weight two within each of six copy bins, and the z noncopies have at least C(6,z) total weight. Thus add max(C(6,n),2C(6,n−z)+C(6,z)), and minimize over z. All inherited anchor weights and copy classifications are exactly those of the cited lemma.
* At m=26 the k≤4 bound can be improved from 72 to 74. Suppose W≤73. Then k=4; at least C(4,26)=72 edges have positive weight, so at most one edge has weight >1. Each point has weighted degree ≤73−C(4,25)=7. The 22 vertices outside four orthogonal anchors carry at least C(4,22)=50 internal weight. Every outsider has weight at least one to some anchor, so at least 21 have weight exactly one to the anchors. Each such vertex belongs to the group of its unique nonorthogonal anchor. Group members are pairwise nonorthogonal: any orthogonal pair could be combined with the other three anchors to give five. Including each group's own anchor gives four cliques covering at least 25 vertices. One contains ≥7; by avoiding one endpoint of the possible exceptional edge, choose five mutually weight-one vertices in it. Their Gram 6I−J is nonsingular mod 7. Each already spends at least four of its weight in the five and has at most three neighbors beyond the five. At least 26−5−5·3=6 other vertices are orthogonal to these five. Choose two avoiding the possible exceptional pair: their two-point Gram determinant 25−w² is nonzero for w=0 or 1. This would give an orthogonal block of rank 5+2 in dimension six. Contradiction.

For 0≤m≤40 the included stdlib checker takes the minimum over the applicable k cases, and verifies ceil((W_lower−L(m))/7) or zero is ≥2m−39. For m=26 and 27 the strengthened weights ≥74 and 78 give 13 and 15 respectively. At m=40 the independently certified bound is at least 51. For m>40 average over all 40-element subsets to obtain Q_P≥51m(m−1)/(40·39); this is already above 2m−39 at 40 and grows faster thereafter.

Run `python -I verify.py`. This is a lower bound on physical short-pair demand, not a matching upper bound or a branch exclusion.
