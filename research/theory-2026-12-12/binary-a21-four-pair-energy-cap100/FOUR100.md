# Exactly four distance-20 pairs: excluding column energy 108

**Theorem.** In an even binary code of size 44, length 21 and minimum distance at least ten, suppose exactly four unordered pairs are at distance twenty. The column energy $K$ defined below is at most **100**. This is conditional on four such pairs. No reduction of the unconditional upper bound 44, or exclusion of four pairs, is asserted.

Use **Four108**, README SHA-256 7d5afe58d9755a92f9344a3429771ea937a3b54d89e4566b9f709802c5fd63e7, with its explicit earlier inputs. The present package is the next step, not a change to those inputs. Four108 gives $K\le108$ and $K\equiv4\bmod8$. We assume $K=108$ and derive a contradiction.

## 1. Setting and local tests

Take the 44 sign rows $V$ (zero bit positive), $W=[\mathbf1,V]$, $W^\top W=44I+2P$, and $K=\sum_{i<j}P_{ij}^2$. For distinct rows let $D=(d-10)/2$. Edges of defects one through four are called contacts, marks, arms and H-pairs. Three defects on a triangle sum to at most six. Delete the eight endpoints at defect five, leaving exactly **36 words** in $Z$. All degrees below are in $Z$. The $h=2s$ H-endpoints have no arms. Among the other $w=36-h$ vertices let $i,j,k,t,f$ count arm degrees zero through four. For each vertex let $p_v,q_v$ count marks and contacts. Use the notation and identities of Four108 Sections 1–2:
$$
\begin{aligned}
a&=\tfrac12\sum_Z v,\qquad e=\|a\|^2,\qquad
d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,\\
b&=3i+2j+k-f,\qquad
P_*=\sum_Zp_v=52+3b+3h,\qquad q=\sum_Zq_v=76-3b-h-e .
\end{aligned}
$$
Here $\delta_v$ is the arm degree and $\eta_v$ the H-indicator. In particular $q$ counts **ordered** pairs; the total contact-edge budget is $q/2$. The numbers $b,e$ are even and $j\ge4f$. For a cubic vertex $x$ let $l_x$ be its number of lower arm neighbours, $l$ the sum over all cubic vertices, $N=j+2k-4f$. Then $0\le l\le\min(N,3t)$ and $l\equiv N\bmod2$.

**Girth here.** The no-square calculation at $K\ge116$ needs one additional step. An arm four-cycle would still have sign sum zero, thus one contact per outside row and no further marks or arms there. It gives $b\ge4,\ q\ge64$, forcing equality in both and $h=e=0$. All 32 other vertices must now be cubic: any further $i,j,k$ or $f$ would raise $b$ since $j\ge4f$. All their neighbours are cubic, so Four108 Section 2 bounds each of their mark degrees by one. This contradicts $P_*=64$. There are no triangles. In a five-cycle each coordinate agrees along an odd number of edges, and on at most two since incident agreement blocks are disjoint. This would give 21 agreements instead of 25. Thus the arm girth is at least six, as needed for all rooted charts used below.

**Eight off-H vertices with $(k,t)=(6,2)$ are impossible.** The nine-edge graph would have minimum degree two, so would be connected by girth. Suppressing degree-two vertices gives either two cycles joined by a path (too many vertices), or three paths joining the two cubic vertices. Their lengths sum to nine and each pair of lengths sums to at least six, so all have length three. Let $T_i,L_i,U_i$ be the successive agreement blocks on path $i$. The endpoint agreement set is $B=T_i\triangle L_i\triangle U_i$, of size $15-2r\le11$ where $r=|T_i\cap U_i|$ is common to all three. The $T_i$ are disjoint, as are the $U_i$. Outside $B$ the blocks $T_i,U_i$ have just the same $r$ slots. Hence $T_i\cap U_j$ is in $B$ for $i\ne j$. Translate the first endpoint to zero. The words with supports $\overline{T_i}$ and $B\triangle U_j$ have distance $16-2r-2|T_i\cap U_j|$, so $|T_i\cap U_j|\le3-r$. The six outer blocks use at least $6(5-r)-6(3-r)=12$ different slots of $B$, a contradiction.

