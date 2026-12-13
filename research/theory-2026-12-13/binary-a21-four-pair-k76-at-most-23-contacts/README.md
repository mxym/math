# Two signed-triple obstructions and at most 23 contacts at energy 76

**Theorem.** Let a binary even code of length 21, size 44 and minimum distance at least ten have exactly four unordered pairs at distance twenty. Put $K=\sum_{i<j}P_{ij}^2$, where $U^\top U=44I+2P$ for the sign matrix with an added positive constant column. If **$K=76$**, the 36 rows $Z$ remaining after deletion of those eight endpoints have at most **23 unordered pairs at distance twelve**. This does not exclude energy 76 or size 44.

## 1. Screening at exactly 24 contacts

Use **A one-unit mark deficit at a four-mark root, and at most 24 contacts at energy 76**, commit 7eef29a, archive SHA-256 c9c1d5169c0eb74d5343d19ebca5745ad1dece8fdded3798c6f5eb07cf627a8b, and the earlier results cited there. It remains to exclude exactly $E=24$ unordered contacts. We redo the necessary tests at this value, not using profiles computed for larger $E$.

As there, contacts, marks, arms and H-pairs refer to distances twelve, fourteen, sixteen and eighteen within $Z$. Let $p_v,q_v,\delta_v,\eta_v$ be mark degree, contact degree, arm degree and H-indicator. Let $H$ consist of the $h$ H-endpoints, $W=Z\setminus H$ of size $36-h$. Arm degrees zero to four in $W$ have counts $(i,j,k,t,f)$. Degree two gives the K-rows, degree three the cubic rows $T$. Write $A,x,B$ for total mark degrees on $H,T,W\setminus T$ respectively and $y,u,R$ for contact sums. For $v$ cubic let $l_v$ count its lower-degree arm neighbours, and put $l=\sum_T l_v$. We have $p_v\le l_v$ there. With ordinary sign rows $v$ and $a=\frac12\sum_Z v$, $e=\|a\|^2$, $b=3i+2j+k-f$,
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,\quad
 e=92-3b-h-48,\quad A+x+B=44+3b+3h .
$$
The arm graph has girth at least six by the earlier triangle, square and pentagon arguments. A square would in particular force at least 32 contacts.

The initial mark, norm and projection tests in screen.py are those of the cited paper, including $h<36$ and $A\le9h/2$. The seven fixed-list exclusions there hold unchanged. Here the TT5 deletion argument applies up to $e=8$: a degree-two row with five marks and both arm neighbours cubic has $q_o=z\le2$. As in that argument delete these $z$ exterior contacts. The $24-z$ retained exterior rows have budget $24-z-c$, where $c$ counts contacts within the twelve anchors. Thus $n-Q=c$ and $2n-Q=24-z+c\ge22+c$, enough to give the same clean and single-contact witness, followed by the four original distance-twenty pairs. The old test excluded it before any completion. This bounds TT roots by four marks in that range.

When $i=j=f=0$ and $e\le8$, use the preceding deficit weighting without any path assumption:
$$
 D=B-3k-\big(\min(6,\lfloor(16+e)/4\rfloor)-3\big)(2k-l),\qquad 2D\le3(l-x).
$$
Indeed $D$ lower bounds the number of TT roots with exactly four marks and all required grandchildren have degrees two or three. The pretest counts are 39,239 initially, 30,509 after $h<36$ and joint and projected bounds, 20,836 after fixed lists and 3,385 after deficit weighting. **Every remaining tuple has $g=A-4h\ge4$.**

### 1.1. Short paths and the nine-mark anchors

At least $g$ H-pairs have nine marks. For any set of vertices exterior to the anchor consisting of one such H-pair and its nine marks, the earlier deletion inequality gives
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X)\le E-23=1,
$$
where $c(X)$ counts internal contacts once. Each vertex of $W$ belongs to at most $p_v$ anchors. Thus every cubic has $q_v\le3$ (since $p_v\le3$), and any two cubics with $p_v\le1$ and $q_v=3$ **are in contact**: some anchor misses both and otherwise $F=2$. Such cubics form a clique of at most four.

