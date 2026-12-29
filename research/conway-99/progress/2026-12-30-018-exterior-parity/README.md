# Binary reconstruction on the exterior of an actual 018

Zhang, Yongxian

Fix a genuine 018 field f in a (99,14,1,2) graph of any rank, with support S of size 18. Let M be the 81-by-18 matrix whose entry at x outside S and i inside S is 1 if x and i are joined. Over the binary field,
~~~
rank M = 17;   ker M = {0, 1_S}.
~~~
More strongly, every nonempty proper subset T of S has at least **six exterior sites with an odd number of neighbors in T**, and at least eight except for nine specified complementary partitions of one of the 26 support cores. The nine are necessary exceptions to the stronger claim; the weaker six is proved uniformly. No 018 core or graph is asserted to be realizable.

Thus any 76 of the 81 exterior parity observations determine every marked subset of S up to complementation. With all eighty-one observations, up to two incorrect entries are also correctable. A fixed size different from 9 distinguishes a subset from its complement. The global (I+A) columns indexed by S are independent: at the exterior M is unchanged, while on S each row sum of I+A on S is 5. This is about the 81 exterior stations of a fixed ordinary 018 support, not the [different 77 exterior blocks of a Hoffman 22](../2026-12-30-hoffman-018-shore-syndrome/README.md).

**Why complementary partitions suffice.** Both shores of f are independent nine-sets, and each support station sees four across. Each outside station sees an equal number h on either shore, 0≤h≤3 ([all-rank support theorem](../2026-12-25-all-rank-018-slot-and-support/README.md)). Thus each exterior degree into S is even; T and its complement have the same parity vector. Every column has ten ones, so the exterior odd weight is even. The pinned [26-core enumeration](../2026-12-30-018-five-two-four-shore/README.md) quotients only separate shore relabelings; arbitrary subsets still range over both shores.

**First, a disjoint site count.** At distinct i,j of S let c_ij=2−[i~j]−|N_S(i)∩N_S(j)| be the number of their common neighbors outside S. Color the two parts T,S−T differently. For i in S let b_i be the positive part of ten minus the sum of c_ij over all other j of its color. At least b_i exterior neighbors meet i and no other station of its color. Each of these has odd T-degree when i has the color T, and has odd T-degree also when i has the other color, by the complement identity. For two selected i,j of like color these singleton incidences cannot coincide. For opposite colors a coincident charge sees **only i,j in S**. Hence i,j must be on different f-shores and c_ij>0. On candidates with b_i>0 put an edge between exactly these possible conflicts. Any independent selection gives a valid lower bound, the sum of its b_i. The verifier checks first each color separately, then enumerates the subset chosen on the first physical shore and takes all compatible vertices of the other shore. It uses all 26·(2^17−1)=3,407,846 nontrivial complementary partitions, retaining all with independent weight at most six. A weight of seven already gives eight by parity.

**Remaining integer prices.** For each retained partition form all possible physical exterior neighborhood masks: h sites on each shore, each pair requiring positive c_ij, and for each interior vertex i the number of its known adjacent marked neighbors is at most 2−[i in mask]. There are 81 exterior masks with multiplicity, ten incidences per site, and exactly c_ij incidences per pair. At most one exterior site has h=3 by the [all-rank height-three theorem](https://github.com/mxym/math/commit/459eba379d8986fe7e0fccf90afba0e0f6a32641). Associate cost 1 to a mask with odd T-intersection and zero otherwise. Each stored integer row price has nonpositive multiplier for the upper height-three bound, arbitrary signs for equalities, and price at most d times mask cost on every column, for a positive integer d. The right-hand-side value strictly exceeds 6d on 3,224 partitions and strictly exceeds 4d on the other nine. Evenness completes the bound.

The nine partitions are on zero-based core 24, with representatives encoded in the first 17 bits of the pinned core labeling:
~~~
50905 53973 60305 76722 81250 92467 108963 117425 123539
~~~
Low nine bits give row-shore membership; high nine bits give column-shore membership. The numbers refer to labels on the core and can be transported by any actual relabeling; they do not count nine separate actual graphs. The theorem does not identify an adjusted lower distance of exactly six or eight.

**Reproduction.** Run `python3 -IBu verify.py` (standard-library Python and C++17). It checks the pinned core hash, enumerates every partition and replays the 3,233 exceptional price rows on 935,654 columns. The exponent and dimension here refer only to this fixed graph support.
