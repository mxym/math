# Exactly four distance-20 pairs: excluding column energy 92

**Theorem.** In an even binary code of length 21, size 44 and minimum distance at least ten with **exactly four** unordered distance-20 pairs, the column energy $K$ is at most **84**. This does **not** exclude four pairs, or improve the unconditional upper bound of 44.

We use the preceding results with these README SHA-256 values and their stated dependencies:

* Four92: d7beae08a6456ff0b53cd726f2752886fd0c0d186f3e2216b12dea05a312aaaa (commit abd63f2778a88ced18a538cff535ec18a175ae85).
* Four100: d1157fade0bb4064f0122c43be70b80e2ef08606fe0e0f624b23b9a6e088fcc0 and Four108: 7d5afe58d9755a92f9344a3429771ea937a3b54d89e4566b9f709802c5fd63e7 (commit d4bf565dc8279714fbfb5506d689b38e16950fa1).

These give $K\le92$ and $K\equiv4\bmod8$. We suppose **$K=92$**. The new programs use no old output as input. In particular none of the thresholds below rely on a five-pair extension.

## 1. Accounting

Write $V$ for the 44 sign rows (zero positive), $U=[\mathbf1,V]$, $U^\top U=44I+2P$ and $K=\sum_{i<j}P_{ij}^2$. For distinct rows let $D=(d-10)/2$, calling edges of defects one to four contacts, marks, arms and H-pairs. Each triangle has defect sum at most six. Delete the four pairs of defect five, leaving $Z$ of size 36. All following degrees count within $Z$, unless specified otherwise.

Write $h=2s$ for the H-endpoints, $W$ for the other $w=36-h$ rows and $i,j,k,t,f$ for counts on $W$ of arm degrees zero through four. We call a vertex of degree three cubic. For each row let $\delta_v,\eta_v,p_v,q_v$ be its arm degree, H-indicator, mark degree and contact degree. The arm neighbours of one vertex have pairwise disjoint agreement five-sets, and a degree-four star is an entire component. By Four108 Sections 1–2, with $a=\frac12\sum_Z v$, $e=\|a\|^2$ and $b=3i+2j+k-f$,
$$
\begin{aligned}
&j\ge4f,\qquad b,e\text{ even},\qquad
d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,\\
&P_*=\sum_Zp_v=48+3b+3h,\qquad q=\sum_Zq_v=84-3b-h-e .
\end{aligned}
$$
Thus $q$ is **ordered**; $E=q/2$ is the number of actual contact edges. At a cubic vertex let $l_v$ count its arm neighbours of lower degree; put $l=\sum_{\rm cubic}l_v$, $N=j+2k-4f$. Then $0\le l\le\min(N,3t)$, $l\equiv N\bmod2$. A cubic vertex with $l_v=0$ is called full.

**Girth.** As before, an arm triangle is impossible and an arm pentagon would have exactly one agreement at each slot (odd and never consecutive), instead of 25 agreements. An arm square would be an isolated component, by the vanishing of the sum of its four sign rows. Every outside word has exactly one contact to it and no other positive defect there. Thus $b\ge4$, $q\ge64$, so $b=4$ or 6 and $h\le8$ or 2 respectively. In the first case all other vertices off H are full. In the second case they are cubic except for either two degree-two vertices or one leaf. The mark bound on cubic vertices in Four108 Section 2 applies here since none is on a square: $p_v\le3$, $p_v\le l_v$ when $p_v\ge2$, hence the cubic sum is at most $t+\lfloor2l/3\rfloor$. At $b=4$ we obtain $60+3h\le32-h+5h$, impossible. At $b=6$ the extra noncubic vertices contribute at most twelve marks, $l\le4$, and $66+3h\le32-h+2+12+5h$ is impossible. Thus girth is at least six. We also use Four100 Section 1's exclusion of $(i,j,k,t,f)=(0,0,6,2,0)$, which depends only on sign distances and girth.

## 2. New local tests

### 2.1. Adjacent full vertices

