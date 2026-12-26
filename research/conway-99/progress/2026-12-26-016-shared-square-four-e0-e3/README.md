# Shared-square angle four requires one or two edges per shore of its 024 difference

Zhang, Yongxian

Across every rank and every marker palette, if two distinct genuine neutral 016 lines share a real four-cycle and their absolute ordinary inner product is four, their genuine signed-unit 024 difference has either one or two edges in each shore. The cases of zero and three edges in each shore are excluded. This does not exclude the remaining two cases or the entire +125 rank-38 eight-type palette.

Exact rank-free double-deck search for two signed 016s at dot four sharing an actual square. Intersection is exactly the square and all common signs agree; units come from unconditional norm-24 difference. Fix the first and second decks to the unique published 16-site incidence matrix; all 20 square placements per deck and shore-preserving isomorphisms are explicitly enumerated; 18 gluing types remain up to the conservative symmetry in shapes.py. The four common sites have global labels 0..3; the first private labels are 4..15, the second 16..27. Q is K2,2. The remaining field h=f−g on the 24 private sites is a neutral signed-unit 024 whose positive and negative shores are matchings of a common size e<=3. Private supports of each 016 consist of six positive and six negative sites, each of the four sign stations groups on two decks has FOUR edges from private vertices to Q. For each private site z the height measured against the other 016 deck is the number of its neighbors of either sign there (0,1,2). Neighbors of the opposite f-sign in the other deck consist of its Q neighbors and the opposite-sign private cross-links. A cross-link is an h same-shore matching edge (only one per site); for each of the four separate deck/sign groups summing heights gives 4+e. This proves the filtering and exact domain sums in check.cpp; e=0 excludes all such cross-links, e>0 permits at most one, with required total enforced. General 016 dark and high station constraints, local codegree stock and Schur complements are exactly as in the angle-six proof, with 28 sites initially and 71 still to add. No arbitrary size limit is accepted as nonexistence.

For the additional 024 field on P,N, define t=A 1_P−4·1_N. For sites outside h, t is the height; on the support t is the same-shore matching degree (0 or 1). For z=1−1_P−1_N−t, the SRG relation A²=12I−A+2J gives Az=3t−10·1. Since P and N already lie in the known core, each candidate exterior vertex's exact height t=|w∩P| and contribution z=1−t are determined from its mask w. Three more exact exterior stock constraints are Σt=120−4e and Σbinom(t,2)=60−9e and Σ(t−1)(t−2)/2=15−5e (the last implied by the previous two and population 75); these are for all sites outside the 024, so subtract the known exterior sites already present. The new algorithm uses integer interval tightening with signed floor and ceiling for general coefficients in these rows, rather than single sign-only rows. The search remains rank-free, assumes no other marking type absent. Every coordinate and proof receipt is checked in integer arithmetic; an unfinished search is only an unknown.


The matching property, height cap 4, exact three exterior moment identities, and bound e≤3 are proved without rank assumptions in [the norm-24 shore theorem](../2026-12-21-n024-ten-positive-packing.md).

## Verified scopes and reproduction

With a standard Python and a C++17 compiler supporting signed 128-bit integers, run:

```
python3 -IB verify.py --matching 3 --jobs 2 --shards 1
python3 -IB dual4.py
python3 -IB verify.py --matching 0 --jobs 4 --shards 1 --shapes 1 2 3 5 6 7 8 9 10 11 12 13 14 15 16 17 18
```

The first command covers all 18 gluing shapes at e=3: 3,866 labelled mother boards, 1,753 orbits, 1,849 exact extension nodes, maximal named order 40, no surviving or unresolved boards. The second generates all 4!² labelled boards of e=0 shape 4, reduces under the actual conservative automorphisms to 181 representatives, and checks each original-column Farkas certificate, including all 269,600 eligible original outside footprint columns with minimum strict integer margin 1. The third covers the other 17 gluing shapes at e=0 by exact complete extension. Including shape 4, this gives 10,368 labelled mother boards and 5,258 representative orbits, with 189,131 exact extension nodes on the 17 non-Farkas shapes and maximal named order 41. Independent cold replays of all three commands exited zero and reproduced these counts. Raw logs are included. No cutoff, sample, floating-point rejection, or e=1/2 geometry is used to prove these scopes.
