# Four deleted pairs, column energy 68: at most 26 contacts

**Theorem.** Suppose 44 even binary words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Append a column of ones to the sign matrix, obtaining $U$, and write $U^\top U=44I+2P$ and $K=\sum_{i<j}P_{ij}^2$. If $K=68$, the 36 rows $Z$ left by removing the eight endpoints of those pairs have at most **26 unordered pairs at distance twelve**. This does not exclude energy 68 or size 44.

Use 3a954af496f951c4baf427a87509aa84fb370d62 (the at-most-27 theorem) with its cited inputs and notation. It suffices to exclude exactly $E=27$ contacts. Two further inputs are:

* 17dc727c78f5dce3092c7f088fc5aa443bf1f39e: a degree-two vertex $o$ with two cubic neighbours and exactly five marks forces $E+q_o\ge29$, using the same four actual deleted pairs.
* c15ad0e0423cbc825b46ec855f38c623105a3240: the eighteen-H-endpoint path obstruction (archive SHA-256 09085337a6114037ca9c9ac472f000d50b055baa48f16573686c2ee91f13e443). Use also its Section 1 girth argument, valid here since $E=27$.

Run **sh replay.sh** in an unpacked directory, Python 3.10+, GNU C++20 with assertions and 32-bit int, sha256sum and cmp. It reproduces all new screening, all seven old lists at a relaxed budget, all 40,300 new arm graphs and every integral separation. About 110 MB extra disk space is needed. It does not rerun the earlier proofs.

## 1. Profile screening

Distances twelve, fourteen, sixteen and eighteen in $Z$ are contacts, marks, arms, H-pairs, of degrees $q_v,p_v,\delta_v,\eta_v$. Unqualified degrees refer to arms. Use $a=\frac12\sum_Z v$ in ordinary sign coordinates and $e=\|a\|^2$; thus
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e.
$$
Let $h$ be the number of H-endpoints and $W$ the other rows. Let $T$ be the cubic vertices, $L=W\setminus T$. The profile is
$$
 h,i,j,k,t,f,e,2E,l,A,y,x,u,B,R
$$
with $i,j,k,t,f$ counting vertices of degrees zero through four in $W$, $l=\sum_T l_v$ for $l_v$ the number of neighbours of lower degree, and $(A,y),(x,u),(B,R)$ the total mark and contact degrees on H-endpoints, $T,L$ respectively. An H-pair is incident to at most ten marks; an H9 or H10 anchor is the pair with its nine or ten marks. Every cubic has $p_v\le l_v$ at this budget.

Use Sections 1–3 of the at-most-27 theorem with exactly the same prior.py, now branches(27), $x\le l$, the old H10 bound, the coarse, weighted and phase inequalities there with actual deficit $l-x$, and when $e=4,j=0$ the sharper phase test in its Section 3. In particular, 359,411 profiles give 48,827 after $x\le l$, then 15,595 before the sharper phase test. One is all H with $A=150$, impossible by precisely the four-deleted-pair argument there: there must be an H9 or H10; $E=27$ only tightens the budget and the upper bound on costs within the base compared with 28.

For the others $i=f=0$. Use the same three-class Gram test grid, all unordered mark and contact allocations on $TT,TL,LL$, the other three by subtraction. As optional early rejection let $b_T,b_L$ be the upper bounds on the two squared norms, and $b_{TL}$ the upper bound on the inner product, as in joint in screen.py. They count the arms, deducting forced internal marks and contacts: e.g. $u-E$ is a lower bound on contacts within $T$, and $(B-A-x)/2$ a lower bound on marks within $L$. Use Cauchy for negative $b_{TL}$, and also after projecting off $a$. If $d_T,d_L$ are the class sums of $d_v$, the latter gives
$$
 (d_Td_L-eb_{TL})_+^2\le (eb_T-d_T^2)(eb_L-d_L^2)
$$
(trivial when $e=0$).