At **$q\le66$** no two full vertices with marks can be arm neighbours. Use the sixteen-anchor generation of Four92 Section 2.2 (charts.py edge and edge.cpp here), with all 34 starting lists. The score required for the remaining 20 vertices is now $2\cdot20-33+c=7+c$, where $c$ counts contacts internal to the sixteen. The prior last-word, positive-weight test is unchanged. There are 2,393,171 lists and 7,467,531 calls, leaving **207** lists to check further.

For any set of fixed rows including zero, generate possible deleted pairs as follows. Their endpoints have distances ten or twelve to all fixed words and at least one endpoint has weight ten (the sum of distances to zero is at most 22). From that endpoint complement all but one bit. The retained position must be a disagreement with each fixed row at distance twelve, and this suffices; a distance ten gives ten or twelve in either case. Keep one order. Require all interpair distances ten or twelve. In edge.cpp enumerate against the initial eleven rows then filter against the final five. Take all four-pair cliques by last-choice recursion, intersecting with compatible exterior rows at each step. For the exterior rows use the same original universe against the eleven rows as in Four92, **without** the score cutoff, enforcing at least ten but not twenty to all five others. Each exterior word must have distances ten or twelve to both ends of each deleted pair. Demand twenty mutually compatible exterior rows (at least ten, not twenty) by another last-choice recursion. The program records 3,811,448 four-pair choices reaching the last step, 3,470,704 with at least twenty available rows, no hits. Consequently for $q\le66$ the cubic mark sum is at most $\lfloor(3t+5l)/6\rfloor$ as in Four92 Section 4.

### 2.2. Degree-two neighbourhoods

Call a degree-two vertex with both arm neighbours cubic a TT root. Use these tests:

| Root marks | Neighbour degrees | Grandchildren taken | Raw | Reduced | Test |
|---:|---|---|---:|---:|---|
| 6 | both at least 2 | 1,1 | 2,940 | 1,175 | impossible at $E\le13$ |
| 5 | 3 and at least 2 | 2,1 | 23,498 | 10,240 | impossible at $E\le13$ |
| 4 | 3,3 | 2,2 | 421,150 | 18,986 | TT4 below |
| 5 | 3,3 | 2,2 | 5,688 | 1,043 | TT5 below |

These rows concern **exact** root mark counts. TT roots have at most five marks by Four108 Section 3.2. Translate the root to zero; its neighbours agree on disjoint five-blocks $X,Y$. Every mark agrees with the root on seven slots, using at most one in each block and meeting any other such seven-set in at most two. The generators gen.py and gen5tt.py append one set at a time, choosing counts in cells of identical prior incidences within the three parts $X,Y,(X\cup Y)^c$ and taking initial slots there. This covers all choices up to permutations fixing the current list. At each step take a minimum over row permutations and sort columns within each part. A grandchild through $X$ has weight ten by the triangle bound, and support $X$ plus five outside slots, meeting $Y$ at least twice and every mark agreement set at least three times. Siblings have disjoint outside sets. Try all such supports on each branch and require all cross distances at least ten.

The reducers identify lists only via actual row and column maps: exchange branches where their chosen roles agree, permute the marks, swap siblings and sort the full column patterns (zero root implicit). Pruning maps first to those minimizing the child-and-mark key cannot equate inequivalent lists: equality of final full keys itself gives the equivalence. In the 2,1 test never exchange branches. Keep a literal input representative.

For an anchor list of size $a_0$ with $c$ internal contacts, suppose $n$ chosen exterior words have at most $Q$ more contacts, including those to anchors. A largest clean subset, with no contacts to the anchors or each other, has size $s'\ge n-Q$. It requires at least $(2n-2s'-Q)_+$ mutually clean exterior words each with exactly one contact to the anchors or the subset. Indeed every omitted word has a contact into this union, and if $j'$ have just one, with $u'$ contacts among them, then $Q\ge j'+2(n-s'-j')+u'$. Delete one endpoint per such internal contact. All tests also require minimum distance and forbid twenty within $Z$.

