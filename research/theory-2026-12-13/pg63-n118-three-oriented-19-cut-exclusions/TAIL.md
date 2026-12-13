## Exhausting a mixed-graph survivor

The original Δ range 3–18 stopped at seed 3 with status 9 and exact prefix 4,10,38,65,86,167. No part of this failed range is counted as finished. The additional source dt.cpp is used only for Δ seeds 3–145. It adds one fallback at a formerly inconclusive mixed-graph prefix. All previously finished seeds keep their original sources and receipts.

For any already selected prefix X of difference labels, consider the board of all edges A_i−A_j∈X. Every legal pair R,S has size at most ten on either side. Enlarge each arbitrarily to exactly ten deletions. The enlarged sets still cover every board edge, and every previously possible C remains possible with respect to the following necessary tests: the forbidden labels for the undeleted L,M are

    (L+M) ∪ (−X−L) ∪ (X−M).

This union can only shrink as L,M shrink, since X is kept fixed. If more difference labels are eventually chosen the forbidden union can only grow for fixed L,M. Thus a failure for every enlarged 10+10 cover excludes every completion, even when the original budget was smaller.

To enumerate all full covers, choose a row of greatest positive degree among still uncovered edges. Either delete that row or mark it as surviving and delete all its neighbors. A surviving row never again has an uncovered edge. Recurse until all edges are covered and generate all ways to fill the two deletion sets to ten, not choosing any previously marked survivor. Every possible 10+10 cover follows an unambiguous branch. Directly assert the original edges are covered at each leaf. Reuse sat on the actual survivor sets, including the same safe matching discount for an unknown q. If its upper bound permits 24 C labels, or the per-prefix guard of five million covers is exceeded, emit the prefix and stop nonzero. A TAIL row reports prefix length, forced q or −1, number of full covers, largest raw count of C labels before the C matching test, inconclusive Boolean and the prefix labels. These counts do not include repeated completions. The separate Python check for the first prefix deliberately permits duplicates when it fills the two deletion sets.

The new full-cover check is called only when all earlier necessary tests have passed. Hence the new acceptance or rejection cannot be used to infer anything from the failed first attempt at that prefix. The former programs and the fallback use identical geometry and identical canonical input orders.
