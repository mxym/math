# Independent double-lex replay of the empty-native-octad exclusion

Zhang, Yongxian

This check starts from the necessary balanced small-mark conditions proved in [No empty native octad](../2026-12-31-no-empty-native-octad/). It neither imports the four surviving parallel-mask systems nor assumes they are complete. It uses a different front end and explicitly builds neighborhoods of named physical vertices at the far end. Both replays concern rank 38 and arbitrary marker palettes.

For k=7,8,9 there are u=22−2k oriented unmatched marks. Write these as the rows of a u-by-8 binary matrix, with row weights four and column weights u/2. The rows may be permuted independently of the eight labels for enumeration. In each orbit an orientation matrix lexicographically maximal in row-major order has rows in decreasing lexicographic order, and its columns are also in decreasing lexicographic order: interchanging two wrongly ordered columns strictly improves its first differing entry in row-major order. The program builds successive columns in that order. Among tied row prefixes the new column must be a block of ones followed by a block of zeros. Rows that cannot attain final weight four are discarded. Taking the smaller four-mask of each row and its complement gives u distinct partitions. To retain only one representative of the resulting partition families, map each of their partitions in turn to index zero using all 1,152 possible label permutations for that partition. Keep the least of all resulting whole-family integers. Hence the reduction is by the entire eight-label permutation group, not a postulate about graph automorphisms.

For every such unsigned unmatched family, append each k-set of unused partitions P satisfying the two degree conditions 3a+2b≤12 on P and 2a+b≤8 on U. Build choices in increasing order; as soon as a previously selected vertex has filled its allowed number of odd neighbors in P, delete only its remaining odd neighbors from the prospective P pool. At a leaf E,D count partitions separating two labels in U,P respectively. The genuine two-site multiplicity is L=E/2+D−5. The two-coordinate Gram bounds in the main proof are equivalently 26−k≤2E+3D≤24. Require 0≤L≤3 and no more than k−7 missing label pairs.

Now give the 36 physical two-sites individual names, even when they carry identical marks. For each side omitted by a matched (resp. unmatched) four-site, list *every* subset of these vertices whose marks are contained in that side and cover each omitted label exactly three (resp. four) times. Both omitted sides of P are mandatory; for U the program tries every simultaneously balanced choice of omitted sides, including its global complement. Choices of neighborhood subsets at two different four-sites cannot share three physical vertices. We remove a choice only if some other four-site has no compatible choice; to resolve remaining ambiguity the search branches on every member of the smallest non-singleton choice list. This is an exhaustive necessary test of physical neighborhoods, not a check only of graph labels.

| k | Double-lex matrices with distinct partitions | Distinct unsigned encodings before relabeling | Full-group unmatched families | Pair tests | Both matched-side neighborhoods | Full balanced assignments | Compatible assignments |
|--:|--:|--:|--:|--:|--:|--:|--:|
|7|2104|1996|26|10|10|0|0|
|8|57|57|4|5|2|4|0|
|9|3|3|1|18|2|4|0|

Run `c++ -O3 -std=c++17 check.cpp -o check && ./check` with GCC or Clang. An optional argument 7, 8 or 9 selects that k. All checks use integers and the complete summary is checked against constants after enumeration.
