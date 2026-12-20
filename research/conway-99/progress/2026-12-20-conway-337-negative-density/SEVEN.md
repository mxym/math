# A seven-site 337 negative component cannot contain a triangle without an 026

Zhang, Yongxian

Assume no signed-unit 026 exists. Let S be a seven-site connected component of the negative graph of a 337. **S has no triangle.** Thus, if the 337 has the maximum seven negative triangles, each of its negative components has at least eight vertices. Neither conclusion makes a rank assumption. The seven-site triangle-free case is not closed.

## Unique possible input

By the [component theorem](COMPONENTS.md), S meets both positives p,q at different sites; the [seven-site bound](README.md) gives at most eight edges. Each site has full negative degree 2 plus its number of positive contacts. Hence there are exactly eight edges and the only contacts are a~p, b~q, a≠b. All other vertices have degree two; a,b have degree three.

By [triangle reflection](../2026-12-20-337-negative-triangles.md) every negative triangle meets both positives. So if S contains a triangle, it contains a triangle T on a,b and a third site m. Precisely one unused edge leaves each of a,b. The other four sites all have degree two, and connectedness forces the single path a,l1,l2,l3,l4,b. In the labeling of the verifier a,b,m,l1,l2,l3,l4 are 0,1,2,3,4,5,6.

## Two small four-zero decks

The four zero neighbors Z_p of p are disjoint from the analogous four at q, by the [unit transfer](../2026-12-20-unit-26-37-transport.md). The sites a and the three S-neighbors of a each see exactly one point of Z_p; the three other S-sites each see two. Indeed a has a unique p-cap which must be zero; a neighbor of a has a as its only negative common neighbor with p. For each of the other three S-sites neither positive nor any negative in or out of S can supply a common neighbor with p. The four single contacts use different labels: a's cap and a neighbor of a would already have the edge to a capped by p; two of a's neighbors using the same label would give that label and a three common neighbors including p. Name the four near zeros by their single contacts. Thus the whole left deck has at most 6^3 assignments. The right deck is parameterized identically.

The attached standard-library verifier keeps just necessary tests. Two slots in the same deck already have their positive root as common neighbor, hence can share at most one S-site. The common-neighbor allowance to any S-site or any pair of S-sites is never exceeded. Opposite-deck slots share at most two S-sites. With the named slots, 64 choices survive on each side and 112 pairs of decks survive those tests. In **all 112** there is a slot z touching T and containing either l1,l2 or l3,l4. Run `python3 seven_triangle.py`; the only output is `64 64 112 112`. The objects counted are tables of seven-site contacts, not distinct graphs.

Reflect the original 337 across T, obtaining b'=−b−D1_T−1. Its positives are the two outside negatives touching T, exactly l1 and l4. The chosen z was zero, touches T exactly once, and remains zero; the appropriate interior vertex l2 or l3 was negative and missed T, hence is now zero. Since z is adjacent to both ends of the indicated path edge, b' has a triangle of values (+1,0,0). This gives an actual signed-unit 026, a contradiction.

Finally when θ=7, at a positive root the seven mate pairs have one covered site apiece. Any negative touching the root is either covered or matched there to a covered negative, thus belongs to a component containing a negative triangle. The component theorem supplies a root contact to every component, excludes sizes at most six, and the result just proved excludes size seven at this endpoint.
