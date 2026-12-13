# Short path phases at nine-mark pairs and a rigid ten-row list

Suppose an even binary code of size 44, length 21 and minimum distance at least ten has exactly four unordered pairs at distance twenty. Delete their eight endpoints, giving 36 rows $Z$. Within $Z$ write contacts, marks, arms and H-pairs for distances twelve, fourteen, sixteen and eighteen. Their degrees are $q_v,p_v,\delta_v,\eta_v$. Other degrees and paths always refer to arms. Let $W$ be the rows not in an H-pair. Put $a=\frac12\sum_Z v$ in ordinary sign coordinates and $e=\|a\|^2$. At a cubic (arm degree three) vertex let $l_v$ count its lower-degree neighbours, and let $l$ be the sum over cubics. A K-row means a vertex of degree two; an H9 means an H-pair with nine marks in total.

**Three obstructions.** Assume throughout that $E$, the number of unordered contacts, is at most 26. None of the following conditions is possible:

1. $W$ consists of four cubics and six K-rows.
2. $W$ consists of ten cubics and eight K-rows, $l\ge12$, $e\le2$, and there are at least five H9.
3. $W$ consists of eleven cubics, six K-rows and one leaf; $l=13$, $e=2$, the cubic mark sum is 13 and the remaining seven rows of $W$ have mark sum 26.

These are conditional statements. No hypothesis on the column energy of the complete code is made. They do not exclude $E=26$ in general.

## 1. Inputs

Use these local facts from 939862e5c53201c2af02dfa12acd396255e9106e, Section 1 and its predecessors:

* $d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v$, $|d_v|\le e$. The arm graph has girth at least six. Incident arm agreement blocks are disjoint five-sets, so arm siblings have mutual distance ten.
* $p_v\le l_v$ at every cubic. In particular this uses the no-marked-full-cubic result through 30 contacts, not an energy-specific profile. On any simple three-edge arm path with both internal vertices cubic and at least one of them marked, the ends have distance ten, by 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4, recalled at c15ad0e0423cbc825b46ec855f38c623105a3240 Section 1.
* Each H9 together with its marks forms an anchor. Every set $X$ exterior to such an anchor satisfies
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X)\le E-23\le3
$$
where $c(X)$ counts its internal contacts. This is the deletion result of 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2, using the same four removed pairs.

## 2. Four cubics and six K-rows

Write $S=\sum_W v$. With twelve arms, $\|S\|^2\le10\cdot30-24\cdot12=12$ before subtracting eight per contact and sixteen per mark. Thus no marks and at most one contact occur in $W$. One would force a single entry of magnitude two and all other entries zero. Yet every row not on that contact has $v\cdot S=30-12\delta_v=\pm6$. Therefore there is no contact either.

Use the reconstruction in 6491d00 Section 2.2 (archive 0cf146341fe9a1dc0c275e92a09a06d4db690614de10a95ff256a02db78e9943), not its old contact bound or mark totals. Here $S$ has three entries of magnitude two. The products $\pm6$ imply that the cubics agree on these three places and all K-rows are opposite. Thus neither type of vertex has two neighbours of its own type. Suppressing K-rows gives four cubic vertices joined by paths of lengths one through three. No loop fits. Two parallel paths would both have length three and use both available K-K edges (each of the four cubics has at least two K-neighbours). A third such path is impossible, as is any other parallel pair. The two remaining cubic vertices could not obtain all their neighbours. The compression is therefore $K_4$, and summing the girths of its four triangles gives equality 24. Opposite edges have equal lengths, hence the possibilities are $l=8,12$, as in that reconstruction.

File h26.py normalizes the first row to zero. It generates all other columns, balanced since $S=0$ there, respecting disjointness of incident arm agreements. At $l=8$ the squared norm of the sum of the four cubic rows is $4\cdot24-24\cdot2=48$, exhausted by the three special slots, so the other columns are balanced on these four rows too. Exact elimination makes the $l=8$ system inconsistent and $l=12$ unique. The ten actual rows are in H26.

Each H-pair has a signed triple on its three agreement positions, equal to the half-sum of its two rows. A row of $W$ with $m$ mismatches on this triple has distances summing to $18+2m$, so $m=0$ is impossible, $m=2$ costs a contact. For the reconstructed rows, direct enumeration finds $m=3$ on at most two rows per allowed triple. There are 102 triples achieving two, on 37 supports; each costs at least one contact. Every other allowed triple costs at least three.

For two triples $g,g'$ the cross defects $(d-10)/2$ between the H-pairs sum to $1-g\cdot g'$. Even intersection of supports forces a contact. Equal supports force two: some row among the other 32 has no contact to either pair as $E\le26$, so has odd mismatch number to both. Signs on the support differ evenly, not in zero positions by the defect sum. Each endpoint of the second pair therefore has two mismatches to the first triple, each costing a contact.