### 1.1. Degree two

At a degree-two root with both arm neighbours cubic we use Four108 Section 3.2, including **all** charts without the distinguished-side requirement. Six marks are impossible. With $q\le32$, four or five marks force at least three contacts at the root. In the five-mark case this holds through $q\le34$: with at most two root contacts, delete two nonanchors as there, taking those contact neighbours first. The anchor cost is at most two. Thus at most $17-2=15$ unordered contacts need be allowed on the resulting 34 words, with the root free of contacts. This is exactly the earlier five-mark test. The four-mark test on 34 words uses **14**, not 15.

### 1.2. Cubic roots

A full vertex is cubic with three cubic arm neighbours. The following are new runs; in particular the old 34-word extension budgets for any charts are not used.

* At $q\le52$, a full vertex is unmarked. Use the sixteen charts and marked.cpp from Four108 Section 3.3 **at budget 26**. There are 25 exterior words, with the one-contact requirement of Section 3.1 there. Even the empty clean set is tested where needed. There are 72,513,012 clique calls and zero hits.
* At $q\le28$, a cubic vertex $x$ with no degree-one neighbour satisfies $2p_x\le1+l_x$. For $p_x=1$ the first test suffices. For $p_x=2$ the old local argument gives $l_x\ge2$, and we now exclude $l_x=2$, i.e. arm-neighbour degrees $(3,2,2)$. For $p_x=3$ all three must be lower and we now exclude $(2,2,2)$.

For these last two cases translate the root to zero. In addition to it take its three arm neighbours, all their further arm neighbours (four or three, respectively) and its two or three marks, in that order: ten anchors. The mark agreement seven-sets use a different slot per mark in each block, and omit disjoint pairs among the six residual positions, so they normalize to the list in marks.py. A grandchild support contains the whole home block and five further slots, meeting each other block at least twice, and meets every mark agreement set at least three times. For the first case take two such supports with disjoint outside parts on the cubic branch. Take one support on each remaining branch. Test all interbranch distances and sort columns in each class of block and mark incidences. The resulting 124 and 60 charts are reduced to 35 and 3 respectively by branch permutations preserving branch sizes, sibling exchanges, mark permutations and column permutations. Each map is checked on every entry by reduce.py. The maps give one-based source, representative index and source of the representative, then the ten row and 21 column images (zero-based).

The program stars.cpp uses the clean and one-contact procedure of Four108 Section 3.1 without its optional lexicographic restriction. There are 26 exterior words, $B=14$ unordered contacts allowed **including** anchor contacts, and the residual budget is $Q=14-c$ after subtracting their actual count $c$. The root has exhausted its marks and arms, so exterior words weigh ten or twelve. The first $10-p_x$ anchors have arms so cannot be on H-pairs. No further arm may reach the first four anchors. Check the remaining distances and retain the clean and one-contact pools, then test all possible largest clean sets of size $u\ge26-Q$ and demand at least $\max(0,52-2u-Q)$ mutually clean one-contact words. For two and three marks respectively there are 4,704,193 and 1,325,475 nodes, eight and zero one-contact clique calls, and zero terminals in either case.

Consequently at $q\le28$ the cubic mark sum is at most $\lfloor(t+l+2j)/2\rfloor$: there are at most $j$ cubic roots with a degree-one neighbour, and for any such root $2p_x\le3+l_x$ by Four108 Section 2. If $t=4,j=0$ and $l=6$ or 8, equality would require every $l_x$ odd, i.e. one or three. The induced cubic graph would have three degree-two vertices and an isolate (a triangle), or two degree-two vertices and two isolates. Neither is possible, so subtract one from this cap in these two cases.

## 2. Contacts into closed arm stars

Let $r$ be the number of unordered contacts internal to H and $z$ the number between H and its complement. On $s$ H-pairs join two pairs if there is a contact between them, giving at most $r$ edges. Write
$$
B(n,b)=b\binom{u}{2}+uv,\qquad n=bu+v,\quad0\le v<b .
$$
By Turán's theorem at least $B(n,b)$ edges are needed on $n$ vertices to have no independent set of size $b+1$.