**Large anchors.** At H9 and H10 the clean noncubic count and exterior deletion arguments of the at-most-27 theorem Section 2 have parameters 6 and 3, and now 4 and 0, respectively. Explicitly for any set $X$ outside the corresponding anchor,
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X)\le 4,\ 0,
$$
where $c(X)$ counts internal contacts. In anchors use the resulting lower bounds on the number of cubic marks of each pair, charging different incidences to distinct $T$-H marks. In particular every cubic with $q_v\ge3$ must belong to the mark set of **every** H10. Thus if there is an H10 and $e\le2$ no cubic can have zero marks, giving $x\ge t$. At $e=0$, every one-mark cubic has three contacts and belongs to that mark set; there are $2t-x$ of them. The clean other H-endpoints, at least $h-2-y/2$ of them, must also belong to it, by eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.3. These give the extra two tests in filt for a forced H10.

**TT count.** A degree-two vertex with two cubic neighbours (a TT root) has at most five marks by Four108 Section 3.2, d4bf565dc8279714fbfb5506d689b38e16950fa1. For $e\le6$ each such root with five would satisfy $d_o=-4-2q_o$, hence $q_o\le1$, contradicting $E+q_o\ge29$. This applies individually, not just on average. Select
$$
 n=\max(0,k-(j+2k-l))
$$
TT roots, possible since each non-TT uses a missing incidence. At most $2j$ selected roots have a grandchild that is a leaf, since each leaf can spoil only the other two arms of its cubic neighbour. For all the others the TT4 incidence inequality from eb388120… Section 2.1 applies. Namely set $r_v=l_v-p_v$ and give a cubic incidence weight $\kappa_v$ zero for $r_v=0$, one for $r_v=1,l_v\ge2$, two otherwise. At a TT4 root the two weights sum to at least two, and $l_v\kappa_v\le3r_v$. Therefore when $e\le6$ we have
$$
 B\le j\lfloor(22+e)/4\rfloor+(k-n)\min(6,\lfloor(16+e)/4\rfloor)+3n+
 \min(n,2j+\lfloor3(l-x)/2\rfloor).
$$

**Old arm lists.** For $j=0$ and $(t,k,(2k-l)/2)$ one of
$$
 (6,6,0),(6,6,1),(8,6,0),(8,6,1),(8,4,0),(10,6,0)
$$
use the same seven $W$ lists of Four84 Sections 4.1–4.2 (3101c24304c60ec369cbfba553f5e816e3ec5ddc), as justified for the eight-cubic case in the at-most-27 theorem Section 4. The arm graph, signed cut and reconstruction arguments for these parameters require only girth at least six and the distance conditions, not the old energy. The $(8,4,0)$ case has no list. For all seven lists run the signed-triple test triples.cpp with **28** minus internal contacts, a relaxation of 27 minus internal contacts. TRIPLES has zero hits on each.

The counters in SCREEN are in execution order of first-applicable rejection, not disjoint prohibitions. The remaining allocations have
$$
 (h,j,k,t,e,l)=(16,0,8,12,2,14\text{ or }16),
 (18,0,8,10,0,12\text{ or }14\text{ or }16),
 (20,0,6,10,4,10),(22,0,6,8,2,8),
 (24,0,6,6,0,8),(24,1,4,7,0,9).
$$
For $h=18$ they have $A\ge78$, so the eighteen-H-endpoint obstruction applies directly.

## 2. Almost all H-supports meet simply

For an H-pair $v,v'$ let $g=(v+v')/2$, a signed triple on their common positions. The four cross defects $(d-10)/2$ between two pairs sum to $1-g\cdot g'$. If no contact occurs across them their supports therefore meet oddly. Equal supports are impossible here. Among the other 32 rows there is a row with no contacts to these four as $E=27$. A row exterior to an H-pair has mismatch number $m$ on the triple, with sum of distances $18+2m$; without a contact $m$ is odd. Thus for equal supports the signs differ in an even number of positions. Identical signs give a negative defect sum. Two sign differences force both endpoints of the second pair to have mismatch two to the first, requiring two contacts. In particular, if at most one contact joins H-endpoints, all but possibly one pair of supports intersect in exactly one position. There are no equal supports.

Suppose $s=h/2\ge8$ and at most one such contact. Let $d$ be a maximum position multiplicity. If $d\le3$, the number of meeting pairs is at most $3s$ by counting position pairs, less than $\binom{s}2-1$. So $d\ge4$. The $d$ triples through that position have two remaining positions each, called petals. If the petals are disjoint, each outside triple misses at least $d-3$ of these $d$ triples. When $d<s$, $(s-d)(d-3)>1$, impossible. If two petals overlap, this uses up the only exceptional pair. Any outside triple now must meet all $d$ triples, possible only for $d=4$ and by using the shared petal position; that position then has multiplicity $2+s-4>4$. Thus all $s$ triples have a common centre in either case.

