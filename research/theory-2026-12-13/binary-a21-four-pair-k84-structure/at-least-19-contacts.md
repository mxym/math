# Four distance-20 pairs at energy 84: the remaining words need at least 19 contacts

**Claim.** In a length-21 even binary code of size 44 and minimum distance at least ten with **exactly four** distance-20 pairs and column energy **84**, delete the eight paired words. Among the remaining 36 there must be at least 19 **unordered** pairs at distance twelve. This rules out $q\le36$ in the ordered convention. It does not rule out $K=84$ as a whole.

Use Four84 (commit 3101c24304c60ec369cbfba553f5e816e3ec5ddc, README SHA-256 735b5a4be5a0521af9fbb32eed2d4038de00b7923529fd7ffd5bdb822bdeabb2), and Four92, Four100 and Four108 pinned in its preamble. No unpublished assumption or five-pair contact budget is required. New local runs, including all the generators needed for those runs, are supplied here.

## 1. Setup

Use the sign notation of Four84 Section 1. The original 44 rows are $V$; append a constant positive column and write the new column Gram matrix as $44I+2P$. The column energy is $\sum_{i<j}P_{ij}^2$. The defect on distinct rows is $D=(d-10)/2$, with defects 1 to 4 called contacts, marks, arms and H-pairs. All pair degrees below are in $Z$, the 36 rows remaining after deleting the four pairs of defect 5. Suppose $q=\sum_Z q_v\le36$, so $E=q/2\le18$ is the number of contact edges.

Write $h=2s$ for the number of H-endpoints, $W$ for the other $w=36-h$ rows, and $(i,j,k,t,f)$ for the counts on $W$ of arm degrees zero through four. Call the vertices of degrees one, two and three leaves, K-vertices and cubic vertices respectively. The letter $K$ without a vertex reference denotes column energy. Write $\delta_v,\eta_v,p_v,q_v$ for arm degree, H-indicator, mark degree and contact degree. Use Four108 Sections 1–2:
$$
\begin{aligned}
 a&=\tfrac12\sum_Z v,\qquad e=\|a\|^2,\qquad b=3i+2j+k-f,\qquad j\ge4f,\\
 d_v&=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |d_v|\le e,\\
 P_*&=\sum_Zp_v=46+3b+3h,\qquad q=88-3b-h-e .
\end{aligned}
$$
Here $b,e$ are even. The triangle defect sum is at most six. In the arm graph, triangles and pentagons are impossible as in Four84 Section 1; a square would require $q\ge64$. Thus girth is at least six. A degree-four vertex forms an isolated star with its four leaves. For a cubic vertex let $l_v$ count its lower-degree neighbours, and put $l=\sum_{\rm cubic}l_v$, $N=j+2k-4f$. Thus $0\le l\le\min(3t,N)$, $l\equiv N\bmod2$, and outside the four-stars the number of lower-to-lower edges is $v_0/2=(N-l)/2$.

## 2. Local tests

At a cubic root, $p_v\le3$ and $p_v\le l_v$ if $p_v\ge2$ (Four108 Section 2). A full vertex, meaning $l_v=0$, is unmarked here by Four100 Section 1.2. A degree-two root has at most six marks, and at most five if both neighbours are cubic (a TT root); in the present range a TT root with at least four marks requires at least three contacts by Four84 Section 2.2.

### 2.1. Clean sets

Inside $Z$ with $a_0$ fixed anchors including zero after translation, count $c$ unordered contacts among the anchors. An additional set of words is clean if there are no contacts to the anchors or one another. For $E\le B_0$ there is a clean set of size at least $36-a_0-B_0+c$ by discarding one outside endpoint per remaining contact. In particular the following tests have the stronger meaning that **even the specified clean set** is impossible for the listed root type, irrespective of how many contacts occurred elsewhere.

| Source and mode | Neighbour degrees | Root marks | Anchors | $B_0$ | Charts | Nodes | Clean leaves | Four-pair choices | Terminals |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| yc84 0 | 3,3,3 | 0 | 10 | 16 | 23 | 5,537,407 | 456,230 | 816 | 0 |
| yc84 1 | 3,3,1 or 3,3,2 | 1 | 9 | 15 | 7 | 131,633,195 | 4,778,528 | 0 | 0 |
| yc84 3 | 2,2,2 | at least 2 | 9 | 12 | 132 | 434,605,177 | 2,947,592 | 0 | 0 |
| k52 | 2,2 | 5 | 10 | 7 | 30,818 | 145,992,104 | 0 | 0 | 0 |

