# Exactly four distance-20 pairs at energy 76: at most 26 contacts

**Author:** Zhang, Yongxian

**Theorem.** Suppose an even binary code of length 21, size 44 and minimum distance at least ten has exactly four unordered pairs at distance twenty. For its sign matrix with an added positive constant column write $U^\top U=44I+2P$, $K=\sum_{j<l}P_{jl}^2$. Assume **$K=76$**. Remove the eight endpoints of the four pairs. Among the remaining 36 rows $Z$ there are at most **26 unordered pairs at distance twelve**. This is a restriction on one energy, not an exclusion of that energy or of size 44.

## 1. Inputs and three classes

Use the following earlier results, including the prerequisites cited there:

* **At most 27 contacts**, README SHA-256 1b2247004f124cf7d53713a44266b86555ed8348b30886f628d197321158ca83, in particular its initial integer and joint norm tests, with the conventions of 83d293ff427f01b02d1cec1b6611e707c1ade5b9 Sections 4–5.
* **No all-H code on the fifteen-clique contact graph**, README SHA-256 e932392d0d607937766ca180b07418135562d066cf309405b64f53a1a4c01b81, Section 1 and its application. The full 36 cannot all be paired at distance eighteen.
* The **ten-mark local search** at 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2, and the **nine-mark deletion inequality** at 98af8fd0fb0295458756c44fc9d9bd4b342e320c, short proof Section 1 with its completed long search. Only their local geometry with the four removed pairs is used, not the older energy's arithmetic.

On distinct rows of $Z$ call $D=(d-10)/2$ the defect. A contact, mark, arm and H-pair have defects one, two, three and four. Triangles have defect sum at most six. Thus H-pairs form a matching and their endpoints have no arm. It remains to exclude exactly $E=27$ contacts ($q=54$ ordered); there are $h<36$ H-endpoints, class $H$. Off them count arm degrees $0,1,2,3,4$ by $i,j,k,t,f$ respectively. Let $T$ be the $t$ cubic rows, and $B_0$ the other $n=36-h-t$ non-H rows. After the first tests $B_0$ consists only of degree-two rows; we then call these the K-rows. In particular $k$ counts K-rows, not column energy.

Within $Z$ write $p_v,q_v,\delta_v,\eta_v$ for the mark, contact and arm degrees and H-indicator. Denote the mark and contact degree sums in $H,T,B_0$ by $(A,y),(x,u),(B,R)$ respectively. Let $l_v$ be the number of noncubic arm neighbours of $v\in T$ and $l=\sum_T l_v$. Use
$$
 a=\tfrac12\sum_Z v,\quad e=\|a\|^2,\quad
 v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |v\cdot a|\le e.
$$
Here $v$ denotes an ordinary sign row. Also $p_v\le l_v$ at cubic vertices, by Four108 Section 2 at d4bf565dc8279714fbfb5506d689b38e16950fa1 and the full marked cubic exclusion for $E\le30$ at 552d3c6ecdeea26eacda5a246d8b43137ed912ec. An H-pair has at most ten distinct marks; its ten or nine marks, when present, have mutual distance ten. See Four108 Section 2: for nine the eighteen residual coordinates are all odd, so their squared norm is at least eighteen and no positive defect between marks is possible.

## 2. Exact integer screening

In screen.py, branches and joint are the unchanged initial functions of **At most 27 contacts**, now evaluated at 27 with $h<36$. This takes all the integer class sizes and degree sums there, not the output profiles for higher contact counts. In particular, for $b=3i+2j+k-f$,
$$
 e=92-3b-h-q,\qquad A+x+B=44+3b+3h .
$$
Write $S=\sum_T v$, $J=\sum_{B_0}v$, $G=\tfrac12\sum_Hv$. In the old joint test TT, BB, TB are upper bounds on $S^2,J^2,S\cdot J$ respectively. As usual $S^2$ means the squared norm. Put $D_T=S\cdot a=10t-4x-2u$ and $D_B=J\cdot a=2e-D_T-(20h-4A-2y)$. Projecting off $a$ and applying Cauchy gives
$$
 (D_T D_B-e\,\mathrm{TB})_+^2
 \le (e\,\mathrm{TT}-D_T^2)(e\,\mathrm{BB}-D_B^2).
