# An actual 022 has at most four 4×4 holes

Write the bipartite edges between the two eleven-site shores of an actual unit 022 with **independent shores** as an 11×11 zero-one matrix. This independence is automatic for the difference of two actual 22-cocliques at exchange distance eleven; no unrestricted 022 with possible internal edges is assumed covered. Every row and column sums to four (by the neutral field equation or the four-neighbor property of a Hoffman coclique). The scalar products of distinct rows, and likewise distinct columns, are at most two by the host codegree bound. The theorem also holds for any abstract matrix satisfying just those conditions.

A hole is a pair of four-subsets, one per shore, whose sixteen joint entries are zero. Four rows use at least seven columns: sixteen incidences on at most six columns would give at least fourteen row-pair intersections, versus twelve available. Thus a hole is the same thing as a four-subset of rows with union of size seven; the four columns in its hole are then unique. This works also upon transposition.

Anchor one hole (if none, the result is immediate). List the two groups of four before the remaining groups of seven. The two rectangular arms between old and new vertices are independent for the purpose of relabeling: the first uses the four old rows and seven new columns, the other uses the four old columns and seven new rows. To list one arm, sort its seven nonzero four-bit masks, require each bit to have count four, and each pair of bits count at most two. Quotient by the 24 possible permutations of the old sites. The complete arm list, in decimal mask notation, is
\[
(1,6,7,10,11,12,13),\quad
(3,5,6,9,10,12,15),\quad
(3,5,6,10,11,12,13).
\]
Because the two sets of labels are disjoint, one can choose a representative for each arm independently. Transposition identifies the two orders. Thus six arm pairs cover every rooted hole, not six graphs or six isomorphism types of the completed matrix.

It remains to choose the 7×7 block, with twelve entries equal to one. For each new row prescribe its missing degree and try every seven-bit mask of exactly that weight. Uphold the new-column degree bounds and both-sided codegree bounds: old-row versus new-row, new-row versus an earlier new-row, old-column versus new-column and new-column versus new-column. At the end insist on all column sums. For each completion count the four-row subsets with union exactly seven. The resulting integer counts (one through four holes as columns) are:

|arm pair|1|2|3|4|
|---|---:|---:|---:|---:|
|0,0|13032|3780|0|108|
|0,1|18432|3240|144|0|
|0,2|23772|1680|72|0|
|1,1|43854|0|6624|576|
|1,2|37164|5472|288|0|
|2,2|50360|3344|240|0|

No completion has more than four holes. Counts are after fixing the arm labels, not counts of unlabelled supports, still less of ambient SRGs. They permit four-hole controls, so four is exact for these hypotheses. The verifier uses standard Node only: `node verify.js`.

Consequently, fixing an actual unordered distance-eleven coclique pair or its signed 022 line, at most eight choices of a third actual 22-coclique have pairwise exchange distances \((11,12,12)\) and triple intersection six. With no genuine 024 there are at most four such choices (apply the fixed-hole price separately in the at most four holes). No statement yet about the multiplicity of all source 335 fields representing an identical triple.

Fresh independent V8 replay reproduced all six complete integer histograms with PASS.

**Improvement.** [Unconditional fixed-hole uniqueness](../2026-12-24-extremal-third-hoffman-hole.md#unconditional-uniqueness-of-the-extremal-third-coclique-in-a-fixed-022-hole) now gives at most four such extremal third cocliques per actual distance-eleven exchange line without any absent marking type. The former at-most-eight bound is superseded.
