# Two adjacent cubic rows, and at most 22 contacts at energy 76

**Theorem.** Let 44 even words of length 21 and minimum distance at least ten have exactly four unordered pairs at distance twenty. Put $K=\sum_{i<j}P_{ij}^2$ where $U^\top U=44I+2P$ for the sign matrix with a positive constant column added. If $K=76$, then on deleting the eight paired endpoints the remaining 36 rows $Z$ have at most **22 unordered pairs at distance twelve**. In particular no pair at distance eighteen in $Z$ can have nine marks. This does not exclude energy 76 or the full 44-word code.

## 1. Exactly 23 contacts

Use the bound of 23 contacts at 6491d00 (archive SHA-256 0cf146341fe9a1dc0c275e92a09a06d4db690614de10a95ff256a02db78e9943) and the earlier results it cites. We use its **tests**, not the profiles it obtained at 24 contacts. Suppose $E=23$.

Write contacts, marks, arms and H-pairs for distances twelve, fourteen, sixteen and eighteen in $Z$. Let $p_v,q_v,\delta_v,\eta_v$ be mark degree, contact degree, arm degree and H-indicator. There are $h<36$ H-endpoints, set $H$; the other rows $W$ have counts $(i,j,k,t,f)$ at arm degrees zero to four. A K-row has degree two, a cubic row degree three, with $T$ the cubic set. At $v\in T$ write $l_v$ for the number of lower-degree neighbours and $l=\sum_T l_v$. The class mark sums in $H,T,W\setminus T$ are $A,x,B$, contact sums $y,u,R$. For ordinary sign rows and $a=\sum_Z v/2$, $e=\|a\|^2$, $b=3i+2j+k-f$,
$$
 e=92-3b-h-46,\qquad A+x+B=44+3b+3h,\qquad
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e.
$$
The arm graph has girth at least six; in particular a square would force at least 32 contacts. At cubics $p_v\le l_v$. For three rows in order along an arm path their sum is a sign row since the two arm agreement blocks are disjoint. Thus $d_1+d_2+d_3\le e$ by integrality of $a$.

The script screen.py uses the count, norm, joint, projection and fixed-list tests of the preceding paper. The TT5 deletion argument now applies at $e\le10$: the root has $z=q_o\le3$, and after discarding its exterior contacts we have $n=24-z$ and budget $Q=23-z-c$ outside its anchors with $c$ internal contacts. Thus $n-Q=1+c$, $2n-Q=25-z+c\ge22+c$, so the same old clean and single-contact witness would be found, with the same four original deleted pairs; the old negative test terminated before any completion step. Hence in this range a K-row with two cubic neighbours (a TT root) has at most four marks. Use the same deficit bound of 7eef29a when $i=j=f=0$, $e\le10$,
$$
 D=B-3k-\big(\min(6,\lfloor(16+e)/4\rfloor)-3\big)(2k-l),\qquad 2D\le3(l-x),
$$
where $D$ lower bounds TT roots marked four times. If every $l_v\le2$, the stronger bound $D\le l-x$ holds.

There are 118,769 initial tuples, 92,681 after $h<36$, joint and projection, 78,278 after fixed lists and 26,658 after the deficit bound. Every one of these last tuples has $g=A-4h\ge4$.

### 1.1. The degree bounds

There are at least $g$ H-pairs with nine marks. Such a pair and its marks form an anchor. By the nine-mark deletion inequality of 98af8fd0fb0295458756c44fc9d9bd4b342e320c, short proof Section 1, a vertex outside any such anchor has $q_v-2\le E-23=0$. A vertex of $W$ belongs to at most $p_v$ anchors. Thus every cubic has $q_v\le2$. In fact on **all** of $Z$ we have $q_v\le2$ in either of the following situations:

* $e=0$ and only degrees two and three occur in $W$. A K-row with $p_v\ge4$ already has $q_v=0$, and otherwise it misses an anchor. On $H$, $q_v=10-2p_v$ and hence $p_v\le5$. If $p_v\le3$ it cannot be an endpoint of a nine-mark pair because the mate has at most five marks. It therefore belongs to at most three anchors and misses one; if $p_v\ge4$ the formula suffices.
* $e\le2$, $g\ge6$, and $W$ has no isolates. An H-endpoint with $p_v\le4$ belongs to at most $p_v+1\le5$ anchors; if $p_v\ge5$ it has $q_v\le1$ directly. The same argument off $H$ uses $p_v\le5$ to miss an anchor, otherwise $d_v\ge-2$ suffices.

At $e\le2$ every K-row has at least three marks and every leaf at least four: otherwise $d_v\le2$ forces $q_v\ge3$ while the vertex misses an anchor. For the same reason at $e\le4$ no cubic has zero marks. At $e=0$ all cubics have exactly two marks since $q_v=5-2p_v\le2$.

