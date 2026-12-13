# Four deleted pairs: the zero-sum eight-cubic case and two path obstructions

Let 44 even binary words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Delete their eight endpoints, leaving $Z$ of size 36. In $Z$ call distances twelve, fourteen, sixteen, eighteen **contacts, marks, arms, H-pairs**, of respective degrees $q_v,p_v,\delta_v,\eta_v$. Unless qualified, degrees, neighbours and paths are for arms. Let $H$ be the H-endpoints, $W=Z\setminus H$, $T$ the cubic vertices, $L=W\setminus T$, and call a degree-two vertex a K-row. For $v\in T$ let $l_v$ count lower-degree neighbours, $l=\sum_T l_v$. Use ordinary sign coordinates and put $a=\frac12\sum_Z v$, $e=\|a\|^2$. An H9 is an H-pair incident to nine marks in total.

**Theorem.** Suppose $E$, the unordered contact count, is at most 26. The following are impossible:

1. $e=0$ and $W$ consists of eight cubics and eight K-rows.
2. $e\le2$, at least five H9, $W$ consists of six cubics and six K-rows, and $l=8$.
3. $e\le2$, at least five H9, $W$ consists of seven cubics, four K-rows and a leaf, and $l=9$.

These are local statements, independent of the energy of the columns of the complete code. They do not exclude $E=26$ in general.

## 1. Inputs

Use the local facts of 939862e5c53201c2af02dfa12acd396255e9106e Section 1 and 40de0b258672ed3b3c1534bf02f802c50f348311 Sections 1–3 and their predecessors, not any energy-specific profile.

* H-pairs are disjoint, disjoint also from arms. We have $d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v$, $|d_v|\le e$. The arm graph has girth at least six. At each vertex incident arm agreement blocks are disjoint five-sets, so siblings are at distance ten.
* $p_v\le l_v$ at cubics under this contact budget. On any three-edge arm path with both internal vertices cubic and at least one of them marked, the ends have distance ten (12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4).
* An H-pair has at most ten marks. Apply 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2 with the same four deleted pairs: for H10, even the empty exterior set requires $0\le E-27$, so H10 is impossible. For H9 and every set $D$ exterior to the anchor (the pair and its nine marks),
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23\le3,
$$
where $c(D)$ counts internal contacts. In particular this applies to any collection in $W$ with total mark degree less than the number of H9, since each incident mark can put a vertex in the anchor of at most one H-pair.
* For a K-row with four marks and two cubic neighbours, all grandchildren of degrees two or three, apply eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1. At a cubic put $r_v=l_v-p_v$ and take weight $\kappa_v=0$ for $r_v=0$, one for $r_v=1,l_v\ge2$, two otherwise. The two weights at those neighbours sum to at least two, and $l_v\kappa_v\le3r_v$.

## 2. At least four anchors in case 1

Write $X$ for the number of K-K edges; $l=16-2X$. Let $A,x,B$ be the sums of mark degrees over $H,T,L$. As $e=0$, the contact degrees are $10-2p_v,5-2p_v,8-2p_v$ on the three classes respectively. Thus
$$
 A+x+B=152-E\ge126,\qquad A\le90,\quad x\le16,\quad B\le32 .
$$
At most $2X$ K-rows lack two cubic neighbours. The weight inequality of Section 1 gives
$$
 2(B-24-2X)\le3(16-2X-x).
$$
If $A\le83$ then $x+B\ge43$, so $x\ge11$ but also $x\le10-2X$. Hence $A\ge84$ and at least four of the ten H-pairs are H9. If there are exactly four, $A=84$, so $x+B\ge42$ gives $10\le x\le12-2X$.

A cubic with no mark contributes three to $F$ before internal deductions. Two such vertices are impossible even allowing their mutual contact. Thus the three-edge rule applies to **all** paths with two cubic interiors. A zero-mark cubic must be in contact with each different cubic having at most one mark. In particular it cannot be one or two arm steps from such a vertex or three steps with both interior vertices cubic.

Call a cubic **low** if $l_v\le1$, **light** if $p_v\le1$. Every low cubic is light. With at least five H9 any four light cubics require a contact among them, since each contributes at least one. This applies whenever $X\ge2$. In particular $X\le3$: otherwise there are $4+X\ge8$ edges induced on the eight cubics, hence a cycle. Four consecutive vertices of that cycle are low and have no internal contact.

For $X=1$ and exactly four H9, $x=10$. There are at least two contacts between cubic vertices. Indeed a zero-mark cubic would force four contacts to the four one-mark cubics. Otherwise there are six one-mark cubics. With at most one internal contact one can select five of them with no mutual contact. Each four of those must cover all four anchors with its four marks by $F\le3$. This would give five pairwise different anchor labels from four.