For a root of degree two or three, discard each H-pair with a contact to the root or any of its arm neighbours. Among the remaining $s'$ pairs take an independent family. Their signed half-sums are supported on agreement triples. For any row free of contacts to such a pair and outside it, the product on the triple is the opposite of the endpoint product, since its scalar product with the signed half-sum is 1 or $-3$. For each pair of triples in the family the four cross defects sum to one minus the scalar product of the signed half-sums, so the intersection size is odd. Equal triples are impossible: their products would have to be opposite by the cross test but equal by the common root. Thus any two meet exactly once.

A triple meets each root arm block oddly since the root and arm neighbour have the same product on the triple. Therefore it uses one slot in each of two chosen blocks and one in the remainder; for a cubic star it uses one in each of the three blocks. Such tripartite triples, pairwise meeting once, have size at most five. If they all contain one slot, the family uses distinct slots in the other two parts, at least one of size five. Otherwise choose two meeting at one slot and a third missing it. At most two triples can miss that slot by the two cross choices between the other entries of the first two triples. At most two through that slot can meet the third. This also proves that at size five the common slot is forced.

Hence $r\ge B(s',5)$. For a cubic root, if $r<B(s',4)$, take five such triples. Each additional retained pair must have at least two contact edges into these five. Otherwise it either enlarges the family or exchanges with one member, keeping the other four triples. Those four have a common slot which any resulting family of five must preserve. The other two blocks each have only one unused slot, forcing equal supports of the exchanged triples. These have odd scalar product, so the sum of the four cross defects is even, contrary to a single contact. Thus in the cubic case also require $r\ge B(s',4)$ or $r\ge2(s'-5)$.

Let $d_2,d_3$ be the minimum numbers $s-s'$ of discards satisfying the applicable tests. An edge crossing from H can affect at most three closed degree-two stars, at most four cubic stars, and at most three stars of both kinds together except at a cubic vertex, where four are possible. Indeed a degree-four centre and its leaves are a separate component. If $u$ is the sum of cubic contact degrees, require
$$
kd_2\le3z,\quad td_3\le4z,\qquad
kd_2+td_3\le3z+\min(u,z).
$$

If $s=5,r=0$ also require $3(t-4z)\le w$. To see this, suppose a closed cubic star free of crossing contacts exists, as it must if $t>4z$. Fix the five H-triples with common slot $c$. Restrict to arm edges between vertices with no crossing contacts, keeping only those whose agreement blocks omit $c$. Such a block has to meet each triple oddly and hence uses one slot of each of five disjoint two-sets. Consecutive blocks are disjoint, so are complements on those ten slots, and the restricted graph has maximum degree two. A path of three edges would have equal first and last blocks, so its endpoints would differ by just the difference of the middle edge. This makes a forbidden four-cycle. Thus each component has at most three vertices, and any component containing a degree-two vertex has three. Each of the at least $t-4z$ clean cubic stars contributes a distinct degree-two vertex in this restricted graph, as at most one agreement block contains $c$.

## 3. Integer check at 108

The program screen.py takes even $h$ from zero to 36, every nonnegative $i,j,k,t,f$ of sum $w=36-h$ with $j\ge4f$ and $b$ even, every even $0\le e\le76-3b-h$, and each $l$ of the range and parity in Section 1. Skip the impossible eight-vertex graph proved there. We detail the tests so that all variables are tied to degrees on **the same 36 rows**.

For a subset of $n$ rows the squared norm of its sum is $n(n+20)-8\sum D$ over internal unordered pairs. Given an upper bound $R_0$ on that norm, the sum $d$ of their $d_v$ must satisfy
$$
R_0\ge0,\quad |d|\le en,\quad d^2\le eR_0.
$$
The function fits uses precisely these tests. The sign threshold cap $M(g,e,n)$ of Four108 Section 4 counts at most $n$ rows with $d_v\ge g$ (or separately $d_v\le-g$). It is zero if $e<g$; otherwise it is $n$ if $e\ge g^2$ and $\min(n,\lfloor20e/(g^2-e)\rfloor)$ if not.

