# Ten cubic vertices at eighteen H-endpoints: a column obstruction

**Local theorem.** Take an even binary code of 44 words of length 21 and minimum distance at least ten. Suppose exactly four pairs have distance twenty. Delete their eight endpoints, leaving $Z$. Within $Z$ call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Assume:

* There are exactly 27 unordered contacts; there are eighteen H-endpoints. The other eighteen words $W$ consist of ten cubic and eight degree-two vertices, referring to the **arm graph**.
* The ordinary sign rows on $Z$ sum to zero. The mark degree sum on the H-endpoints is at least 78. The number $l$ of arms between the cubics and degree-two vertices is 12, 14 or 16.

Then these conditions are impossible. This is a conditional obstruction; the reduction of a more general code to these hypotheses is not part of this result.

## 1. The cubic subgraph

The following earlier local facts are used with the same four deleted pairs:

* 3a954af496f951c4baf427a87509aa84fb370d62 Sections 1–2 and its cited inputs: for a cubic $v$, the mark degree $p_v$ satisfies $p_v\le l_v$, the number of its neighbours of lower degree. This uses the no-full-marked result for at most 30 contacts. The H-pair cap is ten marks. An anchor consists of a pair with nine or ten marks together with all those marks. For a set $X$ exterior to such an anchor,
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X)\le4,\ 0
$$
respectively, with $q_v$ a contact degree and $c(X)$ the internal contact count. Indeed that proof gives $E-23,E-27$ respectively. It applies with $E=27$ and the actual four deleted pairs.
* A triangle has perimeter at most 42. This implies there are no arms at an H-endpoint and arm siblings have mutual distance ten. There are no arm cycles shorter than six. A square has both diagonals at distance ten and its sign rows sum to zero; each exterior row would then have total defect one to the square, since the sign product of two different rows is $1-4D$ for $D=(d-10)/2$. This requires at least 32 contacts, not 27. An arm pentagon would have exactly one agreement per column by parity and disjointness of incident agreement blocks, yielding 21 agreements instead of 25.

Write $T$ for the ten cubic vertices. The zero sum on $Z$ gives $0=10-4p_v-2q_v$ on $T$. Thus $(p_v,q_v)$ is $(0,5),(1,3)$ or $(2,1)$. Any set of at most five cubics each having at most one mark satisfies $F(X)\le4$:

* If no H-pair has ten marks, at least six have nine (otherwise the sum is less than 78). Each of these cubics occurs in at most one anchor, so some anchor omits the set.
* If a pair has ten marks, every cubic with at most one mark must be in its anchor, by the singleton test. Thus there is no zero-mark cubic, and every one-mark cubic uses its sole mark there. There is a one-mark cubic because $\sum_T p_v\le l\le16<20$. Hence no second ten-mark pair exists and at least one nine-mark pair exists by the sum at least 78. Its anchor omits the entire set.

In particular at most one cubic has zero marks: two would give $F\ge5$. No such vertex can have two neighbours in $T$ of **internal** degree at least two. Those neighbours have at most one mark each, and with the vertex the three have no contacts and $F\ge5$. Also any five cubics each with at most one mark have at least one contact.

On any simple three-edge arm path whose two internal vertices are cubic, the ends have distance ten. At least one internal vertex has a mark, so use it as the root in the three-step proof of 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4. To recall: translate it to zero, with three disjoint agreement five-blocks for its neighbours. The two further neighbours of the other internal vertex have supports its block plus two disjoint outside five-sets, each meeting the other two blocks at least twice each. A mark agreement seven-set at the root uses at most one per block and must meet each of those supports at least three times. The two outside sets therefore need at least four incidences with it. At most two can come from the other blocks and at most one from the residual area per set. Equality forces exactly two places in each other block for each outside set, giving the claimed distance ten to the corresponding neighbour. This proof does not assume that the two ends are cubic.

There is no cycle in $T$. If a cycle vertex had three cubic neighbours it would have zero marks, impossible with the two neighbours of internal degree at least two. Thus all cycle vertices have internal degree two and at most one mark. Each five consecutive vertices must have a contact, possible only at gap four by the three-step rule and the shorter gaps. Lengths six and seven are impossible by the other route. At length eight this forces four contacts, and at lengths nine and ten at least as many contacts as vertices. For length $r$ and $c$ internal contacts the squared norm of the cycle sum is at most $r(r-4)-8c$ by the sign products. This is negative for nine or ten. At eight it forces the sum zero. Each exterior row must then have total defect two to the cycle, impossible for a degree-two vertex with an arm to the cycle.

