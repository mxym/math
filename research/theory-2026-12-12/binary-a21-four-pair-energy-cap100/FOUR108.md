# Four distance-20 pairs force column energy at most 108

**Theorem.** Take 44 even binary words of length 21 and minimum distance at least ten. Suppose exactly **four unordered pairs** have distance 20. Write $V$ for the sign matrix (zero bits positive), and define
$$
W=[\mathbf1,V],\quad W^\top W=44I+2P,\quad K=\sum_{i<j}P_{ij}^2 .
$$
Then $K\le108$. This is conditional: it excludes neither four pairs in general nor 44 words. The proof below gives $K\le260$ and $K\equiv4\bmod8$ directly, so it suffices to test $116,124,\ldots,260$. No five-pair energy, contact or degree profile is transferred.

## 1. Accounting on 36 words

Write $D_{xy}=(d(x,y)-10)/2$ for distinct words, $D_{xx}=0$. In a triangle the distances sum to at most 42 so the defects sum to at most six. Call edges of defects 1,2,3,4 contacts, marks, arms, H-pairs. The defect-five pairs form a matching, and their endpoints have no other defects above one. Delete those eight endpoints, leaving $Z$ of size **36**. All further degrees are in $Z$ only. Let $\delta_v,p_v,q_v$ be the arm, mark and contact degrees, and $\eta_v$ the H-pair indicator. H-pairs are disjoint and no arm meets one. Write
$$
h=\sum\eta_v,\quad w=36-h,\quad
q=\sum q_v,\qquad P_*=\sum p_v .
$$
In particular $q$ is the **ordered** number of distance-12 pairs, not the number of edges.

At a fixed vertex, the agreement sets with two neighbours of defects $d_1,d_2$ meet in $6-d_1-d_2-D$ positions where $D$ is their mutual defect, by symmetric difference. In particular arm agreements are disjoint five-sets and $\delta\le4$. A degree-four vertex has four neighbours of degree one: a further arm through one of them, after translating the original root to zero, would give support equal to that five-block plus five positions outside it. Those five positions must meet each other block in at least two slots by minimum distance, impossible.

Off the H-pairs let $i,j,k,t,f$ count arm degrees $0,1,2,3,4$. Put $b=3i+2j+k-f$. Then $j\ge4f$, so $b\ge0$, and the arm degree sum $3w-b$ is even, hence $b$ is even. Set
$$
a=\tfrac12\sum_Z v,\quad e=\|a\|^2,\quad
d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v .
$$
The last identity uses ordinary scalar products $1-4D$ off the diagonal. The vector $a$ is integral, so $|d_v|\le\sum |a_j|\le e$, and $e\equiv d_v\equiv0\bmod2$.

For the original 44 words put $T_x=\sum_y\binom{D_{xy}}{2}$. Equating the traces of the squares of $WW^\top=20I+2J-4D$ and $W^\top W$ gives $K=4\sum_xT_x-1716$: each diagonal entry of the first square is $656+32T_x$. The sum of the $T_x$ is even since every pair is counted twice, proving $K\equiv4\bmod8$. Removing the eight endpoints costs $80$ in that sum, leaving
$$
P_*+3(3w-b)+6h=349+K/4 .
$$
Substitution and $\sum_Z d_v=2e$ give
$$
P_*=25+K/4+3b+3h,\qquad 3b+h+q+e=130-K/2 .
$$
Thus $K\le260$. For the rest assume $K\ge116$, so $3b+h+q+e\le72$.

There is no arm four-cycle. Its diagonals would have distance ten, so the sum of its four sign rows would have squared norm $84+2(-44+2)=0$. Every exterior word therefore has total defect one to the four. Thus the cycle is an arm component on four degree-two vertices, giving $b\ge4$, and $q\ge64$ by its 32 exterior words, impossible. In particular distinct branches at a root have distinct grandchildren.

## 2. Bounds on marks

At arm degrees zero, one and two off H the mark caps are respectively 15, 10 and 6. The seven-sets of mark agreements meet one another in at most two places and each arm block in at most one. With respectively 16, 11 or 7 marks the sums of pair intersections are at least 245, 111 or 43. Indeed minimize the sum of binomial coefficients of the incidence multiplicities, balancing within each block and the residual slots. Use each arm block to the maximum total of one slot per mark, since the residual average still exceeds the block average, and transferring an incidence from higher to lower multiplicity cannot increase the cost. These bounds exceed 240, 110 and 42. At degree four no seven-set fits.