$$
At $e=0$ this inequality is vacuous. There are 291 profiles before this last test and 147 after. In **all** 147, $i=j=f=0$ and $n=k$.

For each remaining profile, grid enumerates the **unordered** mark/contact edge counts $(p_{XY},c_{XY})$ in and between the three classes, now labelled $T,K,H$. Choose the two counts in $TT,TK,KK$ in that order from zero to the remaining degree capacity (halved within a class). This forces both remaining cross counts to H by subtraction, and the internal H counts by halving the residual H sums. Require all nonnegative. For $s=h/2$ the ordinary three-vector Gram matrix has entries
$$
\begin{aligned}
 S^2&=t(t-16)+12l-16p_{TT}-8c_{TT},\\
 J^2&=k(k+20)-12(2k-l)-16p_{KK}-8c_{KK},\\
 G^2&=s(s+2)-4p_{HH}-2c_{HH},\\
 S\cdot J&=tk-12l-8p_{TK}-4c_{TK},\\
 S\cdot G&=ts-4p_{TH}-2c_{TH},\\
 J\cdot G&=ks-4p_{KH}-2c_{KH}.
\end{aligned}
$$
These use $v\cdot w=1-4D$ off the diagonal, $(3t-l)/2$ internal T arms and $(2k-l)/2$ internal K arms. Check all principal minors, including the determinant. The early two-class cutoff uses only the upper bound for $J^2$ before charging internal marks and contacts.

| $h$ | $k,t,e$ | Projected rows | Rows with any Gram pass | Passing allocations | Necessary facts after the test |
|---:|---|---:|---:|---:|---|
|12|8,16,2|74|53|644|$A\ge56,\ u\ge43$|
|14|8,14,0|7|7|1,140|$14\le x\le l\le16,\ 62\le A\le64$; if $A\le63$, $l=16,\ x\ge15$|
|18|6,12,2|47|0|0|none|
|20|6,10,0|19|13|457|$10\le x\le l\le12,\ 86\le A\le90,\ c_{TT}\le4$|

TABLE.txt contains the full 147 rows and the number and maximum $c_{TT}$ of their passing allocations ($-1$ for none). A passing allocation is not asserted realizable. In particular **$h=18$ is excluded**.

## 3. Ten-mark anchors

An anchor here consists of an H-pair and **all** its nine or ten marks. It has no internal contacts. A cubic vertex can belong to at most $p_v$ such anchors because each inclusion uses a mark to a different endpoint.

For a ten-mark anchor, every exterior vertex has $q_v\le2$. In fact if $q_v\ge3$, temporarily discard this one exterior row. There remain $n'=23$ exterior rows with at most $Q=27-q_v\le24$ contacts including those to the anchor. Among these retained rows choose the lexicographically first maximum set with no contacts internally or to the anchor (the eighteen-bit head order). Its size $r$ is at most three by the local test of Four92 Section 3, independent of the total contact count. Each omitted retained row touches the union. If $j'$ touch it exactly once and there are $u'$ edges among those, then $Q\ge 2(n'-r)-j'+u'$. Covering these internal edges leaves at least $22-2r$ mutually clean single-touch rows. This is precisely enough for the ten-mark search ($0\le r\le3$, target $2\cdot24-26-2r$). The lexicographic replacement condition and distinct targets among rows hitting clean members hold among the retained rows by maximality and choice of order, as in that search. The four deleted pairs remain available to it; the search found no such quartet. We do not treat the reduced set as a new 36-row instance.

**$h=12$.** At least two distinct H-pairs have ten marks since $A\ge56>6\cdot9+1$. A cubic row with $p_v\le1$ is exterior to at least one of those anchors and thus has $q_v\le2$. This is a separate single-row test for each such row, never adding two deletion savings. A cubic row with $p_v\ge2$ already satisfies $q_v\le2$ from $10-4p_v-2q_v\ge-2$. Therefore $u\le2t=32$, impossible.

