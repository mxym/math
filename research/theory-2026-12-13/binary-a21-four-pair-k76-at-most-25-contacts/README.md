# The two marked branches test and the energy-76 bound of 25 contacts

**Application.** Suppose 44 even binary words of length 21 and minimum distance at least ten have exactly four unordered pairs at distance twenty. Let $K=\sum_{i<j}P_{ij}^2$, where $U^\top U=44I+2P$ for their sign matrix with an added positive constant column. Suppose **$K=76$**. On deleting the eight paired endpoints, the remaining 36 rows $Z$ have at most **25 unordered pairs at distance twelve**. This does not exclude this energy, or size 44.

For distinct words call $D=(d-10)/2$ the defect. Contacts, marks, arms and H-pairs have defects one, two, three and four. On $Z$ write $q_v,p_v$ for the contact and mark degrees, and $E$ for the number of contact edges. The triangle defect bound is six. Thus H-endpoints do not meet arms; the eight deleted endpoints have only defects zero or one outside their own pair. A K-row is an arm degree-two vertex; $T$ is the set of cubic vertices. For a cubic vertex $v$, let $l_v$ be the number of arm neighbours of lower degree.

**Local lemma.** With exactly four deleted pairs as above, even without the energy or contact bound, the following configuration is impossible in $Z$:

* A K-row $o$ with **exactly four marks**, whose two arm neighbours $A,B$ are cubic.
* One child, say $A$, has $p_A=l_A=1$ with its other two arm neighbours cubic (type I).
* The other child has type I or has $p_B=l_B=2$ with its other two arm neighbours one cubic and one K-row (type II).

Only this configuration is tested. A degree-one neighbour is not interchangeable with a K-row in type II.

## 1. Why the last profile forces the local lemma's configuration

Use the result at 12a08fab6d27a80bb5115769cb6e668f47673b3c, $E\le26$, and **Energy 76 and exactly 26 contacts: a single remaining arm profile**, commit 4278f08eb78f421a7d2e6c605e4fb4837583ea97. If $E=26$, there are 14 H-endpoints, 14 cubic vertices and eight K-rows. All K-rows have two cubic neighbours, $\sum_T l_v=16$, $p_v\le l_v$ on $T$, and
$$
 \bigg(\sum_Hp_v,\ \sum_Tp_v,\ \sum_{\text{K-rows}}p_v\bigg)
 \in\{(62,16,32),(63,15,32),(63,16,31)\}.
$$
Also $a=\frac12\sum_Z v$ for the ordinary sign rows has squared norm two. The identity for the product with $a$ is
$$
 v\cdot a=\begin{cases}
 10-4p_v-2q_v&v\in T,\\
 16-4p_v-2q_v&v\text{ a K-row}.
 \end{cases}
$$
Since $a$ is integral, two actual columns have $a_i=\pm1$ and the rest vanish. Use the signs **relative to $a_i$ in those two columns**, without changing any words. Each product is $-2,0$ or $2$. Thus all K-rows have at most four marks and at most one has fewer than four.

Write $c_j$ for the number in $T$ with $j$ marks ($0\le j\le3$). First, $c_0\le3$. Any two unmarked cubic vertices must be in contact: each has $q_v\ge4$, and if noncontact the two would give $F\ge4$ in Section 2 of the preceding paper. Its hypothesis holds since $\sum_H p_v-4\cdot14\ge6$. Such vertices are not arm neighbours and cannot share an arm neighbour, by the triangle bound. Since the total slack $\sum_T(l_v-p_v)\le1$, their disjoint closed neighbourhoods in the induced cubic arm graph have at least $4c_0-1$ vertices altogether, giving the claim.

Next $c_3\le2$, and $c_3=0$ if all eight K-rows have four marks. Indeed at a three-mark cubic vertex both relative signs are negative. All three of its arm neighbours are K-rows because $l_v=3$. A four-mark K-row has product $-2q_v\le0$ and hence at least one negative relative sign. At any fixed vertex the agreement five-sets of the arm neighbours are disjoint (two such neighbours must have distance ten). Thus at most two four-mark K-rows can neighbour a three-mark cubic vertex, using distinct positions of the two active columns. Each such cubic vertex needs an incidence with the exceptional K-row, if it exists, and the latter has only two incidences.

