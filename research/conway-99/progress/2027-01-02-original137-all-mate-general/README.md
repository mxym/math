# The all-mate cost with arbitrary original 123 and Hoffman populations

**Zhang, Yongxian.** At 7-rank 38, with any palette, let T,H be the genuine original 123 and Hoffman counts, E the number of positive edges of the T fields, W=9T−5E. Write I for genuine original 339s with three independent positives, Q for genuine original 446s, and P for those Q whose unique positive has adjacent zero neighbors. The [general signed-double ledger](../2027-01-02-original137-signed-double-grid/) defines the true original 236 count K, the one-negative-double-only 236 count M, their total positive-edge deficit h, and the original 137 surplus Δ. These are original-class stocks, not sums over extensions.

Over the K+M fields Y set B=Σ max(0,2−e(Y⁺)). Each such Y has at most three positive-single edges; if there is a positive three-vertex path it supplies the only two edges, by the [all-rank path theorem](../2027-01-02-native123-path-surplus/). We prove the unrestricted inequalities
~~~
 h ≥ 2(I+Q−P)+B,          Δ ≥ 3(I+Q−P)+W+2B,          B ≥ 6T−4E.
~~~
In particular this does not transfer the T=0 matching assumption to a positive path.

**The numerical improvement.** In addition exclude ordinary 016 and genuine 026,121,230. With N,F the unoriented genuine 018 and Fano counts, a single exact original-221 plane gives
~~~
2074N ≥ 1518721+5365(1−F)+28730T−8281E+637P+112838H.
F                       0   1   2   3   4   5   6   7   8
if T>0                  749 747 744 741 739 736 734 731 729
if H>0                  790 787 785 782 779 777 774 772 769
without T,H restrictions 736 733 731 729 726 723 720 718 715
~~~
The last line uses the [published T=H=0 integer windows](../2027-01-02-native339-all-mate-four-loss/). Thus L+226 (F≤1) requires **N≥733**, and N≤746 there forces T=H=0. No survival at 733 is claimed. For T=1, E=0 by the positive-edge involution; T≥2 spends at least 2(28730−8281)>28730. For H>0 drop P and the nonnegative T,E contribution.

## When the short-spoke argument needs no palette restriction

Write D=3I_d−Adj and d_x=De_x. Take a genuine independent-positive 339 G. For each of its three positives x, Y_x=G−d_x has its unique negative double at x; its six positive singles are the other two positives and the four G-zero neighbors of x. Its other entries are signed units or zero. Call the spoke full if its positive graph has three edges, necessarily 3K₂. Then each other G-positive y has exactly one G-zero common neighbor with x: this is its mate in that spoke.

Call G regular if every positive pair has precisely one common zero and these three middle vertices and the three positives induce an alternating six-cycle. **Two full spokes suffice for regularity.** They cover all three positive pairs. Coincident middle vertices would give a zero seeing all three positives, hence a path in a full spoke. If the distinct middles for xy and xz are adjacent, the spoke at x contains the four-vertex path from y through those two middles to z, impossible by the path theorem even if this spoke is not full. A middle cannot see the third positive without being the unique middle of two pairs. This proves the assertion.

For a regular G of rim C the companion G′=D1_C−G has charge three and squared norm 114+39−2·57=39. The new positives on C are its three old middles; the old positives are zero. With mass −33, three positive singles exhaust the full excess of six in Σ(G′²+G′), so G′ is genuine. Outside C, G′(v)=−deg_C(v)−G(v); any external point seeing at least two rim vertices must see exactly two and is negative in both parents. The reciprocal middle vertices are consequently unique. This pairs all regular parents with no fixed points, irrespective of T,H.