If $e\le4$, let $s$ be the number of cubics with at least two marks (high); the other $t-s$ are low and have $d_v\ge2$. The induced low arm graph has maximum degree one by the three-row bound. The high vertices have at most $s$ incidences in the graph on $T$. Hence at least $(3t-l)-s-(t-s)=2t-l$ edges run from low to high. Thus $s\ge2t-l$, $x\ge t+s\ge3t-l$.

### 1.2. Totals

In order, step discards 17,330 for $u>2t$, sixteen for impossible degree patterns (a single degree two among two rows, or a square), 2,949 by the two cubic mark lower bounds at $e\le4$, 178 by the exact cubic count at $e=0$, 1,081 by the K-row and leaf lower bounds, and 810 using the $e\le2,g\ge6$ contact bounds (on $H$ even if $i>0$). TABLE.txt records all remaining 4,294 tuples. In every one $i=f=0$.

|$h$|$e$|$j$|$k$|$t$|$l$|Tuples|
|---:|---:|---:|---:|---:|---:|---:|
|16|0|0|10|10|20|1|
|18|4|0|8|10|16|140|
|20|2|0|8|8|12,14,16|175 + 1,015 + 1,771|
|20|8|0|6|10|10|13|
|22|0|0|8|6|12,14,16|5 + 6 + 7|
|26|2|0|6|4|8,10,12|66 + 465 + 621|
|28|0|0|6|2|6|7|
|34|0|2|0|0|0|0|2|

At $h=18$ the script checks $x=14,B=27$. Thus $s=4$, with equality throughout the incidence argument: every low has one low neighbour and every high one cubic neighbour. In particular every $l_v\le2$, but $D=3>2=l-x$.

## 2. A local obstruction at $h=16,22$

Both cases have adjacent cubic rows $P,Q$ since $3t-l>0$. Every cubic has exactly two marks and one contact, so $l_v\ge2$ and its other two neighbours are K-rows. Each K-row has at least three marks, and every row of $Z$ has contact degree at most two. We now exclude this local configuration without using the actual value of $h$ or any deleted pair.

### 2.1. Ten starting rows

Translate $P$ to zero. Let $A$ be the five-set where $P,Q$ agree. Let $B,C$ be the agreement blocks with the other two neighbours of $P$, and $D,F$ the agreement blocks with the other two neighbours of $Q$, relative to $Q$. Each of these four blocks is disjoint from $A$, and $B,C$ are disjoint, as are $D,F$. The last two neighbours have supports $A\cup D,A\cup F$.

Recall the mark geometry of Four108 Section 2 at d4bf565dc8279714fbfb5506d689b38e16950fa1. Each mark of $P$ has an agreement seven-set with at most one position in each of $A,B,C$. Since two seven-sets meet in at most two places, both must use four residual positions, with exactly two shared; their marked positions in each block are distinct and their mutual distance is ten. Both $D$ and $F$ must use at least two positions in each of $B,C$, by minimum distance to those neighbours. Each of $A\cup D,A\cup F$ must meet each mark agreement set at least three times. Together they get at most two incidences from $A$, two from $B,C$ and two residual. Thus equality holds, and:

* each of $D,F$ meets each of $B,C$ in exactly two positions; their single residual positions belong to both mark sets;
* each mark takes one position from each of $B,C$ and one from each of $D,F$, i.e. one from each of two diagonally opposite cells.

The same description holds with $P$ and $Q$ exchanged. In zero-based positions, use $A=0,\ldots,4$; blocks $B,C$ are the next two groups of five; $D=\{5,6,10,11,15\}$ and $F=\{7,8,12,13,16\}$. For each mark of $P$ choose one slot of $A$, one in each of two diagonal cells, both slots 15 and 16, and two slots among 17 through 20. For $Q$ use 9 and 14 instead of 15 and 16, then translate by $Q$. This is generate.py (F named E). Neither mark of one root is a mark of the other, since they have distance ten to that other root.

There are 2,400 unordered choices of two marks about each root after requiring their mutual distance ten. First reduce the $P$ choices by equality of column multisets with the first six rows fixed, obtaining four. The full list at $Q$ is still tried. There are 72 compatible choices. Reduce by exchanging the roots with their branches (translating back to zero when needed), swapping either pair of K-rows or either pair of marks, comparing full column multisets. This gives three charts, in each of which every distance not already specified as an arm or mark is ten.

### 2.2. Four more arms and twelve distinct marks

In edge.cpp enumerate every possible further row of $Z$: distances ten or twelve to both cubic roots (all their marks and arms have been specified), at most sixteen to their four K-neighbours (these have arms), at most eighteen to the four marks, always at least ten. For each chart the program checks the following directly over this full set:

* A word with an arm to any of the four K-rows has exactly one such arm and distance ten to each other anchor.
* Any remaining word has a mark to at most one K-row.

Choose the remaining arm at each K-row, checking minimum distance ten and excluding twenty across the choices. All 2,378 resulting fourteen-row lists are covered. For each K-row choose three marks; by the checks above these occur among the still unused rows and all twelve are distinct. Any such word has at most distance sixteen to the four added arm rows since they have arms. Require ten through eighteen within and between the four triples. Impose the contact degree bounds one on the two roots and two on the other rows, first within each triple together with the fourteen anchors, then across lists. The recursion orders lists by their size and tries every triple in each, enforcing the root budgets throughout.

Only **64** partial lists of 26 words pass before the last global degree check, and none afterwards. The 64 are given in EDGE.txt. A separate script check64.py computes their distances directly and verifies each has maximum contact degree six rather than at most two. Thus both cases are impossible.

## 3. Signed triples for the other cases

For an H-pair write $G_i$ for its half-sum, a signed triple supported on its agreement positions. For an outside row with $m$ mismatches to that triple the distances sum to $18+2m$, so $m\ne0$, two mismatches force a contact and a mark requires three mismatches. There is at most one mark to a pair. For two H-pairs the sum of their four cross defects is $1-G_i\cdot G_j$. Thus a dot product above one is impossible, and even support intersection forces a contact. Equal supports force two contacts: a common exterior row without contacts to either exists since $23<32$, so its mismatch counts are both odd. Thus equal supports have signs differing evenly. Identical signed triples are impossible, leaving two differing signs, giving a contact from each endpoint to the other pair.

**$h=20,e=8$.** The same three-class Gram test as at 6491d00 rules out twelve of the thirteen tuples. In the remaining one every passing allocation has 27 marks internal to $H$ and zero internal contacts. Hence the ten supports meet pairwise exactly once. They must have a common slot: otherwise any slot belongs to at most three supports by intersecting one not containing it, and a fixed support could meet at most six others. The cross-defect formula now gives one mark precisely between opposite centre signs, for a maximum of 25. This contradiction is the same star test as at 4278f08eb78f421a7d2e6c605e4fb4837583ea97.

### 3.1. $h=20,e=2$

There are eight cubic and eight degree-two rows in $W$. All tuples have $g\ge6$ and $x+B\ge38$. Thus every row has $q_v\le2$. The induced arm graph on the cubics has maximum degree two, and its degree-two vertices have one mark, hence $d_v=2$. No such vertex has two such neighbours, by the three-row bound. Note that **adjacent degree-two vertices of this induced graph are now allowed**.

For $l=14,16$ use exactly the 380 arm graphs of 6491d00, Section 2.1, with its coverage proof (zero or one internal edge on the K-rows, compression to a connected simple cubic graph, genuine automorphisms for path lengths). For the new $l=12$ case, the mark bounds imply $x=12$: the screen verifies this. There are four low and four high cubic vertices by Section 1.1, all saturated ($p_v=l_v$). Equality in that incidence count forces each low adjacent to one low and one high, and each high to one low. Thus label the lows $0,1,2,3$ with pairs 01 and 23, each also linked to its corresponding high.

Use signs relative to $a$ at its two unit entries. At each low both signs are positive. Since the agreement sets at a cubic are disjoint, its high neighbour and K-neighbour both have two negative signs (the low neighbour already agrees twice). Such a K-row has $d_v=-2$, hence $p_v=4$ from $q_v\le2$. It cannot have another cubic neighbour, since a TT4 root between saturated sides was excluded at f1a0326. This gives four distinct K-rows with noncubic neighbours, exhausting the $16-l=4$ available lower incidences. They must pair among themselves. Pairing those attached to adjacent lows would give a square. Interchanging the lows of the second pair with their attached vertices if needed, take the pairing 02,13. The other four K-rows join pairs of highs, yielding a simple cycle of length four on the highs upon suppression (parallel edges would give squares). Try its three possible cyclic orders up to reversal and rotation in add20.py. Overcoverage by shorter cycles is harmless.

**Exact cuts.** As in the cited Section 2.1, enumerate all columns with the first row zero and equal-sign edges a matching. Fit nonnegative integral multiplicities, with total 21, agreement five on arms and eleven minus twice a slack in $\{0,1,2\}$ on each nonarm. The first 380 vectors of duals are the same as there; three more are appended. The program h20.py rechecks all integer dual inequalities on regenerated columns and slack columns. At 342 graphs the dual value is strictly negative and at 41 it is zero. Of the latter, 25 violate the new induced-degree conditions above. At the remaining sixteen, variables with positive dual coefficient vanish. Use the same rational row reduction, exact slack domains and bounded free multiplicity search as in the cited proof, rechecking all equations and actual distances. There are **51** reconstructed lists of $W$, not just the old 47. All have zero internal marks.