At a cubic vertex $x$ let $l_x$ count its lower-degree arm neighbours. We have $p_x\le3$, and $l_x\ge p_x$ if $p_x\ge2$. Indeed each mark agreement set has at least four slots among the six residual slots outside the three arm blocks. Two or more marks force exactly four there, disjoint omitted pairs, and different marked slots in each five-block. Thus at most three marks fit.

If the arm over block $X$ is cubic, its two grandchildren have supports $X\cup B_1,X\cup B_2$ with $B_1,B_2$ disjoint five-sets outside $X$. Each $B_s$ meets each of the other two arm blocks at least twice, so uses at most one residual slot. A mark seven-set must meet each grandchild support at least three times. Since it uses at most one slot in $X$, the two $B_s$ must together supply at least four incidences with it. Their disjointness permits at most two in the other blocks and two in the residual slots. Equality forces one mark slot in each arm block and both residual labels of the grandchildren to be in every mark. This already excludes three marks. With two marks those labels are the common residual pair. If a second arm were also cubic then across these two branches, two grandchild supports already intersect in four slots in the first two blocks. Equal labels add a fifth, so their two-sets in the third block must be disjoint; for unequal labels those two-sets meet at most once. The two branch unions in that block, each of size four, would then meet at most twice, impossible.

Let $l=\sum_{x\ \mathrm{cubic}}l_x$ and $N=j+2k-4f$. Removing the four-stars leaves $N$ free lower arm incidences, so $0\le l\le\min(N,3t)$, $l\equiv N\bmod2$. The cubic mark sum is at most $t+\lfloor2l/3\rfloor$ by the preceding bounds.