For three rows forming a two-edge arm path, their sum is a sign row since no two arms at the middle can agree in the same slot. Hence
$$
 d_1+d_2+d_3\le\|a\|_1\le e.
$$
The first inequality is tight only if the path sum agrees with the sign of $a$ at every nonzero slot; the second uses integrality, with equality only for entries zero or of absolute value one.

If $e\le2$ a zero-mark cubic would have $d_v\ge4$, so all have at least one mark. In particular $x\ge t$ and degrees in the arm graph induced by $T$ are at most two. Every degree-two vertex of that induced graph has exactly one mark.

* If $e=2$, at a one-mark cubic $d_v=6-2q_v\in\{0,2\}$. Three successive one-mark cubics on a path or cycle are impossible: none of the three mutual pairs can be contacts, since the outer two share an arm neighbour and thus have distance ten. At most one can have $q_v=3$. The sum of the products would be at least four, exceeding two. This does **not** apply the identity $q_v=5-2p_v$ for zero energy.
* If $e=0$, each cubic has either one mark and three contacts or two marks and one contact. The $2t-x$ one-mark cubics are a contact clique, hence at most four; no two are arm neighbours or share an arm neighbour.

There are therefore no cycles. The paths, counting isolates, have at most four vertices when $e=2$ and at most three when $e=0$. Their number is $(l-t)/2$ by summing shortfalls from degree two, so $t\le2(l-t)$ and at $e=0$ also $2t\le3(l-t)$. Furthermore, if $t>2(l-t)-3$ no isolate fits even at the bound of four vertices per path. Then $l_v\le2$ throughout, so if $i=j=f=0$ the stronger deficit bound $D\le l-x$ applies. At $e=0$ a K-row with at most two marks or a leaf with at most three would have $q_v\ge4$ and would miss some anchor, so $B\ge3k+4j$.

In the order tested by step, 9 tuples require a square on four degree-two rows, 1,770 fail the mark or path bounds, 35 the clique size bound, 39 the last degree bound, and 872 the stronger deficit bound. Take the remaining 660 through the three-class Gram test of the preceding paper, including the general class $W\setminus T$ when there is a leaf. At $e=0$ require at least $\binom{2t-x}2$ internal cubic contacts. There remain 331 tuples with 11,813 Gram allocations. TABLE.txt lists the counts and maximum number of internal cubic contacts for each tuple reaching this stage.

|$h$|$j$|$k$|$t$|$e$|$l$|Tuples|
|---:|---:|---:|---:|---:|---:|---:|
|16|0|8|12|4|12|35|
|20|0|8|8|0|14 or 16|10 + 16|
|22|0|6|8|4|8|215|
|22|1|4|9|4|9|17|
|26|0|6|4|0|8, 10 or 12|11 + 13 + 14|

All have $i=f=0$. No tuple is asserted realizable.

### 1.2. The $e=4$ cases

Here $l=t$. The following argument is the path charge from the short proof at 98af8fd0fb0295458756c44fc9d9bd4b342e320c, Section 4.2, applied to the new ranges. Let $z$ count zero-mark cubics, $r$ those with one mark and three contacts, $s$ those with at least two marks. A zero-mark cubic must have three contacts since $d_v\le4$. Thus $z+r\le4$, and $s\le z$ by $x\le t$. All cubic vertices outside the $r+s$ groups have $d_v\ge2$, so within that complement none has two arm neighbours by the three-row bound. In the graph induced by all cubics, the $r+s$ groups have at most $2r+s$ arm incidences and there are $2t$ incidences in total. The complement sends at least $2t-2r-s-(t-r-s)=t-r$ incidences to the groups. Thus $t\le3r+s\le3r+z$.

At $h=22$ every Gram allocation has at most one cubic contact edge, so the clique has $z+r\le2$, giving $t\le6$. At $h=16$ equality $t=12$ forces $r=4,z=s=0$. Then $u\le28$ and $\sum_T d_v\ge16$. The four three-contact vertices force six contacts, giving $\|\sum_Tv\|^2\le12(12-16)+12\cdot12-8\cdot6=48$. This contradicts $16^2\le4\cdot48$.

## 2. Signed triples at $e=0$

