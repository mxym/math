# A raw 131 midpoint injects the rooted q=29 pairs

Zhang, Yongxian

Work on the rank-38 last no121 six-type face with global absences of 018, 024, 026, 121, 228 and 230. The following transfer is physical and needs only the stated absences and graph-wide short-shell results, not coeligibility in a fixed extension. For two distinct true337s b,b′ on the same closed-star seed (p,O), write q=b·b′; assume q=29. The [same-positive-pair exchange-eight transfer](2026-12-20-conway-337-common-pair-midpoint/README.md) would give true230, so their second positive roots u,v are distinct. The difference d=b−b′ is true independent-shore 016, d=1_S−1_R. Since it has unit coordinates, b′(u)=b(v)=0, u∈S, v∈R. The site p has height zero in d. Write H_i for the exterior vertices meeting each signed shore of d exactly i times. The independent norm16 height spectrum is |H_0|=11, |H_1|=64, |H_2|=8 and no higher heights (see the [rank-free norm16 deck results](2026-12-20-rank-free-44/README.md) and the [zero-star forest profile](../unpublished-neighbor-sieve/n16-zero-star-forest.md)).

Let A be the adjacency matrix, d_p=3e_p−1_{N(p)}, and define
```
 h=A1_R−3·1_S−1,       g=b−h−d_p.
```
The field h has charge one, squared norm 27, and entries zero on S, −1 on R and i−1 on H_i. For example A of the defining expression equals −4 times that expression minus 2·1, and its squared norm is 12·8+2·8²+9·8−6·4·8−2·11·8+99=27. Also b·h=10, b·d_p=13, h·d_p=−5. Therefore g has charge one and squared norm 31.

No coordinate of g can be at most −2: adding its station would give charge two, squared norm 58+14g_x≤30. At −2 the output is true230, which is absent. For completeness a charge-two norm30 field is necessarily unit: a +2 or more shifted down produces charge one norm at most17; a −2 or less shifted up produces charge three norm at most33, and at equality the shifted site is positive although the shell of norm33 is purely nonpositive. Both shifts use the charge-specific signed-sum lower bound. At g_x≤−3 the obtained charge-two norm is at most16, below the minimum22.

## Height restrictions

Let A_0 denote the four mates of O in N(p)=7K2, and B_0 the other six seats. (These symbols name seat sets, not matrices.) On the closed star g_p=−1, g=2−i on O∩H_i and g=1−i on (A_0∪B_0)∩H_i. On H_i outside the closed star g=b+1−i. Thus every H_2 outside N(p) is zero in both b and b′. The only possible positive double is an O∩H_0 seat, and there is at most one: two such seats x,y are a nonedge by the seed definition, and g−d_x−d_y would have charge −1 and norm17. If o=|O∩H_0|=0, g is true131. When o=1, with unique x, g−d_x is a true neutral 022 (norm22), with x negative. Its shores are independent on this face because a corresponding same-sign short edge produces 230. The 022 also has u,v positive, since the height-zero x misses both, so in this case the second roots u and v are nonadjacent.

Write W=N_b∩N_{b′}, the 28 common negative vertices, all outside the support of d, and let w_i=|W∩H_i|, z=|N(p)∩H_0|, a=|O∩H_2|. The A² identity at p forces the sum of d-heights at N(p) to be16, so |N(p)∩H_2|=z+2, hence w_2=z+2−a. Since the contribution to b·h from the signed support of d is seven and from p is −1, its value 10 gives w_0−w_2=4. Exactly z−o of the w_0 sites lie at N(p); hence there are exactly 6−a+o far common-negative H_0 vertices. These are necessary equalities, not an exclusion of q=29.

## Reconstruction across seeds

When b,b′ and S,R are interchanged, h changes to h′ with h−h′=d (since Ad=−4d); consequently g is unchanged. On the support of d, g has precisely the two nonzero coordinates u,v, both +1. On H_0 its unique negative coordinate is p: the other near H_0 sites have g=+1 or +2 and all far H_0 sites have g=b+1≥0. Therefore **the graph-wide rooted q=29 pairs inject into (g, unoriented true016 direction)**. Recover p from H_0 and g, choose either orientation of d, use that orientation to compute h, then recover b=g+h+d_p and b′=b−d. Their common seed is read from b on the recovered closed star. The two orientations only interchange b,b′. This is an injection across all seeds; it does not by itself give a useful multiplicity bound for one fixed true016 direction or for one fixed g. In the doubled case one may equivalently store (g−d_x,x, unoriented d), since the shift is invertible and x was the unique double.