For $h=20,22$ the screen verifies at most one H-H contact and more than $\lfloor s^2/4\rfloor$ H-H marks. But marks require opposite centre signs. Indeed with equal centre signs a simple meeting gives total defect zero, and even with a second shared position gives at most one. Across any two different H-pairs there is at most one mark: the dot product is at least $-2$ for different supports, so the defect sum is at most three. Hence at most $\lfloor s^2/4\rfloor$ marks are possible, a contradiction.

## 3. Twenty-four H-endpoints

Here $e=0$, $A\ge102$, and the screen gives zero contacts inside $T$. Cubics have $(p_v,q_v)=(0,5),(1,3),(2,1)$. Just as in Section 1 of the eighteen-H-endpoint proof, every set of up to five cubics each with at most one mark satisfies $F\le4$: if there is no H10 there are at least six H9; if there is an H10 it contains every one-mark cubic and precludes zero-mark cubics, so there is no second H10 since $x<2t$ and some H9 omits them all.

Two zero-mark cubics would violate this bound. A single one would be joined in such a set by $2t-x-2\ge2$ one-mark cubics, again impossible. Hence $2t-x\le4$, leaving only $t=6,k=6,x=l=8$. All $p_v=l_v$ on $T$, so the cubic subgraph has four vertices of internal degree two and two of degree one. Girth makes it a single six-vertex path.

In path order take weights $w=(93,123,141,141,123,93)$ of sum 714 and set $C=\sum w_i v_i+61\sum_L v$. The two endpoints each have two arms to $L$, the others one each, and $L$ contains two arms. Hence
$$
 \|C\|^2\le 20\sum w_i^2+714^2-24\sum w_iw_{i+1}
 +122(-6\cdot714-12\cdot186)+108\cdot61^2=4392 .
$$
Any additional nonarm defect in $W$ would deduct at least $8\cdot61^2>4392$. Thus there is none. For $v\in L$ with $d$ neighbours on the path,
$$
 v\cdot C=714-12\sum_{i\sim v} w_i+61(26-12(2-d)).
$$
The magnitude must be smaller than 304 by Cauchy, ruling out $d=0$ and $d=1$ at an endpoint. Thus exactly two vertices have $d=2$ since there are eight incidences. All four endpoint arms must use those two vertices, giving a forbidden square.

## 4. Sixteen H-endpoints: ten-mark anchors

The remaining rows have $A=72,73,74,75$. There are eight H-pairs. At $e=2$ the vector $a$ has just two nonzero positions with entries $\pm1$. A cubic with one mark has $q_v=2,3,4$. If $q_v=2$, the row agrees with $a$ on both positions. Call one-mark cubics with $q_v\ge3$ high.

We first note a weight refinement for $l=16$. All eight degree-two rows are TT, all grandchildren have degree two or three, and $B=114-A-x$. At least $90-A-x$ are TT4. Writing $n_3$ for the number of cubics with $l_v=3$, we have
$$
 2(90-A-x)\le\sum_T l_v\kappa_v\le 2(l-x)+2n_3,
 \qquad n_3\ge90-A-l .
$$
Indeed $l_v\kappa_v\le2r_v$ for $l_v\le2$, and at most $2r_v+2$ otherwise.

Suppose $A>72$. There is at least one H10, so no zero-mark cubic, and every high belongs to the ten marks by Section 1. Thus the induced graph on $T$ consists of paths (including isolates) and cycles, with $(l-12)/2$ paths by the edge count. Each internal degree-two vertex in this graph has $l_v=p_v=1$. Three consecutive such vertices cannot all be non-high: their common agreement on both positions would violate disjointness of the two arm agreement blocks at the middle vertex.

Two H10 would permit no high, as its single mark cannot go to two different pairs. Then there would be no cycle and each path would have at most four vertices, not enough for the twelve vertices. So there is just one H10, $A=73$, and all seven remaining H-pairs have nine marks. The highs have no marks left for any H9 and have mutual distance ten, being in the ten-mark set $S$. Thus
$$
 \sum_{\rm high}(q_v-2)\le4
