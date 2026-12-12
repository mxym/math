# No marked corner with two shared rows and two shared columns

Consider an induced $3\times3$ rook grid $G$ of a hypothetical SRG$(99,14,1,2)$. A line is a row or column. It is shared if it is in a further grid. Mark a corner if extra grids on its two lines can use the same perpendicular there.

**Lemma.** If at least two rows and at least two columns are shared, no corner of $G$ is marked. The corollary about the number of private lines also uses the four-line theorem below.

Indeed, if there were a mark, choose its two witnessing extensions, and one additional extension on a different row and one on a different column. In this two-by-two selection there would be at least one agreement. There cannot be just one by the [one-agreement test](square-one.md). By the [diagonal obstruction](diagonal.md) all agreements must lie on the same line. Thus there are exactly two, and we can place them in positions $00,01$ after relabeling or transposing. We now exclude only this pattern, mask 3.

**Corollary with the four-line theorem.** A marked grid has at least three private lines. For clarity, the two-row, two-column lemma by itself would not address a $(3,1)$ or $(1,3)$ distribution of shared lines. The [previous four-line theorem](chart4-0.md), used in pairs.md §1, rules out that distribution even without marks. Indeed when all three rows and at least one column are shared, select an extension on each row and one such column. The number of agreements on the chosen column is 3, 2, 1 or 0; the exclusions [full-column](full-column.md), [double-column](double-column.md), [single-column](single-column.md) and [chart4-0](chart4-0.md) apply respectively. Transpose for the opposite direction. Therefore a grid with at most two private lines must have a private line in each direction (else the opposite direction is all private). It has exactly two, one in each direction. The lemma then precludes marks. The earlier files are in [conway99-grid69-extra.tar.gz](https://github.com/mxym/math/blob/90c12b533fd07b10e99a6eed1fcd008b43d963d9/research/conway-99/grid-bound-66/conway99-grid69-extra.tar.gz), SHA256 5b463aebd10266612fde02ae9038c4960c6ee948b2f724cceb5d5d6a660d4c69. The one-agreement test used for two rows and two columns is square-one.md, not single-column.md.

## 1. Construction

Use the [same charts](diagonal.md#1-two-matchings-first), with one changed pattern. Denote the extensions on the first two rows and first two columns by $R_0,R_1,C_0,C_1$. At the two agreements identify the off-base pairs over matching positions. Layer labels can be made consistent: choose them arbitrarily in $R_0$, then align both $C_0$ and $C_1$ with $R_0$ independently. The 29 resulting sites have all within-grid edges fixed. All additional contacts between $R_0,R_1$ and separately $C_0,C_1$ are perfect matchings on their six off-base sites, written as permutations with index twice the transverse coordinate plus layer bit.

* In the row matching, a site over transverse position $j=0,1$ cannot match to the same position. It belongs to $C_j$, while its proposed mate already sees its base point in $C_j$. This gives the same 152 permutations as in the diagonal pattern.
* In the column matching the sites over row 0 are already matched layer to layer by $R_0$. This leaves $4!=24$ possibilities.

Take the least permutation pair under the eight relabelings: exchange columns 0 and 1 or not, flip the layer labels of $R_0,C_0,C_1$ together or not, and flip $R_1$ independently or not. These are exactly the operations from the diagonal construction preserving this mask. They are not graph automorphism assumptions. Insert both prescribed matchings once per edge, complete remaining contacts by the diagonal construction, and reject capacity violations.

## 2. Exterior and receipt

The 70 exterior points must each have exactly one base projection and one contact per extension. The [source](sqtwo.cpp) uses the same exterior trace and star tests as [the one-agreement computation](square-one.md#2-traces-and-search). In particular two-copy traces of size two are allowed, and a pair of exterior points cannot share three chart neighbours. Compared with that computation the capacity of the catalogue and of a trace's incidence list was increased without cutting off any search. The two extra arguments select a half-open interval on the one-based list of charts, here the entire list. An outside star would cause exit status 4 rather than a terminal line.

The [receipt](sq-two-run.txt) records mask 3, 510 representatives, 2,529 contact-search nodes, 403 charts, 346 supported charts, 143 charts with a complete trace cover, 1,260,906 covers, and as many outside tests. Of these, 425,878 fail at the pivot and 835,028 have no compatible star. The remaining counters give 5,006,178 row calls, maximum pivot-list length 46 and 19,611,124 cover-search nodes. No star survives.

Replay with GNU C++17 including unsigned 128-bit integers, assertions enabled:

~~~sh
set -eu
sha256sum -c SQ-TWO-SHA256SUMS
g++ -O3 -march=native -std=c++17 sqtwo.cpp -o sqtwo
./sqtwo 3 1 404 > sq-two.out 2> sq-two.log
diff -u sq-two-run.txt sq-two.out
~~~

This does not exclude the zero-agreement case or force three private lines on an unmarked grid.
