# Three active squares on one double edge, or a square with opposite double edges

Zhang, Yongxian

Suppose the hypothetical rank-38 graph has a genuine 018 and has neither a genuine 026 nor a genuine 127. In the notation of the [first no127 incidence theorem](https://github.com/mxym/math/commit/59aa7055d7fc84d974ebd59b0071e3187c7754e4), g is the number of positive-charge genuine 121 vectors, G the number of genuine 226 vectors, d the number of physical edges with two centered 121 directions, and I the number of flags consisting of a double edge and an active clean square containing it. Write S=G/2 for the actual number of active squares. The previous theorem implies

    d ≥ g/2−693,    g+S ≥ 3094,    I ≥ 4S−8(693−d).

Let h count the double edges on at least three distinct active squares, s4 the active squares all four of whose edges are double, s3 the active squares on at least three double edges, and O the number of unordered pairs of opposite double edges marked in an active square. In particular a fully double square contributes twice to O, but only once to s3 and s4. Then simultaneously

    s4 + 18h ≥ 28,     s3 + 6h ≥ 224,     O + 12h ≥ 448.

Proof. A double edge meets at most eight active squares; thus I≤2d+6h. Consequently
6h≥4S+6d−5544≥4S+3g−9702≥2674−g. There are 4S−I incidences with edges that are not double. Each square not counted in s4 costs at least one such incidence and each one not in s3 costs at least two. Thus s4≥S−8(693−d)≥3g−7994 and s3≥S−4(693−d)≥g−2450. For a square with k double edges at least k−2 opposite pairs are marked: for k=2 the two edges may be adjacent, for k=3 exactly one pair is opposite, and for k=4 both are. Hence O≥I−2S≥2g−4900. Adding the appropriate multiples of the lower estimate on h proves all three claims.

If no double edge supports even three active squares, there must be at least 28 fully double active squares, at least 224 distinct active squares with ≥3 double edges, and at least 448 marked opposite pairs. These are conditional conclusions, not a local nonexistence claim. All that must still be excluded for this route is a triple load and a fully double active square; excluding *all* marked opposite pairs would also suffice.

Replay: `python3 -IB verify.py`. Only the incidence inequalities and the published original-221 price above are used.
