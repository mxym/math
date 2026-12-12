# Four exact clean-graph shapes at the 64-grid endpoint

Assume that an SRG$(99,14,1,2)$ has **exactly** $\Gamma=64$ induced $3\times3$ rook graphs, called grids. Its existence is not assumed elsewhere as a result. A line is a triangle. At any point $x$ its seven lines are called axes. The clean graph on those seven axes joins two when they are together in a grid. No automorphism is assumed.

Write $ij$ for the unordered pair of axis labels $i,j$, and set $Q=\{02,03,04,12,13,14\}$. Count a point in $X$ if its **entire** clean graph, up to relabelling all seven axes, is one of these edge sets:

| Type | Whole edge set | Degrees (descending, descriptive only) |
|---|---|---|
| A | $Q\cup\{05,16\}$ | 4422211 |
| B | $Q\cup\{05,56\}$ | 4322221 |
| C | $Q\cup\{25,35,45\}$ | 3333330 |
| D | $Q\cup\{05,16,56\}$ | 4422222 |

In C the nontrivial component is $K_{3,3}$. Each point is counted once, regardless of the number of decompositions or labellings. The letter D in the table denotes the fourth type, **not** the diamond obstruction of the earlier proof.

* **Base conclusion.** The published two-family model alone forces $|X|\ge3$.
* **With one extra local input.** If a grid with exactly two private lines cannot have a marked corner, then $|X|\ge4$. A private line belongs to just one grid, and a mark means that the two axes at the corner have a common neighbour in that point's clean graph.

