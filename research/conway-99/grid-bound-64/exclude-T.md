# A forbidden spanning tree in the clean graph

Assume an SRG$(99,14,1,2)$ exists. At no point does its clean graph contain the tree
$$
 T=\{01,02,03,14,16,25\}.
$$
This is a subgraph exclusion, not just an induced-subgraph exclusion.

## 1. Necessary tables

Use the [signed-cell chart and trace construction](diamond-edge.md#1-exact-chart-test). The [same small-chart generator](tpre.cpp) now runs in three modes, with ordered lists of cells
$$
 Q_1=(01,02,34,56),\qquad
 Q_2=(01,02,03,14,25),\qquad Q_3=(01,12,23,45).
$$
The disjoint-cell matchings in each table are in lexicographic order of **pairs** of indices in that list, each permutation ranked lexicographically. The tables have one byte per assignment indexed in base 24. The root, all fourteen neighbours and the listed cells form 31 or 35 chart sites. Each trace has two signed parents and at most four additional sites. Indeed, each possible missing pair touches at least one specified edge of $Q_2$, and for the other two lists there are just four cells.

A preliminary chart is retained if any cover occurs **or** its cover search hits the node cutoff, as in [the diamond case](diamond-edge.md#2-small-necessary-subchart). This is a necessary test, not an exhaustive exclusion. Apply all naming operations to each retained chart when filling the raw table.

| Mode | Matchings | Naming operations | Canonical | Supported | Retained | Raw marked |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 2,048 | 5,012 | 87 | 87 | 64,256 |
| 2 | 5 | 256 | 68,560 | 11,736 | 10,919 | 1,165,728 |
| 3 | 4 | 512 | 1,714 | 332 | 327 | 51,872 |

## 2. Main chart

Run the [main checker](text16.cpp) in mode 16 with cell list
$$
 (14,16,03,25,01,02).
$$
The eight disjoint-cell matchings are now ordered by second index then first. Use the lexicographic representative check on the 256 renamings, together with the [subchart filters](diamond-edge.md#2-small-necessary-subchart). In particular these filters reverse a matching as needed and account for the sign-bit exchange at a reversed axis pair. At depth 5 the checker uses one table of kind 1, at depth 6 two of kind 3, and at depths 7 and 8 one each of kinds 2 and 3. Only the first test per distinct set of matching coordinates within a kind is used.

This leaves 3,056,261 canonical charts, each with 39 sites and 60 exterior points. The catalogue of 7,248 traces again has at most six entries per trace: every two axes not joined in $T$ together touch at least two of the six specified edges. Use all singleton, pair and closed-neighbourhood restrictions, hiding a selected trace and every trace sharing three or more chart sites with it. The final search has **no node cutoff**.

## 3. Exhaustion

The [terminal receipt](exclude-T-run.txt) gives the three preliminary runs and binary table digests followed by the two final intervals. The intervals $[1,5001)$ and $[5001,3056262)$ are one-based, disjoint and exhaustive. They give a total of 308,909 initially supported charts and 2,667,158,708 cover-search nodes. Neither interval has any trace cover, so there is no dependence on the outside-star routines in this computation. This excludes the tree. The interval counts, respectively, are 1,031 and 307,878 supported, 1,009,086 and 2,666,149,622 cover-search nodes, and zero in each of the seven intervening counters in each interval.

In each final line the prefix counts (matching trials, canonical charts, charts) are computed before the interval guard and therefore repeat. Read the remaining entries as supported charts, charts with covers, covers, outside calls, pivot failures, star failures, row calls, maximum pivot list size and cover-search nodes. The same format applies to the first line of each preliminary run, where a cover need not be unique and an unfinished chart is never used as an exclusion. Its second line gives retained charts, marked raw entries and table size.

Extract alongside the diamond test. With assertions enabled, GNU C++17 including unsigned 128-bit integers:

~~~sh
set -eu
sha256sum -c D45-SHA256SUMS
sha256sum -c EXCLUDE-T-SHA256SUMS
g++ -std=c++17 -O3 -march=native tpre.cpp -o tpre
g++ -std=c++17 -O3 -march=native text16.cpp -o text16
{
  for i in 1 2 3; do ./tpre "$i"; done
  sha256sum star1.bits star2.bits star3.bits
  ./text16 16 1 5001
  ./text16 16 5001 3056262
} > exclude-T.out 2> exclude-T.log
diff -u exclude-T-run.txt exclude-T.out
~~~
