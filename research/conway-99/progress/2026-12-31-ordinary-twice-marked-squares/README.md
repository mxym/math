# Repeated marked edges on actual ordinary squares

Zhang, Yongxian

Work at rank 38 with genuine 018 present and genuine 020,024,026,226 absent. Do not remove true 121 or nonunit raw 026. An edge is marked when a genuine 121 field has its positive edge there. Then **at least 39 distinct induced physical squares** each have at least two marked edges and are alternating squares on an actual ordinary 016. On these squares there are **at least 59 distinct unordered pairs of marked physical edges**. Among all such pairs there is a matching of size at least six on the set of physical edges (not necessarily vertex-disjoint in the original graph).

For each unoriented ordinary line f let k be the number of its marked edges, B the number of its alternating squares with at least two marks, and P the sum on its twenty squares of binom(number of marks,2). Actual local inequalities are
~~~
20(k-9) <= 23B,     4(k-9) <= 3P.
~~~
If k>=10, in fact at least two different squares on that line have at least two marks. No independence or uniform spread of the markings is assumed.

**Complete local enumeration.** The ordinary core is the unique signed 8+8 board with row masks 53,77,83,106,154,166,169,212, as in [the square ledger](../2026-12-31-ordinary-shared-square-tariff/README.md). Every square is the unique K2,2 given by a pair of rows with two common columns. Mark arbitrary subsets of the four edges at each row (sixteen choices) for all eight rows. To maximize ck-dB or ck-dP, add the chosen row's edge rewards and subtract the nonnegative pair penalties for each previously chosen row. The sum of independent remaining row maxima, accounting only for earlier fixed rows, is a valid upper bound as every interaction among future rows is a nonnegative penalty. Two complete searches return exactly 180,36. A separately coded 32-edge recursion maximizes k under the requirement that no two chosen edges meet the same square, optionally exempting any one of the twenty squares; in each of the 21 cases the exact answer is nine.

**Removing the line labels.** By [the original-221 eight-partner prices](../2026-12-31-ordinary-eight-square-prices/README.md) we have sum(k-9)=M-9D>=88. Therefore sum B >=ceil(1760/23)=77 and sum P>=ceil(352/3)=118. A physical square belongs to at most two ordinary lines by [its clean 226 inverse](../2026-12-31-ordinary-squares90/README.md). Any pair of marked graph edges on a square determines that square: for adjacent edges their two other endpoints are a nonedge with precisely two common neighbors; for disjoint edges the only ambiguity would require all four cross-edges, i.e. a K4, forbidden by lambda=1. This proves the counts of 39 physical squares and 59 different physical edge pairs. A square with three or four marks can supply several of the latter pairs, so 59 is not a count of squares.

Take any maximal matching of such pairs; delete its endpoint edges from all marked lists. No conflicting pair remains, so each ordinary line retains at most nine marked edges. Each removed physical edge is used by at most eight ordinary lines, by [the through-edge bound](../2026-12-31-ordinary-through-edge-angle-graph/README.md) and its underlying edge capacity. Thus 16 times the matching size is at least M-9D>=88. A given line or square can appear in more than one matched pair.

Run `python3 -IB verify.py` with a C++17 compiler; there are neither numerical optimizers nor external catalogue inputs.