## 3. All arm graphs for case 1

There is no K-only component since $X\le3$. Suppress chains of $m$ K-rows to edges carrying $m$, allowing $m=0$. Then $\sum m=8$ and $\sum (m-1)_+=X$. No loop fits, as the path length is at most five. A parallel pair requires the two $m$'s to sum to at least four by girth, using at least two units of $X$, so two separate double edges cannot occur. A triple edge would be a whole component on two cubics and at least six K-rows. This leaves at most eight vertices with six cubics, too few: they must include adjacent cubics, which require at least ten vertices by expanding to depth two on both sides of their edge, using minimum degree two and girth six. Every component thus has at least ten vertices: if there are no adjacent cubics, there are at least four cubics and one K-row per compressed edge. The graph is connected.

As in 40de0b25… Section 4, core.py and cubic.py generate connected cubic graphs by breadth-first discovery order. At each vertex try all possible old later neighbours with residual capacity, then label any new neighbours consecutively. For a double edge start with 0 and 1 joined twice, each with residual capacity one. Keep one edge in this simple list until assigning lengths. The routine bfs only uses actual relabellings, in this case preserving the double pair. Assign the extra $X$ units to a multiset of edges; on each used edge $m$ is one plus its multiplicity. Complete to total eight with $m=1$ on a subset of the other edges. The first of parallel edges may have shorter or equal length. Test the double cycle and every simple cycle of three through five edges, using the shorter representative. Longer cycles and bridges are allowed. Only actual automorphisms skip assignments.

The test permitted rejects two cubics with $l_v=0$ within distance three, as both have zero marks and a three-step path between them has cubic interiors. For $X=0,1,2,3$ this removes $0,1,33,83$ from $57,323,701,476$ respectively; **1,440** remain.

## 4. Complete signed cut reconstruction

Number the cubics 0 through 7 and the K-rows 8 through 15. Columns may independently be complemented to normalize the first row to zero. File cuts.cpp generates all such cuts where agreeing arms form a matching. Write $b_j=5$ for arm pairs, eleven for other pairs. The number of agreements is fixed at $b_j$ on arms, siblings and ends of three-edge paths with both interiors cubic; otherwise it is at most $b_j$.

Following 939862e5… Sections 6–7, int.cpp finds a vector on pairs, nonnegative on nonfixed pairs, having positive dot product with every cut vector of $21[\,\text{agreement}\,]-b_j$. Their sum on 21 actual columns would have nonpositive dot product. All separations are checked with 64-bit arithmetic. In the search itself one sweep takes at most 1,000 updates of size at most 16 per entry, from absolute value at most 550,000; the 120 terms in each dot product fit signed 32-bit even together. Averages sum at most 32 bounded vectors and are checked for the 550,000 bound before use. Of 1,440 graphs, 1,103 are separated.

For the remaining 337 use the integer system $Mz=b$ with first row total 21, then arms in input order, then other pairs in increasing nested order $(i,j),i>j$. Columns are the agreement vectors with leading one, plus twice a unit vector for each nonfixed pair (integer slack zero, one or two). The file prices.xz contains zero-based graph numbers, a flag and successive sparse vectors $y$ with zero-based index:value entries. File verify.py checks $yM\ge0$ on all still present columns. A negative $yb$ is conclusive (flag one, final step); otherwise only columns with price exceeding $yb$ are removed, since they cannot occur with positive integer multiplicity. Flag zero allows partial or empty elimination, and no price steps are needed for the first two purely graph tests below.

There are 205 negative-price cases. The remaining tests in order are:

* 68 graphs have a vertex with $l_v=0$ too close to another low vertex as in Section 2, and 35 more have $X\ge2$ with four low vertices in succession.
* After partial elimination, ten graphs have $X\ge2$ and at least four low vertices but no possible slack among them. Four others have $X=1$ and the same condition and at most one possible slack between any two cubics combined. These violate Section 2 for five or more H9 and, in the latter case, also for exactly four.

For the fifteen remaining systems take rational reduced row echelon form. Every pivot slack is independent of the free cut multiplicities, checked by assertion. Try all free slacks from zero through two, requiring each determined slack in the same range and each determined cut multiplicity in zero through 21, all integral. Recurse on the remaining free cut multiplicities in zero through 21. If in a pivot numerator all remaining coefficients are nonpositive, the current constant must be nonnegative and every single term can consume at most that constant. Use these upper bounds, choosing a smallest range first. At a leaf require integrality and nonnegativity, checking all original surviving equations and the actual distances. This gives **76** lists of $W$, written as 21-bit integers in CHECK.

