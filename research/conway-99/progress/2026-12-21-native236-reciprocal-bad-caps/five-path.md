# The reciprocal cap-graph five-vertex path is impossible

Zhang, Yongxian

We keep the source definitions and two bad-cap transport requirements of the [main reciprocal-cap argument](README.md). This proof does not assume the reverse 236 is matched-positive; the three-edge bound on the entire cap graph still uses that extra assumption from the triangle exclusion.


After excluding four-cycles, four reciprocal records in a graph of maximum degree two on at most five vertices can either contain a triangle or form a path on five vertices (a five-cycle itself already violates \(D\le9\)). In the matched-reverse scope the ternary triangle has been excluded. This section addresses the remaining path; it only uses the original reciprocal source condition and its two unit bad-cap transports, without requiring its reverse to be matched-positive.

Order the five old positive edges \(E_0,\ldots,E_4\) along the path, and let \(N_i\) denote the reciprocal negative edge anticomplete to \(E_i,E_{i+1}\), for \(i=0,\ldots,3\). These four \(N_i\)'s are isolated negative edges of \(F\). Its two shores have equal edge counts, and the positive shore contains five isolated edges, so the negative shore is exactly these four, a fifth disjoint edge \(N_4\), and four isolates. The positive shore similarly has four isolates. The equal-shore edge count in neutral 028 is immediate by summing its \(-4\)-eigenfield rows on each sign.

There are eight known zero cross cells from the cap path. Put \(H\) for all cross edges between its two ten-point marked sets. Each active cell has at most two crosses. For each marked positive \(E\)-endpoint the old \(F\)-negative degree is five; every old positive isolate sees four negative neighbors. If \(s\) is their signed twenty-vector, then \(\langle D_s,1_{P(F)}\rangle=70\) (using the internal positive degrees and negative-to-positive contacts at the marked points). Equivalently marked-to-old-positive-own counts give \(20+H+(\text{contacts from positive isolates to negative marks})=70\). Hence \(H\ge34\), whereas the eight empty cells give \(H\le34\). All 17 active cells are full, there are exactly eight empty cells, and old isolates of opposite signs are anticomplete. Every full cell is either a cross matching or a star at a positive endpoint: a negative-centered star would cap an old positive edge at a negative instead of its qualifying zero.

### Exact 20-site and isolate deck

Every old negative isolate contacts four distinct \(E\)-rows (two points in a row already share their zero cap). In a row with cap-path degree \(d\), the total number of isolate contacts is \(2d\) because its two old positive endpoints need ten contacts, of which the active marked cells provide \(2(5-d)\). The three interior rows therefore meet all four old negative isolates, and the two end rows meet two apiece. Every old negative isolate hits the three interior rows and one end row.

An active star is forbidden in some cells, even without spectral tests. Two adjacent interior rows have two common active columns (four old marked witnesses), and all four residual negative isolates; two adjacent end/interior rows have three common active columns and two residual negative isolates. Thus their total eight common-neighbor slots are saturated. For the interior row of an interior/interior pair, or the end row of an end/interior pair, every isolate contact of that row is represented in this pair ledger. The imbalance between the two endpoints' old marked-negative degrees is exactly canceled by their isolate degrees. Consequently the imbalance counted using just the shared active columns must equal the full imbalance. The one active column missing from the neighboring row cannot be starred. Explicitly the possible starred rows of \(N_0,N_1,N_2,N_3\) become respectively \(\{3,4\},\{4\},\{0\},\{0,1\}\). \(N_4\) has no such restriction. Each column has at most one star as it has only one cap; any column may have none.

The generator chooses those star positions. In the remaining bipartite graph of matching cells, relabeling endpoints of its row and column edges can set all matching signs on a spanning forest to straight. It enumerates every other matching sign and each star endpoint. The four residual negative isolates choose one endpoint in every interior row and in one of the two end rows, with exactly two isolates on each end, subject to degrees and all old pair quotas. Each residual positive isolate misses both \(N_4\) ends (they already have five marked positive contacts) and chooses four of the other eight marked negative endpoints. Every selected marked negative endpoint has three marked positive contacts, so it requires two of these isolate neighbors. All four residual positive isolates are paired with the residual negative deck, with no edges between the residual decks. This produces 336 explicit old 28-site cores from 55,296 initial marked placements (2,087 pass marked pair quotas, 134 marked configurations admit negative-isolate decks, 19 admit both).

