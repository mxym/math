# Nine active tips support at most ten ordinary lines

Zhang, Yongxian

At station rank 38 in any putative SRG(99,14,1,2), suppose the union of the tips used by ordinary 016 lines through a fixed vertex has size nine. Then **there are at most ten such lines**, and at ten there must be exactly three complete mate pairs among the nine tips, exactly 23 full pairs and exactly 31 collisions. The argument is palette-free. It bounds an abstract tip system and makes no claim that such a system is realizable in a graph.

## A necessary packing

By the [ordinary star theorem](../2026-12-28-rank38-ordinary-016-cap142/), each line supplies a block of four pairwise nonmate tips. No triple occurs in two blocks. Of the six pairs of each block one is private, used in no other block; the other five are full. A full pair can be used more than once, but a pair private in one block cannot be full in any other. Thus it suffices for an upper bound to **retain every block with at least one unshared pair**, without naming its private pair. There are j=3 or 4 complete mate pairs on the nine tips, since the full link has seven mate pairs.

Let m count blocks. If b different pairs occur, exactly s=b−m must be full, even when there are multiple choices for a private pair. A repeated pair of multiplicity n contributes binom(n,2) to P; n≤3 because each use needs two distinct further tips and a triple cannot recur. Hence P is the number of repeated pairs plus twice the number used a third time.

## Complete labelled count

Label the mates (0,1), (2,3), ... up to j pairs and take the rest as singleton tips. There are 66 or 48 possible blocks. Mark a first block. Under permutations of the mate groups, swaps in those groups and permutations of the singleton tips, two choices of first block are equivalent exactly when they use the same number of tips belonging to complete pairs. For each class the checker fixes one representative and multiplies by the class size. It then enumerates the other blocks in strictly decreasing index order, dropping any candidate intersecting a chosen block in at least three tips. Whenever a pair is used twice it ceases to be available as a private pair. Reject a branch if any included block has lost all six possibilities. These rejections are permanent. No constraint is imposed on the order of the marked block relative to the other blocks.

The sum with marked first block is divided by m. This counts labelled families of blocks, not choices of the private pairs and not graph isomorphism classes. The program does not require the union to be all nine during the search, and goes up to size eleven. A larger family would give a size-eleven subfamily still satisfying these necessary conditions.

| j | m | s | families | minimum P |
|---:|---:|---:|---:|---:|
| 3 | 9 | 21 | 1200 | 27 |
| 3 | 9 | 22 | 26784 | 24 |
| 3 | 9 | 23 | 55728 | 22 |
| 3 | 9 | 24 | 38736 | 21 |
| 3 | 10 | 23 | 144 | 31 |
| 4 | 9 | 23 | 96 | 22 |

These are all nonempty rows for m≥9. In the row at m=10 the maximum P is also 31. Run `python3 -IB verify.py` (Python 3.10+ standard library). A second calculation without a marked block, using increasing numeric bit masks and discarding a branch if more than 33−m pairs must be full, yielded the identical labelled count for every (j,m,s,P).

