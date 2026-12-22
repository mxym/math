# An alternative proof of the directed raw040 hexagon injection

The [December 21 argument](2026-12-21-337-negative-hexagon-exits.md#a-unique-positive-hexagon-on-every-neutral-norm-40-field) already proved this injection (and the longer-cycle version). This note is an independent proof: it eliminates the remaining nine-site theta by a common-neighbor budget without invoking the 026 component classification.

Zhang, Yongxian

Let C be an induced negative six-cycle in a genuine 337 field b. The neutral norm-40 field u=b+D_C+1 carries C as an induced cycle of positive singles. Conversely b_C=u−D_C−1 is a genuine 337 for any induced positive-single hexagon C on a physical directed raw040. We prove that the map (b,C)→u is injective, with no rank, girth, no026 or no121 hypothesis.

Any two genuine 337s have scalar product at least −4: the only negative products are on their respective two positive sites. Thus their squared distance is at most 37+37+8=82. Suppose u has two distinct marked cycles C and E. If disjoint, using D²=21I−7A+2J gives
```
||b_C−b_E||² = ||D_C−D_E||² = 228−2(72−7e(C,E)) ≥84,
```
which is impossible.

We recall the overlap classification of [the earlier cap-three lemma](2026-12-22-337-hexagon-raw040-fiber-cap3.md): two intersecting hexagons share a path of one, two or three sites, and their union is an entire component on the +1 shore, a figure-eight or a theta. There are no edges between the two exclusive arcs, as the two crossing edges from either cycle already use its whole boundary allowance. Write t for the number of exclusive sites in each arc, so t=3,4,5. Each exclusive arc is an induced path on t sites and t−1 edges. The difference of their indicators is balanced, whence
```
||b_C−b_E||² = 42t−28(t−1) = 14t+28.
```
This exceeds 82 except for t=3. The only remaining component S is a nine-site theta with paths of lengths 2,4,4 joining its two degree-three ends. The preceding lemma already excludes this when there is a positive double or when there are at most two negative doubles and no negative triple; it also shows no larger coordinate can occur in a marked field. The sole remaining case has no positive doubles, one −3 and no negative doubles: adding the station of the triple gives a genuine 121. This leaves 17 positive and 14 negative singles.

The theta has ten edges and 13 internal common-neighbor incidences (its two vertices of degree 3 each contribute 3 and its seven degree-2 vertices each contribute 1). Thus its external common-neighbor budget is 2 binom(9,2)−10−13=49. For any exterior vertex, let X be its neighbors in S and q=|X|. Each site v in S has |N(v)∩X|≤2−[v∈X], by the common-neighbor bound with the exterior vertex. On summing, 2q+h≤18−q, where h counts the selected degree-three ends. If q=6, both ends are unselected and all inequalities must be equalities; the middle site of the two-edge path then sees neither neighbor in X, contrary to its required at least one. Thus q≤5.

Let q now be the contact count of the −3 site. All +1 neighbors of S lie in S, and the neutral eigenrow summed over S gives total weighted negative incidences 4·9+2·10=56. The 14 negative singles consequently supply 56−3q contact incidences. With binom(t,2)≥2t−3 for integer t, the negative common-neighbor contribution to pairs in S is at least
```
binom(q,2)+2(56−3q)−3·14 ≥ 50   (0≤q≤5).
```
This exceeds 49. All two-mark cases are impossible.

Consequently the number of directed raw040 fields carrying an induced positive-single hexagon equals, exactly, the total number of marked induced negative hexagons over genuine 337 fields (within any chosen scope closed under the shifts and their inverses). In particular for a population B3 of genuine 337s with three negative components and negative girth at least six, with no unit026, the [seventeen-hexagon theorem](2026-12-22-337-three-components-seventeen-hexagons/README.md) gives at least 17 B3 distinct directed raw040s, at least 14 B3 of them without a positive double. The latter are part of the former, not an extra additive stock. No positive lower bound for B3 follows merely from this transport.