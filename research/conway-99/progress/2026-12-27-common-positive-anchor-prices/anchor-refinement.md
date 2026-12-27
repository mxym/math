# The distance-40 four-anchor receipt: exact 232 types and the 335 path-center budget

Zhang, Yongxian

This supplements the [common positive anchor theorem](https://github.com/mxym/math/commit/86d4d526abd9cb8d7ccb2e374c1808a022e15928). No rank, palette or key assumption is needed until the final paragraph. Let two distinct genuine 125 fields Y,Z have squared distance 40. Let S be any independent four-set positive for both. Write F=D_S−Y−Z and d_x=(3I−A)e_x. The original transfer proves that F is a genuine 232 or F has a single negative double z and G=F+d_z is a genuine 335. We sharpen both alternatives.

**Unit alternative.** F has five positive sites; let t be the one outside S. The coordinate at t gives Y(t)+Z(t)=−1−deg_S(t). Thus t has at most one neighbor in S. If it has one then both Y and Z are negative there; if it has none then exactly one is negative and the other is zero. Since S is independent, F's positive graph is empty or consists of one edge plus three isolates. An edgeless positive graph allows at most five choices of S; a single edge allows at most two (delete an endpoint). A 232 with any other positive graph cannot pay this receipt.

**Nonunit alternative.** G has just one positive, at z; for s in S we have G(s)=1−[z∼s]. Accordingly z is adjacent to every s. At z we have −2=F(z)=−4−Y(z)−Z(z), so both sources are negative there. At any negative site of a signed-unit charge-one source its row gives (#positive neighbors)−(#negative neighbors)=2. There are already four positive neighbors. Since each negative component of a true 125 is an isolate, a single edge, or a three-vertex path, z has exactly two negative neighbors and is the center of a path in **both** sources. Moreover, in either source S is precisely the complete set of positive neighbors at z. Alternatively, from G's positive row the four zero neighbors of z recover S.

Let U232,0 and U232,1 count positive-charge genuine 232 fields with respectively zero or one edge in their positive induced graph. Let H be the sum of the numbers of negative path centers over genuine 125 fields. Distinct realized independent four-sets at distance 40 number at most

    5 U232,0 + 2 U232,1 + min(U335, floor(H/2)).

For the last term group the incidences (source Y, negative path center z) by (z, its complete positive neighborhood in Y). Each realized nonunit bucket needs two different sources, and each source-center incidence belongs to only one bucket. Distinct realized S project from those buckets; they also project from the G's by the zero-neighbor inverse above. This counts four-sets, not 125 pairs or their factorizations. If either source has no negative path, only the 232 alternative can occur.

On a shared clean key with positive diagonal p,q in S, z has to be one of the two negative gates, as these are the only common neighbors of p,q. If the two sources have no common gate that is a path center in both (in particular if a source has h=0), the 335 alternative is forbidden. The fifth positive of a one-edge 232 cannot be a gate since it has at most one neighbor in S. In the no-230 supports, a far pair sharing four positives at the key has distance exactly 40; a fifth common positive is excluded already by the common-shore bound at k=5. Writing m for its total number of common negatives and o for all opposite-sign contacts, 40=50−2(4+m−o) gives o=m−1≥1. No retained source key or close-pair vertex cover is counted or deleted by these statements.

Run `python3 verify_refinement.py` for the local counts.