**$h=14$ or $20$.** Here $e=0$, so on $T$,
$$
 (p_v,q_v)\in\{(0,5),(1,3),(2,1)\}.
$$
At least $2t-x\ge t-2$ vertices have $p_v\le1$. If any ten-mark anchor exists then all these vertices must be among its ten mutually distance-ten marks, so no arm joins them. Yet at least $3(t-2)-l$ arm incidences from them go to cubic vertices, and the at most two remaining cubic vertices can absorb at most six. Since $l\le t+2$ and $t\ge10$, this is impossible.

## 4. Nine-mark anchors and the cubic arm graph

In both remaining rows of the table, $A-4h\ge6$. With no ten-mark H-pair this gives at least **six** nine-mark anchors. For any set $X$ of exterior vertices of one such anchor, the cited nine-mark deletion inequality gives
$$
 \sum_{v\in X}(q_v-2)-c(X)\le E-23=4,
$$
where $c(X)$ counts internal contact edges. Thus we may use this inequality on any at most five cubic vertices with $p_v\le1$: one anchor omits them all. In particular any five one-mark cubics contain a contact; and two zero-mark cubics are impossible even if mutually in contact.

There is no single zero-mark cubic either. If there were one, there would be $m=2t-x-2$ one-mark cubics, since the other cubics have two marks. The zero-mark row and two of those $m$ cannot be mutually free of contacts, by $3+1+1>4$. For $h=14$, $m\ge10$, so at least five are not in contact with the zero-mark row. Those five cannot be a contact clique since each has contact degree three. For $h=20$, $m\ge6$. If $d$ of the $m$ do not contact the zero-mark row, they must form a clique, forcing at least $m-d+\binom d2\ge m-1\ge5$ internal T contacts. This contradicts $c_{TT}\le4$.

Now the graph considered is **the actual arm graph induced on $T$**, not the contact graph. Its degree at $v$ is $3-l_v\le2$ since $l_v\ge p_v\ge1$. Also $l=t$ or $t+2$ since $t\le x\le l\le t+2$ and $l\equiv2k\bmod2$. Thus the sum of degree shortfalls from two is $l-t$, either zero or two. The graph consists of cycles and, when $l=t+2$, one path, allowing a single isolated vertex as a path. Every degree-two vertex in this induced graph has $p_v=1$.

**Three steps.** For any simple three-edge arm path $a_0,y,z,b_0$ in $T$, the ends have distance ten. Translate $y$ to zero. Its three children have disjoint agreement five-blocks $X,Y,Z'$ corresponding respectively to $z,a_0$ and the third child. Both other children of $z$ have weight ten by the triangle bound; their supports are $X$ plus disjoint five-sets outside $X$. Each of those sets meets $Y,Z'$ in at least two slots each by minimum distance. Take one mark of $y$, with agreement seven-set $M$. It uses at most one slot per block, and must meet each of the grandchild supports in at least three slots. The two disjoint outside five-sets thus need four incidences with $M$ in total, but can supply at most two in $Y,Z'$ and at most one residual slot apiece. Equality forces each to use a residual slot and exactly two slots in each of $Y,Z'$. Thus $b_0$ has exactly two ones in $Y$, giving distance ten to $a_0$.

It follows that any five consecutive **one-mark** cubics on a path or cycle must have their ends in contact: gaps one, two, three cannot be contacts (arms, the triangle bound, and the three-step result).

**No cycle.** Every cycle consists of one-mark cubics. The girth is at least six as in the initial screen. Its length $r$ is at most thirteen: at $h=14$ we have $A\le63$ so $l=16=t+2$, leaving at least one path vertex; at $h=20$, $t=10$. Lengths six and seven are impossible since the other route around the cycle forbids a gap-four contact. If $c$ contacts occur within the cycle, the squared norm of its row sum is at most
$$
 r(r+20)-24r-8c=r(r-4)-8c.
