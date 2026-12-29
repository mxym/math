# All the counted opposite double sides can be required to carry a second active square

Zhang, Yongxian

Assume rank 38, a genuine 018, no genuine 026 and no genuine 127. Use the physical edge and active-square notation of the [published incidence price](https://github.com/mxym/math/commit/59aa7055d7fc84d974ebd59b0071e3187c7754e4) and [triple-or-opposite theorem](https://github.com/mxym/math/commit/6472aafb6948a0c9e8759cd8deea89100748df9f). There are 693 edges; let d count those with two centered 121 directions. S is the number of actual active clean squares, one per pair of diagonal genuine 226s. Let k(e) be the number of these squares containing a double edge e, I their double-side incidence count, and g the positive-charge genuine 121 count. The cited estimates give

    d ≥ g/2−693,     S ≥ 3094−g,     I ≥ 4S−8(693−d).

Mark only double edges with k(e)≥2, so that each marked edge of a square is on some other actual active square as well. Let F4 count squares with four marks, F3 those with at least three marks, and P the number of unordered opposite pairs of marks **in** an active square (a four-mark square contributes twice). Define the actual load excess R=Σ_double max(0,k(e)−2). Then

    F4+3R ≥ 28,     F3+R ≥ 224,     P+2R ≥ 448.

Proof. Put D1=Σ_double max(0,2−k(e)). Thus I=2d+R−D1 exactly. The three quoted inequalities imply

    D1 ≤ R+9702−3g−4S ≤ R+g−2674,

in particular g+R≥2674. Before deleting the load-one marks, the counts s4,s3,O obey s4≥3g−7994, s3≥g−2450, O≥2g−4900 by the cited theorem. Only a load-one double edge costs a flag when passing to the new marks. Each such edge has exactly one square in which it can be lost, and exactly one opposite side in that square; a load-zero edge costs none. The loss in *each separate count* is consequently ≤D1, also for F3 where a square retaining three marks is not lost. Hence F4≥2g−5320−R, F3≥224−R, P≥g−2226−R. Use g+R≥2674 in the first and last.

If no double edge is on three active squares, R=0. At least 28 actual active squares then have four marked sides, each with a second actual square; at least 224 have at least three such sides, and at least 448 opposite-pair flags are in the all-double-edge-with-a-second-square catalogue on **both** sides. For a four-mark square the four other squares are distinct: two induced 4-cycles sharing adjacent sides share an opposite pair, whose two common neighbours determine the cycle. If they share opposite sides they already have the same four vertices and are the same induced cycle. This is a conditional reduction, not exclusion of either local configuration.

Replay: `python3 -IB verify.py`; only addition of the preceding published inequalities is needed.