$$
by deletion at any H9. Two highs cannot be two arm steps apart: the intervening vertex would be exterior to the H10, with two terms of three in its weighted defect sum of five (eb388120… Section 2.3). Adjacent highs are also impossible. Consequently **every three consecutive internal degree-two vertices contain exactly one high**. If a high has two such neighbours, both neighbours agree with $a$ on both positions, forcing that high to disagree on both by arm disjointness. Thus $q_v=4$, costing two of the four units.

On a cycle the length must be a multiple of three, each third vertex costing two. Length at least nine is impossible; length six uses all four units. If $l=14$ there is one path. A six-cycle leaves a path on six vertices requiring a high; without a cycle the path has ten interior vertices, whose one-in-three patterns cost at least six (positions 1,4,7,10; 2,5,8; or 3,6,9). If $l=16$ there are two paths, at least one an isolate by $n_3\ge1$. Two isolates would leave ten vertices for cycles, impossible. One isolate and a six-cycle leave a path on five vertices requiring a high. Without a cycle the other path has nine interior vertices, with three highs, at most one of them on the boundary, costing at least five. This proves $A=72$.

## 5. Sixteen H-endpoints: defect bounds on the twenty rows

The screen now has $l=16,x\in\{11,12\}$, so $n_3\ge2$. Write $D$ for the **sum of defects off the arms within $W$**, with contributions $w_{TT},w_{TL},w_{LL}$: in each case charge marks twice and contacts once. No H-pairs occur there.

If there is at most one contact within H, all eight signed triples have the common centre of Section 2. In $V=\sum g$ at least fourteen petal positions are odd: there are sixteen petals with at most a single twofold repetition. At least twelve are outside the two positions of $a$. Therefore
$$
 48\le4\|a-V\|^2=\left\|\sum_W v\right\|^2=20\cdot40-24\cdot26-8D,
$$
forcing $D\le16$.

Otherwise for $D\ge17$ we may require at least two H-H contacts. For **every** remaining allocation in this case screen.py checks $x=12$, no $T$-$L$ marks, at most one $L$-$L$ mark, and
$$
 17\le D\le19,\qquad
 w_{LL}\le4,\qquad 2w_{LL}+w_{TL}\le16,\qquad
 w_{TT}\ge4,\qquad w_{TL}\le12 .
$$
The final H line of SCREEN gives the 35 distinct passing triples. Also $B=30$ forces at least six TT4; at most six are possible by $2n_4\le3(l-x)$. Thus six have four marks and the other two each have three. The respective contact degrees are at most one and three by $|d_v|\le2$. Allowing one $L$-$L$ mark, the incident nonarm defect sum **within $W$** at each vertex of $L$ is at most five.

## 6. Arm graphs and cuts

All eight degree-two vertices lie between two cubics. Suppress each, recording a subdivision on the resulting edge. The cubic graph is simple: each suppressed vertex has different neighbours, and parallel edges would give a cycle of length at most four before suppression. There is no separate degree-two cycle. Each component has at least ten original vertices: a cubic root with three neighbours gives at least seven distinct vertices out to distance two; more precisely, starting from an edge with both ends cubic gives six vertices through the first neighbours and at least four further distinct vertices by girth six and minimum degree two. If there is no such edge, all edges in the compressed component are subdivided, giving at least $4+6=10$. Thus a disconnected graph has two ten-vertex components. Each has an even number of cubics, at least four by simplicity of the compressed graph. Splits $(4,8),(6,6)$ exhaust twelve.

The generator cubic.py uses breadth-first discovery of connected simple cubic graphs. In raw, each vertex receives all its remaining neighbours, a subset of already discovered later vertices with remaining capacity and then newly numbered vertices. A queue empty before completion is rejected. This covers every graph under some discovery order. The procedure bfs tries roots and neighbour orders, recording actual relabellings and using only those preserving the edge set to skip equivalent placements of subdivisions. The procedure cases subdivides the designated number of distinct edges once, requiring every original cycle of length three through five to have expanded length at least six. There is no omitted restriction on bridges. File gen16.py treats the connected case and the two splits; only the connected case contributes, with 40,300 lists. Cubics have labels 0 through 11, degree-two vertices 12 through 19.

