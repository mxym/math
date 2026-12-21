# A Hoffman-coclique bijection for two blind sites of a shared-positive angle-27 pair

Zhang, Yongxian

This is a rank-free physical correspondence in an SRG(99,14,1,2), without an absent-type hypothesis. Consider distinct genuine337s b,b′ with the same positive pair {p,u} and physical product 27. Their unit difference F=b−b′ has squared norm 20. Call an exterior site F-blind if it misses the support of F; for an independent-shore F this is precisely height zero. The correspondence concerns pairs for which there is a blind positive root p and either (i) the second positive u is blind, or (ii) the common closed star at p has a blind zero neighbor t. The output is an unoriented independent-shore true020 F accompanied by a Hoffman 22-coclique C disjoint from its support. More precisely the output conditions for the two cases are:

- Case (i): C has two blind sites. They are exactly the original two positive sites {p,u}; all other twenty C sites have F-height two.
- Case (ii): C has a blind site t with a blind neighbor p. The site t is unique in C, and p is its unique F-blind neighbor.

In both cases there are unique inverse **unrooted** pairs. In case (i) either positive root is a common-seed root, so it supplies two rooted flags; case (ii) has just one. This is a bijection with the stated flags, not a bound by the isolated Hoffman-coclique population.

## Forward map

Write F=1_S−1_R and e=e(S)=e(R), using the unit difference and neutral eigen-equation (the shores are not initially assumed independent). Put
```
 h=A1_R−3·1_S−1=−D_R−3F−1,       g=b−h−d_p.
```
As |S|=|R|=10 and the positive sites agree, h has charge −1 and norm 49−14e, and b·h=13, h·d_p=−9. Thus g has charge three and norm39−14e. At either x=u in case (i), or x=t in case (ii), g_x=+2. Subtracting d_x gives charge two and norm22−14e. This forces e=0 and the pure nonpositive Hoffman field −1_C. On F-support this output vanishes: the original b exchanges only zeros and negatives along F, h is zero on S and −1 on R, and both station roots are blind. There cannot be a second positive double in g under these hypotheses: any other candidate is an old blind zero neighbor or the other positive root. If two are nonadjacent, subtracting their independent stations gives charge one norm9; if adjacent, the station norm is even smaller. Thus the two cases never occur at once for a fixed blind root.

In case (i) the output is
```
                  −1_C=b−h−d_p−d_u.
```
Both p,u are negative in this field. Every F site has four neighbors in C (Hoffman equality), hence the C-sites have total F-height 40. Other C-sites miss p,u by coclique independence and satisfy b=height_F−2 there, so each has height at most two. The remaining twenty C sites are therefore all of height two. In this branch the [blind radius-ten cap theorem](2026-12-21-blind-337-forces-negative-caps.md) shows that both old common neighbors are negative without assuming no026. Away from the support, C and the roots, the old value is height−1 minus its number of adjacencies to p,u; height three would require a zero common neighbor, and height four is impossible. Thus this branch has no height-three or height-four sites at all. The same theorem also yields at most one such double-positive-blind unrooted pair per actual physical F, not just at most one per (F,C).

In case (ii) the output is −1_C=b−h−d_p−d_t, with p zero and t negative. Outside p,t, any blind point has its output value b+1 plus the number of its contacts to p,t, necessarily nonnegative (if the second original positive is blind the value is even positive, already impossible). Thus t is the unique blind site in C. Set a=−1_C+h+d_t, so b=a+d_p. Every blind neighbor x of t is outside C by independence and has a(x)=−2. For x≠p the station d_p does not increase its entry, contradicting the unit nature of b. Hence p is the unique blind neighbor of t.

There is no height-four site anywhere in F in case (ii). The second original positive u is not such a site: p misses u, and at height four the output would be −2 if u misses t, or −1 with u adjacent to t in C otherwise. More generally for an independent 020 any height-four site has six exterior neighbors of height zero, comprising all the height-zero sites by the moment identity n0+n3+3n4=9. It must therefore neighbor p and t, hence is the unique cap of pt, the matched mate t′ of t in N(p). This is neither original positive. At height four the Hoffman output at t′ is b(t′)−1, since both shifted stations contribute −1 there. If b(t′)=−1 it would be a negative double; if b(t′)=0 then t and t′ would be adjacent in C. Either is impossible.

In fact at most four exterior sites have height three in this single-blind branch. If K is their number, the 79 exterior sites have total height100 and 9−K of them are blind. The complement of C within those sites has 57 vertices, total height60 and 49+K positive-height sites (C has a unique blind site). Its total surplus over one per positive-height site is thus 11−K. All fourteen neighbors of t lie in this complement, with total height20 and exactly one blind neighbor p. They already use surplus 20−13=7. Thus K≤4.

## Reverse map

Take an independent signed 020 F and a Hoffman coclique C disjoint from it. Every signed support site has four C-neighbors, so Σ_C height_F=40 and (−1_C)·h=−18. Use h=A1_R−3·1_S−1 for either orientation of F.

If C has two blind sites p,u, form b=−1_C+h+d_p+d_u. These stations are nonadjacent, and each has product −3 with −1_C and −9 with h. Hence b has charge three and squared norm22+49+50−36−12−36=37. Both p,u are positive. If instead t∈C is blind and adjacent to a blind p, put a=−1_C+h+d_t. Its charge is two and norm22+49+23−36−6−18=34, with a_p=−2. Thus b=a+d_p has charge three and norm37, positive at p and zero at t. In either construction every charge-three norm37 field is true unit337 (a negative double shifted up would give pure nonpositive norm44 with a positive entry, and the signed excess excludes +2 and higher magnitude). Reversing F changes h to h−F and yields b′=b−F with the same positives: its only changed sites are S and R, where the two fields exchange −1 and zero. It follows that q=27, a shared closed star exists at p, and the forward checks give the stated uniqueness of roots and blind-site counts. Thus no arbitrary ordering of a recovered positive pair or of the two opposite orientations of F creates a second unrooted preimage.