### 3.1. Initial caps

Use the following necessary bounds on sums of mark degrees, writing $x_+=\max(x,0)$.

* On H take $H=5h$, reduced to $9s$ if $q<\max(h-2,2h-24)$ or $q\le34$, and to $8s$ if $q\le24$. These are Four108 Sections 2 and 3.4.
* For degrees zero and one use $L=i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor)$. At degree four there are no marks.
* On the cubic class take $C=\min(3t,t+\lfloor2l/3\rfloor)$, capped by $l$ at $q\le52$ since a full vertex cannot have marks and otherwise $p_x\le l_x$. Use also Section 1.2 at $q\le28$ and $t+2j$ for $q\le12$ (Four108 Section 3.3).
* At degree two put $v=N-l$. At most $v$ vertices fail to have two cubic neighbours, as each failure needs a remaining lower incidence. For $R$ an upper bound on the sum of contact degrees on this class, put
$$
\begin{aligned}
m_4&=k,\quad m_5=M(4,e,k),\quad m_6=\min(v,M(8,e,k)),\\
G(R)&=\min(6k,\;k\lfloor(16+e)/4\rfloor,\;3k+m_4+m_5+m_6),
\end{aligned}
$$
where before evaluating $G$ cap $m_5$ by $v+\min(\lfloor R/3\rfloor,M(10,e,k))$ for $q\le34$, and $m_4$ by $v+\min(\lfloor R/3\rfloor,M(6,e,k))$ for $q\le32$. These bound the counts with at least four, five or six marks by Section 1.1 and $d_v=16-4p_v-2q_v$.

First use $P_*\le H+L+k\min(6,\lfloor(16+e)/4\rfloor)+t+\lfloor2N/3\rfloor$, then $P_*\le H+L+G(q)+C$ at the chosen $l$. With $m=w-t$, put
$$
n_T=t(t-16)+12l,\qquad n_M=m(m+20)-12(j+2k+4f-l).
$$
These bound the squared sum norms on the cubic class and the rest off H, using respectively $(3t-l)/2$ and $(j+2k+4f-l)/2$ internal arms. Require both nonnegative and
$$
(10t-4C-2q)_+^2\le e n_T,\qquad (20h+10t-4H-4C-2q-2e)_+^2\le e n_M .
$$
These are the same tests as Four108 Section 4.2, since $\sum_Zd_v=2e$. At most $\lfloor l/2\rfloor$ cubic vertices have two or more marks, so $t-\lfloor l/2\rfloor-q\le M(6,e,t)$. At $q\le52$ at most $l$ cubic vertices have marks, so $t-l-q\le M(10,e,t)$.

### 3.2. Exact class sums

Let $(A,y)$ denote mark and contact sums on H, $(x,u)$ the corresponding sums on the cubic class, and $(B,R)$ on the other $m$ vertices. Try all
$$
\begin{aligned}
\max(0,P_*-L-G(q)-C)&\le A\le\min(H,P_*),&0&\le y\le q,\\
\max(0,P_*-A-L-G(q))&\le x\le\min(C,P_*-A),&0&\le u\le q-y .
\end{aligned}
$$
Then $B=P_*-A-x,\ R=q-y-u$. Also try $\max(0,y-q/2)\le r\le\lfloor y/2\rfloor$ for internal H contact edges. Thus $z=y-2r$ cross and $q/2-y+r$ are entirely off H. Apply Section 2. If $A>9s$ at $e=0$ also require $y\ge2(s-1)$: a ten-mark pair exists, and by Four108 Section 2 at least $s-1$ H-vertices need a contact into the pair or its marks. All H contact degrees are even by $d_v=0$.

Use fits on the following classes:

| Class | Size | Sum of $d_v$ | Upper bound for squared sum norm |
|---|---:|---:|---:|
| H | $h$ | $D_H=20h-4A-2y$ | $h(h+4)-8(2A-P_*)_+-8r$ |
| Off H | $w$ | $2e-D_H$ | $w(w-16)+12b-8(P_*-2A)_+-8(q/2-y+r)$ |
| Cubic | $t$ | $D_T=10t-4x-2u$ | $n_T$ |
| Other | $m$ | $2e-D_H-D_T$ | $n_M-8(2B-P_*)_+-8(R-q/2)_+$ |