* For low.cpp the first two rows each have $a_0=11,n=25,Q=13-c$. Exterior words weigh ten or twelve; forbid eighteen to anchors on arms and sixteen to the exhausted cubic child in the 2,1 test. The root's marks and arms are exhausted. No clean set passes the stated test.
* For two.cpp the last two rows have $a_0=7+p$ with $p=4,5$ respectively. The exterior rows under consideration must have distance ten to the root. Forbid eighteen to the arm anchors and further sixteen to either child. The initial block counts of a weight-ten row are thus two through four in each block, with a contact for a count of three. Ignore rows with two or more contacts to anchors when forming the two pools. Use the following exact numerical cutoffs:

| Test | Maximum clean size searched | Required minimum size | Required one-contact clique |
|---|---:|---:|---:|
| TT4 | 23 | $5+c$ | $(28-2s'+c)_+$ |
| TT5 | 23 | $3+c$ | $(26-2s'+c)_+$ |

Here $c$ counts **unordered contacts within the anchors**, not all contacts among the 36. Both tests give zero completions. More precisely they rule out any compatible set containing the anchors that meets these clean and one-contact requirements and can be completed to the full code. At every clean size in range enumerate as in Four108 Section 3.1: remove $d-1$ independent sets when $d$ more choices are needed, then branch on the first remaining choice used, preserving the removed sets as possible neighbours. On adding a clean vertex retain its clean neighbours in the old one-contact pool and contact neighbours in the unrestricted old clean pool. In two.cpp choose the lexicographically first maximum clean set in increasing pool indices. A one-contact word hitting a clean member must have larger index than that member by exchange. In a mutually clean set of these words no two can hit the same clean member, or its replacement by both increases the size. At most $s'$ such words can therefore contribute. Test the one-contact clique by last choice.

At a successful local test in two.cpp use just the anchors and clean set as fixed rows in the deleted-pair test of Section 2.1. For any compatible four pairs require a completion to 36 undeleted words using rows of weight ten or twelve, compatible to fixed rows and mutually (at least ten, not twenty), and at ten or twelve to each deleted endpoint. These are necessary conditions even when the local test deliberately ignored certain rows. The terminal files give all counts.

**Consequences.** With $\tau$ root contacts, discard their other endpoints (none is an anchor since grandchildren have weight ten). This leaves $n=36-a_0-\tau$, $Q=E-\tau-c$ on words of weight ten. For TT4 at $E\le20,\tau\le2$ the two cutoffs apply. For TT5 they apply at $E\le20,\tau\le2$ or $E\le21,\tau\le1$. If the largest clean size exceeds 23, choose any 23 clean words. At that size the lower size cutoff holds and the required one-contact clique is empty: charges.py explicitly checks that $c\le4$ for TT4 and $c\le2$ for TT5 on every representative. No exchange condition is needed in this truncation.

## 3. Integer screen

Use Four100 Sections 1–3 and Four92 Sections 1–4 with the totals of Section 1 here. In screen.py the domain is all even $0\le h\le36$, every nonnegative $i,j,k,t,f$ summing to $36-h$ with $j\ge4f$ and $b$ even, every even $e$ from 0 through $84-3b-h$ and every allowed $l$. As there, $A,y$ count mark and contact degrees in H, $x,u$ on cubic vertices, $B,R$ on all remaining vertices (so $A+x+B=P_*$ and $y+u+R=q$); $r$ counts contact edges internal to H. Use the full ranges and the norm and closed-star tests of Four100 Sections 2 and 3.2. In particular the off-H sum norm bound is
$$
w(w-16)+12b-8(P_*-2A)_+-8(E-y+r).
$$
If $g>0$, write $M(g,e,n)$ for zero when $e<g$, for $n$ when $e\ge g^2$, and otherwise $\min(n,\lfloor20e/(g^2-e)\rfloor)$. This bounds either the number with $d_v\ge g$ or with $d_v\le-g$ in a class of size $n$: for $m$ such rows use $g^2m^2\le e\,m(m+20)$.

The changes to the inputs of Four92's integer screen are:

1. Apply the full-mark nonadjacency at $q\le66$ instead of 60 (Section 2.1). Keep the small-$q$ cubic restrictions, the H-pair mark cap of ten, reduced to nine when $q<\max(h-2,2h-24)$ or $q\le40$, and to eight at $q\le36$.
2. In kmax the counts of degree-two vertices with at least four, five and six marks are bounded by $k,M(4,e,k),\min(v,M(8,e,k))$ respectively, where $v=N-l$ is the remaining lower incidence count. At most $v$ are not TT. By Section 2.2, at $q\le40$ a TT vertex with four or five marks has at least three contacts. Cap the four- and five-mark counts also by $v+\min(\lfloor R/3\rfloor,M(g,e,k))$ with $g=6,10$ respectively; use $q$ as an initial upper bound for $R$. At $q\le42$ a TT vertex with five marks has at least two contacts; use also $v+\min(\lfloor R/2\rfloor,M(8,e,k))$ for the five-mark count. These follow from $d_v=16-4p_v-2q_v$ at degree two.
3. Apply the subset test of Four100 Section 3.2 up to $q=40$ rather than 32: in the set of $F$ degree-two vertices with at least four marks, at least $F-\lfloor R/3\rfloor$ touch a lower neighbour. There are only $v/2$ lower-to-lower arms outside four-stars, so $(F-\lfloor R/3\rfloor-v/2)_+$ arms must be internal to this set. The same norm bound applies.

The initial, cap, coarse, H and row counts are 61,071; 13,334; 4,044; 145,562; 35,934. The last rows are disposed of in the following order. Programs assert applicability, not just a count of successful rows.

### 3.1. $q\le26$: 18,445 rows

All have $i=f=0$. Let $z$ of the $j$ leaves have a degree-two neighbour, using $z$ of the $N-l$ lower incidences on their leaf ends alone. At $q\le18$ the cubic bounds of Four92 Section 4 apply with $j-z$ exceptional leaves instead of $j$, since none of these $z$ touches a cubic vertex. In particular
$$x\le\min(t+2(j-z),\ \lfloor l/3\rfloor+2(j-z)),\qquad 2x\le t+l+2(j-z).$$

Let $V_5$ be the number of degree-two vertices with at least five marks. At most $z$ have a leaf neighbour. Every other one has exactly five marks and both neighbours of degree two, by the first two tests of Section 2.2. At most $z$ vertices have six marks. Test
$$
0\le V_5\le\min(k,z+\lfloor(N-l-z)/2\rfloor),\qquad m=(V_5-z)_+ .
$$
On any $m$ of these vertices without leaf neighbours, $d_v\le-4$ and all $2m$ arm incidences belong to the $(N-l)/2$ lower-to-lower edges. Therefore
$$
16m^2\le e\big[m(m+20)-24(2m-(N-l)/2)_+\big].
$$
On the $j$ leaves the mark total is at least $J=B-4k-V_5-z$, so $J\le j\min(10,\lfloor(22+e)/4\rfloor)$ and $(4J-22j)_+^2\le e\,j(j+20)$. Function low tests every $z,V_5$; no row passes.

### 3.2. H-anchor contact excess: 16,535 rows

Set aside the six all-H rows for Section 5. At $q\ge38$ use the following aggregate strengthening of the deletion test of Four92 Sections 3–4. For one H-pair with nine or ten marks, fix the pair and its marks as anchors. They have no internal contacts. On the 25 or 24 exterior vertices no set of seven or four respectively can be clean to the anchors and mutually clean. Thus one must delete at least $L=19$ or $21$ exterior vertices to cover all contacts.

Consequently, for this anchor set,
$$
\sum_{v\ {\rm exterior}}(q_v-1)_+\le3(E-L).
$$
Indeed while an exterior vertex has current contact degree $d\ge2$, delete it. This saves $d-1$ deletions compared with charging one per edge and reduces the left side by at most $(d-1)+d\le3(d-1)$. When none remains the left side is zero; cover each remaining contact by one exterior endpoint. The total saving was at most $E-L$.

Try each possible number $n_{10}$ of ten-mark pairs:
$$
(A-9s)_+\le n_{10}\le\min(\lfloor A/10\rfloor,s),
$$
requiring $n_{10}=0$ if $q\le40$. If $n_{10}>0$, Four108 Section 2 gives $y\ge h-2-\min(s-1,10)$ since at least that many H-endpoints must have a contact to the pair or its marks. Select $n_9=(A-8s-2n_{10})_+$ nine-mark pairs, possible by the mark sum. Put $g=n_9+n_{10}\le s$. Sum the preceding inequality over these $g$ anchor sets. A vertex occurs in at most $p_v+\eta_v$ of them. For a class of size $M$ and contact sum $Z'$ with $d_v=d-4p_v-2q_v$ and mark cap $p$, take
$$
C=(Z'-M)_+,\qquad C\gets\max(C,Z'/2)\quad\text{if }e=0,\quad 4\mid d .
$$
This bounds the class contact excess from below since the latter condition forces even contact degrees. Vertices contributing to excess have $q_v\ge2$. Thus require
$$
\sum C\left(g-\eta_v-\min\left(p,\left\lfloor(d+e-4)/4\right\rfloor\right)\right)_+
\le3[n_9(E-19)+n_{10}(E-21)].
$$
Here use $(M,Z',d,p,\eta_v)=(h,y,20,10,1),(t,u,10,3,0)$, and also $(k,R,16,6,0)$ **only** if $i=j=f=0$. Function htest rejects 16,535 rows.

### 3.3. Two small orders and two simultaneous-saturation cases

* Six rows have $w=4$ and at least four arms, contradicting girth.
* In 28 rows $w=10$, $j=1,k=4,t=5,i=f=0$, $b=6$. For $S=\sum_Wv$ we have $\|S\|^2=12-16p_W-8q_W$ where $p_W,q_W$ are **edge** counts of marks and contacts within $W$. Thus there is no such mark and at most one contact. The entries of $S$ are even, so $\|S\|_1\le6$, but the leaf has scalar product at least $30-12-4=14$ with $S$.
* In 23 rows $h=16,k=8,t=12,l=16,e=2,q=42,B=32,u>t$. All eight degree-two vertices are TT roots with four marks each (their cap by $e$) and at most one contact each.
* In three rows $h=10,k=8,t=18,l=16,e=6,q=44,B=40,R=0,u>2t$. All eight are TT roots with five marks each and no contacts.

For the last two bullets there are no other vertices off H. Fix a cubic vertex with at least two or three contacts respectively, by $u$. It belongs to at most six of the eight TT anchor lists. Indeed, it can be a mark for at most $p_v$ roots, a child for at most $l_v$, and a grandchild for at most $2(3-l_v)$ (through its cubic neighbours). Here $p_v\le l_v$, including full vertices by the $q\le52$ test of Four100. Choose a TT root for which this vertex is exterior.

In the four-mark case discard that vertex and the root's contact if any. If these discards coincide or there is no root contact, this leaves 24 exterior words with $Q\le19-c$. Otherwise at least three distinct contact edges disappear: two at the chosen cubic vertex and the root contact edge, not incident with that vertex. There are then 23 exterior words with $Q\le18-c$. Either case gives the TT4 cutoffs. In the five-mark case discard just the chosen cubic vertex, leaving 23 exterior words with $Q\le19-c$, giving the TT5 cutoffs. In all cases the retained words have weight ten relative to the root, and the full code itself supplies the completion. Section 2.2 excludes both cases.

## 4. Arm graphs and signed cuts: 888 rows

Here $i=j=f=0$ and the number of arms joining two degree-two vertices is $x_0=(2k-l)/2$. The following table exhausts the remaining rows off H.

| $t,k,x_0$ | Screen rows | Graphs | Zero faces | Reconstructed $W$ lists |
|---|---:|---:|---:|---:|
| 6,6,0 | 30 | 4 | 2 | 2 |
| 6,6,1 | 6 | 3 | 1 | 1 |
| 8,6,0 | 772 | 18 | 1 | 2 |
| 8,6,1 | 17 | 19 | 1 | 1 |
| 8,4,0 | 2 | 1 | 0 | 0 |
| 10,6,0 | 61 | 212 | 2 | 1 |

### 4.1. From the arm graph to the 257 lists

There is no component entirely of degree two since $x_0\le1$. Suppress chains of degree-two vertices. All paths suppressed to an edge have length at most three, and at most one has length three. Thus there is **no loop or parallel edge**: a loop would give a cycle of length at most three, and two parallel edges one of length at most five. Every component compresses to a simple cubic graph, with at least four cubic vertices. Each original component has at least ten vertices. If it has adjacent cubic vertices, expand to depth two on both sides of this edge: there are at least $2+4+4$ distinct vertices by minimum degree two and girth six. If there are none adjacent, the component has at least three halves as many degree-two as cubic vertices by counting incidences. Since $w\le16$, there is one component.

In cubic.py take the cubic vertices in discovery order. For each current vertex choose any still needed neighbours from already discovered later vertices of residual degree, plus the next block of new vertices. Skip premature component closure. This covers every connected simple cubic graph by renaming on discovery. Reductions use actual vertex relabellings: try all roots and orders of newly discovered neighbours. Keep those mapping the edge set to itself as usable edge permutations. Give one edge length three if $x_0=1$, and give $k-2x_0$ other edges length two, the rest length one. Test that every simple cycle of at most five edges has weighted length at least six; any longer cycle is safe. Only identify decorations by these edge permutations. Expand all paths.

### 4.2. Exact column certificates

Translate the first row of $W$ to zero. Each column is a cut $P$ of the graph, represented by a bit pattern whose first bit is zero. Its monochromatic edges form a matching since incident arms have disjoint agreement blocks. In cuts.cpp assign vertices successively, permitting at most one earlier neighbour on the same side; if there is one, it must not already have a monochromatic edge. Mark both endpoints used for the recursion. This is an exact enumeration of the allowed columns.

For each allowed column introduce a multiplicity $z_P\in\{0,\ldots,21\}$. Write $M z=b'$ with these rows:
* total multiplicity 21;
* for each arm the sum of multiplicities agreeing there is 5;
* for each other vertex pair the sum agreeing plus an individual slack is 11. The slack belongs to $\{0,2,4\}$ since distances in $W$ off arms are ten, twelve or fourteen.

Here $z$ includes the slacks. File DUAL.xz.b64 supplies one compressed integer row vector $y$ per graph, as a flag and zero-based index:coefficient pairs after decompression. The order is the total, then arms as generated, then nonedges $(a,b)$ in nested increasing order $a>b$. Program verify.py checks every entry of $yM$ is nonnegative, including the slack entries, and checks $yb'<0$ at flag zero, $yb'=0$ at flag one. This proves impossibility for 250 graphs. An optional numerical search program is provided only to explain certificate discovery; **no floating-point test enters verification**.

For the other seven graphs every coordinate with positive coefficient in $yM$ must vanish. Keep all original equations on the remaining variables. Use rational row reduction, test consistency, try all free variables in their indicated finite domains and solve all pivot variables exactly; verify integrality, domains and original equations. The zero-based graph indices 0, 3, 6, 22, 35, 45, 154 yield respectively 1, 1, 1, 2, 1, 0, 1 lists. In particular there is no assumption that a zero certificate or feasible real point is a code. Rebuild each $W$ by repeating columns according to the multiplicities; their order is immaterial. Test the original distances directly.

### 4.3. Outside signed triples

For an H-pair take the signed triple of its common positions, i.e. the support and signs of its half-sum $g$. For a row of $W$ with $m$ mismatches on this triple, its two distances sum to $18+2m$. Thus $m\ne0$, and $m=2$ forces exactly one contact. Use this as a cost per signed triple. Do not impose any condition when $m=3$ beyond this lower bound.

For two different H-pairs the sum of their four cross defects is $1-g\cdot g'$. Hence identical signed triples cannot repeat, and even support intersection requires at least one contact: the sum is odd and a cross distance can only be ten, twelve or fourteen. Additionally, for identical supports with exactly two sign differences every endpoint of the second pair has two mismatches to the first triple, so there are at least **two** cross contacts. All these costs concern disjoint sets of edges when charged once per triple against $W$ and once per unordered pair of triples.

With $Q_W$ the number of contact edges already in $W$, the available cost is at most
$$
\frac{84-3k-h}{2}-Q_W,
$$
dropping $e\ge0$. In triples.cpp generate all supported sign choices, excluding zero mismatches. Choose $h/2$ distinct triples by branching on the first used one in the current list ordered by accumulated individual cost. Add its pair penalties to the costs of all later candidates, retaining only choices within the remaining budget, then re-sort. When $r$ more triples are required, break if $r$ times the cheapest remaining individual cost exceeds the budget. In the order of the seven reconstructed lists the node counts are 73, 11,533, 1,531, 73, 73, 19, 28. No selection fits, even before requiring the four deleted pairs.

## 5. All H

Here $E=19,\ldots,24$ and $e=48-2E$. Use the contact graph $G$ of the 36 vertices, its binary matrix $M=I+\operatorname{Adj}(G)$ and the binary label argument of Four100 Section 5. The sparse component bound forces equal rows in $M$ since $36-E/2>22$; thus $\rho=\operatorname{rank}M\le20$. We still have an independent set of size seventeen: Turán gives $B(36,16)=24$ edges as a minimum to avoid one. Equality at $E=24$ would force a union of sixteen balanced cliques, twelve of order two and four of order three. But $e=0$ then forces all degrees even. Thus Four100 Section 5.1's common-difference proof applies: every equal-row pair has the same nonzero label difference $\Delta$, and no row occurs more than twice. A connected component with $n$ vertices, $m$ edges and rank $r$ has cost $c=m-n+r$; these sum to $E-36+\rho\le E-16$. Except for isolated vertices and edges we have $m\le2c$ by the sparse component bound (triangle components are forbidden). Hence at least $32-E$ isolated edges occur, impossible at $E=24$ by parity and sufficient at $E=19$ for the quartet argument below.

### 5.1. The sign at rank twenty

On the 22-dimensional binary label space of $(b,c,x)$ with $x$ of even weight in 21 coordinates, put $F(b,c,x)=bc+|x|/2\bmod2$. Its nondegenerate polar form $B'$ is the label Gram form plus $bb'$. The labels $\lambda_x=(1,|x|/2,x)$ are singular; the Gram form on them has matrix $M$. Their nonzero singular difference $\Delta$ from equal rows is perpendicular to them all in both forms and has first coordinate zero. At $\rho=20$ the span is exactly $\Delta^\perp$ for $B'$: it has dimension at least 21 because of this radical element, and lies in the 21-dimensional perpendicular.

The total signed sum of $(-1)^F$ on the full space is $2\operatorname{Re}(1+\mathrm i)^{21}=-2^{11}$. The terms outside $\Delta^\perp$ cancel by translation by $\Delta$. Inside, each pair of translates contributes twice its common sign. Therefore the signed sum on the 20-dimensional quotient by the line of $\Delta$ is **$-2^{10}$**. The map from the 36-dimensional binary space of subsets of rows onto this quotient has kernel dimension sixteen. Consequently at rank twenty
$$
\sum_{S\subseteq Z}(-1)^{\binom{|S|}2+E_G(S)}
=\sum_{S\subseteq Z}(-1)^{F(\sum_{x\in S}\lambda_x)}
=-2^{26},
$$
where $E_G(S)$ counts induced edges.

### 5.2. Component accounting

Now $20\le E\le23$. For a connected component with $n\ge3$ take $c\le7$, so $m\le14$, $n\le15$. As in Four92 Section 5.1, $r\ge3$ and $n\le2^r$; hence $m\le n+4$. In components.cpp generate connected graphs by growing every tree through all leaf attachments, reducing only by actual rooted-tree isomorphisms, then adding arbitrary missing edges up to the indicated limits. Screen by $2^{n-m+7}\ge n$, actual binary rank and absence of triple rows. This is the same proof of coverage as Four92, now with the larger cost bound. Among 65,938,550 trials we record 331 distinct signatures
$$
(n,m,r,\#\text{odd degrees},\text{maximum degree},Z_0,Z_1),
\qquad
Z_b=\sum_{\substack{S\subseteq V(G_0)\\ |S|\equiv b\bmod2}}
(-1)^{\binom{|S|}2+E_{G_0}(S)}.
$$
The complex numbers $Z_0+\mathrm iZ_1$ multiply over disjoint unions, by writing them instead as the sum of $\mathrm i^{|S|}(-1)^{E_{G_0}(S)}$. The real part plus imaginary part of the product is the sum in Section 5.1. For isolated vertices and edges use $1+\mathrm i$ and $2+2\mathrm i$ respectively.

Program signatures.py takes every multiset of the nontrivial signatures within cost $E-16$, filling the remaining edges by isolated edges and the remaining vertices by isolates. If all cost is used then $\rho=20$ and Section 5.1 applies. With at most twelve isolated edges only one signature multiset remains: $E=23$, twelve isolated edges, three isolated vertices and a component of signature $(9,11,5,2,8,-64,-64)$. No uniqueness of a graph is needed.

Here $e=2$. A vertex of degree eight has $p_v\le1$ by $|20-4p_v-16|\le2$. At least six H-pairs have nine or ten marks since $P_*=156=18\cdot8+12$. The vertex belongs to at most two such anchor sets, so choose one for which it is exterior. Discard it and one exterior endpoint of each remaining contact, losing at most $1+15=16$ exterior vertices. This leaves at least nine clean vertices in the nine-mark case or eight in the ten-mark case, contradicting Four92 Section 3.

### 5.3. At least thirteen isolated edges

Apply Four100 Section 5.2 matching just these isolated edges. There are at least four quartets, i.e. pairs of H-pairs translated by the common difference. The intersection argument still works since $E\le23<32$ supplies a common contact-free row. Distinct quartet centres cost at least sixteen in energy against $e\le10$. With identical or mixed centres, six quartets leave no room for the at least two exterior H-pairs with one matched endpoint. Five need at least fifteen further contacts against $E-10\le13$, and four at least twenty against $E-8\le15$. Thus all-H is impossible. This completes the exclusion at $K=92$.

## 6. Reproduction

Use a fresh directory, Python 3.10+ (standard library), GNU C++20 with 64-bit unsigned long long, sha256sum and cmp. Keep assertions enabled. Run **sh replay.sh** for the whole new calculation. For separate stages:

* **sh replay.sh short**: integer screen, component census, all 257 graphs, cuts, integer certificates, zero-face reconstruction, signed-triple extensions. Compare STRUCTURE and SHORT.txt. This checks the deductions conditional on the local tests, not those long tests.
* **sh replay.sh charts**: reconstruct the local chart inputs, including all raw and reduced lists. Compare CHARTS and check the internal-contact bounds. Run before the next commands in the same directory.
* **sh replay.sh local**: adjacent full vertices, two low-contact tables, TT5.
* **sh replay.sh tt4**: the long TT4 test, in nineteen ranges. To run one range instead, e.g. the first, use **sh replay.sh range 0** with start 0, 1000, ..., 18000. Indexing is zero-based, upper endpoint excluded. Ranges partition the 18,986 representatives. All terminal files are compared byte for byte; progress on stderr is not a terminal count.

The optional search-duals.py uses NumPy and SciPy with arguments cubic.txt cuts.txt and writes a candidate table to stdout. Different solvers may supply different weights. This script is outside replay; the checked data are integers and the face solver uses the standard-library Fraction class.
