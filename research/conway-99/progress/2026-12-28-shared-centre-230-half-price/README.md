# Shared-centre 230 doubles spend at least two genuine 123 edge fields

Zhang, Yongxian

**Scope.** All ranks and marker palettes of a hypothetical srg(99,14,1,2). Roots are the general inverse pairs from [230-roots-global](../2026-12-26-230-roots-global/), not only alternating-square roots. Let S be the number of actual positive-charge genuine 230 fields having two roots sharing a centre, and let E be the number of actual positive-charge genuine 123 fields with a positive edge. Each such 123 has a unique positive edge. There is no division identifying Y with its reflection.

Partition S into S0 and S2 by whether the four positive vertices of the 230 do **not** induce, or induce, two disjoint edges (an induced 2K2). Then S2 is even and

    4 S0 + 2 S2 <= E,   hence S <= floor(E/2).

In fact the distinct fields paid into E by this construction number exactly 4 S0 + 2 S2. We claim no exclusion of a whole support. Disjoint-root 230s are not included in S.

**One ticket fixes two decompositions.** Write d_v=3e_v-Ae_v. Take roots xy,xz sharing x. They are physical nonedges and yz is an edge. Order y,z once by labels. With f1+f2=d_x+d_y-w and h1+h2=d_x+d_z-w, the four distinct signed neutral 016 parents have signs (++-) and (+-+) on x,y,z, respectively. By the global root theorem all six pairwise ordinary inner products are 2: the internal products come from the root definition, the four cross products from the shared-station lemma. The four distinct edge tickets are Yij=d_y-fi+hj. They are true 123 fields, positive at y and z, with no second positive edge. Their complements obey Yij+Ykl=d_y+d_z when k is different from i and l is different from j.

Given a ticket Y, its ordered edge therefore recovers y,z. By the [016 Sidon theorem](../2026-12-24-all-016-sidon/) the nonzero vectors d_y-Y and Y-d_z each fix their unordered pair of *signed* 016 summands. Using one existing preimage for notation, these pairs are {fi,-hj} and {fk,-hl}. A new preimage must select one member from each to form its two xy-side parents (with x now its prospective centre); the two negated complements form the other two parents. The given representation selects fi,fk. Flipping the choice in just one split gives same-root product -2 rather than +2 and cannot be a representation. There are only the original choice, and both flips simultaneously. At fixed choice the two chosen parents are already +1 at y. No two 016s with product 2 can agree positively at three stations: the [same-shore three-mark budget](../2026-12-26-all-rank-016-angle-five-independent-339/) gives product at least 5 in that case. So the prospective centre, different from y, is unique for that choice. Its w is recovered from the root equation. Thus every ticket pays at most two fields, whereas each field spends four tickets.

**The second payment is exactly the matching case.** If the opposite choice yields a new centre t, the original four parents are all -1 at t. The point t is distinct from x,y,z by their sign patterns. Since t shares its negative shore with y in the h parents and with z in the f parents, it misses both y and z. The first root equation yields w(t)=2-[xt]. As w is genuine, xt is an edge, w(t)=1, and the four positive stations are precisely Q={x,t,y,z} inducing 2K2.

Conversely, if Q induces 2K2 then its fourth vertex t is adjacent to x and misses y,z. Both f parents are -1 at t by their sum, as are both h parents. Reverse signs and exchange the two parent groups, so the ty-side parents are -h1,-h2 and the tz-side parents are -f1,-f2. The same-shore transfer at the two + stations t,y of the -h parents, of product 2, gives the actual genuine 230

    w' = d_t+d_y+h1+h2 = D_Q-w = d_t+d_z+f1+f2,

where D_Q is the sum of the four d's on Q. Thus ty,tz are roots. At x, w'(x)=3-1-w(x)=1, and likewise at y,z,t. The two fields are distinct: otherwise a single genuine 230 would have four distinct roots, contradicting the published two-root theorem. Reflection in D_Q exchanges them with no fixed point. Its tickets are d_y+hj-fi, exactly the original four. By the two-choice inversion there cannot be a third preimage. Tickets from different unpaired fields, or different reflection pairs, are disjoint; counting completes the proof.

**Replay.** The zero-dependency companion checks the orientation signs, the centre capacity on the exact sign cells, the matching on the four positives and the four tickets under the reflection. It is a finite check of the new reduction; it does not enumerate Conway graphs or independently verify the cited shell, Sidon, or angular theorems. Run `python3 -I verify.py`.
