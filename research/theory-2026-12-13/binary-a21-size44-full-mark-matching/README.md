# No two incident edges between full marked cubic vertices

Let $C$ be an even binary code with 44 words of length 21 and minimum distance at least ten. Give an unordered pair of distinct words defect $D=(d-10)/2$. Call the edges of defects 1 through 4 contacts, marks, arms and H-pairs. These names refer to distances 12, 14, 16 and 18. A vertex is cubic if incident to exactly three arms; it is full if it is cubic and each of its three arm neighbours is cubic. A full vertex is marked when it has a mark.

**Theorem 1.** On the full marked vertices the induced arm graph has maximum degree at most one. This holds without a column-energy hypothesis and **without any assumption on the number of distance-20 pairs**.

**Theorem 2.** In the special case of exactly four distance-20 pairs and column energy $K=76$, delete their eight endpoints. Among the remaining 36 words there are at most **30 unordered** contacts. The accounting for this application is separate from Theorem 1. Neither result excludes 44 words.

## 1. Geometry for Theorem 1

Distances around a triangle sum to at most 42, so defects sum to at most six. Around a vertex, the sets of agreement with two neighbours of defects $d_1,d_2$ meet in $6-d_1-d_2-D'$ positions where $D'$ is their mutual defect. In particular the five-sets of agreement on arms are disjoint, arm siblings have distance ten, and any word incident with an arm or a mark cannot belong to a distance-20 pair. Nor can any word incident with an arm belong to an H-pair.

A square of arms is an entire component: its diagonals have distance ten and the sum of its four sign rows has squared norm $4\cdot21+2(-44+2)=0$. Every exterior word therefore has total defect one to its vertices, using the off-diagonal sign product $1-4D$. A pentagon of arms would have exactly one agreement in each column (an odd number, with no consecutive agreements), not the required 25 agreements. Arm triangles are impossible. In particular at a cubic root the two-level tree has no collisions.

Translate a full root to zero. Its children are the complements of disjoint five-blocks $S_0,S_1,S_2$. The remaining six positions are called residual. Each grandchild in branch $i$ has weight ten and support $S_i\cup B$, where $B$ is a five-set disjoint from $S_i$: this follows from its distance ten to the root and sixteen to the child. In one branch the two $B$'s are disjoint by sibling distance ten. Each $B$ must meet the other two blocks in at least two places each, by minimum distance to the other two children.

Suppose the root has a mark, with agreement seven-set $M$. It uses at most one place in each arm block. A grandchild support must meet $M$ at least three times, by minimum distance. Thus in every branch the two disjoint $B$'s together must use at least four places of $M$. They can use only two in the other arm blocks and at most one residual place each. Equality is forced throughout. Consequently:

* $M$ uses one place in each arm block and four residual places;
* each $B$ consists of two places in each other block and a residual label, with distinct labels for siblings;
* the mark has distance ten to each child and grandchild.

There is **only one** mark. If there were two, their agreement seven-sets would meet in at most two places. Their four-sets of residual places would then meet in exactly two, so those two would have to be the sibling labels on every branch. On a third block compare the two pairs of two-sets supplied by the two other branches. Supports from different branches already have four shared positions in the two home blocks and can intersect in at most five. Equal labels thus require disjoint two-sets on the third block; different labels allow at most one common place. The two four-element unions within that block would meet in at most two places, impossible in a five-block.

## 2. Charts and the two branches

Assume a marked full root has two arm neighbours also marked and full. First fix eleven anchors: the root, three children, six grandchildren and its mark. No anchor can be an endpoint at distance twenty by Section 1.

The generator charts.py edge uses the same 34 charts as Four92 Section 2.2 (abd63f2778a88ced18a538cff535ec18a175ae85); the derivation here does not use any four-pair assumption. Generate partitions of the six residual labels, with different sibling labels, up to renaming, branch permutations and sibling swaps. On each five-block the two other branches each give two ordered disjoint two-sets and a singleton. Their intersection table has margins $(2,2,1)$. Try all four leading entries in $\{0,1\}$, forcing zero for equal labels, as in Section 1; these determine the rest. Nonnegative tables are realized up to permutation within the block. This yields 157 neighbourhoods. Try all mark seven-sets of the forced form meeting each grandchild support at least three times, retaining all 34 marked charts. No further branch symmetry is used.

