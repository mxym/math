# Four positive coordinates of a ten-word: only two inequivalent populations remain

Zhang, Yongxian

In the rank-38 L+226 four-direction square problem, the [two-opposed-neighborhood theorem](https://github.com/mxym/math/commit/ace1023c420f695338d54479072f1cf4dc9acf8f) rules out twelve of the last eighteen indexed four-positive ten-word populations. Among the six indices it left, three more are impossible by rotation. The only surviving indices are **2665, 3253, 3267**; the last two are equivalent. Thus two, not six, independent population problems remain. Neither population is asserted realizable. All permitted leaf tables and induced ten-word edge counts are covered.

Number the corners cyclically. Mother field b_i has zero cap at corner i, negative cap at the opposite corner, and positives at the two neighbors. Shifting the index of every corner and every mother by k is a renaming of the same geometric configuration, not an assertion that this SRG has an automorphism. Let H be the multiplicity table of the full eight ordered integer coordinates (four corner fields, then the four mothers), on all 99 stations. These tables, not a hash or a count of odd roles, are the parent hypotheses. Each proof excludes every permitted refinement of its parent H. Every true triangle leaf on side i renames to the leaf on side i+k, so no leaf table or later choice is held fixed during a rotation. Earlier tightening masks need not be equivariant as algorithms: whichever table is reached by the relabeling has its own universally necessary masks.

On writing H^(k)(v) for the population after selecting coordinates in order k,k+1,k+2,k+3 in both blocks (modulo four), exact table equalities are:

|first index|k|second index|
|---:|---:|---:|
|3264|2|3265|
|3308|3|3311|
|3308|2|3313|
|3253|2|3267|

Indices 3265 and 3308 were already eliminated. The standard-library checker regenerates all 3,605 indices using the pinned earlier enumeration, independently constructs their full 99-site tables, and verifies each equality by exact integer tuples. It also searches all eight dihedral relabelings within the original indexed domain; neither of the two surviving orbits has an already eliminated representative. Run `python3 -B verify.py`.