$$
At length thirteen, the contact independence number is at most four. Turán applied to the complement gives at least $\binom42+3\binom32=15$ contacts, so the bound is negative. At lengths nine through twelve the gap-four contacts give $c\ge r$, excluding nine through eleven. At length eight there are four opposite contacts. Thus in either remaining case $r=8,12$ the cycle sums to zero. Every exterior vertex then has total defect $r/4$ to this cycle. Each cycle vertex has one arm to a K-row. At length eight that arm alone exceeds $r/4$; at length twelve each K-row can take at most one, impossible since $k\le8$.

## 5. Two negative integer norms

Only one path remains and it covers all $t$ vertices. Number them $0,\ldots,t-1$ in path order. All interior vertices are one-mark cubics; both ends have two K-neighbours and all interiors have one. For nonnegative weights $w_i,b'$ consider the squared norm of
$$
 \sum_{i=0}^{t-1} w_i v_i+b' J .
$$
The baseline is $20\sum w_i^2+(\sum w_i)^2$. Subtract $24\sum_i w_iw_{i+1}$ for arms, and $8\sum_{i=1}^{t-6}w_iw_{i+4}$ for the forced gap-four contacts in the interior. The contributions involving $J$ are bounded above by
$$
 2b'\left[(k-12)\sum_i w_i-12(w_0+w_{t-1})\right]+(b')^2 k(k+20).
$$
Indeed $v_i\cdot J\le k-12l_{v_i}$. Omitted positive defects can only lower the resulting bound.

* **$h=20$, $t=10$.** Take $b'=1$ and weights $1,2,3,4,4,4,4,3,2,1$. The bound is $2624-2112-320-384+156=-36$.
* **$h=14$, $t=14$.** Take $b'=2$ and weights $0,5,8,11,13,14,15,15,14,13,11,8,5,0$. The first four interior vertices $1,2,3,4$ are mutually free of contacts, as are the last four $12,11,10,9$. Each vertex of one four-set must contact at least one vertex of the other by the five-vertex inequality. These cross edges have path gaps at least five and have not yet been charged.

For this last case use the following dual prices, the same on both sides.

| First position | Last position | Weight | Price |
|---:|---:|---:|---:|
|1|12|5|0|
|2|11|8|32|
|3|10|11|55|
|4|9|13|65|

Across the two sets, each weight product is at least the sum of the two prices. The matrix of differences is
$$
 \begin{pmatrix}
25&8&0&0\\8&0&1&7\\0&1&11&23\\0&7&23&39
 \end{pmatrix}.
$$
Since the edges cover every position and prices are nonnegative, the sum of their weight products is at least $2(0+32+55+65)=304$. This does not assume a perfect matching. The resulting norm bound is
$$
 49424-37224-8592-8\cdot304-2112+896=-40.
$$
Both negative bounds are impossible. This exhausts $E=27$ and proves the theorem.

## Independent verification

The original `binary-a21-four-pair-k76-at-most-26-contacts-20261213.zip` has SHA-256 `5babf89f2691541a2acf7b0f0bcf7287a80a96a2a221aeff61498887a9d144aa`. The full integer screen and the two weighted-norm computations were independently rerun and matched the stored output. The inherited arithmetic functions match the earlier 27-contact package, and the anchor arguments use the earlier local searches at their retained-row thresholds. See `independent-replay.log`. The [all-H exclusion](https://github.com/mxym/math/tree/444c5202cb85008a1a1f9b4523ee814e0e0e5120/research/theory-2026-12-13/binary-a21-all-h-excluded-k76) is a fixed input.

## Replay

Run **sh replay.sh** in a fresh directory with Python 3.10+, assertions enabled, sha256sum and cmp. This regenerates all 147 rows and their three-class tests. Independently, **python3 -B paths.py** checks the price matrix and both integer norm certificates without any profile input. The earlier local searches are cited results, not repeated here.