Put $x=\sum_Tp_v$. The number of one-mark cubic vertices is $c_1=28-x-2c_0+c_3$. A one-mark vertex with $l_v=1$ is type I and has exactly one incident K-row.

* If $x=15$, all K-rows have four marks. There are at least seven one-mark vertices, at most one with positive slack. So at least six type I incidences are available. At most three can have the opposite child at the same K-row equal to the unique positive-slack vertex. Every other opposite child satisfies $p_v=l_v\ge1$ and is not three-marked.
* If $x=16$, all cubic vertices have zero slack, and there are at least $6+c_3$ type I incidences. At most two are at the exceptional K-row. Among the others at most $2c_3$ have a three-mark opposite child, by the active column argument. Since $6+c_3>2+2c_3$, at least one required root remains.

In either case the local lemma applies.

## 2. Geometry of the local lemma

Arm siblings have mutual distance ten. There are no triangles of arms. A four-cycle would have both diagonals at distance ten, and the four sign rows would sum to zero by their squared norm. Every exterior row would then have total defect one to the four, so no cubic vertex belongs to a square. An arm pentagon would have just one agreement per column: the number is odd and consecutive edges cannot both agree. This gives 21 rather than 25 agreements. These observations suffice for the tree neighbourhoods below.

### 2.1. Eleven starting rows

Use the TT4 charts from 3101c24304c60ec369cbfba553f5e816e3ec5ddc Section 2.2, regenerated from gen.py and reduce.cpp. Translate $o$ to zero and put the disjoint five-blocks of agreement with $A,B$ first and second. The anchors are $o,A,B$, their two further neighbours apiece (the four grandchildren), and the four marks of $o$. Each mark agrees with zero on a seven-set meeting each five-block in at most one place; the seven-sets meet one another in at most two. Each grandchild on a side has support its side's block plus five slots outside it meeting the opposite block in at least two and the resulting support must meet each seven-set in at least three. Siblings have disjoint outside parts; require all cross distances at least ten.

The generator takes new seven-sets by counts within identical incidence cells, taking initial slots in each, and sorts column patterns in each block and the residual part over mark orders. The reducer's identifications use actual column multisets after exchanging branches with their descendants, exchanging siblings and permuting marks. The two types have not been prescribed when taking this quotient; **both** choices of side in the mixed test and both choices of which grandchild is cubic on that side are tried. There are 421,150 original lists and 18,986 charts.

Any further row of $Z$ has weight ten or twelve because $o$ has exhausted its arms and marks and has no H-mate. Its distance to either child is ten, twelve or fourteen since their arms are exhausted. Require distances ten through sixteen to the grandchildren (all have arms), and ten through eighteen to the four marks. This is the **outside pool**, independent of the branch type.

### 2.2. Five additional rows on a side

Locally translate the child $C$ of a given side to zero. Its three disjoint five-blocks correspond to $o$ and its two other neighbours $u,v$. Call further arm neighbours of $u,v$ descendants. A descendant via $u$ has support the $u$-block plus a five-set outside it meeting the other two blocks in at least two each. Indeed it has distance ten to $C$ and sixteen to $u$; the intersection lower bounds are minimum distances to the two siblings. Its distances to the two siblings are $6+2b$, where $b$ is the corresponding intersection, hence ten or twelve.

Each mark of $C$ has an agreement seven-set $M$ meeting each of the three blocks in at most one. Suppose $u$ is cubic. Its two descendants' supports must each meet $M$ in at least three positions. Their disjoint outside five-sets must therefore supply at least four incidences in total with $M$. At most two are available in the other blocks, and each outside five-set has at most one residual slot. Equality forces each to meet each other block in exactly two slots, and each support meets $M$ in exactly three. Consequently:

* $M$ uses one slot in each of the three blocks. The mark has distance ten from $o,u,v$.
* Both descendants through a cubic neighbour have distance ten from the other two siblings and every mark of $C$.
* If there are two marks, each uses four of the six residual positions, so their seven-sets meet in exactly two and the marks have distance ten.

All these extra rows are genuinely outside the eleven. A mark has distance ten to $o$, hence cannot be an original mark or child. It cannot be a grandchild on its own side by definition, or one on the opposite side: in the blocks about the opposite child, $C$ is a descendant through $o$, so its distance to either other neighbour of the opposite child is ten or twelve. A descendant through $u$ or $v$ has distance ten or twelve to $o$, cannot coincide with a grandchild on the opposite side by the pentagon exclusion, and cannot coincide with a sibling or parent on its own side by the arm incidences and triangle bound.

