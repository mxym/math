# Four distance-20 pairs at energy 76: at least eight contacts

**Theorem.** Let 44 even binary words of length 21 and minimum distance at least ten have exactly four unordered distance-20 pairs. Let $U$ be their sign matrix with a constant positive column adjoined, and write $U^\top U=44I+2P$. Assume column energy $K=\sum_{i<j}P_{ij}^2=76$. Delete the eight paired endpoints, leaving the 36 words $Z$. At least **eight unordered pairs** in $Z$ have distance twelve.

This is a lower bound on a parameter of the putative code, not a lower bound on code size. No recent upper bound on the number of contacts is used. We argue throughout by assuming $0\le E\le7$, where $E$ is the unordered count, and $q=2E$ its ordered version. The symbol $e$ below is a different energy.

## 1. Notation and prior inputs

In $Z$ distinct distances are $10+2D$ for $D=0,1,2,3,4$, with positive defects called contacts, marks, arms and H-pairs respectively. The sum of three defects in a triangle is at most six by the binary perimeter bound. The H-pairs form a matching and no arm meets one. Let $H$ be their $h$ endpoints, and $W$ the other $w=36-h$ words. Degrees without qualification refer to arms. In $W$ let $i,j,k,t,f$ count degrees zero through four. Call vertices of degrees one, two and three leaves, K-rows and cubics; write $T$ for the cubics. For a vertex $v$ write $q_v,p_v,\delta_v,\eta_v$ for its contact, mark, arm and H-pair degrees. At a cubic vertex write $l_v$ for its number of lower-degree arm neighbours, and $l=\sum_{v\in T}l_v$.

Use the following published inputs, all on four removed pairs; the references identify the exact local tests, **not** the numerical screens at different column energies.

* Four108 Sections 1–2 (d4bf565dc8279714fbfb5506d689b38e16950fa1; README SHA-256 7d5afe58d9755a92f9344a3429771ea937a3b54d89e4566b9f709802c5fd63e7). The sign identities before imposing a lower bound on $K$, at the present $K=76$, give
$$
\begin{aligned}
 a&=\tfrac12\sum_{v\in Z}v,\qquad e=\|a\|^2,\qquad b=3i+2j+k-f,\\
 d_v&=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |d_v|\le\|a\|_1\le e,\\
 P_*&=\sum p_v=44+3b+3h,\qquad q=92-3b-h-e,\qquad \sum d_v=2e .
\end{aligned}
$$
Here $b,e$ are even. Agreement five-sets at arms from one vertex are disjoint. A degree-four vertex is unmarked and forms an isolated star, hence $j\ge4f$. A four-cycle would have zero sign sum, forcing one contact to every other word and thus at least 32 contacts. Hence distinct branches have distinct grandchildren. At degrees zero through three the mark caps are $15,10,6,3$; at a cubic vertex with $p_v\ge2$ we have $p_v\le l_v$. These are direct agreement-set bounds.
* Four92 Section 2.1 (abd63f2778a88ced18a538cff535ec18a175ae85; README d7beae08a6456ff0b53cd726f2752886fd0c0d186f3e2216b12dea05a312aaaa). At $q\le18$ each cubic has $l_v\ge1$. If it has no leaf neighbour and is marked, then $p_v=1,l_v=3$.
* Four84 Section 2.2 (3101c24304c60ec369cbfba553f5e816e3ec5ddc; README 735b5a4be5a0521af9fbb32eed2d4038de00b7923529fd7ffd5bdb822bdeabb2) and the low, k52 tests at 79704e48c0362e6cb909b9407c01e3787bf8878d, Sections 2.1–2.3 (archive 52061eefdd5d97ad3fe88d70c1c4d371dfb8e6e41d2b8ca0aa30fe6c4c2096f5). At $E\le7$ any K-row with at least five marks touches a leaf. A K-row with four marks cannot have two cubic neighbours: if it did, remove the $z$ exterior root contacts from consideration. For the eleven anchors with $c\le4$ internal contacts, $n=25-z,Q=E-z-c$ give $n-Q\ge5+c,\ 2n-Q\ge28+c$ since $z\le E$. These are the earlier TT4 cutoffs. Truncate a clean set larger than 23 to 23 as there, when the single-contact cutoff is zero. Deleted words remain available for the old completion to 36.
* Each H-pair has at most eight marks in total. For instance use the nine-mark exclusion at 035e99a, for this same column energy 76 and $E\le22$, with its earlier prerequisites (including the exclusion of ten). Alternatively the eight-mark cap at $q\le24$ already occurs in Four100, Section 3.1. We use no lower bound on the number of H-pairs.

