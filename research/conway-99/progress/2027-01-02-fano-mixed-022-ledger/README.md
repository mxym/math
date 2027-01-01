# Exclusive Fano/ordinary 022 receipts, and ordinary lines at eight blue Fanos

Zhang, Yongxian

For a candidate Conway SRG with station 7-rank 38, count actual unoriented lines and unordered pairs. Write M_j for Fano/ordinary-016 contacts at absolute inner product j, A_j for Fano/018, x_j for ordinary-016/018, a_j for 018/018, and L22 for the unoriented genuine neutral 022 population. On any palette:
~~~
M4 + x6/5 ≤ L22,
10 M4 + 5 A5 + 2 x6 ≤ 10 L22 + a6 + 2a7.
~~~
When ordinary light pairs are absent, replace 5 in the first by 4. If additionally genuine 026 is absent, the second strengthens to
~~~
4 M4 + 4 A5 + x6 ≤ 4 L22 + a6 + 2a7.
~~~
These are alternative ledgers, not disjoint totals. In the second and third inequalities the a6 term can separately be replaced by min(a6,x7). All statements hold on any actual parent families; the first uses coefficients from the [five mixed split bound](../2027-01-02-022-five-mixed-splits/) and its [no-light refinement](../2027-01-02-022-four-unlighted-mixed-splits/).

**Three distinct source types.** At a signed owner h there are: (P) h=f+d with f Fano and d ordinary 016; (Q) h=f+e with e genuine 018; and (R) h=o+n with o ordinary and n genuine 018. Their contacts with h, in the order shown, are (10,12), (9,13), (10,12). The norm determines all these values: the summand products are respectively −4,−5,−6. Conversely each such source pair gives one unoriented genuine 022 via the short signed combination; integral neutral fields of norm 22 are signed-unit. Fixing the sign of h removes overall sign duplication.

A P source is **the only P, Q or R source at that owner**. Every other Fano g satisfies |g·h|≤|g·f|+|g·d|≤4+4=8, below 9. Using the same f for Q is impossible by its contact with h. Every other ordinary o has |o·h|≤4+4=8, below 10; the same d has contact 12, not 10. This uses the actual Fano/ordinary cap four, not a missing-shell assumption. For two distinct Q sources f+e=g+e' the Fano contact must satisfy g·f≥3 since g·h=9 and |g·e|≤6. Thus the contact is +4: all such Fanos would form a strong clique, of size at most two by the [rank-38 strong-triangle exclusion](../2026-12-31-fano-four-contact-triangle-free/). It is at most one without 026, since every strong Fano pair is heavy and buys two actual 026s. The relevant mixed absolute-product caps 4 and 6 follow from the short-field spectrum, the [mixed-class exclusion](../2026-12-24-fano-mixed-class-excluded/) and the cited universal mixed-angle results [for Fano/018 angle six](../2026-12-31-fano018-six-020/).

**Every possible Q/R collision is paid.** At h=f+e=o+n put t=f·o. We have
~~~
f·n=9−t,     e·o=10−t,      e·n=3+t.
~~~
The caps |f·n|≤6 and |f·o|≤4 force t=3 or 4. The short difference z=f−o=n−e has norm 24 or 22 and is signed-unit. For fixed orientation of z the Fano/ordinary pair is unique: its Fano has z-product 14−t≥10, while any other Fano has absolute product at most 4+4 with f−o. From the actual 018/018 pair at 6 or 7, its short difference z is fixed up to sign, so fix that sign and recover f,o. The two possible ordered and signed versions of n−e=z are related by (n,e)↦(−e,−n). At t=3 the f products with n and e must be +6 and −5, so at most one orientation works. At t=4 these products are +5 and −5 and we retain a conservative factor two. Every such ordered collision counted at h is recovered from these data; hence the total is ≤a6+2a7. For t=3 alternatively f−n=o−e is a short genuine 020, with the Fano/018 angle-six pair fixed by its [single-receipt theorem](../2026-12-31-fano018-six-unique/). Given o,e at product seven, the sign on their difference orients the distinct types and recovers the whole collision. Thus that part is also ≤x7.

With p,q,r the numbers of P,Q,R sources at an owner, p≤1, q≤2 and r≤5. If p=1 then q=r=0. Otherwise q/2+r/5−qr/10≤1 by (1−q/2)(1−r/5)≥0. Summing this and applying the collision invoice proves the stated bounds; when q≤1 and r≤4 use q+r/4−qr/4≤1 instead.

**A finite-to-real price at an ordinary/blue eight-frame.** Fix *any* eight Fano lines all pairwise at absolute product two. Call an ordinary line cheap if it has absolute product 0 or 1 with each of these eight. If they have signed Gram type I or II in the [eight-Fano classification](../2027-01-01-fano-eight-unpinned-positive-pencil/), respectively, the population of cheap ordinary lines is at most **46 or 40**. Hence D, the number of ordinary lines, satisfies
~~~
D ≤ c + M2 + M3 + M4,    c=46 or 40.
~~~
Only contacts with the selected eight are needed in this bound. No restriction is placed on other Fano lines or other shells. With no genuine 026, M2=0. In the already known first-entrance endpoint T=0,N=61, F=8, M3+A4≤28, the whole eight is such a frame. Thus 5D+x6+5A4≤5L22+5(c+28); if no light pair is assumed one can use 4D+x6+4A4≤4L22+4(c+28).

To prove the finite-to-real cap, orient the eight Fanos as in their classified Gram G (real diagonal 14; off-diagonal ±2). Six of them have nonsingular 6×6 Gram mod 7, hence form a basis of the six-dimensional residue space. For a cheap ordinary residue the mixed products on these six are each 0,±1, fixing the residue completely. Try all 729 cases; impose norm 16≡2 and cheap products with the other two. Forgetting a simultaneous sign leaves respectively 26 and 12 projective types. Orient each cheap ordinary along the chosen representative of its residue; all copies within a type then have exactly the same real mixed products s with the eight (there is no ambiguity between 0,1,−1 mod 7).

For any two **distinct** ordinary lines their real product is the unique member of {0,±1,±2,±4} in the observed residue class. Write lift for this function. On all the finite types define
~~~
K_ij = lift(v_i·v_j mod 7) − s_iᵀ G⁻¹ s_j.
~~~
The lift on the type diagonal is 2, whereas an actual ordinary line's diagonal norm is 16. For an arbitrary multiset of realized cheap types with one standard-basis incidence column per actual line forming X, the Gram after real orthogonal projection off the eight Fanos is exactly 14 I + Xᵀ K X. This remains true for distinct lines of the same type because their product is 2, not 16. The eight Fanos are real-linearly independent, so this projected Gram has rank at most 44−8=36. On its kernel the quadratic form Xᵀ K X equals −14I, strictly negative definite. Thus the number of zero directions cannot exceed the negative inertia index of K, even if X has repeated columns. Exact rational symmetric elimination gives the inertias (+,−,0)=(16,10,0),(4,4,4). This proves the bounds. Each noncheap ordinary line pays at least one contact at 2,3 or 4.

Run `python3 -IBu verify.py` with standard Python only. It reconstructs both finite catalogues and exact Schur forms, checks both rational inertias, and checks the elementary local incidence price.