Indeed each internal contact costs eight and each internal mark sixteen, while a class with mark sum $A$ has at least $(2A-P_*)_+/2$ internal marks. Before enumerating $r$, the first two tests use the lower bounds $(y-q/2)_+,(q/2-y)_+$ for the respective internal contact counts. Require $B\le L+G(R)$.

Finally, at $q\le32$ consider the set of degree-two vertices with at least four marks, of size $F$. Try $0\le F\le\min(k,v+\lfloor R/3\rfloor)$. The mark count on these vertices is at least $B-L-3(k-F)$, so the negative of their sum of $d_v$ is at least $4(B-L)-4F-12k$. At least $F-\lfloor R/3\rfloor$ must have an arm to a noncubic vertex. There are only $v/2$ lower-to-lower arm edges outside four-stars. To cover that many distinct vertices, at least $(F-\lfloor R/3\rfloor-v/2)_+$ edges must have both ends in the set. Require a choice of $F$ with
$$
R_F=F(F+20)-24(F-\lfloor R/3\rfloor-v/2)_+\ge0,\qquad
(4(B-L)-4F-12k)_+^2\le eR_F.
$$

The recorded initial, mark-cap, coarse norm and H-pass counts are 39,508, 8,127, 480, 3,150 respectively (each finer stage includes its new loop variables). All **43** surviving rows are listed; there is no stop at the first value of any displayed parameter.

## 4. The three cases with non-H vertices

Only $h=22,24,26,36$ occur. Here handle the first three.

**$h=22$.** There are six rows, with $e=0,q=36,k=6,t=8,l=12,A=100,y=20,B=24$, and $i=j=f=0$. Every degree-two vertex therefore has both neighbours cubic and four marks, hence zero contacts by $d_v=0$. Fix any such root and its eleven anchors in Four108 Section 3.2. The first seven have arms, so there are **at most four H-endpoints among the anchors**, regardless of the marks' other roles.

Since $A=100>9\cdot11$ there is a ten-mark pair. Its test requires at least ten H-vertices with a contact. On H the contact degrees are even, and their sum is only 20, so exactly ten vertices have degree two. At least six of these vertices are **outside** the eleven anchors. Choose two not in contact with one another: each has only two contact neighbours. Deleting those two nonanchors removes exactly four distinct contact edges. The root still has all eleven anchors and no contacts, but now there are only $18-4=14$ contact edges on 34 words. This contradicts the four-mark test.

**$h=24$.** The 28 rows have $e=0,q=34,k=t=6,l\ge10,A\ge106,y\ge24,B\ge22$, again with $i=j=f=0$. The degree-two mark cap is four, so at least four of the six attain it. At least four have two cubic neighbours, since $2k-l\le2$. Choose a root with both properties, necessarily contact-free. As before at most four H-endpoints are among the eleven anchors.

Each H-pair has at most nine marks, and the total deficit from nine each is $108-A\le2$. By $d_v=0$ an H-pair with $p$ marks has contact-degree sum $20-2p$. Thus any four H-endpoints between them have at most $2\cdot4+2\cdot2=12$ contact incidences, bounding by the full pairs they lie in. Outside the anchors at least $24-12=12$ H contact incidences remain, measured before deletion. If an exterior H-vertex has at least four, delete it and any other nonanchor. Otherwise all positive exterior H degrees are two by parity, and again two nonadjacent exterior degree-two vertices can be chosen among at least six. Either way at least four distinct contacts are saved, leaving at most $17-4=13$ in 34 words. This is impossible by the same test.

**$h=26$.** The single row here has $(k,t,e,q,l)=(6,4,6,26,8)$ and $(A,y,r,x,u,B,R)=(117,24,11,5,2,26,0)$. Put $b_H=\sum_H v$. The first row of the norm table gives
$$
\|b_H\|^2\le26\cdot30-8(234-148)-8\cdot11=4,\qquad b_H\cdot a=4.
$$
All entries of $b_H$ are even, so exactly one has magnitude two and the corresponding entry of $a$ also has magnitude two. As $e=6$ the remaining entries of $a$ are two units and zeros. Thus $|d_v|\le4$ for every row. But $D_T=40-20-4=16$ forces all four cubic rows to have $d_v=4$. By $10-4p_v-2q_v=4$ each has at most one mark, contradicting $x=5$.