The yc84 charts are exactly the corresponding modes of Four92 Section 2.1, with the same hashes. Use the root, its children, grandchildren selected by branch (2,2,2; 2,2,0; 1,1,1 respectively), then the selected root marks (zero, one or two). The anchor and exterior restrictions are those proved there. In particular an exterior clean row has weight ten except in mode 3 where a third mark of weight fourteen is also allowed; there is no distance eighteen to any anchor known to have an arm. Forbid further arms to all children in mode 0 or the first two in mode 1. In mode 3 no child-arm restriction is needed.

For k52 use Four84 Section 2.2's generation of five marks at a degree-two root, but take only one grandchild on each side. In particular their supports are the respective five-blocks of agreement and five more slots, meeting the opposite block at least twice and each mark agreement set at least three times; cross distance must be at least ten. In g52.py this gives 127,611 lists. The reducer red52.cpp allows branch exchange along with the corresponding grandchildren, and permutes the marks. For any retained trial order of these rows, the sorted list of all 21 complete column patterns (implicit zero root) certifies equivalence whenever keys coincide. Restriction to orders minimizing the child-and-mark key cannot merge unrelated lists. Keep literal representatives. In k52.cpp the root has exhausted both arms and all marks. A clean row has weight ten, and its counts in the two five-blocks must be two or four, since its distances to the exhausted children are ten or fourteen. Forbid eighteen also to the grandchildren.

Use the independent-set removal and first-choice clique recursion of Four92 Section 2.1. All additional rows require distances at least ten, not twelve or twenty. For a clean leaf also require the four deleted pairs: use Four84 Section 2.1's complement-all-but-one-slot rule to generate them on the anchors. Intersect their compatibility sets over each clean row, and demand four mutually compatible pairs, all cross distances ten or twelve. At any such choice, seek the remaining $36-a_0-s'$ words, $s'$ the clean size tested, from weights ten, twelve and fourteen (no further arm or H-pair can meet the root). Require distances ten or twelve to the eight deleted endpoints and at least ten but not twenty to all fixed and newly chosen rows in $Z$. These last two clique searches are by last choice without an ordering assumption across the sets. In fact in mode 0, the only mode to reach these four-pair choices, at most seven further candidates remain at any such choice.

### 2.2. Largest clean set with a one-contact test

Use the following direct reruns at the new budgets, retaining the original input hashes.

| Program | Root marks | Neighbour degrees | Charts | $B_0$ | Nodes | Terminals |
|---|---:|---|---:|---:|---:|---:|
| low | 6 | both at least 2 | 1,175 | 15 | 98,289,063 | 0 |
| low | 5 | 3 and at least 2 | 10,240 | 15 | 211,211,679 | 0 |
| star84 | 3 | 2,2,2 | 3 | 16 | 20,666,721 | 0 |
| star84 | 2 | 3,2,2 | 35 | 16 | 59,103,613 | 0 |

The low charts, eleven anchors and exterior restrictions are precisely those of Four84 Section 2.2; the star84 charts, ten anchors and restrictions are those of Four100 Section 1.2. For clarity, with $n=36-a_0$ and $Q=B_0-c$, a largest clean set of size $s'\ge n-Q$ requires at least $(2n-2s'-Q)_+$ mutually clean exterior rows each with exactly one contact into its union with the anchors. Every omitted row has at least one such contact by maximality, and each omitted row without exactly one costs at least two; delete one endpoint for every contact among the one-contact rows. Enumerate clean sets over all relevant sizes by the same clique recursion, maintaining zero-contact and one-contact pools and testing the required further clique by last choice.

### 2.3. Consequences

* For $q\le32$ no full vertex exists by mode 0. A cubic vertex without a leaf neighbour satisfies $2p_v\le1+l_v$ by the two star84 tests (the proof of Four100 Section 1.2 with budget 16). Thus $2x\le t+l+2j$ for the cubic mark sum $x$ since with a leaf the loss is at most two. The one-unit improvement of the cap on $x$ at $j=0,t=4,l=6$ or $8$ in that section also applies: equality needs every $l_v$ odd and gives an impossible induced graph.
* For $q\le30$, mode 1 implies that a marked cubic vertex has $l_v\ge2$. Thus for each cubic vertex $p_v\le l_v-1$ unless it has a leaf, in which case add one, using the preceding bullet when there is no leaf. There are at least $(2t-l)_+$ unmarked cubic vertices. A K-vertex with six marks has a leaf neighbour, and one with five either has a leaf neighbour or has two K-neighbours, by low.
* For $q\le22$ a cubic vertex with no leaf neighbour has at most one mark: only $l_v=3,p_v=2$ remains to exclude, and mode 3 suffices. For $q\le18$ retain Four92 Section 2.1: a marked cubic vertex without a leaf neighbour requires $l_v=3$. Finally for $q\le14$ any K-vertex with at least five marks must touch a leaf by k52 and low.

