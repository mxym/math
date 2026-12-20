# Zero-neighbor heights of whole negative components of a 337

Zhang, Yongxian

Suppose the putative Conway graph has a 337 and no signed-unit 026. Every connected component of the 35 negatives has at least **eight vertices**, and contains at least **two** neighbors of **each** of the two positives. Neither assertion requires a negative triangle; no rank hypothesis is needed beyond the existence of this marking and the stated absence. A subset that is not a whole negative component is not asserted to obey these conclusions.

Write p,q for the two positives, N for the 35 negatives, and Z for the 62 zeros. The standard 337 normalization is Ab = −4b − 6·1, with b = 1 on p,q, −1 on N. By the no-026 transfer p,q are nonadjacent and both their common neighbors are negative. The sets Zp and Zq of zero neighbors of p,q are disjoint, with four sites each. Write Zf for the other 54 zeros. A zero z has 6 + δp + δq negative neighbors and 8 − 2(δp + δq) zero neighbors, where δp = [z∼p], δq = [z∼q].

**Component identities.** Let S be a negative component of size r with e edges. Among its sites let x,y,c count the p-contacts, q-contacts, and common contacts, respectively (so c is included in both x and y). Each v in S has negative degree 2+η_v, with η_v its number of positive neighbors, and all these negative neighbors belong to S. Thus 2e = 2r + x + y. Put h(z) = |N(z)∩S| on the zeros; put d_p(z) = |N(z)∩S∩N(p)| and define d_q analogously.

The sums over Zp, Zq and Zf, respectively, are
$$
L=2r-4x-c,\qquad R=2r-4y-c,\qquad F=8r+2(x+y)+2c.
$$
Indeed, the two-step sum from p to S is 2r−x. Its negative intermediates contribute 3x+c, and it has no positive intermediates. The total number of edges S→Z is 12r−2(x+y). Because A² = 12I − A + 2J, we also get the full height-square budget
$$
G=\sum_{z\in Z}h(z)^2=6r+2r^2-6(x+y)-2c-x^2-y^2.
$$
To see this, subtract x²+y² and the negative-site contribution 4r+5(x+y)+2c from 12r−2e+2r². Evaluating the same adjacency identity at each zero separately gives
$$
\sum_{w\sim z,\;w\in Z}h(w)=2r-3h(z)-d_p(z)-d_q(z)-\delta_p x-\delta_q y.\qquad(1)
$$
Here the negative intermediates contribute 2h(z)+d_p(z)+d_q(z), since no negative outside S touches S.

**No seven-site component.** Use the [component lemma](COMPONENTS.md): r≥7; each positive touches S and distinct contacts can be chosen. The [seven-site density bound](README.md) gives e≤8 at r=7. Thus x=y=1, c=0, e=8. The three sums are (10,10,60) and G=126. The two near groups, each with four sites summing to 10, have square sum at least 26 each. The 54 far heights sum to 60 and have square sum at least 72, giving a total baseline 124. A near zero of height zero would force its remaining three heights to contribute at least 34, impossible. For a far site the inequality h²≥3h−2 is tight at 1,2; h=0 contributes two more than this lower bound. Thus at most one of all 62 heights vanishes. There is some z in Zp with h(z)≥3. It has six distinct zero neighbors, at least five of positive height, so the left side of (1) is at least 5. The right side is at most 14−9−1=4, a contradiction.

**No positive has a unique contact in a component.** Suppose x=1. By the [unique-contact lemma](COMPONENTS.md), the sole contact a cannot also see q, so c=0 and a has three negative neighbors. Every site in S except a and its three negative neighbors must take both common neighbors with p from Zp, since it cannot see the unique negative contact a. No two such sites can use the same pair: this pair would have at least three common neighbors including p. Hence r≤4+binom(4,2)=10. Now r is 8, 9, or 10. As x+y=2(e−r), y is odd; by [the edge bounds](COMPONENTS.md), y≤3,3,5 respectively. If B(n,t) is the minimum square sum of n integers of sum t (distribute t as evenly as possible), the necessary slack G−B(4,L)−B(4,R)−B(54,F) is as follows:

| r | y in order | slack in the same order |
| --- | --- | --- |
| 8 | 1,3 | −6,−6 |
| 9 | 1,3 | −18,−10 |
| 10 | 1,3,5 | −26,−10,−34 |

Every entry is negative, ruling out x=1. Interchanging p,q proves the assertion for y.