## 2. Three marks and just one leaf

**New local test.** A cubic with three marks cannot have exactly one leaf neighbour when $E\le7$. This test does not require the value of column energy.

Translate such a root to zero. Three marks force $l_v=3$ by Section 1, hence the other two children have degree two. Take nine anchors: the root, its children over the disjoint five-blocks $X,Y,Z'$ in that order with the leaf first, its three marks and the further neighbour on each of the last two branches. They are distinct: grandchildren have weight ten by the triangle rule and a coincidence between them gives an arm square.

A mark agrees with the root on a seven-set meeting each block at most once. Any two such seven-sets meet at most twice. They use at least four slots each in the residual six; consequently each uses exactly four, the omitted pairs are disjoint, and each block carries three distinct marked slots. By column permutation put the blocks on indices 0–4, 5–9 and 10–14. For $b=0,1,2$, mark $b$ uses slot $b$ in each block and omits the residual pair $15+2b,16+2b$ in its agreement set.

A grandchild has weight ten, meets its home child at distance sixteen, and so contains its whole home block in its support. It must use at least two slots in each other block and meet every mark agreement set in at least three slots by minimum distance. File charts.py finds twelve choices on either side and 84 ordered pairs at distance at least ten. Permute marks, optionally exchange the last two branches with their grandchildren, and sort the full binary columns to obtain a key. Equality implies actual equivalence. The result is three charts. Independently, maps.py takes every ten-set and tests the raw distances instead. For each allowed ordered pair it exhibits and verifies a row and column permutation to one of the charts in MAPS.txt (two words, one-based representative number, nine zero-based row images and 21 zero-based column images). The chart multiplicities are 12, 48, 24.

All three charts have zero internal contacts. Among the 27 exterior vertices at least 20 are mutually free of contacts and free of contacts to all anchors: discard an exterior endpoint for every external contact. These clean vertices weigh ten relative to the root since its marks and arms are exhausted. They must be at distance ten or fourteen to the children, whose arms are exhausted, and not at eighteen to the grandchildren since these have arms. Elsewhere allow ten, fourteen, sixteen and eighteen, including on all pairs in the required clique.

File clean.cpp tests these cliques. To find $d$ more members from a pool, remove $d-1$ independent sets. Every qualifying clique uses some remainder member. Branch on its first used remainder member, preserving the removed sets among its potential neighbours. A second verifier cross.cpp generates the pool by increasing ten-set masks, sorts vertices by degree, and instead branches by the last used vertex in a greedy coloring order. A prefix colored in fewer colors than the remaining target can be discarded. Both calculations give:

| Chart | Pool | Size-20 witness |
|---:|---:|---:|
|1|925|none|
|2|945|none|
|3|896|none|

For each chart the relaxed target ten does have a witness. The listed decimal words in CONTROL.txt are checked by maps.py, including all required distances. These are local controls only.

## 3. Two charges and a joint norm

Let $A,x,B$ be the mark sums on $H,T,W\setminus T$, respectively; write $y,u,R$ for contact sums. Thus $A+x+B=P_*$, $y+u+R=q$, and $A\le4h$. Outside four-stars the free lower incidence total is $N=j+2k-4f$. Of these $l$ go to cubics, leaving $r=N-l$ even. Let $z$ be the number of K-row to leaf arms. Then
$$
 0\le z\le\min(j-4f,2k,r/2),\qquad J=j-4f-z .
$$
Here $J$ is an upper bound on the number of arms from leaves to cubics. It may count both ends of a leaf-leaf arm as well, which only relaxes the following inequalities.

**Cubic charge.** If $s_v$ is the number of leaf neighbours of a cubic $v$, then
$$
 p_v\le1+s_v,\qquad 3p_v\le l_v+4s_v .
$$
For $s_v=0$ use Four92. For $s_v=1$ the new local test gives $p_v\le2$ and two marks require $l_v\ge2$. For $s_v\ge2$ the inequalities follow from $p_v\le3$ and $l_v\ge s_v$. Hence
$$
 x\le C=\min(3t,t+J,\lfloor(l+4J)/3\rfloor).
$$

**K-row charge.** Each K-row with at least four marks needs a lower neighbour. Their count is at most $F=\min(k,r-z)$ since the $z$ leaf incidences on K-leaf arms are not K-row incidences. The number with at least five is at most $\min(F,z)$. Five marks require $e\ge4$, six require $e\ge8$ by $d_v$. Thus their whole class has mark sum at most
$$
 G=3k+F+\min(F,z)([e\ge4]+[e\ge8]).