## 3. Integer screen

Use Four84 Section 3 with the accounting and local inputs above. For clarity, screen.py considers all even $0\le h\le36$ and all nonnegative counts summing to $36-h$, with $j\ge4f$ and even $b$. For each even $0\le e\le88-3b-h$ take $q=88-3b-h-e\le36$. Use the previous impossible $(i,j,k,t,f)=(0,0,6,2,0)$, the eight-mark cap per H-pair, and the class-sum and closed-star inequalities of Four100 Sections 2–3.2 exactly as in Four84 Section 3. The notation is:
$$
\begin{array}{c|cc}
 &\text{mark degrees}&\text{contact degrees}\\\hline
 \text{H}&A&y\\
 \text{cubic}&x&u\\
 \text{all others}&B&R
\end{array}
$$
Here $A+x+B=P_*$ and $y+u+R=q$. There are $r$ contacts internal to H, so $y-2r$ across to $W$. For a subset of $n$ rows, an upper bound $U$ for the squared norm of their sum gives the tests
$$
 U\ge0,\qquad \big|\sum d_v\big|\le en,\qquad (\sum d_v)^2\le eU .
$$
Start at $U=n(n+20)$, subtracting eight per unit of known internal defect. Write $M(g,e,n)$ for the cap on the number with $d_v\ge g$ or separately $d_v\le-g$ in a class of size $n$, for $g>0$. As in Four84 this is zero for $e<g$, otherwise $n$ if $e\ge g^2$, and otherwise $\min(n,\lfloor20e/(g^2-e)\rfloor)$. In particular among any lower bound $n_0$ on the number of unmarked cubic vertices, $n_0-u$ or more have $d_v=10$.

The initial stages use the cubic bounds in Section 2.3 and the K-vertex caps and subset test of Four84 Section 3, including the TT penalties when applicable. The first five counts (initial, caps, coarse, H, rows) are 68,168; 25,315; 11,370; 249,924; 691,820.

### 3.1. Leaf assignment (scout)

Apply only for $q\le30$. Try the number $z$ of edges between leaves and K-vertices, with $0\le z\le j-4f$ and $2z\le v_0$. At most $J=j-4f-z$ cubic vertices can then touch a leaf. Hence
$$
 x\le l-t+J,\qquad 2x\le t+l+2J,\qquad
 x\le t+2J\quad(q\le22\ \text{only for this last bound}).
$$
If $q\le18$, use also $x\le\lfloor l/3\rfloor+2J$; a vertex with a leaf has $p_v\le l_v/3+2$ since $p_v\le l_v$. The number of marked cubic vertices is at most $\lfloor(l-t+J)/2\rfloor$ here: each marked vertex costs at least two in the sum of $l_v-1$ plus a unit for a leaf neighbour.

Try $V_5$, the number of K-vertices with at least five marks. Those not touching leaves require two lower incidences each; the others require at least one. Thus $V_5\le\min(k,\lfloor(v_0+z)/2\rfloor)$, and if $q\le14$ use $V_5\le z$. At most $\min(V_5,z)$ have six marks. Of the K-vertices with at least four marks, at most $v_0$ can be non-TT and each TT one requires at least three contacts. Put
$$
 L=i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor).
$$
Consequently the mark sum on the isolates and leaves is between
$$
 J_0=B-3k-\min(k,v_0+\lfloor R/3\rfloor)-V_5-\min(V_5,z)
 \quad\text{and}\quad L
$$
since the four-star centres are unmarked. Apply
$$
 (4J_0-22j-28i)_+^2\le e(i+j)(i+j+20).
$$
Finally choose $m=(V_5-z)_+$ of these high K-vertices not touching leaves. All their $2m$ arm incidences lie on the $v_0/2$ lower edges, requiring at least $(2m-v_0/2)_+$ internal arms. Each has $d_v\le-4$. Thus
$$
 16m^2\le e\{m(m+20)-24(2m-v_0/2)_+\}.
$$

Before the $q\le14$ restriction on $V_5$ the combined number of rows is 3,635 (including larger $q$). With it the count is 2,578, all at $q=32,34$.

### 3.2. High K-vertex subsets (high, strong)

Let $F$ count the K-vertices with at least four marks. Here the TT ones cost three or more contacts and have $d_v\le-6$. Thus
$$
 F\le F_{\max}=\min(k,v_0+\min(\lfloor R/3\rfloor,M(6,e,k))).
