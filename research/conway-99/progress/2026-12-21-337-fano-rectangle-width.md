# A parallel Fano switch forbids 337 rectangle width fifteen and above

Zhang, Yongxian

A rectangle here consists of four actual unit 337 fields on the same positive pair {p,q}: the parallel horizontal changes replace a negative set X by Y (disjoint sets of size r), and the parallel vertical changes replace an independently supported seven-set S by R. The four moving sets are pairwise disjoint. We show **r≤14**, with no assumption about negative triangles. The only needed root condition in the rectangle argument is p nonadjacent to q, as always for true 337. None of the arguments conflate physical fields with coincident residue lines.

**The two 121 midpoints.** Orient the vertical change f=1_S−1_R so the two top fields b,b′ are both −1 on S (they differ by the horizontal change). By [the symmetric exchange-seven midpoint](2026-12-20-conway-337-common-pair-midpoint/README.md), f has Fano-complement incidence between S,R. The 15 exterior vertices Z missing both shores are independent, I=S∪Z is a 22-coclique, and
```
u=b+1_I,                  u′=b′+1_I
```
are genuine 121 fields. This is the **same** I for both, since it depends only on the common oriented f; using the lower endpoints gives the same u,u′ by adding 1_(R∪Z). Each midpoint has five positives: p,q and three sites of Z. Each is zero on both Fano shores. Both p and q see one site per Fano shore. These facts follow directly from the cited coordinate midpoint; no common modular extension is assumed. Each midpoint has one positive edge (and independent negatives). Since p,q are nonadjacent and the three additional positives are independent, the edge connects one root to one additional positive. Call the extra positive endpoint y for u and z for u′.

Put G=u+u′−d_p−d_q with d_x=(3I−A)e_x. Their difference has cost 2r, so u·u′=21−r. Each midpoint pairs to d_p+d_q by 18 and this station sum has cost 50. Hence G is neutral with cost 62−2r. On I, u and u′ are both nonnegative. Thus G(y),G(z)≥2. If y=z then G(y)≥3. In fact any such value at either site would give the charge-one field d_y−G (or d_z−G) of cost at most 43−2r, below the charge-one floor 21 for r≥12. Therefore for r≥12 the sites are distinct and independent (both in Z), and G(y)=G(z)=2. Now
```
 h=d_y+d_z−G,        charge(h)=2,         cost(h)=56−2r,
 h(y)=h(z)=+1 .
```
Two positive sites and coordinate sum −22 require cost at least 26: Σ h(h+1)≥4. This immediately rules out r≥16.

At r=15 the cost is 26. The same identity shows that h has precisely the two positives y,z and is signed unit everywhere. For each Fano-shore site x∈S∪R,
```
                       h(x)=−|N(x)∩{p,q}|
```
because both midpoints vanish there and y,z see neither shore. Thus the two roots' two contacts in S are distinct, as are their two in R, and these four sites are negative in h. Each misses both h positives. The charge-two row at a negative site reads d_negative=d_positive, so all four are isolated in h's negative subgraph. But two different S sites have exactly one common nonneighbor on R: their 4-element Fano-complement neighbor sets meet twice and have union of size six. They cannot both miss the two distinct R contacts. This proves r≤14.

**Width 14 and 13.** The same construction gives respectively a true 228 and true 230 with both positives y,z specified (not their only positives). For either cost t=28 or 30, a positive double in charge two produces a charge-one field with cost at most t−13<21 by subtracting its station. A negative double gives charge three of cost ≤t+3, which is either <33 or equals 33; the equality must be all nonpositive whereas the shifted double is +1 (a still lower initial coordinate gives cost <33). Hence these outputs are genuine. At width 14 there is a third positive h-site. The four distinct Fano contacts still have h-negative degree bounded by one and the two designated positives miss them. At least one contact-to-contact edge is forced by the Fano argument, so its cap must be the third positive. There cannot be a second such edge: it would need the same cap adjacent to all four contacts, whereas an exterior Fano site sees at most one vertex of either shore. This is an optional shape restriction, not an exclusion of width 14 whenever 228 is available.

**Fixed-root difference multiplicity (assume no026).** Fix an oriented actual exchange 1_X−1_Y of radius r and the physical positive roots p,q. Any two realizations have common negative cores T,T′ of size 35−r, outside X∪Y. By the [fixed-pair long-difference packing argument](2026-12-21-337-long-difference-packing/README.md), |T∩T′|≥10: both include the two common root neighbors, and each of the two exclusive 12-decks contributes at least four. Explicitly in a private deck with k old-X and k old-Y sites, each T chooses 8−k of the remaining 12−2k sites. Thus the parallel change between the realizations has size s≤25−r and, if distinct, s≥7. The moving s-shores lie outside the r-shores, so s=7 gives exactly the Fano rectangle above.
* At r=18 a second realization would have s=7, now impossible. Hence any actual r18 difference line is used at most once at fixed p,q.
* At r=17 a second realization requires s=8, forcing both 016 and 230 by the exchange-eight midpoint. Without either one the line is injective.
* At r=16 a second realization requires s=8 or 9. The latter forces true018 as the difference itself. Thus if 018 and at least one of 016,230 are absent, each actual r16 line is used at most once. By the [unit norm-32 half-shore theorem](2026-12-21-neutral-032-halfshore-unique.md), even fixing the one **oriented 16-set X** determines Y uniquely. Consequently, given p,q and X, there is at most one r16 exchange in this case, with no θ assumption.
* Similarly, r=15 repetition requires s=8,9 or 10, the last forcing true020. If 018,020 and at least one of 016,230 are absent, each r15 difference is used at most once. The previous half-shore uniqueness through norm 30 identifies it from X also.

For example, in the no-018/no-026 branch with all selected types contained in either {016,020,024,121,127,337} or {016,020,125,127,226,337}, the absence of 230 gives the radius-16 and radius-17 injectivity bounds despite possible presence of 016, and the absence of 228 forbids width 14 Fano rectangles. Repetition at radius 15 via a ten-exchange is not ruled out by this argument. No full support or Seidel rank is excluded by these multiplicity statements.
