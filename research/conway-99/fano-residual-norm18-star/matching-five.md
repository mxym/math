# A second restriction on the common low contacts at residual norm 18

**Conditional theorem.** Suppose the two distinguished Fano pairs have exactly two edges between them and these edges are disjoint. The two exceptional sites of $B$ have at most one common neighbor in $Z_1$.

Use the notation, initial signature enumeration, and covering of $C\cup D$ in [the common-endpoint calculation](README.md). There $K=P\cup N\cup Z_1\cup B\cup W$ has 28 members, $C=H\cup B$, and $D=Z_1\cup W$. The remaining 71 vertices split into $T,O,Z_2$ of sizes $18,41,12$. The hypothesis here uses the other orbit of the distinguished pairs, represented by $P_2=N_2=\{1,2\}$. A common neighbor in $Z_1$ is a low site belonging to both exceptional triples.

## The case and its reduction

The low contacts of the two members of $B$ together cover all three low sites. Their intersection has size at most two by the common-neighbor bound. For a contradiction suppose it has size two. Their low counts are then 2 and 3. They have no other common neighbors and cannot be adjacent. The generator has 37 such signatures, numbered 108 through 144.

The same search on $K$ applies, with one change to the description of the low incidences. A low site $z$ has $|N(z)\cap W|=|N(z)\cap B|-1$. Each of the two shared low sites must therefore meet one $W$, and the other low site meets none. The two choices from $W$ may coincide. Enumerate them in nondecreasing order since these low sites have interchangeable names. The implementation in [search.cpp](search.cpp) includes this loop. All $Q$ counts and low-contact costs use the chosen incidences.

The first step produces projected covers. Every remaining vertex $u$ has a row $M_u=N(u)\cap(C\cup D)$. A $T$ row has one fewer $D$ contact than $C$ contacts. An $O$ or $Z_2$ row has two more. Each pair in $C\cup D$ occurs in precisely the prescribed number $Q_{ij}$ of rows. The previous search could stop at this point for its own case. Here the extra steps below are necessary.

## Completing the signed labels

Call the ten signed sites outside $H$ low labels. Every $T$ or $O$ row has exactly one label from each signed shore. A high label already occurs in $M_u$, leaving only the missing low labels to choose. Every $Z_2$ row is unsigned.

For each row with a nonempty $C$ part use the type selected by the projected cover. Add the singleton $T$ rows counted there. Each remaining required pair of $D$ creates one further row with empty $C$ part. Such a row is $O$, with one low label on each shore, or possibly $Z_2$ when both contacts are in $W$. These are all cases. The program checks the count of 71 rows. The allowed signed pairs for each row are exactly those passing the individual label tests used by the projected cover.

For $c\in C$ take either signed shore and a subset $S$ of its low labels. At least $\sum_{i\in S} Q_{ci}$ rows through $c$ must allow a label from $S$, because one row can supply at most one of these labels. The total number of rows requiring such a label on the shore must equal the sum over the whole shore of low labels. This is the preliminary Hall test.

Use a finite domain for each row, with one value for each allowed signed pair and a separate unsigned value. Impose these exact counts.

* For every low label $i$ and every $j\in C\cup D$, exactly $Q_{ij}$ rows through $j$ take label $i$. For opposite low labels $i,j$, exactly $Q_{ij}$ rows take that pair. Zero counts were already excluded by the individual row tests.
* Each low label occurs on two $T$ rows.
* Each $w\in W$ occurs in exactly $3-\ell_w$ unsigned rows, as these give its remaining $Z$ contacts.

If two projected rows already share two sites, they cannot share an additional low label. If they share one site, they cannot take an identical pair of low labels. Among repeated rows with the same options and type, order the choices nondecreasingly. Permutations here only exchange names of the 71 new sites. In particular, this ordering does not assume a graph automorphism.

For each exact count the program counts how many rows must contribute and how many still can. A target outside that interval fails. Equality at one endpoint fixes all optional contributions for that count. Enforce the intersection and ordering restrictions too. When these operations stop changing the domains, split a remaining domain into a contributing and a noncontributing part for one count, or branch on each of its allowed values. All possibilities are retained.

## The last local check

A surviving assignment gives the full $K$-contact vector $m_u$ of each vertex outside $K$, including its low signed labels. Put $X=A[K]$. For each such $u$, the neighbors of $u$ outside $K$ form a set $J_u$ satisfying

$$\sum_{j\in J_u}m_j=2\mathbf1-(I+X)m_u.$$

This is the mixed block of $A^2+A=12I+2J$. An eligible neighbor $j$ differs from $u$ and has at most one contact in common with $u$ in $K$. The prescribed counts in $J_u$ are

| Type of $u$ | Members of $T$ | Members of $Z_2$ |
|---|---:|---:|
| $T$ | 4 | $3-\ell_u$ |
| $O$ | 2 | $3-\ell_u$ |
| $Z_2$ | 4 | 0 |

The remaining count for $O$ makes the total $14-|N(u)\cap K|$. To test the displayed identity, choose a positive outstanding coordinate with the fewest eligible rows hitting it. Branch on a row hitting that coordinate, decrease all its counts, and discard rows hitting exhausted coordinates or belonging to exhausted types. When the chosen coordinate needs two rows, the branch first taking a row can ignore all earlier candidates for the same coordinate. Any solution using one of those would already have been covered by its earlier branch. Every row has a nonempty contact set, so there are no additional empty rows to choose when the coordinates are exhausted.

The test is independent for each $u$. Failure at just one vertex excludes the assignment. No simultaneous choice of the sets $J_u$ was required.

## Replay and counts

Run in this directory with Python 3.10 or later and GCC or Clang supporting 128-bit integers.

~~~sh
python3 signatures.py
c++ -std=c++17 -O3 extension.cpp -o extension
./extension
./extension --reverse
~~~

The optional argument pair following `--range` specifies inclusive first and last signature numbers. The default is 108 through 144.

| Stage | Count |
|---|---:|
| Signatures | 37 |
| Charts on $K$ | 2,127,278 |
| Projected covers | 19,027,564 |
| Passing the Hall checks | 14,034,870 |
| Reaching the label search | 6,460,127 |
| Complete assignments of labels | 8 |
| Passing all local tests | 0 |

All eight complete assignments occur at signature 114. In a separate check of those assignments, even the first exterior row in each forward assignment had no choice of neighbors satisfying the mixed equation, the degree and the pair bound. This check omitted the type counts. The per-signature counts are in the [forward replay](matching-five.txt) and the [reversed replay](matching-five-reverse.txt). The program counts enumeration branches, without claiming that all of them are nonisomorphic. The final zero rules out this case. The existence of a general residual norm-18 field remains undecided by this test.