For an H-pair $x,x'$ let $g=(v_x+v_{x'})/2$ with support its agreement triple. Each mark of either is at distance ten from the other, so the marks are distinct and opposite to $g$ on the triple. For their set $S$ of size $p$ put $r=\sum_{s\in S}v_s+pg$. Then
$$
0\le\|r\|^2=20p-2p^2-8\sum_{\{s,t\}\subset S}D_{st}.
$$
Hence $p\le10$. At ten there is equality, with $r=0$. Taking the scalar product against any $z$ outside $S$ and the pair gives
$$
5(D_{zx}+D_{zx'})+\sum_{s\in S}D_{zs}=5.
$$
For any H-endpoint $z$ of this kind, there is no incident arm so there must be a contact to $S$ or the pair. These contacts are distinct. The set $S$ contains at most one vertex of any other H-pair since it is equidistant at ten. Thus there are at least $h-2-\min(10,h/2-1)$ such endpoints. Consequently $p=10$ requires
$$
q\ge\max(h-2,2h-24).
$$

## 3. Extension checks and their scope

All unordered budgets here apply to **the indicated set of words**, including contacts already among the anchors. Only the two degree-two tests at four or five marks pass to 34 words, by explicit deletion in Section 3.2. No test assumes the existence of five additional pairs or any previously proved property of 34-word sets obtained from such pairs.

### 3.1. The one-contact test

For a specified anchor chart with $c$ unordered contacts, $n$ exterior words and total unordered contact budget $B$, put $Q=B-c$. Call distances allowed if at least ten and not twenty; clean additionally excludes twelve. A largest set $S$ of exterior words clean to anchors and one another has size $s\ge n-Q$, by deleting one exterior endpoint per outstanding contact. Every remaining exterior word has a contact to the anchors or $S$. If $j$ have exactly one and there are $u$ mutual contacts among these $j$, then
$$
Q\ge j+2(n-s-j)+u,\qquad j-u\ge2n-2s-Q .
$$
Thus the one-contact pool must contain a clean clique of size $\max(0,2n-2s-Q)$.

The search keeps the unrestricted clean and one-contact pools. Appending a clean word intersects the clean pool with its clean neighbours. For the new one-contact pool take clean neighbours in the old one-contact pool and contact neighbours in the old clean pool. The choice order for appending clean words does not constrain the unrestricted clean pool. In marked.cpp only, take the lexicographically greatest maximum $S$ (list indices decreasing). A word whose unique contact is with an appended word must then have smaller index than that word: otherwise replacing the latter improves $S$. The resulting restriction on new one-contact candidates is therefore necessary.

To branch on a clique needing $d$ more vertices one can greedily remove $d-1$ independent sets from the ordered choices, and branch on the first remainder vertex used. Every such clique uses a remainder vertex. Remove from each branch only earlier remainder choices and non-neighbours. Alternatively choose the last vertex and retain earlier neighbours. If the target size has been reached the clean search still tests larger sets, up to $n$; when only a lower bound on a clean clique is checked, reaching the target itself counts as a hit. Tests on candidate counts discard only undersized pools. All sizes and terminal counts are in TERMINALS.txt.

### 3.2. Two arms to cubic vertices

For a degree-two root with both neighbours cubic, the two branches have four distinct grandchildren. Translate the root to zero, use the first two five-blocks for its arm agreements, and take the root, two children, four grandchildren and all $p$ marks as anchors (or five chosen marks when testing a sixth).

Use the raw charts of **FourPairs** Section 2 for four marks and **SoleProfile** Section 1.1 for five. Those constructions depend only on the necessary incidences above. In particular mark seven-sets are grown modulo permutations of slots of the same block and previous incidences, sorting columns within blocks over all mark orders. For each side take all pairs of disjoint further five-sets outside its block. Each meets the opposite block at least twice, and the grandchild support meets each mark agreement set at least three times. Require all cross distances at least ten. Chart reductions permute the two branches together with descendants, the two grandchildren within either branch and the marks, then sort columns. The scripts recheck the row and column permutations on every entry.

* Five chosen marks give 5,688 charts covered by 1,043 representatives. Even a sixth mark of the root at distance at least ten to each anchor is impossible. The program sixth.cpp tries every weight-14 word passing the two arm distances (16,500 each), testing the other nine nonroot rows: 17,209,500 trials, zero hits.
* Four marks give 421,150 charts. **The earlier five-pair theorem required a distinguished side; the present four-pair problem does not.** In the earlier test a side was eligible if its child had zero anchor contacts and each grandchild at most one. There were 415,992 charts with at least one eligible side, covered by 18,731 representatives. The extension test itself imposed no distinction. We use that same test and its old terminal counts on these charts. Separately take **all 5,158 charts with no eligible side**. This is an enlargement for the present hypothesis, not a correction to the earlier problem. The extra.cpp and verify.py files now give and independently check 5,158 maps to 255 representatives. The generated extra-map.txt follows the FourPairs convention: one-based source, representative index and original source of the representative, then the eleven row and 21 column images, zero-based. It is locked by INTERMEDIATES. The unchanged FourPairs cover.cpp run on this extra input reaches 371,663 nodes, 1,318 clean sets at 12 and 50 at 13, zero one-contact clique calls and **zero terminals**. The original 18,731 representatives had 190,747,419 nodes and 24,484 clique calls, also zero terminals.

The actual extensions used are as follows. On any **34** of the words containing the anchors, if the root has no contacts there, every exterior word has weight ten: the root has no more marks, no more arms and no H-pair. The first seven anchors incident with arms cannot have an H-pair and the first three have exhausted all arms. These and the minimum distance and absence of distance twenty suffice for the tests of FourPairs Section 3 ($n=23,B=14$) and SoleProfile Section 1.2 ($n=22,B=15$); both use Section 3.1 above, without the lexicographic restriction. The five-mark test has 12,945 clique calls and zero terminals.

Now suppose $q\le32$ on our **36** words, $p_v\in\{4,5\}$ and $q_v\le2$. Delete two nonanchors, first taking all contact neighbours of the root, which are exterior. If needed use any remaining deletions to remove an exterior endpoint of another contact, filling out the deletions arbitrarily if none is needed. This always leaves at most 14 unordered contacts: there were at most 16, and the anchor-only maxima checked by costs.py are four with four marks and two with five. In particular, if two root contacts are deleted, those edges are distinct; if there is only one, one further deletion is available. This contradicts the tests just listed, preserving every anchor. Therefore at $q\le32$ any such root with at least four marks has at least three contacts.

### 3.3. Cubic vertices

A **full** vertex is cubic with three cubic neighbours. For $q\le46$ no full vertex has a mark. Such a root would have exactly one by Section 2. Take its three children, six grandchildren and the mark with it as eleven anchors. For each branch the two grandchild supports consist of the entire home block, two slots in each other block and one residual label, as proved in Section 2. Labels are distinct within a branch.

The file charts.py (marked mode) uses the following construction. List all partitions of the six residual labels up to relabelling, permuting the branches and exchanging siblings, rejecting equal sibling labels. In each five-block the other two branches give ordered partitions into two two-sets and an unused singleton. Their intersection table has margins $(2,2,1)$; try all four leading entries 0 or 1, with a zero required for equal residual labels. Indeed the supports on different branches already intersect in four places in their two home blocks and can meet in at most five in all. The margins determine the rest of the table, which is retained only if nonnegative. Permuting slots realizes the canonical table. Try every seven-set with one slot in each arm block and four residual slots meeting each grandchild support at least three times. This yields 157 neighbourhoods before the mark, 34 with a mark, 16 after sorting columns within blocks over actual branch and sibling permutations. In marked.cpp the exterior pool has weight ten or twelve, no distance 18 to the first ten anchors incident with arms and no further arm to the first four. Apply Section 3.1 with $n=25,B=23$, including its lexicographic condition. There are 13,567,362 calls of the one-contact clique search and zero terminals.

For $q\le12$, a cubic root with two or more marks must have a neighbour of degree one. Otherwise choose one grandchild on each side and any two marks, giving nine anchors. The marks occupy distinct slots in each block and omit disjoint residual pairs, by Section 2; normalize as in two.py. Each grandchild uses its home block and five further slots, at least two in each other block, and must intersect each mark agreement set in at least three positions. Enumerate successively, testing cross distances and sorting columns within each class of block and mark incidence. The 1,486 resulting charts map to 132 representatives under branch permutations with their descendants, mark permutations and coordinate permutations, checked entry by entry. In clean.cpp look for $27-6+c$ mutually clean exterior words clean to the anchors. They have weight ten or fourteen (the third mark was not excluded), and no distance 18 to the first seven anchors. There are 35,185,392 nodes and zero hits. Hence the cubic mark sum in this range is at most $t+2j$: at most $j$ cubic vertices have a degree-one neighbour.

### 3.4. H-pair checks

The nine- and ten-mark chart constructions of **Nine** Sections 1–3 are local to an H-pair, not its ambient size. For precision the three generators and their argument are included here. At $p=9$ the vector $r$ of Section 2 has 18 odd coordinates off the triple and squared norm at most 18. Thus they are signs and the marks form an equidistant set at ten. Since $r\cdot v_s=21+8-27=2$, the auxiliary sign row $-g-r$ is at distance ten to all nine, hence also even. This completes their sum to $-10g$; the extra row need not be in the code. Translate the auxiliary row to zero (at ten, use a real mark instead). Put the H-triple last. Its bits are 111 at both endpoints and 000 in the ten rows. On the first eighteen positions the ten rows are balanced in every column. For the nine nonzero rows mark the places in which each is zero. Each column contains four marks; each row eight, with pair overlaps three.

The incidence matrix $A$ has $AA^\top=5I+3J$. The projection $R=A^\top(AA^\top)^{-1}A$ has diagonal $1/2$, off-diagonal entries $(2c-3)/10$ for column intersection $c$. Each row of $5(2R-I)$ has squared norm 25 with zero diagonal and seventeen odd off-diagonals. Thus exactly one has magnitude three and the others one. Columns are distinct and each has a unique exceptional partner of intersection zero or three. In design.cpp fix one block and its partner to masks $15,240$ or $15,23$ by relabelling. Try the rest among the four-subsets of nine points. Each pair needs three occurrences. Select an unfinished pair of least excess candidates over quota, branching on the least candidate used for it; reject a deficit, an excess occurrence or a second exceptional partner. At eighteen columns all quotas are met since $18\cdot6=36\cdot3$. Actual point permutations preserving the initial unordered pair reduce the output to 48 designs.

On the first eighteen coordinates let one H-endpoint be $u$, the other its complement. Each of the nine nonzero rows has distance 7 or 11 from $u$ there. By balance, the sign scalar product on the chosen zero row is the negative sum of nine numbers $\pm4$, of magnitude at most 18, thus has magnitude 4 or 12. Exchange the endpoints to take $|u|=7$ or 3, only 7 when the chosen zero is a real mark. The generator pointed.cpp tries every such mask passing these nine distances, sorting columns over permutations within the two row-distance classes. This gives 303 charts for nine. At ten, unpointed.cpp also translates each of the ten marks to zero in turn, exchanging endpoints as needed, giving 33 charts. All identifications are actual isometries.

Now use the **36-word** extension in hcover.cpp, with $n=34-p$ and $c=0$. For $p=9$ the chosen zero is not an anchor. Every exterior word has distances ten or twelve to the two H-endpoints, since every mark was included. Their sum is $18+2(3-r')$ with $r'$ its last-three weight. For the clean or one-contact pools this forces $r'=2$ or $1$, determined by even parity. Test one such tail per eighteen-bit head, expanding to all three choices since every anchor has constant tail. Check all distances and count contacts, then use Section 3.1 without restricting lexicographic order. At $p=10,B=17$ there are 57,307,266 nodes, 14,098,020 clique calls, zero terminals; at $p=9,B=12$ there are 153,532,557 nodes, zero clique calls and zero terminals. Thus an H-pair has at most nine marks for $q\le34$ and at most eight for $q\le24$.

## 4. Integer check

The program screen.py tries the 19 energy values stated above. Try even $0\le h\le36$, all nonnegative $i,j,k,t,f$ summing to $w$ with $j\ge4f$ and $b$ even, and every even $0\le e\le130-K/2-3b-h$. In this program $Q$ denotes **exactly $q$**, not the residual unordered budget of Section 3.1. Try every admissible $l$ from Section 2. For a class of $r$ sign rows the elementary identity is
$$
\left\|\sum v\right\|^2=r(r+20)-8\sum_{\{v,v'\}}D_{vv'} .
$$
In particular if $s$ of the $r$ rows satisfy $d_v\ge g>0$, then $s^2g^2\le es(s+20)$ by Cauchy; the same holds for $d_v\le-g$. Use the cap $M(g,e,r)$ equal to zero if $e<g$, equal to $r$ if $e\ge g^2$, and otherwise $\min(r,\lfloor20e/(g^2-e)\rfloor)$.

### 4.1. Reaching the mark total

Use the following caps on sums of mark degrees.

* $H=5h$ on H, decreased to $9h/2$ when $q<\max(h-2,2h-24)$ or $q\le34$, and to $4h$ at $q\le24$.
* $L=i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor)$ at degrees zero and one, and $G=k\min(6,\lfloor(16+e)/4\rfloor)$ at degree two, using $d_v\ge-e$. Degree four contributes zero.
* $C=\min(3t,t+\lfloor2l/3\rfloor)$ at degree three. For $q\le46$ also take $C\le l$ since full vertices have no marks and otherwise $p_x\le l_x$. For $q\le12$ also use $C\le t+2j$.

First check $P_*\le H+L+G+t+\lfloor2N/3\rfloor$. Refine as follows. For $r=4,5,6$ let $m_r$ bound the number of degree-two vertices with at least $r$ marks. At most $u=N-l$ degree-two vertices fail to have two cubic neighbours, because each failure needs an available lower incidence not going to a cubic vertex. Thus Section 3.2 and $d_v=16-4p_v-2q_v$ give
$$
m_4=k,\qquad m_5=M(4,e,k),\qquad m_6=\min(u,M(8,e,k)).
$$
For $q\le32$, also use the caps
$$
m_4\le u+\min(\lfloor q/3\rfloor,M(6,e,k)),\qquad
m_5\le u+\min(\lfloor q/3\rfloor,M(10,e,k)).
$$
Indeed any counted row with two cubic neighbours has $q_v\ge3$, forcing the corresponding negative scalar product. With $G'=\min(G,3k+m_4+m_5+m_6)$ require $P_*\le H+L+G'+C$.

### 4.2. Norm and contact tests

The cubic class has $(3t-l)/2$ internal arms, hence its squared sum norm is at most $T=t(t-16)+12l$. Its sum of $d_v$ is at least $10t-4C-2q$. Require $T\ge0$ and $(10t-4C-2q)_+^2\le eT$, where $x_+=\max(x,0)$. Since at most $\lfloor l/2\rfloor$ cubic vertices have two or more marks, $t-\lfloor l/2\rfloor-q\le M(6,e,t)$. At $q\le46$ at most $l$ cubic vertices have any mark, giving $t-l-q\le M(10,e,t)$.

For the $w-t$ vertices outside H and the cubic class, the internal arms number $(j+2k+4f-l)/2$. Their squared sum norm is therefore at most
$$
R=(w-t)(w-t+20)-12(j+2k+4f-l).
$$
Their sum of $d_v$ is $2e$ minus that on H and the cubic class. Require $R\ge0$ and
$$
(20h+10t-4H-4C-2q-2e)_+^2\le eR.
$$

Finally try every integer $A$ between $\max(0,P_*-L-C-G')$ and $\min(H,P_*)$ for the actual sum of mark degrees on H, and $0\le y\le q$ for the contact sum there. Set
$$
\begin{aligned}
D_H&=20h-4A-2y,\\
R_H&=h(h+4)-8(2A-P_*)_+-8(y-q/2)_+,\\
R_W&=w(w-16)+12b-8(P_*-2A)_+-8(q/2-y)_+ .
\end{aligned}
$$
These are the sum of $d_v$ on H and upper bounds on the squared sum norms on H and its complement. Indeed the H-pairs and arms give the first terms respectively. The excess of mark degrees on one side over the other is at most twice the number of internal marks there; each internal mark reduces the squared norm by 16. Internal contacts on H number at least $(y-q/2)_+$ and similarly on its complement. Require nonnegative norm caps and
$$
|D_H|\le eh,\qquad D_H^2\le eR_H,\qquad (2e-D_H)^2\le eR_W .
$$
The output columns after $K$ are the initial tuple count, coarse rejections, counts of $l$ passing refined mark and then norm tests, and surviving initial tuples (search stops at the first passing $l$ for each). At 124 and above there are none. At 116 there are exactly six surviving tuples, all with $h=36$, all five other class counts zero, and
$$
(e,q)\in\{(0,36),(2,34),(4,32),(6,30),(8,28),(10,26)\}.
$$

## 5. The six all-H cases

Here $P_*=162$, and $q\le36<2h-24$. Thus all eighteen H-pairs have exactly nine marks. Let $G$ be the graph of contacts on the 36 vertices, with $E=q/2$ edges. Over $\mathbf F_2$ use the 22-dimensional space of $(b,c,x)$ where $x$ is an even word of length 21, with nondegenerate form
$$
bb'+bc'+cb'+x\cdot x'.
$$
The ordinary dot product is nondegenerate on the even subspace since its ambient perpendicular is generated by the odd all-ones word. The labels $(1,|x|/2\bmod2,x)$ have Gram matrix $M=I+\operatorname{Adj}(G)$: on distinct words the entry is $1+d(x,y)/2\bmod2$, and distances 16 and 20 are absent. Hence $\operatorname{rank}M\le22$.

If $E=18$ then $e=0$. Each $d_v=20-4p_v-2q_v=0$ forces $p_v\le5$, so the nine marks of each H-pair split four and five, with respective contact degrees two and zero. There are eighteen isolates plus disjoint cycles of total size eighteen. On a cycle of size $s$ the kernel of $I+\operatorname{Adj}$ has dimension at most two by the recurrence from any two successive entries, giving rank at least $s-2\ge s/3$. The total rank is at least 24, impossible.

Suppose $E\le17$. In a connected component with $n$ vertices, $u$ edges and block rank $\rho$, the cost $u-n+\rho$ is nonnegative, since $u\ge n-1$ and $\rho\ge1$. A noncomplete connected component contains an induced three-vertex path, giving $\rho\ge3$ and cost at least two. The total cost is at most $17-36+22=3$.

There must be two equal rows of $M$. Otherwise every nonsingleton component is noncomplete, so at most one exists. That component has $n\ge15$ since the isolates and one more rank must fit in 22. Its rank is at most four by the cost bound. But it has an independent set of size at least $n^2/(n+2u)>4$, by taking vertices preceding all their neighbours in a random order and using Cauchy. Its principal submatrix is an identity, a contradiction.

Equal rows yield a nonzero difference of labels in the radical of their span. Writing $r$ for its radical dimension and $\rho$ now for the total rank, we have $\rho+2r\le22$ by nondegeneracy in the ambient space. Thus $\rho\le20$, whereas nonnegative cost gives $\rho\ge36-E\ge19$. Therefore $r=1$, and all repeated rows give the **same** label difference with ordinary word part $L$ of weight twelve: equal rows force the two vertices adjacent because the diagonal entries are one. In particular no row occurs three times. Total cost is now at most one, so no noncomplete connected component occurs. Complete components have size at most two. We have exactly $E=16$ or 17 isolated edges, all adding the same shift $L$, and $36-2E$ isolates. In particular $e=36-2E\le4$.

Call endpoints of those edges matched. At least $18-(36-2E)=2E-18$ H-pairs have both endpoints matched. Adding $L$ to both endpoints of any such pair gives another H-pair, distinct since $|L|=12$. Group the two pairs into a quartet. This gives at least $E-9\ge7$ disjoint quartets. The two H-pairs of a quartet have the same agreement triple. That triple contains exactly two slots of $L$: the matched partner of one vertex is at distance ten from its H-mate, by the triangle bound and because the contact graph is a matching. If the triple meets the support of $L$ in $a'$ places the distance is $18+12-2(12-a')=6+2a'$.

An H-pair outside a quartet meets its triple in exactly one slot. To see this, take one of the quartet's H-pairs and the outside pair. No contact runs between them. Their four cross defects sum to $1-g\cdot g'$ by the signed half-sums, an even integer. Thus their triples intersect oddly. Equal triples are impossible: a row free of contacts to an H-pair and outside it has scalar product $1$ or $-3$ with its signed half-sum, so its sign product on the triple is the opposite of either endpoint's product. If the triples were equal, their two endpoint products would therefore be opposite. A row outside both, contact-free to both, would then be impossible; such a row exists since the graph is a matching.

For each quartet write its triple as a two-set in the support of $L$ and a centre outside. If all centres agree, the two-sets are disjoint, allowing at most six. If a centre repeats but is not universal, two quartets there give disjoint two-sets and every other centre requires choosing one slot of each. There cannot be a third quartet at the repeated centre, and no choice of those two slots can repeat. This allows at most $2+4=6$ quartets. Hence all centres are distinct. The two-sets then intersect pairwise in one slot and share a common slot: without one, two intersecting edges and an edge avoiding their common slot form a triangle, with no fourth possible. Each H-pair not in a quartet must also contain this common slot, since otherwise its three slots would have to meet at least seven disjoint two-slot remainders after deleting the common slot. It must avoid all the centres. At every centre only its own quartet contributes to $a=\tfrac12\sum_Z v$, and the two H-pairs there have the same sign because $L$ avoids this slot. Thus $e\ge4\cdot7$, contradicting $e\le4$. This proves the theorem.

## 6. Reproduction

In a clean directory with Python 3.10+ (standard lzma), GNU C++20 with 64-bit unsigned long long, sha256sum and cmp, keep assertions enabled. Supply these two exact older ZIPs together in a directory **outside** this package:

| Input | ZIP SHA-256 |
|---|---|
| binary-a21-size44-at-most-four-pairs-20261212.zip | 12602e5dedb4481e53f73d559c45f3e4d05ac3f0d8e654779c361160bc5458d2 |
| binary-a21-five-pair-sole-profile-20261212.zip | e4cf9c7fb12555a9f14167db7716db25fe07d40a97bb3a2b9bad237313d3694c |

These are the FourPairs and SoleProfile inputs at mxym/math commit 551f2a5e58ebc547004385f27350a179360c4a9d, research/theory-2026-12-12/binary-a21-size44-at-most-four-long-pairs. If a copy has a different filename, identify it by exact SHA and restore the indicated filename. The driver checks both hashes before extraction.

    sh replay.sh /path/to/the/two/inputs all

This reruns all the needed earlier maps, both original degree-two extension tests and all the new calculations. For just the new work plus all old maps and the old five-mark extension, omit the final **all**; this version uses the earlier locked four-mark extension result on the original 18,731 charts. Either version rechecks the 255 new representatives, all mappings and anchor maxima, and the entire new integer screen. To check just the integer accounting:

    python3 -B screen.py

No earlier uncertainty about $A_2(21,10)$ is an input. No older long-run result other than the explicitly specified local tests is needed.
