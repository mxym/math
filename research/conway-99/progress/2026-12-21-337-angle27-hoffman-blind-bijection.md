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
