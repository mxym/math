# At most one native Hoffman coclique on the final rank-38 six-type face

Zhang, Yongxian

Only the exact six-type support {016,020,125,127,226,337} and rank 38 are assumed. No negative-triangle assumption, prior H bound, fixed coclique, fixed pair, E=0 or Q=0. Write H=C222 for the number of native 22-cocliques. **H≤1**. This excludes H=2 even for blocks meeting in eight vertices; it does not eliminate H=0 or 1 or the entire support.

## Stock and five diagonal-free inequalities

Use the physical normalization and prior indicated formulas of e7f4e73, 736eab6, fef06dfb, 105049 (the final-six bound), 7a4ca8bc. T=C123−99 counts genuine native 123; E sums their (at most one per field) positive edges; all positive charges are one-sided, I counts oriented unit native028. S counts unit native236, R is the raw native028 positive-edge aggregate, U its earlier genuine-edge upper surrogate (the graph quantity bounded by both is R_u). K=693a3660 and X=693a3715 are the raw236 positive-positive-negative and raw339 triangle \((+1,0,0)\) stock atoms, respectively; use the explicit type reconstruction in the cited stock packages, not a claim that every raw flag is unit. The five appended coordinates, B=0, M, D, P and F=3J0−3B−M−D−P have exactly the earlier 143-coordinate meaning. Put Y=C137−14I−129T+27E−154H−D and A=7C137−693a786−98I+5U−616H. The 137 single-positive-edge budget uses 7 per generic leftover, upper bounds 5 or 4 per flagged old output and 4/6 for specified doubled outputs.

The portion from 14I is disjoint from the other positive-double pool: shifting its designated +2 gives a genuine 028, while shifting the single +2 of the one-double outputs used below gives a nonunit 028; a two-positive-double output cannot come from the 14I pool. The universal 14I edge bound is 4R_u+g, g counting isolated, negative-capped positive edges; the other positive edges each survive four times instead of five. Two safe choices in the old budget, after subtracting the separate 159T−29E refinement to the remaining positive-double stock, are

G = A−5U+4R+K−2P−F−159T+29E,
V = A−5U+5R−2P−X+26T−6E−159T+29E.

For G, g≤K−2P−F by the old actual negative-cap reflection, reserving two marked P3 flags and F disjoint private flags (the same physical K stock as the published 105049 bound). For V, the two edges of each marked P3 and each zero-capped isolated edge lose at least one from the five-edge cap. The old X accounting lower-bounds their combined loss by 2P+X−26T+6E: the raw X contribution not supplied by unit 028 can be at most 26T−6E via the native nonunit028 inverse. This uses the all-Q version; it does not set Q to zero. Replacing R_u by the larger R is a weakening in both. See the exact all-Q X-derived pricing in the 99c2be3/fef06dfb line of budgets. The earlier 159T−29E is separate and applies to the 129T−27E pool.

Let n count isolate flags of actual unit 236 positives. Every such isolate gives its own raw137 with exactly one negative double. Published lower bounds on n:
N0=S (every unit236 has an isolated positive);
N2=7S−2K+4P+7F+6M−41T+17E (the private-isolate/negative-cap budget fef06dfb);
N3=(8S−2K+4P+2F−T−6E)/2 (the three-edge shape and two zero-cap debit in the 105049 proof). The other, disjoint, private negative-cap resource has size at least max(0,V0), V0=6J0+2D−2M−2X+F (fef06dfb). Both resources are accounted inside Y. No independence of the lower estimates is presumed: each row uses only one n estimate and one private-stock estimate.

Recall the [7a4ca8bc geometric improvement](../2026-12-21-last-six-H2-no-singleton/README.md). A genuine 236 has seven positives and at most three positive edges; P3+K2 is impossible (reflect its P3 to a genuine 123: its two leaf positives would both miss an entire companion negative edge, whose endpoints each see ≥3 of the six positives with at most one common positive). Consequently the one-isolate case is 3K2+K1, and otherwise there are ≥3 isolates. For h=g−d_q arising from its unique isolate, the verified bound on positive-single edges is 4+b, where the private b pairs inside the six old q-zero neighbours map to disjoint unit137 stock. This step is a general geometric lemma, independent of the specific angular certificate there: it uses the 39 common-neighbor slots of the seven positives, the 29 negative degrees summing to 62, and the c3t39 midpoint potential to prohibit using a shared positive contact and an extra paired zero simultaneously. Each unit137 is charged at most six times (only isolated edges), so sum b≤6(Y−n−v) with v the private negative-cap resource. There are at least (3S−n)/2 unique-isolate sources, hence from their baseline of seven positive edges the saved amount is at least (9/2)(S+n)+6v−6Y. This is purposely an inequality even when the right side is negative. These savings take place in the isolate-137 and unpaid unit137 pools, not in the positive-double pools.

## A disjoint 285T−81E saving, without assuming E=0

Take one true native123 g with e∈{0,1} positive edges, six positives and 17 negatives, with 1+e edges between its negatives. For any of its 15−e unordered nonadjacent positive pairs x,y, h=d_x+d_y−g is raw native137, with two positive doubles exactly x,y. Its single positives lie among old negatives missing both x,y. Thus the induced single-positive graph has ≤1+e edges, rather than the four previously charged. The output reads its unique inverse and unordered pair through its doubles.

For every positive x and adjacent old zero y, the same formula has only one positive double y. In addition to x, its single positives lie among old negatives missing x,y and hence miss x: x is isolated in the single-positive graph. Again ≤1+e replaces the earlier cap six. Shifting h−d_y=d_x−g reads its positive double x, and then g; in particular h is not in the 14I group. There are 48−4e such ordered choices, since an old positive with degree d in the positive shore has 8−2d zero neighbours. These two classes are disjoint. Their total further saving above the old four/six caps is
(15−e)(3−e)+(48−4e)(5−e), equal to 285 for e=0 and 204 for e=1. Summing gives 285T−81E, on top of 159T−29E, not in place of it. Both latter caps refer to the preexisting reduced edge budget; this argument only reduces them further.

Thus for any B0∈{G,V}, n0∈{N0,N2,N3}, v0∈{0,V0}, one valid row is
B0−(9/2)(S+n0)−6v0+6Y−285T+81E≥0.
The verifier reconstructs exactly five such rows: (V,N0,0), (G,N2,0), (V,N2,0), (G,N3,0), (G,N3,V0). It also uses the earlier D≥2M (the two double witnesses for a joint private flag), and only prior physical rows. Conditional Q=0 prices do not participate; nor does the bound 538T−164E being studied separately.

## Exact replay

Python standard library, no optimizer. Use the same six published source inputs and order as in e7f4e73 (the four concluding archives can also be their hash-matched extracted arrays):
```
python3 verify.py rank38-135040-transfer-reduced.json.gz station-atlas.tar.gz unrestricted.tar.gz convex.tar.gz stock.tar.gz joint.tar.gz
```
The reduced atlas canonical digest, station archive bytes and decompressed arrays are checked. The 48 strictly positive multipliers and 91 homogeneous equalities sum on all 143 original coordinates to (2c−1)·1−cH, where c=6971257488514970681699053077/3716453987450109433923172055. Hence H≤10226060989579831929474934099/6971257488514970681699053077<2, so H≤1. The extra Hfix coefficient in the rational file only stores c, is removed before bounds are checked, and is never asserted to be a physical assumption. No previous claimed ceiling on the global number of 337 fields is used.