### Full old-zero exterior masks and exact separators

All old \(F\)-support sites are among those 28 labels; the 71 exterior sites are \(F=0\). For each \(i=0,\ldots,3\) the original and reversed fields are explicitly
\[
    g_i=F+D_{N_i},\qquad h_i=D_{E_i\cup E_{i+1}}-D_{N_i}-F .
\]
All seven \(g_i\)-positive sites are known in the core; precisely five \(h_i\)-positive sites are known there (the four reserved positive endpoints and the cap of its \(N_i\)). The other two must be outside. These formulas give their exact signs on each old candidate and their exterior values \(-d_{N_i}\) and \(d_{N_i}-d_{E_i\cup E_{i+1}}\), respectively.

At every original \(g_i\) the negative sites have positive-degree histogram \(1^2,2^{21},3^6\). Indeed the no-sharing condition exhausts the pair budget on negatives, giving \(\sum d_P=62,\ \sum\binom{d_P}{2}=39\). A negative point of positive degree four would have at least three contacts into \(X\); four contacts would give a forbidden \(-3\) in its six-positive raw 460, and exactly three would make it one of the two flagged double caps and require a contact to the old positive isolate. Those two caps have precisely their marked edge ends as old \(F\)-positive neighbors, and the old isolate is a different untouched old \(F\)-positive, so neither can contact it. No degree zero or five is allowed by the same pair budget. The moments yield the stated histogram. The core \(g_i\)-signs or degree counts already reject 271 of the 336 old deck pairs.

The verifier then enumerates every old-neighbor mask for a single exterior \(F\)-zero, with no numerical spectral tests, imposing:
* the old-pair unused quotas and the common-neighbor bound of the new site against every old mark;
* equal contacts to the two old \(F\)-signs, by the zero row at the new site;
* actual unit exterior values of the eight fields \(g_i,h_i\), the no-sharing rule for \(g_i\)-zeros, and the positive-degree bound on \(g_i\)-negatives.

Its integer column records this mask and all old pair, old vertex degree, \(g_i/h_i\) graph row, \(h_i\) exterior positive count and \(g_i\) negative-degree histogram contributions. For each surviving old deck pair a stored sparse rational separator is evaluated on **every** permitted column, showing it is nonnegative there and negative on the required total. Only standard-library arithmetic is used for the replay. The separation does not require a unit native 339 fold for a reverse \(h_i\), nor its own matched positive graph; the only needed reverse property is genuine \(\,236\), which follows automatically in a reciprocal source because both old negative doubles meet the common third edge. (The extra matched-reverse condition remains needed for the independent triangle exclusion.)

Replay the five-path case as `python verify-five-path.py five-path-duals.json`. The independent standard-library replay produced exact counts 55,296 marked assignments, 2,087 old-pair survivors, 134 with a negative-isolate deck, 19 admitting both isolate decks, and 336 joint isolate-deck assignments. Of those, 187 fail the signed core and 84 fail a negative-degree histogram; the remaining 65 are separated over 53,473 total exact exterior masks. No instance survives.

Combining the path with the four-cycle and the independent five-cycle count, any cap graph in the matched-reverse scope has at most three edges (and no cycle). The alternative linear consequence is
\[
 A_2^\circ+\tfrac32 L+P_{\rm prod}\le3I.
\]
Pointwise it uses the bounds three, two, zero at \(k+p=0,1,2\), respectively; the earlier coefficient-two inequality is still available and can be stronger at large literal/path stock. Without the matched-reverse hypothesis, the triangle plus a disjoint edge remains an unexcluded way to have four cap records, and the alternative bound is not asserted there.