The forest on $T$ has $(l-10)/2=1,2,3$ components by its edge count. There are two disjoint cases:

1. It consists of paths, counting isolates as paths.
2. Exactly one vertex has internal degree three, necessarily the unique zero-mark cubic. At least two of its neighbours are leaves in this forest by the exclusion above. Its component consists of this vertex with two single leaves and one more path of positive length from it; all other components are paths.

## 2. Exhausting the arm graph

Programs gen.py and branch.py treat these respective cases. Take nondecreasing path lengths in vertices. In the second case the special component comes first, with the branching vertex numbered 2 and the two leaves 0,1. The other vertices continue as a path from 2. Permute ordinary paths of equal length and independently reverse them. Also allow exchange of the two special leaves, without requiring all automorphisms. Each permutation used is an actual automorphism of the specified forest.

Each cubic vertex $v$ has $3-\deg_T(v)$ remaining incidences. There are only $(16-l)/2\le2$ edges between degree-two vertices, so no separate cycle of such vertices. Pair the remaining incidences by chains with $m\ge1$ degree-two internal vertices each; these $m$ sum to eight. No chain can return to the same cubic vertex, since $m\le3$ and the girth is six. **Parallel chains are permitted** if the girth allows them. There is no connectivity restriction. Take the least vertex with remaining incidences and a later endpoint, using nondecreasing triples (endpoints, $m$). Test girth by adding the new length $m+1$ to the current shortest path between the endpoints; update all distances through the new chain, using 18 as infinity. Every forbidden short cycle is detected on insertion of its last chain. Skip a completed list only if obtained from one already used by the stated genuine permutations. The number of graphs is 3,196 and 1,606 respectively.

## 3. Exact column certificates

Translate the first row of $W$ to zero. Each of its 21 columns is a cut of the graph. Edges monochromatic in that column form a matching, since incident arms have disjoint agreement blocks. File cuts.cpp tries both bits on each further vertex, requiring at most one monochromatic edge to earlier vertices and neither endpoint already used by such an edge. This lists every allowed cut with the first bit zero.

Use a nonnegative integral multiplicity for every cut and an equation system $Mz=b$:
* total 21;
* each arm has five agreements;
* each other vertex pair has agreement count plus a nonnegative **integer** slack equal to eleven.

In flag 1 cases also use exact distances ten for two-step paths and for the three-step paths specified above. Among five consecutive cubics of internal degree two along a path, the gap-four pair must have distance twelve by Section 1. File geometry.py uses just the numerically consecutive occurrences of such paths, a safe subset. Require exactly nine agreements there. No slack is included for prescribed distances. Flag X means two such prescriptions conflict, checked directly. Flag 0 uses none of these extra facts.

Each certificate is a sequence of integer row prices $y$. Check $yM\ge0$ entry by entry on the surviving columns, including all surviving slack columns. If $yb<0$ the system is impossible. Otherwise each column with price larger than $yb$ must have multiplicity zero, by nonnegativity and **integrality**, and is removed. Check the next price on everything left. No numeric optimizer is used by the verifier. Prices are in compressed ASCII lists, one line per graph, with zero-based index:value pairs separated by spaces and successive prices separated by a vertical bar. The equation order is the total, the arms as generated, then other pairs $(i,j)$ in nested increasing order $i>j$.

Of 4,802 graphs, 166 give a direct conflict. Two certificates use multiple steps, at zero-based indices 2375 in the ordinary family (three steps) and 920 in the branched family (five steps). Each of the other 4,634 graphs has one strictly negative price. Thus no graph admits the required columns, proving the local theorem.

Run **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum, cmp and assertions enabled. It regenerates both graph families and all allowed cuts, checks the intermediate hashes and verifies the integer certificates with Python integers against CHECKLOG. Earlier local results are inputs, not rerun.

### Assembling the archive

Join `replay.zip.part00`, `replay.zip.part01` and `replay.zip.part02` in that order (for example, `cat replay.zip.part0{0,1,2} > replay.zip` in Bash). The assembled ZIP SHA-256 is `09085337a6114037ca9c9ac472f000d50b055baa48f16573686c2ee91f13e443`. Extract it into a fresh directory before running the replay.
