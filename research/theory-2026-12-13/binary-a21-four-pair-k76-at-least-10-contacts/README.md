# Inactive coordinates at nine contacts

**Theorem.** Suppose 44 even binary words of length 21 and minimum distance at least ten have exactly four unordered distance-20 pairs. For the sign matrix $U$ with an extra constant positive column, write $U^\top U=44I+2P$ and assume column energy $K=\sum_{i<j}P_{ij}^2=76$. Delete the eight paired endpoints to obtain $Z$. Then there are **at least ten unordered pairs at distance twelve in $Z$**.

Use the at-least-nine theorem at cc1e11be565f7820e0edc713f081c16d85e51cfe (archive SHA-256 228e29fd59fbefd04e4b1ed62c56f670129f3e8795293d000e355d445677cd2c) and its stated dependencies. It remains to exclude $E=9$ contacts; $q=2E=18$. The result does not exclude energy 76 or the full 44 words.

## 1. Updating the inputs

Use Sections 1, 2 and 4 of that proof for the notation and necessary tests, replacing $E=8$ by $E=9$ throughout. Here are the budget checks.

* Use Four92 Section 2.1 at its endpoint $q=18$. For a cubic vertex with no leaf neighbour, a mark still requires all three neighbours lower, and is unique. The low tests of 79704e48c0362e6cb909b9407c01e3787bf8878d Section 2.2 apply through $E=15$. The k52 exclusion requiring $E\le7$ is **not** used.
* For the Four84 Section 2.2 TT4 test, at $z'$ root contacts outside the eleven anchors with $c'$ contacts internal to them, $n=25-z'$ and $Q=9-z'-c'$ give $n-Q\ge5+c'$ and $2n-Q\ge28+c'$ since $z'\le9$. The earlier truncation and restoration argument is unchanged. The cap of eight marks per H-pair holds through $E=22$ at this energy by 035e99a.
* A three-mark cubic with exactly one leaf neighbour has the same nine anchors as before: zero root, one leaf and two degree-two children, three marks, two grandchildren. We regenerate the 84 admissible ordered pairs and literal row/column maps to the three representatives of multiplicities 12, 48, 24. Among 27 exterior words we now need **18** words free of contacts to the anchors and one another (discard at most one exterior endpoint per contact). The previous 19-word test is **not** enough. Both clique solvers are rerun at 18. There are no hits among the three pools of sizes 925, 945 and 896. The positive controls at ten are checked against the anchors.
* All the charge, joint norm, star and projection inequalities of Section 2 therefore still apply, and no earlier arithmetic survivors are used. With $H$ the distance-18 endpoints and $W=Z\setminus H$, let $h=|H|$, $i,j,k,t,f$ be counts of arm degrees zero through four on $W$, and $b=3i+2j+k-f$. The energy of the half-sum is $e=92-h-3b-18$, the mark sum $44+3b+3h$. In screen.py take $r$ contacts inside $H$, $c$ across, and $v$ inside $W$, so with $y$ the contact degree sum on $H$ we have $c=y-2r$ and $v=9-y+r$. Keep **each** $v$ through the rank test.

## 2. Equality in the update bound

Let $M=I+\operatorname{Adj}$ over $\mathbf F_2$ on **arms alone** in $W$, and $\nu=\dim\ker M$. From the previous proof Section 3 we need
$$
 \nu\ \ge\ D_0=14-E-v+\min(2,\lceil r/3\rceil).
$$
This counting bound is independent of the particular value of $E=r+c+v$. To recall it: the Gram matrix of the binary labels is identity plus adjacency of arms and contacts and has rank at most 22. Delete the H-endpoints incident with crossing contacts (at most $c$). If the retained H-block has a two-vertex component, its nullity is at most $r$ and the principal Gram rank cap drops to 20 by a nonzero label difference in the radical. Otherwise that nullity is at most $\lfloor2r/3\rfloor$. The rank contributed by $W$ is at least $|W|-\nu-2v$, giving the formula in either case.

Call a coordinate of $M$ inactive if all vectors in $\ker M$ vanish there. If $\nu=D_0$ then **all $v$ contacts inside $W$ are disjoint and use only inactive coordinates**. Indeed the preceding estimate must have equality in the possible rank loss of $2v$. If contacts share an endpoint the update matrix has fewer than $2v$ nonzero rows and cannot lower rank by that much. If a contact uses an active coordinate $i$, add that edge $ij$ first. For a vector $x\in\ker M$ with $x_i=1$, every vector $y$ in the new kernel satisfies $y_j+x_jy_i=0$, by multiplying the updated matrix by $x^\top$ and $y$. The new kernel thus has image of dimension at most one on $i,j$; the old kernel has image of dimension at least one, and their subspaces vanishing at both positions coincide. This edge costs no rank and the remaining edges cost at most $2(v-1)$, impossible.

## 3. Applying the test

The new screen gives 368 arithmetic assignments, 39 distinct shortened rows before retaining the extra coordinate $v$, and 15 groups $(j,k,t,l,z)$. Here $l$ counts lower neighbours at cubic rows with multiplicity, and $z$ counts K-leaf arms. In every case $i=f=0$ and there are no leaf-leaf arms. Use the separate group minima for (i) the number of five-mark K-rows without a leaf neighbour, and (ii) $D_0$, as in the previous proof. This only weakens the graph test.

The same chain enumeration includes all pairings of cubic and leaf incidences (loops, parallel edges, bridges and disconnected cases allowed), subdivides each edge, and partitions all remaining degree-two vertices among cycles. The direct arm totals and the minimum number of suitable K-rows give 258 assignments; 229 have girth at least six. The ordinary nullity test leaves six. All have $\nu=4$ equal to the relevant group minimum of $D_0$. For each, graphs.py returns to **all** original arithmetic assignments in its group with $D_0\le\nu$; it verifies in every case $v=3$. The compatible-profile column counts these assignments before any further restrictions. Thus one needs at least six inactive coordinates.

For each coordinate, test whether adjoining its standard unit row to $M$ leaves the binary rank unchanged: this holds exactly on the inactive coordinates, by orthogonality to $\ker M$. Label the two cubic vertices 0, 1, then the inner vertices in edge order from smaller to larger endpoint, then the separate cycle. Except in the second row the three multiedges are 01,01,01; in that row they are 00,01,11.

| Group $(j,k,t,l,z)$ | Inner counts | Separate cycle | Compatible profiles | Inactive coordinates |
|---|---|---:|---:|---|
|0,14,2,6,0|2,2,4|6|7|6,9|
|0,16,2,4,0|5,0,5|6|12|0,1,4,9|
|0,16,2,4,0|0,5,5|6|12|none|
|0,16,2,6,0|2,2,3|9|21|7|
|0,16,2,6,0|2,2,6|6|21|7,10|
|0,16,2,6,0|2,3,5|6|21|5|

For example, the fourth row has a theta graph with paths 0–2–3–1, 0–4–5–1 and 0–6–7–8–1, then a cycle on 9 through 17. An explicit binary kernel basis, read from position zero on the left, is
~~~
001111000000000000
111010101000000000
000000000110110110
000000000011011011
~~~
All four membership tests and all sixteen distinct sums are checked. The only inactive coordinate is 7. This example cannot be rejected by assuming a separate six-cycle. In fact **every** row of the table has fewer than six inactive coordinates. This excludes $E=9$.

## Replay

Run **sh replay.sh** with Python 3.10+, GNU C++20, cmp and sha256sum. Separate commands are **sh replay.sh local** for the actual size-18 searches, chart generation, maps and controls, and **sh replay.sh short** for the complete arithmetic and rank stages. Assertions must remain enabled.