## 5. All H

The eight remaining rows have $h=36,\ e+q=40$, $0\le e\le14$. Use the contact graph $G$ on the 36 vertices with $E=q/2\le20$. As in Four108 Section 5 its matrix $M=I+\operatorname{Adj}(G)$ over $\mathbf F_2$ is the Gram matrix of the labels $(1,|x|/2,x)$ for binary words $x$, in dimension 22 with the nondegenerate form
$$
B((b,c,x),(b',c',x'))=bb'+bc'+cb'+x\cdot x',
$$
where $x,x'$ have even weight. Write $\rho$ for the rank of $M$.

### 5.1. Two binary restrictions

We include the sparse rank and common-difference arguments for clarity.

**Rank loss.** A connected component of order $n$ and size $m$ has block rank $\rho_0\ge n-m/2$, except possibly an isolated edge or triangle. Indeed this holds if $m\ge2n-2$. Otherwise remove at most one vertex for each edge outside a spanning tree, trimming to leave an induced forest of $n-\beta$ vertices where $\beta=m-n+1$. The larger shore of a bipartition gives an identity submatrix. Since $(n-\beta)/2=n-(m+1)/2$, failure requires even $n-\beta=2a_0$ with equal shores and rank exactly $a_0$. Then the forest block has identity diagonal blocks and a cross block $C$ with $C^\top C=I$ by Schur complement. Its columns have odd weights and pairwise disjoint supports, since the forest has no square and intersections are even. Thus $C$ is a permutation matrix.

The full component block, of rank $a_0$, is the ordinary Gram matrix obtained by projecting onto one shore, so the two endpoints of each forest edge have the same basis vector. Join the $a_0$ basis indices to the $\beta$ remaining vertices according to their supports. The resulting incidence graph is connected since an edge between remaining vertices requires intersecting supports. Hence it has at least $a_0+\beta-1$ incidences, each providing two original edges. Consequently
$$
2a_0+2\beta-1=m\ge a_0+2(a_0+\beta-1),
$$
so $a_0\le1$. A rank-one component is complete, and only the edge and triangle fail the stated inequality.

If no two rows of $M$ were equal, isolated edges and triangles could not occur. Then $\rho\ge36-E/2>22$. Two equal rows give a nonzero label difference in the radical of the label span, so $\rho\le20$ as in Four108.

**A common difference.** There are at least 17 independent vertices, by the random-ordering bound $36^2/(36+2E)>17$. On the binary label space put
$$
F(b,c,x)=bc+|x|/2\bmod2 .
$$
Its nondegenerate polarization is $B+bb'$; all labels are singular. The signed sum of $(-1)^F$ on the whole space is $2\operatorname{Re}(1+\mathrm i)^{21}=-2^{11}$. On the first sixteen independent labels the polar matrix $I+J$ is invertible, and the signed sum on their span is
$$
\sum_{j=0}^{16}\binom{16}j(-1)^{\binom j2}=2^8 .
$$
The six-dimensional polar complement therefore has signed sum $-8$, so contains no totally singular three-space: such a subspace would be its own perpendicular there and summing over cosets would give $+8$ by cancellation on all other cosets.

The sum of the seventeen independent labels belongs to this complement and is singular since $\binom{17}2$ is even. Its first coordinate is one. A difference of labels of equal rows of $M$ has first coordinate zero, is singular since their mutual entry in $M$ is one, and is perpendicular to every label for either form. Two different such nonzero differences together with the sum of the seventeen labels would give a totally singular three-space. Thus all repeated rows give the same label difference; their ordinary word difference is a common $L$ of weight twelve. Three rows cannot coincide. Every vertex has the same parity on the support of $L$ by orthogonality to the common difference.

### 5.2. Quartets

For a connected component use the cost $c=m-n+\rho_0$. The costs sum to $E-36+\rho\le E-16$, so $16\le E\le20$ and $e\le8$. On every component other than isolated vertices or isolated edges, $m\le2c$ by the rank-loss bound (triangles would give three equal rows). Thus at least $b_0\ge E-2(E-16)=32-E$ edges are isolated. At $E=20$ we have $e=0$ forcing even contact degrees, impossible. Hence there are at least thirteen isolated edges.

Match just the endpoints of those isolated edges. Each matched partner is obtained by adding $L$. As in Four108 Section 5, when both endpoints of an H-pair are matched, translating them by $L$ gives a second H-pair. The two H-pairs make one quartet. The number $\nu$ of quartets satisfies $\nu\ge b_0-9\ge4$ since at most $36-2b_0$ H-pairs can have an unmatched endpoint. There are $2b_0-4\nu$ exterior H-pairs with one matched endpoint. Any H-pair with a matched endpoint has an agreement triple of the form
$$
P_i\cup\{c_i\},\qquad |P_i|=2,\quad P_i\subseteq\operatorname{supp}(L),\quad c_i\notin\operatorname{supp}(L),
$$
by the distance-ten calculation in Four108. Each quartet has the same triple on both its H-pairs.

Any two H-pairs with no mutual contact meet in exactly one slot of their triples. The odd-intersection argument in Section 2 applies, and a common contact-free row exists among the other 32 vertices because $E\le19$. In particular every H-pair outside a quartet meets its triple once. Call the distinguished slot outside $L$ the centre.

* If all quartet centres are distinct, their two-sets meet pairwise in one position, so share a slot since $\nu\ge4$. All other H-pair triples contain this slot as they cannot meet the $\nu$ disjoint remainders otherwise, and must avoid all centres. At each centre just its own quartet contributes to $a$ and gives magnitude two. This contradicts $e\le8$.
* If all centres are identical, the two-sets are disjoint, so $\nu\le6$. An exterior H-pair with one matched endpoint must use this centre (its two-set cannot hit all the disjoint two-sets) and avoid the used positions in $L$.
* For mixed centres, take two quartets with the same centre. Their two-sets are disjoint. A quartet with a different centre must choose one slot of each of these two-sets; no third quartet can have the first centre, and no cross choice may be repeated. Hence $\nu\le6$. Each exterior H-pair with one matched endpoint must use one of the remaining cross choices: having the first centre and avoiding the first two two-sets would miss the other quartets. Repeating a used cross choice would intersect a quartet in at least two slots.

In the last two cases $\nu=6$ leaves no possible two-set for the at least two exterior H-pairs with one matched endpoint. For $\nu=5$ there are at least six such exterior pairs. With a common centre all have the same triple, since only two positions remain in $L$. With mixed centres only one cross choice remains, and its centre is forced equal to the centre of the complementary cross choice already used (their two-sets are disjoint). Again all triples agree. Each two therefore need a contact, requiring at least 15 edges against $E-10\le9$. Finally for $\nu=4$ there are at least ten such exterior pairs. A mutually contact-free family of them has size at most two: in the common-centre case their disjoint two-sets fit into four slots; in the mixed case only two cross choices remain and a choice cannot repeat in the family. Hence at least $B(10,2)=20$ edges are required against $E-8\le11$. This ends the all-H case and proves the theorem.

## 6. Replay

Use Python 3.10+, GNU C++20 with 64-bit unsigned long long, sha256sum and cmp, with assertions on. Supply the previous **binary-a21-four-pair-cap108-20261212.zip** (SHA-256 93b915883094d7ff6e633d5b19525016067a01f74212becd7ce35ae19e46b87f) in an external directory. In a clean unpacked working directory run:

    sh replay.sh /path/to/previous/input

This checks the source manifest, binds the two reused files in Four108 by the full ZIP hash, checks all 184 chart mappings (the mark generators and maps are reused from SixEights, not the extension bound) and intermediate hashes, executes all **new** extension tests, and compares the complete 43-row output and graph counters. To check only the integer part run python3 -B screen.py. For the prior tests and their two earlier ZIPs see Four108 Section 6.