For each child $y$ that might be full and marked, generate a block of five additional words: the four grandchildren of $y$ not through the root, and its mark. The four grandchildren are new to the eleven. A three-step extension along a branch cannot return to the root or its children or grandchildren, by distances, siblings and the forbidden short cycles through cubic vertices; the root mark has distance ten to all the root grandchildren. The mark of $y$ is new too. It is at distance fourteen from $y$, whereas the root and the two children of $y$ farther from the root are its arm neighbours. The other two root children and the root mark are at distance ten from $y$. The four grandchildren in other branches also have distance ten from $y$, by the two positions used in its five-block.

In trial, translate $y$ to zero and use its own three five-blocks, identified by its three known arms. Generate its mark and the four further words from Section 1. Test sibling distance ten and the lower distance bounds internally and against the anchors. Its mark must have distance ten also from the root and the other two root children, since the latter are grandchildren of $y$ through the root.

Use the same pool of possible exterior words for all additional words. They have weights ten or twelve since the root has used all arms and its unique mark. Their distances to all anchors are at least ten and not twenty, cannot be eighteen to the ten anchors on arms, and cannot be sixteen to the root or three children, which have all their arms specified. These are local restrictions. In particular a word **not** incident with one of the fixed arms or marks is free to belong to a distance-20 pair elsewhere.

For each of the three unordered pairs of branches, join their extension blocks. Equality of a word on different sides is allowed. For distinct words the cross distance must be at least ten and not twenty, since each extension word lies on an arm or mark. In join_sides, for each word used on the left form the bitset of right blocks passing this test against it. Intersect the five bitsets for each left block. The rotation of the three lists tests pairs $(0,1),(1,2),(2,0)$, with no requirement on an unused third branch.

## 3. Completion to 44, with distance twenty unrestricted between remaining words

For each compatible pair of blocks, let $B$ be their **union**, counting coincidences only once. To the original pool restrictions add distances at least ten and not twenty to $B$, not eighteen to the four new grandchildren on each side, not fourteen to the selected two children (unique marks used), and not sixteen to the root grandchildren through those two children (all three arms used). No restrictions from a presumed count of deleted pairs are applied.

On this residual pool use adjacency **exactly** distance at least ten, including distance twenty. Seek a clique of $44-11-|B|=33-|B|$. The routine feasible removes $b-1$ independent sets greedily from a copy of the pool if $b$ more vertices are needed. Any clique of size $b$ must use one of the vertices left over. Branch on the first such choice, intersecting its neighbours with the original pool minus earlier tried choices. The bitset capacity is asserted for each nontrivial completion. A positive and a negative check on a triangle precede the enumeration.

| Statistic | Count |
|---|---:|
| Branch positions over the 34 charts | 102 |
| Tested four-grandchild lists before attaching the child mark | 23,318,549 |
| Five-word extensions | 2,393,171 |
| Largest single branch list | 54,672 |
| Cross pairs covered by bitsets | 60,336,954,513 |
| Compatible block pairs, all tested | 1,002,622 |
| Largest residual pool | 698 |
| Pools large enough to call the clique test | 1,002,584 |
| Clique calls | 1,667,394 |
| Completions | 0 |

This proves Theorem 1. No other energy, contact or degree-profile result is needed for it.

## 4. Application only to the four-pair, $K=76$ case

Let $V$ be the sign rows (zero positive), $U=[\mathbf1,V]$, $U^\top U=44I+2P$, $K=\sum_{j<l}P_{jl}^2$. Here and only here assume **exactly four** distance-20 pairs and $K=76$. Their eight endpoints cannot participate in any mark, arm or H-pair, so Theorem 1 applies unchanged on the remaining set $Z$. Count all degrees now within $Z$. Write $E$ for the number of contact edges, $q=2E$.