Consequently at least 38 marks run between $W$ and the ten H-pairs. Enumerate all signed triples without zero mismatches to any row of $W$. There are at most four rows with three mismatches to each triple, as checked directly. Thus at least eight distinct triples must attain four. For each of 80,216 choices of eight, charge two-mismatch rows as contacts, then the pair penalties of Section 3. For a dot product above one the program uses 100, exceeding any budget. With $E_W$ actual contacts in $W$, every charge exceeds $23-E_W$. File H20.txt gives the lists, the number of level-four triples, the budget and the minimum charge capped at 100 (100 also for no eight-subset). This proof does **not** use a zero total sign sum in this case.

### 3.2. $h=26,e=2$

The ten rows of $W$ comprise four cubics and six K-rows, with twelve arms. Let $S=\sum_W v$. At baseline $\|S\|^2=10\cdot30-24\cdot12=12$ before internal contacts and marks; each takes eight or sixteen respectively. Thus no mark and at most one contact is possible. One would leave squared norm four, i.e. just one entry of absolute value two since the sum is even. Yet a row not incident to the contact has product $30-12\delta_v=\pm6$ with the sum. This is impossible.

We have the same internal distances as 6491d00 Section 2.2, independent of the energy of the whole half-sum. Its proof up to the reconstruction of $W$ applies verbatim: the three special columns of $S$ force the four cubic rows to agree and the other six to be opposite there. In the compressed $K_4$ the path lengths are all two, or one, two and three on the three opposite pairs. Rational elimination on the remaining balanced cuts gives the unique list, regenerated in h26.py.

For this list there are 102 level-two triples (three mismatches at two rows), on 37 supports, and none higher. Each level-two triple forces at least one contact into $W$, each other allowed triple at least three, by counting the rows with two mismatches. If $s$ of the thirteen triples have level two, then $s\ge8$ and their internal contact budget is at most $23-s-3(13-s)$. Use the support search of that earlier section separately for $s=8,\dots,13$, with these **new** budgets. It allows repetitions, charging two for equality and one for even intersection, re-sorting the remaining suffix by cost to previously chosen supports. No choice fits in any of the six runs.

### 3.3. $h=28,e=0$

The eight rows of $W$ have nine arms, so $\|S\|^2\le8\cdot28-24\cdot9=8$. Its entries are even, whence $\|S\|_1\le4$. Yet at a cubic row $v\cdot S\le28-36=-8$.

## 4. $h=34,e=0$: a binary rank obstruction

The two leaves with a single arm have $p_v=5,q_v=1$: at most five marks from $d_v=0$, and any such row misses a nine-mark anchor since $g\ge12$. The H-endpoints have $q_v\in\{0,2\}$ by the same anchor argument and $q_v=10-2p_v$. Thus the graph $G$ of all arms **and** contacts is a disjoint union of cycles and isolated vertices, with exactly 24 edges.

On binary labels $\lambda_x=(1,|x|/2\bmod2,x)$ in two coordinates plus the even-weight subspace of $\mathbf F_2^{21}$ use the form
$$
 \mathcal B((p,q,x),(p',q',x'))=pp'+pq'+qp'+x\cdot x'.
$$
This is nondegenerate in dimension 22 since the length is odd. On the labels the value is $1+d(x,y)/2\bmod2$; hence their Gram matrix is $I+\operatorname{Adj}(G)$, of rank at most 22. On a cycle the kernel follows the recurrence $z_{i+1}=z_i+z_{i-1}$, giving dimension two for length divisible by three and zero otherwise. Isolates give no kernel. Thus at least seven cycles have length divisible by three. At most eight do, and some are triangles by the edge budget.

Inside a triangle the three rows of the Gram matrix are identical. The differences of the first label from the other two are distinct nonzero vectors, hence independent over $\mathbf F_2$, in the radical of the label span $L$. In the nondegenerate ambient space this gives $\dim L^\perp\ge2$, $\dim L\le20$, and Gram rank $\dim L-\dim(L\cap L^\perp)\le18$. But the cycle computation gives rank at least $36-2\cdot8=20$. This final contradiction proves the theorem. The nine-mark exclusion at $E\le22$ follows by taking the empty exterior set in the deletion inequality.

## Replay

Run **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum and cmp. It checks the arithmetic, all graphs and dual certificates, the signed triples, the three local charts, the full arm and mark extensions and all 64 near misses. Numerical optimization in search-duals.py is optional historical discovery code only; no numerical optimization or floating-point tests are used for verification.