Write $S=\sum_Wv$. For each H-pair the ordinary half-sum $G_i$ is supported on its three agreement positions, with signs there. We use
$$
 \sum_{i=1}^{h/2}G_i=-S/2.
$$
For $v\in W$ with $m$ mismatches to one signed triple the two distances to that H-pair sum to $18+2m$. Thus zero mismatches are impossible, two force a contact, and a mark requires three mismatches. Three need not force a mark, but **at most one** mark to that pair is possible. Between H-pairs the sum of the four defects $(d-10)/2$ is $1-G_i\cdot G_j$; in particular identical signed triples cannot repeat.

### 2.1. $h=20$: from 380 arm graphs to 47 lists

Here $W$ has eight cubic and eight degree-two vertices; the number of edges between degree-two vertices is $x_0=(16-l)/2\in\{0,1\}$. We give new certificates for these parameters. Use the generation argument of 3101c24304c60ec369cbfba553f5e816e3ec5ddc, Sections 4.1–4.2. There is no component entirely of degree two. Suppress chains through degree-two vertices. Paths have length at most three with at most one of length three; a loop or two parallel edges would give a cycle shorter than six. The compressed graph is simple cubic. Each original component has at least ten vertices: if two cubic vertices are adjacent, expand the edge to depth two on each side using girth and minimum degree two; otherwise each of at least four cubics has three lower incidences. Thus there is just one component.

In cubic.py take the cubic vertices in discovery order, trying later discovered vertices and then a fresh block for new neighbours. Trying roots and orders of discovery only merges graphs by actual relabellings. Use the resulting automorphisms to decorate edges by lengths up to three, testing weighted girth on cycles of at most five edges. This gives 57 graphs with $x_0=0$ and 323 with $x_0=1$.

Translate the first row to zero. The program cuts.cpp assigns signs in each possible column in vertex order, allowing at most one previously assigned neighbour of the same sign and then only if not already matched on such an edge. Thus it enumerates all columns whose equal-sign edges are a matching, necessary since arm agreement sets at a vertex are disjoint. Introduce a nonnegative integral multiplicity for each. Require sum 21 and exactly five agreements per arm. On every nonarm the agreement count plus twice a slack in $\{0,1,2\}$ is eleven (distances ten, twelve or fourteen).

For each graph, duals gives a flag and an integer vector $y$ in sparse zero-based notation. Rows of the system $Mz=b'$ are total, arms in graph order, then nonarms $(i,j)$ in increasing nested order $i>j$. The program h20.py checks $yM\ge0$, including slack columns. For 340 graphs the flag is zero and $yb'<0$. On the remaining 40 faces $yb'=0$, so only variables with zero coefficient in $yM$ may be positive. We discard 33 graphs with an impossible cubic degree three in the induced graph, or two induced degree-two cubics adjacent or with a common arm neighbour, by Section 1.1.

For the seven other faces use rational row reduction, multiplicities before slacks. Each pivot is expressed as a constant and a linear combination of free variables with positive common denominator. Try all free slacks in their three-valued domains. All pivot slacks now have determined values, as checked in the program. Reject nonintegrality or out-of-range values in any determined pivot. Search the remaining free multiplicities from zero to 21. To tighten a bound when the unknown terms of a pivot numerator all have negative coefficients, its current constant part must be nonnegative, and each term alone can subtract at most that constant. Branch on a smallest resulting range. At every solution check all original equations and the actual reconstructed row distances.

|Graph (zero-based)|Free multiplicities|Free slacks|Lists of $W$|
|---:|---:|---:|---:|
|36|0|0|1|
|54|1|0|2|
|55|14|6|42|
|56|14|10|0|
|130|0|1|2|
|336|0|0|0|
|378|0|0|0|

Each of the 47 lists has **no internal marks**. Since $A\le90$ and the total mark degree is 128, at least 38 marks must run between $W$ and the ten H-pairs. Enumerate all signed triples, rejecting zero mismatches to any row. Each surviving triple has three mismatches to **at most four** rows. Call it high if it attains four. The counts of lists with respectively $0,2,4,8,12,16$ high triples are $1,2,8,24,6,6$.

