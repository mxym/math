# At least 69 genuine 125 directions on the rank-38 terminal six-type face

Zhang, Yongxian

On the terminal genuine palette {016,020,125,127,226,337} at native Seidel rank 38, the actual charge-positive 125 fields occupy at least **69 distinct native projective directions**. This strengthens [the 62-direction milestone](../2026-12-22-terminal-six-62-norm25-directions/README.md); it does not eliminate the palette, entire rank, or graph.

Fix a singular point p of the original six-dimensional minus space. In the four-dimensional minus quotient p-perp/p there are 50 singular points h, one for each maximal extension through p. Each of the visible 125 directions has norm 2 on an antipodal representative and its perpendicular contains eight h. Actual 125 directions that project to the same line are identified only for the covering test, not counted as the same field. The previous fixed-extension certificates give these two exact necessary constraints on the **per-sign** actual 016 mass:
* the sum of 016 mass eligible at any h is at most 35;
* if the eligible 125 fields have a unique projected direction at h, its perpendicular norm-2 sector contains at least 18 actual per-sign 016 fields.
Also any two occupied actual 016 quotient sites must have dot other than ±3 (using norm-2 representatives up to sign), by subtraction/translation to a forbidden actual 024,026 or 121. All three statements were proved in the linked milestone. We show that **no cover by nine projected 125 directions** admits these necessary demands.

## No truncated tangent line in the cover

A cover of size nine either is minimal or contains an eight-cover. The prior seven-cover classification is exact: every seven-cover is a full tangent line with its singular radical point removed. Search normalized square directions of norm 2 in the form diag(1,1,1,3), with projectively unique antipodal representatives. The isometry group is transitive on these directions. For a minimal nine-cover fix any member; for one containing an eight-cover fix a member of a contained eight-cover. The exhaustive search chooses a candidate hitting an unmet point, then removes that candidate from subsequent sibling choices, so each completion is generated once. Pruning uses only the sum of largest possible gains and the individual necessary gain when all other choices would cover at most eight new points. The C++ version’s order is deterministic. It generates 1,720,337 non-tangent-containing nine-covers, and 1,568 non-tangent-containing eight-covers through the fixed direction. Adding every extension by one direction to the latter set yields 1,945,530 distinct candidate nine-covers altogether. Nothing from an optimizer is used to generate these candidates.

The 49 reflections with normals perpendicular to the fixed direction generate a projective subgroup of order 672 (the checker constructs a generating subfamily). The candidate set is exhausted by 3,594 orbit representatives. For every singleton h its 016 demand requires at least one norm-2 site that is perpendicular both to h and to its 125 direction. Branch on one unmet site clause, imposing the actual ±3 incompatibilities between selected sites. A branch with all clauses met is enlarged to all sites compatible with the selected ones; these newly admitted sites need not be mutually compatible, which only enlarges the system. For 3,317 representatives there is no compatible support even before using the numerical quotas. The remaining 277 yield 824 distinct candidate pools. For each, nonnegative integer weights on the 35-cap and 18-demand rows give a nonnegative coefficient on all allowed 016 masses and a strictly negative right side. All 824 identities are replayed exactly without an LP solver.

## With a truncated tangent line

Write the seven tangent directions as [u+t w] with w singular, u of norm 2 and perpendicular to w. The extension point w sees all seven; all 49 others see exactly one. After adding two directions, there are at least 33 singleton h, each requiring 18 perpendicular 016 fields. Total projected per-sign 016 mass is at most 218, as each 016 direction meets eight h and total mass over h is at most 50·35. Those perpendicular to w account for at most 35 and contribute to at most seven singleton h each (w is never singleton). Others can supply at most two each: they are orthogonal to exactly one of the seven tangent normals, and their anisotropic span with that perpendicular normal has a split two-dimensional complement with just two singular points. Thus the total supply is at most 7·35+2·(218−35)=611. There cannot be 34 or more singleton h, so each added direction must hit eight of the original singleton points and their hit sets must be disjoint. This leaves 2,499 unordered pairs. If no useful site perpendicular to w hits seven surviving singleton h, the supply is at most 6·35+2·(218−35)=576<33·18, excluding 1,323 pairs. The checker explicitly constructs a 588-element projective stabilizer for the tangent set and partitions the remaining 1,176 pairs into four orbits. The same compatibility-and-integer-quota replay excludes those four.

Consequently each singular p sees at least ten different projected 125 directions, hence at least ten originals. Each original nonisotropic direction is perpendicular to 400 of the 2,752 singular points, so D125≥ceil(10·2752/400)=69. The previous every-H lower bound of 8,944 actual 125 fields over the graph remains a separate statement.

## Reproduction

```
g++ -O3 -std=c++20 enumerate-covers.cpp -o enumerate-covers
./enumerate-covers 8 > eight.raw
./enumerate-covers 9 > nine.raw
python3 verify-nine.py eight.raw nine.raw
```

The verifier uses only Python's standard library and exact bit sets and integers. It independently replays the seven-cover baseline, reconstructs both isometry actions and every 016 support branch, and checks the integer witness rows against the original point-direction incidence. Neither generated cover list is committed. The SHA-256 of `nine-duals.json.gz` is `430badc524f446f9c4b9efa7799bbadad001386e90b5e7a139328946c71c18b7`. The C++ enumeration's second run has 168,116,617 recursion nodes. Intermediate infeasibility status from the search that found witnesses is not a proof input.