The extra input has its own [finite proof](sq-two.md), [source](sqtwo.cpp) and [author's terminal receipt](sq-two-run.txt), included here. At packaging time it is offered **for separate independent review**. The two integer multiplications below do not by themselves verify that finite proof. The base conclusion does not use it. Neither conclusion rules out the four shapes or resolves existence.

## 1. Common input and exact recognition

Use the [published 64-grid model](https://github.com/mxym/math/tree/b0aab90e4c405de4cf50f34201ca465a470cd9f8/research/conway-99/grid-bound-64) at commit b0aab90e4c405de4cf50f34201ca465a470cd9f8, file conway99-grid64-direct.tar.gz (SHA256 ca117749469a484fa61164bf920fcdfedadb0f04f37aa33c6e0feff383ee4d18). The pinned [pairs.py](pairs.py) is included unchanged. Use its point, grid, line, matrix and incidence variables and all its necessary constraints, including the zero row for its two forbidden subgraphs. First fix $\Gamma=64$ in the two-family inequality; then impose the grid count as an equality (undo the optional relaxation of this equality). No exclusion of $K_{2,3}$, of a forest with two disjoint extra edges or of an unmarked grid with two private lines enters this argument.

[target.py](target.py) constructs the orbit of each table entry by all $7!$ permutations and compares the full edge set of each point column for **equality**. There are respectively $420,840,70,420$ different labelled sets in the orbits, mutually disjoint. The ordered-degree convention of the base model leaves respectively $2,4,10,20$ matching point columns. These are sizes of column lists, not counts of points. Each original set and its reversed labelling are positive controls. In each original set replace $02,13$ by $01,23$ to obtain a negative control with every labelled degree unchanged. All four negatives are checked to be outside all four orbits.

## 2. The two multiplications

Let $z\ge0$ denote the column-count vector and $c$ the indicator of the recognised point columns, zero on all other columns. Write $f$ for the indicator of grid columns with exactly two private lines and a nonempty mark set. The base program constructs rows of type $Az=b$ or $Az\le b$. Keep all of them. The supplementary check also appends $f z\le0$, justified only by the extra input. In the contradiction for bound $u+1$ append $cz\le u$ as the final row.

The four-line theorem, listed in pairs.md §1, rules out $(3,1)$ and $(1,3)$ distributions of shared lines, see the [corollary](sq-two.md). In pairs.py lines 76–77, the sorted private-line counts $p,q$ are tested by `if not p and q<3:continue`, discarding both $(0,2)$ and $(2,0)$ even before marks are generated. Thus $f$ is supported only on the $(2,2)$ shared-line split, with private counts $(1,1)$; target.py checks this explicitly for every two-private column. The supplementary two-by-two agreement test is used only on this split.

Use the two rows of [multipliers](target-certificate.json), in order. The multipliers of upper bounds must be nonnegative; those of equality rows are unrestricted. With all rows included, write the combined coefficients as $y^\top A$ and combined right side as $y^\top b$. [Exact integer verification](target-run.txt) gives:

| Check | $u$ | Rows | Columns | Minimum combined column | Combined RHS | Multiplier of $cz\le u$ | Multiplier of $fz\le0$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base | 2 | 1091 | 27750 | 9999945 | −10000002 | 19028952947 | absent |
| Supplement | 3 | 1092 | 27750 | 9999951 | −9999994 | 475951904764 | 728008928575 |

Thus $0\le(y^\top A)z\le y^\top b<0$ under each contrary assumption. Explicitly, without imposing the final row, its positive multiplier $m$ implies
$$
 |X|=cz\ \ge\ u-\frac{y^\top b}{m}>u.
$$
This strictly exceeds 2 in the base case and 3 in the supplement. The integer rounding is on a count of points, not on a numerical optimizer result. The supplementary row has a positive multiplier in its certificate and is not silently assumed in the base case.

## 3. Reusable local reduction (not an exclusion)

It would suffice to exclude A, B and C even as subgraphs, since D contains A and B. In the following coordinates each extension imposes a transversal test. This observation and any subsequent local searches are **not** used by the integer certificates.

At $x$ label its neighbours $p(i,s)$, $0\le i<7$, $s=0,1$, by axis and sign. Outside this first layer there is exactly one child for every choice of two parents on different axes, by $\lambda=1,\mu=2$. Thus a pair $ij$ gives four children indexed by the two signs. When $ij$ is clean the four children form a square, with an edge for changing one sign. An outside point has exactly one neighbour in this grid: internal pairs already attain their common-neighbour quotas, and the $9(14-4)=90$ outgoing edges suffice for all 90 outsiders. Therefore the child sets of clean pairs sharing an axis are anticomplete, whereas those of disjoint clean pairs have a perfect matching.

Keep the six cells of $Q$ visible, indexed as $C_{hj}$ for axes $h,j+2$, $h=0,1$, $j=0,1,2$. An additional clean pair $ab$ requires its four children to project to a permutation of the four positions in **every** visible cell disjoint from $ab$. The same four children must be used in each such cell, with their actual parents. The following gives three local checks without extrapolating from any particular chart:

* A: the four children of $05$ must be transversal in all three cells with hub 1, and those of $16$ in all three cells with hub 0. The two new child sets have a perfect matching to each other.
* B: the same $05$ test, and the four children of $56$ must be transversal in all six cells. The two new child sets are anticomplete.
* C: for each $j=2,3,4$ the four children of $j5$ must be transversal in the four visible cells not involving $j$. The three new child sets are mutually anticomplete.

In D apply both A and B with the same axis labels; $16$ and $56$ are anticomplete as well. Passing any of these necessary checks is not sufficient. The local point promised here is not asserted to be any point supplied by a separate adjacency argument.

## 4. Replay and review boundaries

Use Python 3.10+ with assertions enabled in a clean directory. The integer checks require no solver. Optional target_find.py uses SciPy and rewrites the certificate; use it only on a scratch copy.

~~~sh
set -eu
sha256sum -c TARGET-SHA256SUMS
python3 -B -S target.py > target.out
diff -u target-run.txt target.out
~~~

For the extra local lemma check the separate hashes and run its own checker with GNU C++17, assertions enabled (see sq-two.md for the earlier geometric inputs referred to there):

~~~sh
set -eu
sha256sum -c SQ-TWO-SHA256SUMS
g++ -O3 -std=c++17 sqtwo.cpp -o sqtwo
./sqtwo 3 1 404 > sq-two.out 2> sq-two.log
diff -u sq-two-run.txt sq-two.out
~~~

The input mask here is **3**, not 0. It covers all 403 registered charts in the half-open range $[1,404)$. Of the 1,260,906 covers, 425,878 fail at the pivot and 835,028 at the simultaneous star. This separate input neither assumes nor concludes the absence of the zero-agreement case.