## 5. The ten H-pairs

Let $q'_v$ count contacts within $W$. Since $x+B\ge36$, require nonnegative upper bounds
$$
 p_v\le\min(l_v,\lfloor(5-q'_v)/2\rfloor)\quad(v\in T),\qquad
 p_v\le\lfloor(8-q'_v)/2\rfloor\quad(v\in L)
$$
whose sum reaches 36. Thirteen lists fail.

For each remaining list use every signed triple $g=(v+v')/2$ for a prospective H-pair, supported on its three agreement places. A row in $W$ with $m$ mismatches there has distances summing to $18+2m$. Thus $m=0$ is impossible, $m=2$ costs a contact, and only $m=3$ can provide a mark, at most one. Between two H-pairs the four defects $(d-10)/2$ sum to $1-g\cdot g'$, so dot product above one is impossible, including identical signed triples. Even support intersection forces a contact. Equal supports require two contacts: among the other 32 rows there is one avoiding all contacts to the two pairs since $E\le26$. It has odd mismatch number to both triples. Thus on the support the signs differ evenly, and not identically, hence differ twice. Both endpoints of the second pair then have two mismatches to the first.

For each of the 63 lists choose ten distinct signed triples, sorted by decreasing number of three-mismatch rows and then increasing cost. Require at least $36-2\,\#\{\text{marks within }W\}$ offered marks and allow $26-\#\{\text{contacts within }W\}$ further contacts. At each choice charge the two-mismatch rows and the pairwise costs against all earlier choices, once each. Stop if the suffix is too short or its maximum offer times the remaining count is insufficient. In **376,824** recursive calls no complete choice occurs (the assertion on positive remaining count would fail). This proves case 1.

## 6. Two path obstructions

For cases 2 and 3, any two unmarked cubics must be in contact, since each has $q_v\ge4$. In particular no two are adjacent and the three-edge rule always holds for cubic interiors. As in 40de0b25… Section 3, every three consecutive low cubics have one mark each: they have no internal contacts and their row sum is a sign row by disjointness of incident agreements. Thus the sum of $d_v$ on them is at most $\|a\|_1\le2$, yielding $\sum(q_v-2)\ge8-2\sum p_v$, whereas $F\le3$. A six-cycle of low vertices is impossible. Each consecutive triple contributes at least two to the sum of $q_v-2$, so the cycle contributes at least four. The six individual contributions are in $[0,2]$ and a subset of at most four vertices already contributes at least four, with no contacts by the three-edge rule, impossible.

The induced cubic subgraph on $t$ vertices has $t-1$ edges for $t=6,7$ respectively. It cannot have a cycle by girth and the six-cycle test. It is therefore a tree. A vertex of internal degree three would be unmarked, so at most one of its neighbours can have internal degree at least two (or there are three consecutive low vertices including the unmarked one). Such a neighbour has degree two, and its other neighbour must be a leaf in the tree by the same triple test. The tree would have at most five vertices. Thus it is a path.

In case 2 apply the last two paragraphs of 939862e5… Section 3, which use only this path with its degrees. In path order take weights $w=(93,123,141,141,123,93)$ of sum 714 and put $C=\sum w_i v_i+61\sum_L v$. The endpoints each have two arms to $L$, the others one each; $L$ contains two arms. Hence
$$
 \|C\|^2\le20\sum w_i^2+714^2-24\sum w_iw_{i+1}
 +122(-6\cdot714-12\cdot186)+108\cdot61^2=4392.
$$
An additional nonarm defect would deduct at least $8\cdot61^2$, impossible. For $v\in L$ with $d$ neighbours on the path,
$$
 v\cdot C=714-12\sum_{i\sim v} w_i+61(26-12(2-d)).
$$
The magnitude must be smaller than 304 by Cauchy, excluding $d=0$ and $d=1$ at an endpoint. Thus exactly two vertices have $d=2$ since there are eight incidences. The four endpoint arms must use those two vertices, giving a forbidden square.

In case 3 use $w=(7,9,11,12,11,9,7)$ of sum 66 and weight five on $L$. All nine incidences from $L$ lead to the path. The weighted squared norm is at most
$$
 20\sum w_i^2+66^2-24\sum w_iw_{i+1}
 +10(-7\cdot66-24\cdot7)+125\cdot25=-11,
$$
impossible. This completes the proof.

Run **sh replay.sh** with Python 3.10+ (assertions enabled), GNU C++20, sha256sum and cmp. It rebuilds all graphs and checks the exact certificates and enumerations of case 1. Cases 2 and 3 are analytic. Referenced earlier proofs are inputs, not rerun.
