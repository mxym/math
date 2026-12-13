# At most one large hyperplane on a 20-cut at size 118

Author: Zhang, Yongxian.

**Proposition.** If a 118-point cap in PG(6,3) meets a projective 4-space K in 20 points, exactly one hyperplane through K meets the cap in at least 44 points. Its width is at least 49. This is conditional on having such a K; it does not assert a new global upper bound on cap size.

Indeed the four widths sum to 178. GEOMETRY.md, using the cited previously verified inputs for this specific pencil, reduces the hypothetical case of two or more large members to exactly two, each having labels in a common signed Hill chart. After normalization the two smaller banks C and Z each have size at most 23 and at least 3+b, for total deletion budget b≤19. In that same orientation put X equal to the difference-ray labels off the twenty axes. The matching inequalities proved there and the finite Y search exclude |X|≤6. DIFFERENCE.md and the complementary X search exclude |X|≥7. Thus at most one member is large; it must have width at least 178−3·43=49. For example, in any size-118 cap with maximum hyperplane width 47 or 48 there would be no 20-cut. No other hypothesis on the maximum width was used.

## Exact cover fallback for X

In the final xcov.cpp, on passing the endpoint test of DIFFERENCE.md the prefix is not immediately left OPEN. For a solution with **exactly this** X, the original banks both have at least 24 labels, so |R|, |S|≤12. Moreover b≤min(19,d+η−3) by the axis count. Test whether this board has a cover obeying both side bounds and this total. For unresolved edges with uncovered row r of maximum degree, a cover either selects row r or contains all its remaining neighboring columns. These alternatives cover all possibilities. Prune on a side or total overflow, or when disjoint remaining row-column edges found greedily cannot be covered in the remaining total. On coverage failure set the required number of **additional** X labels to one. Supersets may permit larger budgets; the exact-cover failure is not applied to supersets. On coverage success the program aborts with the selected labels and cover masks; no such case occurs.

The only call to this fallback is on Delta root 31, X=(40,52,94,106,109,54,162), where a matching gives 16 and at most twelve axes remain. A literal independent check, branching on columns, finds just the two covers of sizes (2,14),(0,16) within 16 deletions. Both violate the side bound. The saved input shows why this is not an empty endpoint artifact: twelve mutually compatible endpoints do exist with this X. With those endpoints added, the two unrestricted covers would leave zero and two raw C positions, respectively. These last C counts are diagnostics, not used to prune.

## Running the checks

Unpack into an empty directory. Python 3.9+ with assertions, g++ and C++17 suffice. From that directory:

    python3 -B -S verify.py
    python3 -B -S verify.py --full
    python3 -B -S verify.py --history

The first command checks the manifest, reconstructs both coordinate frames and the local secant tables, checks all receipt ranges, and reruns control.py. The second additionally builds both final programs and replays the six production pieces in series, comparing every byte. The last separately reproduces the **superseded** x.cpp diagnostic (intentional exit 2; not a proof run). Native verification uses roughly 45 CPU seconds on the development machine. Only standard output is part of the bytewise records.

Every native argument list is: chart (0 Delta, 1 Gamma), budget 19, split 6 for Y or 7 for X, first root inclusive, last bound exclusive, expansion cutoff 1000000000. Standard input is charts.txt. The first T line counts labels and table-generating triples before compatibility. ROOT has the local zero-based pair number, two actual V labels, and cumulative expanded prefixes. DEPTH records depth, visited prefixes, labels scanned and labels retained; X appends unrefuted terminal count. OLD counts calls to the exact endpoint test; COVERS counts fallback calls and their recursion nodes. SHARP prints d, matching size, crude axis bound and the X labels. COVER prints d, deletion budget, feasibility flag and X labels. The end line identifies the search, chart, range, and number of canonical compatible first pairs in the chart. A cutoff or unrefuted terminal is a failure, not a resolved case.

|file|program|chart|root interval|expanded|exit|
|---|---|---|---|---:|---:|
|y0.txt|y.cpp|Delta|[0,168)|870091|0|
|y1.txt|y.cpp|Gamma|[0,45)|566740|0|
|xc0.txt|xcov.cpp|Delta|[0,31)|3070321|0|
|xc31.txt|xcov.cpp|Delta|[31,32)|260007|0|
|xc32.txt|xcov.cpp|Delta|[32,123)|3047376|0|
|xc1.txt|xcov.cpp|Gamma|[0,26)|2208373|0|

The initial x0.txt is retained with its exact x.cpp source. It stopped on the non-refuted endpoint test at Delta root 31. Its printed ROOT 31 is **not** a completed root. Its 0–30 prefix was rerun with xcov.cpp; no row of this earlier diagnostic is needed to complete any range. Both SHARP records in root 0 have crude upper bound ten, need ten, and true maximum eight, independently checked with explicit seven-component coordinates in control.py. The size-19 difference-ray control at root 31 is not a solution to the original problem.