Use Four108 Sections 1–3 (d4bf565dc8279714fbfb5506d689b38e16950fa1) and the class norm bookkeeping of Four76's short proof Section 2 (98af8fd0fb0295458756c44fc9d9bd4b342e320c), **not** its $K=84$ profile or contact ranges. Use also Four84 Section 2.1 (3101c24304c60ec369cbfba553f5e816e3ec5ddc) at its actual four-pair budget: for $E\le33$ no two full marked vertices are arm neighbours. This last local result depends on the four deleted pairs, not on a specific energy. Its square-free local setting holds here: squares are entire components and a square would cost $K\ge100$ as shown in Section 1 at 90f1730f978584bf660831e1e85b1c4c1c7b9b10.

Let $h$ count H-endpoints and let $W$ be the other $w=36-h$ words. Count $W$ by arm degrees zero to four as $(i,j,k,t,f)$ and call the cubic class $T$. At each vertex write $\delta_v,\eta_v,p_v,q_v$ for its arm degree, H-indicator, mark degree and contact degree. Put $a=\frac12\sum_Zv$, $e=\|a\|^2$, $b=3i+2j+k-f$. Four108 gives
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,\quad
 P_*=\sum_Zp_v=44+3b+3h,\qquad e=92-3b-h-q .
$$
For $v\in T$ let $l_v$ count lower-degree arm neighbours and put $l=\sum_T l_v$, $N=j+2k-4f$. Four-stars are components. In screen.py suppose $E>30$, so $31\le E\le46$ since $b\ge0$. Take every even $0\le h\le36$, nonnegative counts summing to $w$ with $j\ge4f$, $b$ even and $e\ge0$, and every $0\le l\le\min(N,3t)$ with $l\equiv N\bmod2$.

Write $(A,y),(x,u),(B,R)$ for the mark and contact degree sums on H-endpoints, cubic vertices and the rest. Take all nonnegative such sums with $A+x+B=P_*$, $y+u+R=q$. A full cubic vertex has at most one mark. Other cubic vertices have $p_v\le l_v$ by Four108 Section 2. Thus the number $m$ of full marked vertices satisfies $m\ge x-l$. By Theorem 1 each such vertex has at least two arm neighbours among the other cubic vertices. Their available incidences give $2m\le3(t-m)-l$. For $E\le33$ replace two by three on the left by Four84. Hence use
$$
 x\le\min(3t,t+\lfloor2l/3\rfloor,\lfloor(3t+4l)/5\rfloor),\qquad
 x\le\lfloor(3t+5l)/6\rfloor\quad(E\le33).
$$
Use $A\le5h$ (at most ten marks per H-pair) and
$$
 B\le i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor)
       +4k+M(4)+\min(N-l,M(8)).
$$
As in Four76's short proof, a degree-two vertex has at most six marks, at most five if both arm neighbours are cubic. For at least five or six marks the row product is at most $-4$ or $-8$, respectively. For threshold $c$ use $M(c)=0$ if $e<c$, otherwise $k$ if $c^2\le e$, else $\min(k,\lfloor20e/(c^2-e)\rfloor)$ by Cauchy on their sum.

For a class of $n$ rows with product sum $d$ and squared sum-norm upper bound $r$, require $r\ge0$, $|d|\le ne$, $d^2\le er$. Put $D_H=20h-4A-2y$, $D_T=10t-4x-2u$, $n'=w-t$. Each internal edge of defect $D$ costs $8D$ from the baseline $n(n+20)$. Charging all internal arms and H-pairs and the unavoidable numbers of internal marks and contacts gives:

| Class | $d$ | $r$ |
|---|---:|---:|
| H-endpoints | $D_H$ | $h(h+4)-8(2A-P_*)_+-8(y-E)_+$ |
| $W$ | $2e-D_H$ | $w(w-16)+12b-8(P_*-2A)_+-8(E-y)_+$ |
| $T$ | $D_T$ | $t(t-16)+12l-8(u-E)_+$ |
| remaining $n'$ | $2e-D_H-D_T$ | $n'(n'+20)-12(j+2k+4f-l)-8(2B-P_*)_+-8(R-E)_+$ |

## 5. The four final arithmetic rows

Call a ten-mark H-pair saturated. Write $g$ for its signed half-sum on its agreement triple and $S$ for its ten marks. Each mark is opposite to $g$ on the triple; hence their summed squared norm is at least 300, and at most 300 by minimum distance. Thus all mutual distances are ten and $\sum_S v=-10g$. An outside row $z$ therefore satisfies
$$
 5(D_{zx}+D_{zx'})+\sum_{s\in S}D_{zs}=5
$$
for this pair $x,x'$. An outside H-endpoint has no arm and cannot belong to an H-pair with $x$ or $x'$. Regardless of whether its H-mate lies in $S$, the odd right side forces a contact to $S$ or the pair. At most one endpoint of each other H-pair belongs to $S$. Accordingly the code includes the test
$$
 A>9h/2\ \Longrightarrow\ y\ge h-2-\min(10,h/2-1)
$$
and doubles the right side if $e=0$, since each H contact degree is then even.

All remaining rows have $E=31$ and $i=j=f=0$:

| $h$ | $k$ | $t$ | $e$ | $l$ | $A$ | $y$ | $x$ | $u$ | $B$ | $R$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|10|6|20|2|12|48|4|20|58|24|0|
|10|6|20|2|12|49|4|20|58|23|0|
|10|6|20|2|12|50|4|20|58|22|0|
|12|6|18|0|12|55|10|19|52|24|0|

**First three rows.** At least $A-9h/2\ge3$ pairs are saturated. Every H-pair has a different saturated pair, so some endpoint in each H-pair has positive contact degree. Thus $y\ge5$, not four.

**Last row.** At least one pair is saturated. If two were, the preceding argument with even degrees gives $y\ge12$. For the unique saturated pair $x,x'$ the other five H-pairs each contribute at least one positive contact degree and hence at least two. Equality forces exactly one zero-degree endpoint and one of contact degree two per such pair, with zero contact degrees at $x,x'$. All five of the other zero-degree endpoints must belong to $S$.

Write $b_j$ for those five endpoints and $b'_j$ for their mates. With $g_j=(b_j+b'_j)/2$, the total cross defect between these pairs and the central pair is $1-g\cdot g_j=2$: there is one mark, no contact, and both endpoints cannot be marks. On their common slots the signs are opposite, so each $g_j$ meets the central triple in exactly one slot. Let $J_j$ denote its other two slots.

Every other row in $S$ differs from $b_j$ in at least one of $J_j$, since it agrees on the central triple and no outside word can agree on all three positions of an H-pair. On $S$ the eighteen columns off the central triple are balanced. On the two columns of $J_j$, orienting signs as on $b_j$, the pattern $++$ thus occurs once, $--$ once and each mixed pattern four times. Their product sum is $-6$ in these orientations.

Each of the eighteen columns belongs to exactly one such **absolute-product-six** pair. Indeed the $10\times18$ sign matrix $M$ has $MM^\top=20I-2J$ with $J$ all ones, by mutual distances ten and the common triple. For a column $c$ the sum of squares of products with the other columns is $20\cdot10-10^2=100$. All products between balanced columns of length ten are 2 modulo 4, so $17\cdot4$ leaves only 32, exactly one upgrade from magnitude two to six. Hence the $J_j$ are disjoint or identical. They cannot be identical: a second special row on the same two columns would also have to give a singleton pattern, thus the opposite pattern. It would differ at both slots, giving distance twelve to the first row's mate (the distances to that H-pair sum to $18+2\cdot2=22$, and the first distance is ten). This contradicts contact degree zero.

The $J_j$ are therefore pairwise disjoint, and the one possible common slot on the central triple has matching signs. Thus $g_j\cdot g_k\ge0$ for $j\ne k$, and the cross-defect sum $1-g_j\cdot g_k$ is at most one: **there is no mark between those five H-pairs**. Exactly five internal H marks remain, all at the central pair. Consequently $A-2\cdot5=45$ marks must go from H to $W$, but the $W$ mark sum $x+B=43$ is too small. This proves Theorem 2.

## Replay

In a fresh directory run **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum and cmp. Keep assertions enabled. Use **sh replay.sh local** for Theorem 1 only or **sh replay.sh short** for the arithmetic of Theorem 2. The progress lines on stderr are not terminal results. No network access is required.

Author: Zhang, Yongxian.

[Original archive](original.zip), SHA-256 `dffaeef324856914867c2aa2cffed0918842bd75f70c0ca895967757d291ee39`. [Separate full replay](root-replay.log) matched the original terminal evidence.