## Single-blind position and population prices

In the single-blind case the edge pt is **isolated** in the graph induced on F-height-zero sites. The t-uniqueness is proved above. If y is any other blind neighbor of p, then b_y=−1_C(y)+h_y+d_t(y)+d_p(y)≤−2, since h_y=d_p(y)=−1 and d_t(y)≤0. This is impossible in a true337. Thus for each unoriented F there are at most eight ordered (p,t) positions, since its height-zero set has at most nine vertices.

For each fixed unoriented F and ordered (p,t) there is at most one such C, with no missing-type hypothesis. Fix a direction of F throughout this comparison. For a site y outside F and p,t, write i=height_F(y) and r=1_{y∼p}+1_{y∼t}. Its original value is b_y=i−1−r−1_C(y). All t-neighbors are outside C. Among the p-neighbors that miss t, height-three sites are forced into C (otherwise they would be positive adjacent to p), and only height-two memberships can vary. Away from p,t and both their neighborhoods, height-zero sites are excluded from C, height-one memberships may vary, and all height-two sites must lie in C except a possible single omitted site that is the other positive of b. A far height-three site must lie in C and must itself be that other positive. Similarly, if the other positive is forced as a t-neighbor, there is no far height-two omission.

Write c3_near for the forced height-three count in C near p and c3_far for the count missing both roots (at most one), with c3=c3_near+c3_far. These counts are fixed by F,p,t. Exactly 3−c3_near of its p-neighbors in C are of height two, apart from the site t; the unique C-height-zero site is t, and the count of C-height-one sites is 2+c3 from Σ_C h_F=40. (No p-neighbor of height one besides the designated t-height-zero site can be in C, by the displayed formula.) Therefore between any two candidate C choices the one-sided exchange distance is at most
```
  (3−c3_near) + (2+c3) + I = 5+c3_far+I ≤ 6,
```
where I=1 if the single far height-two omission varies, zero otherwise. A far height-three site forces the original other positive and precludes a variable omission, so c3_far and I cannot both be one. Distinct Hoffman cocliques cannot exchange at most six (their difference is neutral of norm twice the exchange and minimum at least14). This proves the uniqueness at a fixed oriented edge.

There is a further charge for using both directions of one isolated edge. Suppose C_t and C_p give inputs in the two orientations. Here there are at most two possibilities for the locations of height-three sites. If a height-three site misses both p and t, it is the common other original positive in both orientations, belongs to both C's, and precludes any height-three site adjacent to just one endpoint: such a site would be forced to be the other positive in the reverse orientation. Otherwise there is at most one height-three site on each one-sided neighborhood of the edge, since each is the forced other positive of the reverse orientation. A height-three common neighbor of p,t is allowed in this discussion but is in neither C.

In either situation C_t and C_p exchange at most seven. In the first, the differing near sets have four sites per direction (t and three p-neighbors, versus p and three t-neighbors), each C has three height-one sites, and no height-two omission can vary. In the second, if a is the number (0 or 1) of height-three sites on the p-only neighborhood, C_t has 2+a height-one sites and can have at most 1−a extra far height-two sites over C_p, because if a=1 the latter's other positive is already forced near p. The reverse calculation is identical. The near/far upper total is thus four plus at most three per direction in both situations.

So the exchange is exactly seven, and G=1_{C_p}−1_{C_t} is a true Fano direction. The intersection of the cocliques is its entire fifteen-site zero-height set: it misses both Fano shores and has the correct size. The original F-support is disjoint from both C's, hence is among the height-one sites of G. Every height-one site of a Fano direction has three neighbors in its height-zero set (from the usual exterior height row), giving Σ_{C_p∩C_t} height_F=30. In the first height-three situation above, equality in the exchange count forces the two three-sets of height-one sites to be disjoint. The common fifteen sites would then all have height at least two and include the far height-three site, contradicting the height sum30. Thus every common site has height two in the remaining situation, and each of the Fano sign shores has one and only one F-blind site (respectively p and t). In particular, for a fixed unoriented F, a given unoriented Fano direction can charge at most one doubly used isolated edge.

Writing N014 for the graph-wide oriented Fano count and K for the number of F-height-three sites, the single-blind correspondence therefore has graph-wide multiplicity per unoriented F at most
```
  floor((9−K)/2) + min(floor((9−K)/2), N014/2) ≤ 8.
```
On the last no121 six-type face N014≤4, giving at most six, and in a Fano-free graph at most four. These are actual per-direction upper bounds on this specific single-blind class, not on all physical angle-27 pairs.


For the union with case (i), its two recovered blind roots are isolated vertices of the height-zero graph: any blind neighbor of either would be outside C and get a negative double by the inverse formula. If case (i) occurs, it occurs at most once, and there are at most three isolated edges available for case (ii). Thus in the last six-type face the entire two-case union has at most six unrooted pairs per F (as opposed to all angle-27 pairs); in a Fano-free graph the corresponding union cap is four. Without the Fano count it is at most eight, since coexistence gives at most 1+2·3=7.
