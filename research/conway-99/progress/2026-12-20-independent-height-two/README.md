# The eight height-two sites of every norm-16 field are independent

Zhang, Yongxian · 20 December 2026

**Theorem.** Let $P,N$ be disjoint independent sets of size eight inducing a 4-regular bipartite graph in an SRG$(99,14,1,2)$. The eight exterior sites $H$ with two neighbours on each shore have no edges among them. The eleven exterior sites $Z$ missing both shores induce a forest with exactly five edges.

This applies to every integral $-4$-eigenvector of squared norm 16. It is independent of rank and symmetry. It leaves open whether any such vectors exist. The calculation extends [the $4+2+2$ edge exclusion](../../unpublished-neighbor-sieve/shared-norm-18/n16-422-no-edge.md) to the other possible decks. The comparison was §7.3 of [Ralph Beckmann's project, version 1.0.1](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/rank36.pdf). We generate the graphs directly and test them without the modular rank condition.

## 1. Marking a possible edge

Use the [height and forest lemma](../../unpublished-neighbor-sieve/n16-zero-star-forest.md). An edge $ab$ in $H$ would be unique. In this case $Z$ has six edges and at most four pairs of incident edges, with every component a tree on at most four vertices. The deficiency multigraph on either shore has multiplicities $2-c$, where $c$ counts common neighbours on the opposite shore. Each edge represents the two contacts of one site of $H$ there. The [classification](../../unpublished-neighbor-sieve/shared-norm-18/n16-five-shore-cores.md) and the exclusions of [four double edges](../2026-12-20-rank-free-conflict-forest/README.md) and [$4+2+2$](../2026-12-20-rank-free-422/README.md) leave the component lists $6+2,4+4,8$.

[generate.py](generate.py) fixes the positive deficiency cycles in order. It constructs all eight columns of the crossing adjacency by splitting each class of equal column prefixes according to the next row. It enforces row and column weight four, the prescribed row intersections and the column pair bounds. After row permutations preserving the deficiency and column sorting there is one model for each list.

Match the eight positive deficiency edges to the negative ones in all orders. Write $W_i$ for the four shore contacts of $i\in H$. Repeated words and any two sharing more than two entries are impossible. For a signed site $p$ in $W_i$, at most one of its neighbours belongs to $W_i$. A pair of opposite signs can occur in at most two words, or one if adjacent. Reduce by actual sign-preserving permutations. We allow octagons in the graph of two-entry overlaps and [exclude shorter cycles](../2026-12-20-rank-free-conflict-forest/README.md).

By the [edge theorem](../../unpublished-neighbor-sieve/shared-norm-18/norm16-edge-and-cube.md), $W_a,W_b$ are disjoint. For the six other $g$ write $s_g=|W_g\cap W_a|$, $t_g=|W_g\cap W_b|$. The sums $s_g+t_g$ are $2,2,1,1,1,1$ and the two words attaining two are disjoint. Check that $2-[p\in W_a]-[p\in W_b]-|N(p)\cap W_a|$ is nonnegative for every signed $p$, and likewise swapping endpoints. This is the remaining common-neighbour count of $a,p$.

The next step uses only pairwise word intersection sizes. Try both endpoint orders, sort the six other words by $(s_g,t_g)$ and try all ties. Group by the least pairwise intersection tuple and keep each physical placement in that order. This grouping never identifies the underlying signed sites.

## 2. From the marked edge to 35 sites

The edge theorem partitions $Z$ into an isolated common neighbour, two blocks of four adjacent to just $a$ or just $b$ among the endpoints, and two sites missing both. Row $g$ has $2-s_g,2-t_g,s_g+t_g$ ones in the last three blocks. Enumerate the binary columns up to permutations inside each block. Each missed site sees the two heavy rows and at least one light row, since the two missed sites have degrees in $Z$ summing to four and each degree is at most three. In general $d_Z=d_H-2$ on $Z$.

Apply the degree limits, common-neighbour bounds and the four-wedge bound. For every incidence table choose the later neighbours of each successive $Z$ site in all ways at the remaining degrees. Check the forest and order bounds, all pair bounds and reattach every physical placement. The counts include multiplicities, so there is no need for an isomorphism test on the final graphs.

| Deck | Signed representatives | Marked placements | Intersection tuples | Tuples with tables | Tables | With physical placements | Graphs |
|---|---:|---:|---:|---:|---:|---:|---:|
| $6+2$ | 118 | 102 | 25 | 10 | 75 | 325 | 17,649 |
| $4+4$ | 77 | 136 | 10 | 7 | 97 | 1,750 | 78,470 |
| $8$ | 243 | 293 | 70 | 40 | 513 | 3,206 | 166,869 |

## 3. Testing the remaining 64 sites

Use the [35-site extension proof and code](../2026-12-20-rank-free-480/README.md). The extra edge in $H$ is included in the adjacency matrix. The height-one identity used in that test follows from $A^2 1_P$ and still gives exactly one neighbour of each sign, $h$ contacts in $H$ and $h+1$ in $Z$, $0\le h\le5$. All masks are distinct because they contain at least three original sites. All common-neighbour and positive-semidefinite tests use the supplied adjacency, including $ab$. An exhausted list of choices for any unmet pair suffices for a contradiction.

| Deck | Graphs passing initial Gram test | Initial masks | Recursive calls | Maximum order | Survivors |
|---|---:|---:|---:|---:|---:|
| $6+2$ | 9,295 | 10,120,004 | 10,524 | 43 | 0 |
| $4+4$ | 33,867 | 31,177,686 | 37,658 | 41 | 0 |
| $8$ | 61,532 | 51,274,239 | 66,841 | 42 | 0 |

This exhausts the single-edge case. The forest lemma now gives the asserted five edges on $Z$.

Run `python3 -B verify.py` with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers. The replay checks [counts.txt](counts.txt) with separate SHA-256 digests for the input and output of each successive block of at most 4,096 graphs, indexed by deck and cumulative size. Each total gives the deck, graph count, count passing the initial test, initial masks, recursive calls and maximum order. The optional `--input DIR` checks existing `62.in`, `62.out` and corresponding files for `44` and `8` without running the search.