Write h₀=h−B. It counts exactly those K+M fields with fewer than three positive-single edges, **once per field**, even if one is a path or has no edge. Each regular pair contributes at least four distinct such fields. Indeed its six spokes already contain two disjoint positive edges each. A third edge is possible only if the two remaining tips are matched. Thus the six spokes cost 6−m where m is the number of matching groups. Sections 1–3 of the [all-mate four-loss proof](../2027-01-02-native339-all-mate-four-loss/) now apply to this genuine reciprocal pair: their rim and tip lists follow from G+G′=D1_C and the signed station equation, not from any global exclusion. Every successful ordered test constructs an original **genuine** 236 with precisely two matching edges and recovers its ordered test uniquely via the two edge caps. This contributes two actual fields per good-good adjacency, with at least three additional tests in the alternating three case. Total lower costs at m=0,…,6 are 6,5,4,5,6,9,12. These genuine receipts are distinct across frames and separate from all the nonunit spokes. Only those local parts of the previous proof are invoked, not its T=H=0 global inventory.

A nonregular G has at least two nonfull spokes. Let j be the number of its positive pairs with no common zero. Both spokes at each such pair are nonfull: the other original positive has no possible mate in the spoke. Thus when j=2 or 3 all three are nonfull. If l counts its nonfull spokes, always l≥2 and 2l−j≥3 (including j=0). Spokes have a single recoverable pivot. The [446 cap argument](../2027-01-02-native446-cap-deficit/) applies to each of the Q−P 446s separately: the two zero neighbors u,v of its positive are nonadjacent by definition. The two resulting one-negative-double 236s have an isolated positive cap and cannot have three positive edges (if they have a path they have only two). Both are therefore counted in h₀. Their inverse parent is a negative-double 339, distinct from the genuine 339 parents; there is no claim on the P adjacent cases.

## Subtract precisely the two-negative-double subtype

Let nᵢⱼ be the populations in the signed-double ledger. A field counted in n₀₂ is recovered by shifting BOTH of its distinct nonadjacent negative doubles u,v, yielding a raw original 339 with nonadjacent positive singles u,v. Conversely X=Z−d_u−d_v. For an independent-positive genuine 339, a positive double in X occurs exactly at a common zero of u,v in Z; thus precisely its missing pairs contribute to n₀₂. For the single eligible pair in each of the Q−P negative-double 339s the same criterion holds: an existing negative double cannot create a positive double. A genuine one-edge 339 always gives a positive double at its third positive, adjacent to one endpoint of its eligible nonedge. The literal triangle, positive-double 339 and paired negative-double 339 have no eligible nonedge. These are all classes by the [signed-double mark inversion](../2027-01-02-original137-signed-double-grid/). Each X has only the one unordered double pair. Therefore the regular pairs spend no n₀₂; nonregular G spends j; and each Q−P field spends at most one. Combining the preceding physical costs gives
~~~
 h₀ ≥ 2(I+Q−P),          2h₀−n₀₂ ≥ 3(I+Q−P).
~~~
The signed table gives Δ=(n₀₀−77H)+2h+W−n₀₂. Its first term is nonnegative: the [Hoffman triangle predebit](../2027-01-01-native137-mass/) already places 77H signed-unit fields there. This proves the first two inequalities.

Finally use the [123 zero-cap matching triangles](../2027-01-02-native123-zero-cap-surplus/). Each edgeless-positive S yields six distinct **one-edge** 236s. For an edged S choose four marked triangles at its isolated positives; the extra matching edges over the four images total at most two, so at least two images have exactly one edge. Each one-edge Y recovers its marked triangle from its sole edge and unique cap, then S=D1_triangle−Y. Thus the selected Y do not repeat across S. These are genuine or one-negative-double 236s; each contributes an extra unit to B, independently of whether its first unit was spent in h₀. This proves B≥6(T−E)+2E.

**Replay.** Run `python3 -IB verify.py /path/to/rank38-four-families.zip`, optionally supplying the signed-double ledger directory as its second argument. The 36 inequalities/equalities in price.json cancel the full original 221 coordinates exactly; F,T,E,P,H are retained as affine parameters, not fixed to a discovery cell. No solver is needed. The script also checks all fourteen nonregular missing/bad incidence roles, the six-bit rim costs, and integer rounding in each F window.
