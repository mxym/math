# Full physical exclusion of the fourteen-refund layer of ordinary 016

Zhang, Yongxian

At every rank and without restricting the palette, the contribution of any ordinary unoriented 016 axis to the nongenuine-125 path inventory is at most **12**. The result excludes four configurations *of the axis*; it does not exclude 016, 125 or 337.

## Exhaustion

1. In the [path refund calculation](../2026-12-27-125-exact-nonunit-triple), each 016 has two independent shores of eight (with the ordinary octagonal defect), eight exterior height-two stations (each hits two sites of each shore), eleven fully blind stations and 64 height-one stations. Pair the eight deficient pairs of one shore with the eight of the other. Every physical assignment obeys the opposite-shore codegree caps, the matching condition in each high word, and the published at-most-one refund per support point. The refund is even; the sixteen-refund layer is [excluded by the all-rank conflict forest](https://github.com/mxym/math/commit/5796f5beb8685ed86dc35e256db43448f71ba92d). For fourteen, supports.py redoes all 8! pairings, retains the 32 labelled assignments with refund fourteen, and collects them under all 16 automorphisms of the signed support allowing shore exchange. It builds four orbits of eight each and computes their order-two stabilizers on the eight high words. The order of those words is only a deterministic search optimization, not a restriction.
2. The [independent height-two theorem](../2026-12-20-independent-height-two) makes the eight high stations mutually nonadjacent. The archived [35-site core generator](../2026-12-20-rank-free-422) now enumerates how the eleven blind stations meet these eight: each high sees four blind sites; each blind site needs two more high neighbours than blind neighbours, all codegrees are at most two, and the lambda-one conditions within an occupied edge remain mandatory. It generates every possible blind graph consistent with the quotas, reducing by blind relabelling and the certified stabilizer. Joining the signed core, highs and blinds gives the entire necessary 35-site mother universe. We do **not** claim that every mother is realizable.
3. The [all-rank completion test](../2026-12-20-rank-free-62) applies unchanged. In the hypothetical graph the principal blocks of \(3I-A+J/9\) must be positive semidefinite, and pair demands record the missing degree and common-neighbour counts. Each available new site is a height-one: its core column picks one site per shore and, for \(h\) high neighbours, \(h+1\) blind neighbours. Candidate exterior columns obey degree, pair demands and positive semidefiniteness. For every selected still-unpaid demand the fallback branches over all possible next columns meeting it, with or without adjacency to already added exterior points as allowed. Short preliminary pruning never silently declares an unfinished search closed: it passes to the full search. Range, depth, divisibility or overflow-check failures abort the program. The checker periodically repeats the initial stage through the unoptimized independent routine, and compares the exact pivot block, possible columns and search outputs. No finite-field rank restriction is used.

|Orbit|High/blind incidence tables|After stabilizer|35-site boards|Rejected by pivot|Passed pivot and excluded on extension|
|---:|---:|---:|---:|---:|---:|
|0|3,390|1,699|131,711|74,071|57,640|
|1|18,141|9,100|503,928|166,913|337,015|
|2|18,141|9,100|503,928|224,183|279,745|
|3|11,106|5,570|410,034|183,374|226,660|

All 1,549,601 boards are excluded. Run **python3 -IB verify.py --jobs 2** using a C++17 compiler with signed 128-bit integers. No data file or network needed. The three vendored C++ sources are the earlier archived engines, not new assumptions; see the references above. The Python verifier reconstructs all four inputs, checks their digest, compiles anew in a temporary directory, verifies every 65,536-board checkpoint transcript by digest, and verifies each full aggregate. The optional --simple flag uses direct checked signed division in place of checked fast quotients.

## Global price

With the [earlier conventions and injective edge reflection](https://github.com/mxym/math/commit/5796f5beb8685ed86dc35e256db43448f71ba92d), \(D\) counts actual unoriented ordinary axes, \(A\) counts genuine 125 fields, \(A_2\) those with two positive edges, and \(E_{125}\) is the total of their positive edges over all genuine fields. Thus
\[
H_{\rm bad}\le12D,\qquad J_{\rm bad}=32D-H_{\rm bad}\ge20D.
\]
The actual isolated-positive-cap receipt gives
\[
2A_2\le j-2h
=J_{\rm raw}-2H_{\rm raw}-32D+3H_{\rm bad}
\le J_{\rm raw}-2H_{\rm raw}+4D .
\]
Since \(A_2\ge E_{125}-A\), the original inventory can use \(2E_{125}-2A+2H_{\rm raw}-J_{\rm raw}\le4D\) directly. For example \(H_{\rm raw}=16D,\ J_{\rm raw}=2A+16D\) would force \(E_{125}\le 2A-6D\). These are strict necessary constraints on one graph, not a claim that any such inventory point is realizable.