Translate row zero to the zero word. In each column the agreeing arm edges form a matching because incident arms have disjoint agreements. As in the eighteen-H-endpoint proof, cuts.cpp lists all such columns with bit zero at vertex zero. When appending a bit, it may create at most one agreeing edge to earlier vertices, not meeting an existing one. The files G (arm lists) and P (column lists) are bound by INTERMEDIATE.

## 7. Exact separation of all lists

**First pass.** For each vertex pair $j$, set $b_j=5$ on arms and eleven otherwise. For a cut $c$ write $A_{cj}=21[\,c\text{ agrees on }j\,]-b_j$. A vector of prices $y$ unrestricted on arms and nonnegative elsewhere, with $A_c y>0$ on every cut, is impossible for a true graph: summing over its 21 columns must give a nonpositive result by the distance bounds.

File int.cpp finds prices by bounded repeated additions and averaging. Only the final check matters: every accepted price is range-checked, checked for required signs, and tested by recomputation from every original cut with 64-bit dot products. For clarity the search also stays in range: at most 500 columns per sweep, coefficients bounded by 16, entering prices bounded by 550,000. Each price stays within 558,000 during a sweep, so even the 190-term search dot products fit signed 32-bit. At most 32 bounded iterates are added to the averaging accumulator; dot products on that vector require a fresh 550,000 check. Unsuccessful indices (zero-based) are written to U with no inference against the graph. There are 39,262 successes and 1,038 residual lists.

**Second pass.** File check.py verifies the exact residual index set and all certificates in other.xz. Use a system $Mz=b$ of nonnegative integer multiplicities as in the eighteen-H-endpoint proof Section 3. Each cut contributes one to the total of 21 and its pairwise agreements. Arms have five agreements. Other pairs have eleven after adding slack, except that two-step pairs have eleven exactly. The row order is total, arms in list order, then nonarms $(i,j)$ in increasing nested order $i>j$. An integer price $y$ must have $yM\ge0$ on all remaining columns, including all remaining slack columns. A negative $yb$ ends a certificate. Otherwise remove only columns with price strictly greater than $yb$, forced to have multiplicity zero. Each price is an index:value list, successive prices separated by vertical bars. All these checks use Python integers. No floating point separation assumption is used.

* Mode 1 uses ordinary unit slack. It accounts for 988 graphs, of which indices 387 and 949 require ten and three steps, respectively.
* Mode W uses $n_3\ge2$ to reject 37 graphs.
* Each of the remaining thirteen graphs has mode L for $D\le16$, and a second test for $D\ge17$. In the price tests L, H and R use slack with coefficient **two** on nonarm pair rows: the variable is now the defect itself because agreement count is $11-2D_{ij}$. Mode L appends $D\le16$. Mode H appends, in order, the bounds on $D,-D,w_{LL},2w_{LL}+w_{TL},-w_{TT},w_{TL}$ from Section 5, then the eight individual bounds of five on the incident nonarm defect within $W$. For each appended inequality add its own unit slack. These charge the defect variables, not the cuts. Eight graphs have a negative mode H price.

For $D\ge17$ the remaining five graphs are handled as follows.

1. Mode T: on three graphs there is no assignment $0\le p_v\le l_v$ on the twelve cubics summing to twelve and providing at least six vertices of $L$ with sum of incident weights at least two. Procedure assignments tries all choices by exact remaining deficit.
2. Mode F: on graph 40234 the four cubics with $l_v=0$ are unmarked and have $q_v\ge4$. An H10 is then impossible, so $A=72$ requires eight H9. These four cubics are exterior to any H9. At least four of their six pairs are adjacent or share a neighbour in the arm graph, leaving at most two contacts. They give $F\ge8-2>4$.
3. Modes R: on graph 30869 the only assignment is $(1,1,1,0,0,1,1,1,1,2,2,1)$. Exactly six eligible places force the TT4 labels $13,14,16,17,18,19$. In the individual bounds of mode H use one for these labels, three for the other two, then add two at both ends of the possible single $L$-$L$ mark. Either no such mark exists or its endpoints share no arm neighbour. These are precisely the 21 modes tested with separate negative prices; R-1.-1 means no mark.

The count CHECKLOG thus verifies all 1,038 residual lists, completing the contradiction.