With $d$ of the thirteen triples from the 37 supports above, $d\ge7$ and the pair budget among those $d$ supports is at most
$$
 26-d-3(13-d).
$$
As in 035e99a Section 3.2 (with a different budget), choose a multiset, even allowing repetitions, adding two on equality, one on other even intersections. In current increasing cost order, branch on the first selected support and retain that suffix including the selected one. Re-sort by updated costs, stopping if the minimum times the remaining count is too high. All seven budgets fail. This proves obstruction 1.

## 3. Three- and four-vertex tests for obstruction 2

Under the hypotheses of obstruction 2 any subset of cubics with total mark degree at most four is omitted by some H9 anchor, so satisfies $F\le3$. A zero-mark cubic has $q_v\ge4$. Two such vertices must be in contact, in particular not adjacent. Thus on **every** three-edge arm path with its two internal vertices cubic the ends have distance ten by Section 1.

Call a cubic low if $l_v\le1$. Three low vertices in order on an arm path have no internal contacts. Their row sum is a sign row by disjointness of incident agreements. Consequently
$$
 \sum_{\rm three} d_v\le \|a\|_1\le e\le2,\qquad
 \sum_{\rm three}(q_v-2)\ge8-2\sum_{\rm three}p_v .
$$
As the left side of the second inequality is at most three, **all three have exactly one mark**.

Consider now a path or cycle of low vertices of length at least six in **vertices**. Write $z_v=q_v-2$; all have one mark, so $0\le z_v\le2$. Every three consecutive values sum to at least two, and every four to at most three: the latter uses the three-edge rule and $F\le3$. Each value is at most one, since it has three consecutive others on at least one side; these sum to at least two. Thus $e=2$, since $e=0$ would force every value to be one. Both nonzero entries of $a$ are units and $z_v$ counts the positions in which $v$ disagrees with their signs, by $d_v=2-2z_v$. Among any four such vertices with value one, at least one actual contact must occur.

A six-cycle is impossible: at least four values are one and every pair is at arm distance at most three along the cycle. On an eight-cycle the sum of values is at least six and at most six by the three- and four-term inequalities. Every four consecutive values sum to three, so the zeros are opposite. The only possible contacts within the cycle are on antipodal pairs of cycle vertices. All three antipodal pairs of ones must be contacts, as otherwise one can select four ones with no contact. If $C$ is the sum of the cycle rows then
$$
 C\cdot a=4,\qquad \|C\|^2\le8\cdot28-24\cdot8-8\cdot3=8 .
$$
Thus $C=2a$. Each exterior row $v$ with an arm to the cycle has $v\cdot C\le8-12=-4$, with equality forced. It disagrees at both unit positions and has only one arm to the cycle. Every cycle vertex has exactly one K-neighbour ($l_v=1$); hence these eight K-neighbours are distinct and exhaust the K-rows. Any K-K edge agrees at both unit slots, so the two cycle neighbours must agree with $a$ at both slots. There are only two zeros; at most one K-K edge is possible, also using disjointness of agreements. These are the eight-cycle tests, not a prohibition of all eight-cycles.

## 4. Complete graph generation

Let $X=(16-l)/2$, the number of K-K edges, so $0\le X\le2$. There is no component entirely of K-rows. Suppress each chain of $m$ K-rows between cubic vertices to an edge, recording $m$, with $m=0$ permitted. Then $\sum m=8$ and $\sum (m-1)_+=X$. No loop fits as path lengths are at most four. Parallel edges require the two $m$'s to sum to at least four by girth; they consume at least two units of $X$, so there can be at most one double edge. Three parallel edges would need at least three units. Every component has at least ten vertices before compression. If there is a cubic-cubic edge, expand to distance two on both sides, obtaining at least $2+4+4$ vertices by minimum degree and girth. Otherwise there are at least four cubics since triple edges are impossible, and at least one K-row per compressed edge. Therefore there is only one component.

File core.py calls cubic.py for simple connected compressed graphs, enumerating in breadth-first discovery order, trying old later neighbours of residual capacity and then consecutively numbered new neighbours. For a double edge start with 0 and 1 joined twice, each requiring one remaining incident edge. Likewise grow all other edges, keeping just one copy in the underlying simple list until the lengths are assigned. The routine bfs records actual relabellings, in this case requiring preservation of $\{0,1\}$. Only actual automorphisms are used to skip length assignments. Choose a multiset of $X$ edges for the extra units $(m-1)_+$, assigning $m=1+$ the multiplicity there; complete to total eight with $m=1$ on a subset of the other edges. Of the two parallel edges the first may have smaller or equal length; the double cycle must have length at least six. Every simple cycle with three to five edges is checked using the shorter parallel representative where applicable. Longer cycles are safe and bridges are allowed.

