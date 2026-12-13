# No marked width-44 member of an intact twenty-cut pencil at size 118

Author: Zhang, Yongxian.

For a 118-point cap in PG(6,3), **any hyperplane of width 44 containing a nine-point solid meets every projective four-space in at most 19 cap points**. No ambient maximum-width condition is needed. We do not exclude all marked 44s, all twenty-cuts or 118-point caps.

See GEOMETRY.md for the input theorems, the reduction to one marked and one large member on the same physical chart, and the search proof.

## Reproduce

Use Linux x86-64 with POPCNT, GNU C++17 and CPython with assertions. From the extracted directory:

    python3 -B -S verify.py
    python3 -B -S verify.py --full

Short mode checks hashes, receipt digests, all output rows and subcounts, all four single-shore witnesses as actual 95-point caps, and a separate seven-coordinate check of both the 17,496 required-row relations and all 117,855 pairs of candidate vertices on row zero. The full command also regenerates the complete marked input, all physical maps, and the 4,374 representative searches and four subsequent joint searches. For the maps and regenerated input without the final search use --maps. For a full replay reusing an available marked input instead of generating it again, use --banks PATH_TO_BOTH_LOG; the exact SHA-256 is checked in either case.

The original full search on the representatives used a single process, about 99 CPU seconds. The original local input took about 42 CPU seconds and the chart reduction about 6.5 seconds. Full stdout of both.cpp and orb20.cpp is reproducible; this packet includes the resulting input to check.cpp in bank.gz and the full search record joint.log. To retain the map list use (in a writable directory):

    g++ -O3 -std=c++17 -mpopcnt both.cpp -o both
    ./both 0 101 0 > both.log
    g++ -std=c++17 -O3 -mpopcnt orb20.cpp -o orb20
    (gzip -dc bank.gz | head -n 2; cat both.log) | ./orb20 > maps.log
    sha256sum maps.log

The digest of maps.log is 02c7b5267d16966a2bfd1c0a6115e2ff999031ef0b203124308574cbbdb79089. To run rows [lo,hi), retaining all input rows on stdin, use for example:

    g++ -std=c++17 -O3 -mpopcnt check.cpp -o trial
    gzip -dc bank.gz | ./trial 0 1

## Receipts and controls

Each CASE line records representative id, chart, p, mode (0 sum or 1 joint), number of search nodes, number of precise include/exclude calls at unlocked sets, and status (0 excluded or 2 local threshold reached), followed by node counts then precise-call counts for r₀=0,...,8. A SUM entry gives row id, bit mask of deletions, bit mask of guaranteed retentions, and the C labels (indices in lexicographic F₃⁵). The tested single set works for precisely those deletions, retaining even the undecided rows. It is **not** a joint witness. A joint status 2 would be recorded as OPEN with the same metadata and candidate labels numbered 0–242 for C and 243–485 for Z; the program would exit nonzero, even if that open set only satisfied the relaxation.

* 4,374 first passes: 202,844,862 nodes, 2,921,646 precise tests. Four local positives, rows 0,120,185,956.
* Four complete joint passes: 618,664 nodes, 1,635 precise tests, none open.
* End record: END 0 4374 4, exit 0.

For example on row zero, retain all 36 labels and take C = 87,13,153,144,141,138,126,117,111,59,58,32,31,23,22. This is the first 95-point control. The full 118-point target would require 23 additional labels; the joint pass covers this and all other deletion sets at once.