In proof4.cpp, side builds the five rows on a type I side: two sibling pairs through $u,v$, and one mark. All five have weight ten in the original normalization. The descendant pairs have distance ten within each, and all cross distances must be at least ten. In mixed, the type II side consists of two descendants through the cubic neighbour, one through the K-row, and two marks. For the one through the K-row allow both weights ten and twelve, distance ten or twelve to the other neighbour, and require only minimum distance to the two marks and the two other descendants. Further tests such as excluding distance twenty within a branch can be dropped: this only enlarges the search.

## 3. Joining the two sides, and the four removed pairs

The two lists of five rows may **overlap** across the sides. For each row of a list on the larger side, cache a bit set of the lists on the smaller side such that every cross comparison is either equality or a distance from ten through eighteen. Intersect the five sets. This tests exactly the stated comparisons; no disjointness of the two lists is assumed. The counts below are search records, not numbers of inequivalent configurations. In the mixed case each oriented choice of side is counted separately.

| Modes | Both lists nonempty | Raw products | Passing comparisons |
|---|---:|---:|---:|
| I and I | 13,079 | 36,325,198,045 | 726,495 |
| I and II | 10,990 | 1,620,524,191 | 36,020 |

On reaching a compatible pair of lists, require four actual pairs at distance twenty. Such a pair consists of a word and its complement with one position retained. At least one endpoint has weight ten, since the two weights are ten or twelve and their sum is at most 22. Enumerate weight-ten endpoints fitting the anchors. For each anchor at distance twelve, the retained position must be a disagreement; at distance ten either choice gives ten or twelve to the mate. Keep one ordering when both ends have weight ten. These pairs are first built against the eleven anchors of the chart, then fitted against both added lists. Testing that both endpoints have distance at least ten to a word suffices by the triangle bound. Enumerate every four distinct pairs with all six interpair comparisons passing. The retained positions need not be distinct.

For every such choice, remove duplicates from the union of the added lists. If the union has size $b$, there must be **$25-b$** further rows of $Z$, taken from the outside pool of Section 2.1, at distances ten through eighteen to this union and ten or twelve to each deleted endpoint. This is a necessary test only. No contact budget, distribution of the two active signs, or total column sum is imposed in this part. The signs in Section 1 prove existence of a root; they are **not** assigned to partial lists here.

There are 6,800 passing quartet records from 407 charts. Of them, 36 need sixteen further rows and 6,764 need seventeen. The largest available pool is fifteen. In fact each individual deficit is at least two; no clique search on the last pool is needed. This proves the local lemma and the application.

## 4. Positive controls and replay

The compressed quartets.txt.xz records every positive quartet test. Each line after decompression gives the **one-based** chart, mode (0 for I/I, 1 for mixed), the two blocks of five masks as joined (the smaller list is indexed first), eight masks grouped into four removed pairs, required and available counts, and all available masks. The eleven initial masks are the specified row of reps4.txt after regeneration. Bit zero is the low bit.

For example line 806 uses chart 5853, mode 0. Its eleven anchors are

    0 2097120 2096159 43327 267871 54258 75756 2065374 1864637 1724283 486135

and the two additional blocks are

    1986755 1267352 1780105 1755316 607639
    2033189 1780105 1986755 957201 1346281

The repeated masks 1780105 and 1986755 count just once each. The actual four distance-twenty pairs are

    1846930 1298797
    1696337 925102
    1399558 701689
    874616 1226631

These nineteen ordinary rows require seventeen further ordinary rows. Even before imposing mutual distances among the missing rows, only these fifteen remain:

    163156 212306 244298 451914 451924 452138 504362 637126 844902 845130 975402 1129571 1369190 1369418 1467732

Use **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum and cmp in a fresh directory. This regenerates all charts and the full search, compares the aggregate output and every quartet record, and runs an additional literal check. **sh replay.sh last** instead regenerates the charts and runs only the latter check on the fixed records. In literal.cpp, independently enumerate all weight-ten and weight-twelve masks for each chart with a record, filter by direct distances to all anchors, then rebuild each pool and check all actual partial distances and the full list of remaining masks. This independent check of the terminal step does not replace the proof of coverage of the upstream branch lists.