$$
For $V_5\le\min(k,v_0+\lfloor R/3\rfloor)$ put $s_6=(B-L-3k-F_{\max}-V_5)_+$. At least $s_6$ K-vertices have six marks. Require $s_6\le\min(V_5,v_0)$ and $e\ge8$ if positive. At most $T_5=\min(\lfloor R/3\rfloor,V_5,M(10,e,k))$ of the $V_5$ are TT. Thus at least $V_5-T_5$ touch a lower edge, and we need
$$
 (4V_5+4s_6)^2\le e\{V_5(V_5+20)-24(V_5-T_5-v_0/2)_+\}.
$$
Separately for $0\le F\le F_{\max}$ apply
$$
 \{4(B-L-3k-F)_++6(F-v_0)_+\}^2
 \le e\{F(F+20)-24(F-\lfloor R/3\rfloor-v_0/2)_+\}.
$$
Indeed the first term counts excess marks over four, while the second counts the minimum cost from contacts at TT vertices, so these costs add.

The code verifies the hypotheses of the following five cases for all remaining rows. Throughout, $i=j=f=0$.

| $q$ | $h$ | $k$ | $t$ | $e$ | $l$ | $x$ | $B$ | Rows |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|32|12|12|12|8|12|12|58|33|
|32|16|10|10|10|10|10|50|44|
|32|18|10|8|8|10|9|49|45|
|34|22|8|6|8|8|8|40|12|
|34|24|8|4|6|8|8|38|1|

## 4. End cases

**$q=32$.** In each row $u>t$. No cubic vertex is full. There is equality in $2x\le t+l$, so every cubic vertex has $l_v=1,p_v=1$ or $l_v=3,p_v=2$. The first kind induce cycles, the second are isolated in the induced cubic subgraph. The number of vertices of the first kind is respectively 12, 10 and 7.

Choose a cubic vertex $w_*$ of contact degree at least two. Among the first kind choose a root for the nine anchors of mode 1 which does not include $w_*$ in its anchors. Indeed at most five roots have $w_*$ in their cubic neighbourhood of radius two along the induced cycles: the selected grandchildren are only through the cubic branches. If $w_*$ is itself of the first kind it is a mark for at most one more root, and if of the second kind it is on no cycle and is a mark for at most two roots. There are enough choices in each case.

Now discard $w_*$ and then one exterior endpoint of every remaining contact not internal to the anchors. This costs at most $1+(16-c-2)=15-c$ exterior words. These anchors have a clean set as large as forbidden by mode 1. This is the **same** clean-set threshold as in Section 2.1, not a new claim that $E\le15$.

**$q=34,h=22$.** The screen gives $R=0$. Write $S$ for the sum of the eight K-vertices. Their four internal arms give $\|S\|^2\le8\cdot28-4\cdot24=128$. Since $a\cdot S=16\cdot8-4\cdot40=-32$ and $e=8$, equality holds and $S=-4a$. At a cubic vertex $v$, let $p_{vK}$ count its marks in this set. Then
$$
 -4d_v=8-12l_v-8p_{vK}.
$$
Thus $l_v$ is even since $d_v$ is even. Some $l_v=2$ since $l=8$. The full-vertex mark exclusion at $q\le52$ gives $p_v\le l_v$ at every cubic vertex, so $x=l$ forces $p_v=2$ there. This gives $d_v\le2$ but the displayed equation gives $d_v\ge4$.

**$q=34,h=24$.** Here $(A,y,r,u,R)=(96,34,17,0,0)$ and $P_*=142$. At least 25 marks are internal to H, with each extra one corresponding to an internal mark in $W$. The sum of the H rows has squared norm at most $24\cdot28-8\cdot17-16\cdot25=136$, and its product with $a$ is $28$. Each extra internal mark would cost sixteen, impossible since $28^2>6\cdot120$. Thus $W$ has no internal marks or contacts. Its twelve rows have fourteen internal arms. For $c_W=\tfrac12\sum_W v$,
$$
 \|c_W\|^2=(12\cdot32-14\cdot24)/4=12,\qquad a\cdot c_W=(2e-28)/2=-8.
$$
Therefore $a+c_W$ is integral of squared norm two. At a K-vertex $v$ the product with $c_W$ is $(32-24)/2=4$; hence $|(a+c_W)\cdot v|=|20-4p_v|\le2$. This forces all eight mark counts to be five, contradicting $B=38$. The claim follows.

## 5. Replay

Run **sh replay.sh** in a fresh directory with Python 3.10 or newer (standard library), GNU C++20, cmp and sha256sum. Assertions must remain enabled. The separate stages are **sh replay.sh short** (integer conditions, assuming the local certificates), **sh replay.sh charts** (generators, including the row/column checks for the star tables; compare INTERMEDIATES), and then **sh replay.sh local** (the eight local terminal runs, compared to LOCAL.txt). Progress on standard error is not part of the terminal proofs. Nothing is read from earlier archives during replay.