The routine permitted rejects if two cubics with $l_v=0$ have graph distance at most three: such vertices must be unmarked, and even at distance three both internal vertices are cubic. Counts for $X=0,1,2$ are respectively 121, 1,455, 4,673 rejected and **1,367, 5,412, 5,242 retained**.

## 5. Integral cuts, paths and the final two columns

Use the integer separation method of 939862e5… Sections 6–7. Cubics are numbered 0 to 9 and K-rows 10 to 17. File cuts.cpp lists all columns with bit zero on vertex zero in which the agreeing arms form a matching. For a pair $j$ let $b_j=5$ on arms, eleven otherwise. Its agreement count must equal $b_j$ on arms, two-step pairs and pairs at the ends of three-edge paths with cubic interiors. Otherwise the count is at most $b_j$.

In int.cpp a price vector on pairs is unrestricted for the equality rows, nonnegative elsewhere. Require positive dot product with every cut's vector of $21[\,\text{agreement}\,]-b_j$. Summing over the 21 actual columns would give a nonpositive sum. The final checks recompute the strict inequalities with 64-bit dot products. In the search a sweep has at most 1,000 columns, so price entries remain bounded by $550000+16000$ within a sweep; 153 terms of magnitude at most $16\cdot566000$ fit signed 32-bit. Averaging sums at most 32 bounded vectors and is checked for the 550,000 bound before use. Of 12,021 graphs 11,528 are rejected, leaving 493.

In verify.py use the nonnegative integer system with the total row 21, then arm pairs in input order, then other pairs $(i,j)$ in increasing nested order $i>j$. Add twice an integer slack to each nonfixed agreement count. For a price $y$ check $yM\ge0$ on every remaining column of this system, including slacks. If $yb<0$ this is impossible; otherwise remove only those columns with price greater than $yb$ since they cannot occur with positive integer multiplicity. File prices.xz (compressed text, zero-based index:value prices, steps separated by vertical bars) handles 473 graphs. Of the other twenty graphs the program finds eleven forbidden triples containing a zero-mark cubic, two forbidden six-cycles and three eight-cycles violating Section 3.

On each of the remaining four graphs take the interior low segment of the specified maximal path in the cubic subgraph. File path.py takes the path starting at the first endpoint with $l_v=2$ and checks its interior has $l_v=1$ and at least six vertices. Try every binary pattern satisfying Section 3. For every four ones there must be a contact, possible only at a gap of at least four and with no common arm neighbour. Try every subset of these possible contacts covering all four-sets of ones. Across patterns it suffices to try inclusion-minimal subsets: a larger subset satisfies all equalities of any smaller one it contains. The resulting 3, 4, 3, 4 lists respectively are given in CHECK. Fix nine agreements on each specified pair, with no slack there. Thirteen of the fourteen tests give immediate negative prices (path.txt).

The exception is graph 5676 (zero-based in G), with interior path $0,2,6,5,7,9$. The alternatives requiring a contact on $(7,0)$ or $(9,2)$ are already impossible, so among the possible pairs of ones only $(9,0)$ may be a contact. Thus each four-set of ones includes the first and last positions. The unique pattern is $(1,0,1,1,0,1)$. With this contact, five price steps leave 84 cuts. Choose the two active columns of $a$ from them allowing equal cuts, and **independent choices of the two phases** relative to the normalized bits. Out of $4\binom{85}2=14280$ tests exactly nine pass. CHECK gives all nine pairs. For each, subtract the two actual columns from the target vector (so the total is now 19), retaining the entire surviving pool, even the same cuts again. Each of the nine resulting systems has a strictly negative price from nine.txt. All price and phase tests use exact integers. This proves obstruction 2.

## 6. The single leaf

For obstruction 3 all eleven cubics are saturated ($p_v=l_v$) by the total 13. Every K-row has two cubic neighbours and the leaf has one. By $d_v\ge-2$ each K-row has at most four marks and the leaf at most six. A four-mark K-row requires a leaf among the four grandchildren through the two cubic neighbours, by eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 1: otherwise all grandchildren have degrees two or three and both branches are saturated. The single leaf can allow this exception at most twice. Thus 26 requires two such K-rows, the leaf with six marks and all other K-rows with three. The leaf's cubic neighbour then has $l_v=p_v=3$. Both this cubic and the leaf have $d_v=-2$, so they agree at both unit positions. Each of the two K-rows must therefore disagree with the cubic at both positions, requiring $d_v=2$, impossible with four marks. This proves obstruction 3.

Run **sh replay.sh** with Python 3.10+ (assertions enabled), GNU C++20, sha256sum and cmp. It rebuilds the rigid list, all three graph families and the exact prices and phase checks. Earlier local results are inputs, not rerun.