$$

**Joint norm.** Let $I$ consist of **all** isolates and **all** leaves, including those with few marks and those in four-stars. Let $M$ consist only of K-rows with at least five marks. The two sets are disjoint. Denote by $p(S)$ the sum of mark degrees over $S$. The remaining K-rows contribute at most $3(k-|M|)+(F-|M|)$, whence
$$
 p(I)+\sum_{v\in M}(p_v-4)\ \ge\ P_*-4h-C-3k-F .
$$
By summing $d_v$ on $I\cup M$, ignoring its nonpositive contact term and taking the positive part of the resulting lower bound on the negative sum, Cauchy gives
$$
 (4(P_*-4h-C-3k-F)-22j-28i)_+^2
 \le e\,m(m+20),\qquad m=i+j+\min(F,z).
$$
Indeed the squared norm of a sum of $n$ sign rows is at most $n(n+20)$ by minimum distance, and $|I\cup M|\le m$. Also apply this argument separately to $I$ and use the individual degree caps:
$$
 p(I)\le L=\min\left\{i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor),
 \left\lfloor\frac{22j+28i+\sqrt{e(i+j)(i+j+20)}}4\right\rfloor\right\}.
$$
This is a separate test, not an additional contribution to the joint norm. As four-star centres are unmarked, $B\le L+G$.

## 4. Final integer enumeration

File screen.py tries each $E=0,\ldots,7$, all even $h$ from zero to 36, and all nonnegative class sizes summing to $36-h$, with $j\ge4f$, $b$ even and $e\ge0$. It uses $t\le l\le\min(3t,N)$ with the required parity, the displayed range of $z$ and the preceding constraints. It ranges over all $A,y,x,u$ satisfying the specified caps and totals, with the following standard tests:

1. For any class of size $n$ and product sum $D'=\sum d_v$, require a nonnegative upper bound $U'$ on the squared row-sum norm and $|D'|\le en$, $(D')^2\le eU'$. The baseline $n(n+20)$ loses 8 per unit of known internal defect. Class degree sums $d$ out of a total $d_0$ force at least $(d-d_0/2)_+$ internal edges. Thus H loses $16h$ for H-pairs, $W$ loses $12(3w-b)$ for arms, $T$ loses $12(3t-l)$ for arms and $W\setminus T$ loses $12(j+2k+4f-l)$ for arms. Use the mark and contact deductions as shown in the code. The H and T product sums are $20h-4A-2y$ and $10t-4x-2u$; others follow by subtraction from $2e$.
2. Use the weaker closed-star test from Four100 Section 2 (README d1157fade0bb4064f0122c43be70b80e2ef08606fe0e0f624b23b9a6e088fcc0, same commit as Four108). If $a'$ is the number of internal H contacts, there are $y-2a'$ crossing ones and $(y-E)_+\le a'\le y/2$. For a closed arm star rooted at a K-row or cubic, discard H-pairs with a crossing contact to its rows. A contact-free family among the retained H-pairs has size at most five, by the tripartite agreement triples there. Thus for $s=h/2$, the number discarded must be at least
$$
 d_2=\min\{u'\in[0,s]: B(s-u',5)\le a'\},
 \quad B(5v+b',5)=5\binom v2+vb'\quad (0\le b'<5),
$$
by Turán's bound. Each crossing contact affects at most four such closed stars, since degree-four centres are in separate stars. Require an $a'$ in range with $(k+t)d_2\le4(y-2a')$.

The pre-test replaces $C$ by $\min(3t,t+2J,\lfloor(l+6J)/3\rfloor)$, using no new local exclusion. The only change in the second test is restoring the stronger $C$. The counts are arithmetic profiles, not individual codes:

| $E$ | Before | After |
|---:|---:|---:|
|0|103|0|
|1|396|0|
|2|613|0|
|3|950|0|
|4|1,233|0|
|5|1,524|0|
|6|1,455|0|
|7|937|0|

All 7,211 are excluded. This proves the lower bound.

## Replay

Run **sh replay.sh** with Python 3.10+, GNU C++20, cmp and sha256sum. The stages **sh replay.sh local** (all charts, maps, literal controls, and both clique solvers) and **sh replay.sh short** (arithmetic only) can also be run separately. Assertions must remain enabled. Only published prior results are used as inputs; no other files are needed for these computations.