At least eight of the ten H-pairs must be high. If exactly eight are, the other two must each have three such rows. If at least nine are, the last must have at least two. The high triples are distinct. Test the required vector sum of Section 2 for every eight- or nine-subset of highs, respectively testing two further triples of level three by subtraction or one of level at least two. For the final choices repetitions are harmlessly allowed. The script applies the integer linear map $G\mapsto\sum_j 64^j G_j$ to this equality: failure is conclusive without any injectivity assumption. **No sum works.**

### 2.2. $h=26$: the rigid three columns

Now $W$ has four cubic and six degree-two vertices. Every Gram allocation has zero internal marks and contacts in $W$, and $x+B\ge25$. There are twelve arms, so
$$
 \|S\|^2=10\cdot30-24\cdot12=12,\qquad
 v\cdot S=30-12\delta_v \quad(v\in W).
$$
Since its entries are even, $S$ has exactly three entries of absolute value two. The cubic products are $-6$ and the degree-two products $+6$, so on those three slots all cubics agree, and all degree-two rows are opposite. In particular no degree-two vertex has two degree-two neighbours, and similarly no cubic has two cubic neighbours: their arm agreement sets would meet. There is no component consisting only of degree-two vertices. Suppression now has path lengths at most three. Loops are impossible. Parallel edges would require two paths each of length three, using four degree-two vertices. These use both possible internal degree-two edges since $(12-l)/2\le2$. The other two compressed cubic vertices must each be joined to the first two or to each other, with no further parallel pair possible. In a simple graph on the remaining edges the other two both need to be adjacent to both first vertices, which have only one free incidence each. A third parallel edge on the first pair is also forbidden by girth. Thus the compression is $K_4$.

The six lengths sum to twelve. Its four triangles each have length at least six, and the sum is 24, so all four have length six. Comparing triangle sums gives equal lengths on opposite edges. Hence the lengths are either three opposite pairs of length two ($l=12$), or opposite pairs of lengths one, two and three ($l=8$), unique up to relabelling.

Translate the first cubic to zero. The three special columns are now fixed. In every other column exactly five of the ten entries are ones. For $l=8$ the four cubics have two internal arms, so their sum has squared norm $4\cdot24-2\cdot24=48$, exhausted by the three fixed columns. Thus every other column has exactly two ones among the cubics in this case. Enumerate all columns obeying these conditions and the matching constraint on arms. Fit all pairwise distances by rational elimination. For $l=8$ the twelve possible columns give an inconsistent system. For $l=12$ all eighteen columns must occur once. The resulting $W$ is given in H26.txt.

For this list, each allowed signed triple has three mismatches to at most two rows. There are 102 such level-two triples on 37 distinct supports. At least twelve of the thirteen triples must have this level since there are at least 25 cross marks. On $W$ the total contact degree is $4\cdot5+6\cdot8-2(x+B)\ge16$, using $x+B\le26$ by the same two-mark bound. With no internal contacts, this leaves at most eight inside $H$.

Two supports meeting evenly force at least one contact by the cross-defect identity: the sum is odd and cross defects are zero, one or two. Equal supports force at least two. Indeed among the 32 rows outside the two pairs some row has no contacts to either pair (only 24 contacts in all). It has an odd number of mismatches on each triple. On the same support the triples therefore differ evenly, and not in zero positions, so in two positions. Then each endpoint of the second pair has two mismatches to the first triple and forces a contact.

In h26.py choose twelve supports **allowing repetitions**, with cost two on equality, one on even intersection otherwise, zero on intersection one. Charge each unordered pair once. Sort choices by cost to the already selected multiset. Branch on the first selected choice in that order, retaining it as an option for repetition, updating the costs on that suffix and re-sorting. If the first cost times the number still needed exceeds the budget, stop since future costs are nonnegative. In 1,213 calls no multiset fits eight. This finishes the proof.

## 3. Replay

Run **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum and cmp. It rebuilds the full arithmetic, 380 graphs, allowed columns, exact dual and face checks, all 47 reconstructed lists and both signed-triple tests. H20.txt lines beginning W are list number, graph number, high count and the sixteen row masks; the low bit is the first column. Optional search-duals.py documents how the dual vectors were found with numerical optimization; verification neither runs it nor uses any floating-point arithmetic.
