# Rank 38, last six types: at most two native Hoffman cocliques

Zhang, Yongxian

On the exact six-type support {016,020,125,127,226,337}, in rank 38,
let H=C222 be the number of actual native Hoffman 22-cocliques. Then

**H ≤ 4940359429376818551218612418414 / 1785469415765472200087053465139 < 3.**

and hence H is 0, 1 or 2. There is no hypothesis on the negative triangles of a 337, on pairwise Hoffman intersections, or on H itself. This eliminates the entire H=3 subcase, not rank 38 or the six-type support. No fixed-K angular equations, intersection graph dichotomy, or previous H=3 population interval are needed.

## Physical rows that make the difference

All variables and signs here have precisely the established whole-native marked-count normalization in 736eab6 and fef06dfb. In particular I counts oriented unit028; T counts unit native123 and E their positive edges. Let C=C137, S=Sg be the number of true native236s, and D the marked 137 pool with two negative doubles and no positive double. The common remaining 137 inventory is
    Y=C−14I−129T+27E−154H−D.
Set U to the upper bound for true-028 positive edges from 736eab6, and let
    A=7C−693a786−98I+5U−616H.
The dual uses two improvements from 736eab6:
    GG=A−U+3S−159T+29E ≥0;
    GG−8S+6Y ≥0.
They hold without fixing any actual K. In the 14I paid pool, each old positive edge of a unit028 survives at most four negative pivots except for isolated negative-capped edges (the latter supply at most 3S extra survivals), giving 4U+3S. On the other 129T−27E fields with a positive double, each has at most six positive-single edges and the 15T−E fields with two doubles have at most four. This supplies the further 159T−29E saving. For a unit236 with one isolated positive q, its 137 image g−d_q has at most 5+b positive edges; b counts private matching edges between old zero neighbors of q. Each produces a recoverable isolated-positive-edge flag of a unit137 outside both the four paid pools and the n single-negative-double images of the 236 isolated-positive flags. At most six flags fit in each such 137, so sum b ≤6(Y−n). At least 2S−n sources have a unique isolate, and n≥S. Thus the improvement is at least 2(2S−n)−6(Y−n)≥8S−6Y. The full edge-survival and private-flag proofs are the two positive-edge sections of 736eab6.

The two *different* fef06dfb requirements used here are, with X=693a3715, K=693a3660, and notation F=3J0−3B−M−D−P for failed-path flags (B=0):
    Y−S−(6J0+2D−2M−2X+F) ≥0;
    Y−7S+2K−4P−7F−6M+41T−17E ≥0.
The first spends every genuine 236’s guaranteed isolated positive plus a disjoint pool of 137 isolated flags. The second counts all seven positives per true236: isolated positives, isolated edges, whole P3s. Negative-capped edge flags are bounded by K−2P−F, zero-capped flags by 7T−E−F, and path flags by their marked true123 budget, disjoint as in fef06dfb. These are simultaneous valid inequalities on the *same* Y; no two derivations are asserted to create disjoint 137s merely because they occur in separate inequalities. This joins the actual improvements in 736eab6 to the isolate inventory of fef06dfb; the latter’s earlier H=3 interval did not use GG or its surplus row.

## Exact certificate

After moving the H term to the target, 49 strictly positive rational multipliers of nonnegative rows and 91 rational multipliers of homogeneous equality rows sum to
    (3c−1)*one−c*H, c=1785469415765472200087053465139/416048817919598049042547977003.
The Python standard-library check reconstructs all 143 coordinates, checks sign and normalization, and counts H as an actual integer. No numerical LP, 301-coordinate angular chart or prior privately supplied bound is an input. The stored key H=3 merely encodes the target coefficient c: it is explicitly popped before summing, never used as an equation. The other physical rows are exactly those from e7f4e73, 736eab6 and fef06dfb; cone/color sources are the original four public arrays previously pinned in e7f4e73 (only the final eight convex records). Signed equalities are reused; positive multipliers do not assume equality in earlier bounds.

Run:
    python3 verify.py REDUCED138.json.gz station-atlas.tar.gz UNRES CONVEX STOCK JOINT

Use the same six public inputs, in the same order, as e7f4e73. Each is pinned by a canonical or byte hash in verify.py. Accepts original published tar archives or their pinned inner compressed row arrays. Expected ending: “49 strictly positive row multipliers, 91 homogeneous equality multipliers; 143 exact coordinates. No angle chart.”

