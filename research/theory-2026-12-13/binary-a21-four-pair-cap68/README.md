# Four distance-20 pairs: excluding column energy 76

**Theorem.** For 44 even binary words of length 21 at minimum distance at least ten, suppose exactly four unordered pairs have distance twenty. Put $U=[\mathbf 1,V]$ for the sign matrix $V$, write $U^\top U=44I+2P$, and take $K=\sum_{i<j}P_{ij}^2$. Then **$K\ne76$**. Together with the previous upper bounds and the congruence, this implies **$K\le68$** in this four-pair case.

No exclusion of all four-pair codes is claimed, nor any change to the bounds on $A_2(21,10)$. This note only needs the contact counts 10, 11 and 12 at energy 76; the energy reduction is detailed separately in Section 6.

Delete the eight endpoints to give the 36 words $Z$. Assume $K=76$. Let $E$ count unordered pairs at distance twelve in $Z$, and $q=2E$ the corresponding degree sum. Use the following fixed inputs with their dependencies:

* $E\le12$ at 635625aaeb64eb3ea830ab41bf4ecb06df9947dc, archive SHA-256 b52cb3b77705c8d2fc055c2e1dd1517543a21deff7a2a7573ddd683d156b2083.
* $E\ge10$ at 17cb39758713f4a03def9b1b847674b9b5b26c5b, archive b02051a89f08b7fc6ad37ba777245507e8304beb71cf04ee49412925b48fdcf3.
* The charge, projection, binary-rank and graph arguments at cc1e11be565f7820e0edc713f081c16d85e51cfe, archive 228e29fd59fbefd04e4b1ed62c56f670129f3e8795293d000e355d445677cd2c. We give the changed bounds and regenerate the entire arithmetic domain. In particular **do not transfer** its restrictions requiring $q\le18$, its no-leaf five-mark incidence conclusions without the specified hypotheses, or its single-leaf cubic test.

## 1. Checking the budget-12 input first

Use the **local tests** at 79704e48c0362e6cb909b9407c01e3787bf8878d, Sections 2.1–2.2. File prior/source.zip is that original archive, SHA-256 52061eefdd5d97ad3fe88d70c1c4d371dfb8e6e41d2b8ca0aa30fe6c4c2096f5. File prior.py verifies its manifest, the extracted files and the exact command and receipt. The older Section 2.3 only used a particular consequence through $q\le22$. **We are not extrapolating that sentence to 24.** Instead Section 2.1 and its actual calculation give the following precise budget:

* prior/replay.sh line 36: **./yc84 3 12 <two.txt** after **python3 -B two.py >two.txt**. The generator gives 132 charts, SHA-256 of two.txt 9d60489888341b7b017e97f0f25132ec635c3711bf07327ca461bd3b349589a1.
* prior/LOCAL.txt line 3: **charts 132 max 957 nodes 434605177 leaves 2947592 maxY 12 filtered 10640 pairs4 0 maxZ 0 terminals 0**. The whole original log is included.
* In prior/yc84.cpp the argument 3 selects the mode; the argument 12 is the **unordered** budget. The anchors are root, three children, three grandchildren, two marks. For $c'$ contacts inside these nine, the program sets $Q=12-c'$ and searches for $36-9-Q=15+c'$ clean rows. For any $E\le12$ these follow by deleting one exterior endpoint for each further contact. Both weight ten and fourteen are allowed, so a third mark is not lost. No energy input is read. Four compatible deleted pairs are required, and there is no choice of four even before any further completion.

In the terminology below, the test excludes a cubic with all three children of degree two and at least two marks. The budget applies at $E=10,11,12$; only at 12 is the distinction from the older Section 2.3 consequence needed. As a control, dropping this particular test at 12 changes the arithmetic count from zero to 488, not a claim that any of those profiles is realizable.

## 2. Adjusting the arithmetic

Call distances 12, 14, 16, 18 in $Z$ contacts, marks, arms and H-pairs. All degrees refer to arms unless specified. The $h$ H-endpoints form $H$, and $W=Z\setminus H$ has counts $i,j,k,t,f$ at degrees zero through four; leaves, K-rows and cubics mean the degree-one, two and three rows. Write $T$ for the cubic class. At vertex $w$ let $p_w,q_w,\delta_w,\eta_w$ count marks, contacts, arms and H-pairs. Let $l_w$ count lower neighbours of a cubic and $l=\sum_Tl_w$. With the ordinary sign vector convention, let $a$ be half the sum of the 36 rows, $e=\|a\|^2$. Use
$$
 b=3i+2j+k-f,\quad e=92-h-3b-2E,\quad P_*=\sum p_w=44+3b+3h,
$$
$$
 d_w=w\cdot a=28-6\delta_w-8\eta_w-4p_w-2q_w,\qquad |d_w|\le e.
$$
These identities and the mark and degree caps come from Four108 Sections 1–2 (d4bf565dc8279714fbfb5506d689b38e16950fa1). Each H-pair still has at most eight marks by 035e99a ($K=76,E\le22$). A four-cycle of arms forces 32 contacts, and the girth is at least six. Outside the isolated degree-four stars let
$$
 N=j+2k-4f,\quad R=N-l,\quad
 z=\#\text{ K-leaf arms},\quad d=\#\text{ leaf-leaf arms},\quad
 J=j-4f-z-2d,\quad s=R/2-z-d .
$$
Thus $J$ is the number of cubic-leaf arms and $s$ the number of K-K arms.

### 2.1. Cubics

The cited local tests at 79704e4 give no full cubic ($l_w=0$) at $E\le16$ by yc84 mode 0. A marked cubic cannot have $l_w=1$: two or more marks would require $l_w\ge2$ by Four108, and a single mark in this case is excluded by mode 1 through $E=15$. If there is no leaf neighbour then:

* at $l_w=2$ two marks are excluded by star84, child degrees $(3,2,2)$, through $E=16$; three would require $l_w=3$;
* at $l_w=3$ two or more marks are excluded by the budget-12 mode-3 test just checked.

Consequently a cubic with no leaf neighbour has at most one mark, and any mark requires $l_w\ge2$. We do **not** require $l_w=3$ for such a mark. If it has a leaf neighbour, simply use $p_w\le l_w\le3$. A leaf-neighbour exception permits at most two extra marks over one, at most three extra in $2p_w\le l_w$, and at most one extra in $p_w\le l_w-1$. Thus the cubic mark sum satisfies
$$
 x\le C=\min\{t+2J,\lfloor(l+3J)/2\rfloor,l-t+J\}.
$$
In the control without mode 3 one can instead take $\min\{\lfloor(t+l+2J)/2\rfloor,l-t+J\}$ using star84 including its $(2,2,2)$ test for three marks.

### 2.2. Degree two, including root contacts at twelve

By the low tests of the archived Section 2.2, valid through $E=15$, a K-row without a leaf and with at least five marks has exactly five and two K-neighbours. In particular a TT root (two cubic neighbours) cannot have five or more. We do not use k52.

For a TT root with exactly four marks, use the numerical clean and one-contact thresholds in Four84 Section 2.2 at 3101c24304c60ec369cbfba553f5e816e3ec5ddc. Temporarily remove its $z'$ contact neighbours, all exterior to the eleven anchors since the grandchildren have weight ten. With $c'$ contacts internal to the anchors there are $n=25-z'$ remaining exterior rows and budget $Q=E-z'-c'$. If $z'\le22-E$, then
$$
 n-Q\ge5+c',\qquad 2n-Q\ge28+c'.
$$
As in that test, if necessary take just 23 clean rows ($c'\le4$, so no single-contact row then required); the original unselected rows, including removed contacts, are available for the completed code. Thus $z'\ge23-E$. This is impossible at $E=10,11$, since $z'\le E$. At $E=12$ **retain** the exception $z'\ge11$: it needs $e\ge22$ by $d_w=-2z'$. There are at most two such rows since the total contact degree is 24.

Let $V_5$ count the K-rows with at least five marks and no leaf, called heavy below. These are exactly-five rows with both neighbours K-rows. They have $2V_5$ incidences among $s$ arms, so $V_5\le s$. Bound the number of K-rows with at least four marks by
$$
 F=\min\{k,R-z-2d-V_5+2[E=12,\ e\ge22]\}.
$$
Outside the TT exceptions such a row needs one lower K-incidence, and each heavy row needs a second. Define $a_{\max}=\min(z,F-V_5)$. As before a K-row with five marks requires $e\ge4$, one with six requires $e\ge8$, and at most $a_{\max}$ rows have at least five and a leaf. Hence the K-row mark sum is bounded by
$$
 G=3k+F+V_5+a_{\max}([e\ge4]+[e\ge8]).
$$

### 2.3. Remaining tests and counts

Use the rest of Sections 2 and 2.1 at cc1e11b with these revised $C,F,G$, including the two-endpoint convex bound for the joint norm on all isolates, leaves and K-rows with at least five marks. In particular at least $(2V_5-s)_+$ arms are internal to the heavy set. The closed-star inequalities of Four100 Section 2 and all four class norm and projection tests use their actual parameters. For $r,c,v$ the contacts respectively inside $H$, crossing, and inside $W$, we have $y=2r+c$ for the H contact sum and $v=E-y+r$. Use the full integer ranges in Section 4 of that earlier proof, separately at each $E=10,11,12$. No row from an earlier contact count is taken as an input.

File screen.py outputs all surviving assignments, not just the representatives. In the row files the last field is the contact sum on $W\setminus T$, distinct from $R=N-l$. The mark sums on $H,T,W\setminus T$ are $A,x,B$; the corresponding contact sums are $y,u,q-y-u$. Every row has $i=f=d=z=0$.

| $E$ | Assignments | Section 3 | Left for graphs | Graph groups |
|---:|---:|---:|---:|---:|
|10|1,334|165|1,169|14|
|11|161|0|161|2|
|12|0|0|0|0|

## 3. A sharp norm at sixteen H-endpoints

All 165 entries with $h=16$ have
$$
 E=10,\quad e=8,\quad k=16,\quad t=4,\quad l=8,\quad V_5=8,\quad B=72.
$$
There are no leaves, hence the eight other K-rows all have exactly four marks: the eight heavy rows contribute 40 and the others are capped at four. With $s=12$, at least four arms are internal to the heavy set. Write $S$ for the sum of the eight heavy sign rows. Then
$$
 S\cdot a\le -32,\qquad \|S\|^2\le8(8+20)-24\cdot4=128.
$$
Cauchy with $e=8$ forces equality, $S=-4a$, and exactly four internal arms. Of the sixteen heavy incidences, eight therefore go to other K-rows. Pick such an endpoint $w$ with four marks. It has $d_w=-2q_w\le0$, so $w\cdot S=-4d_w\ge0$. But a single arm to a heavy row gives $w\cdot S\le8-12<0$, impossible.

## 4. Complete arm graphs and rank

For each group $(j,k,t,l,z)$ use the compressed graph enumeration at cc1e11b, Section 4. Pair terminal incidences, allowing loops, parallel edges, bridges and disconnected graphs. Assign all numbers of inner K-rows, leaving every possible partition into separate cycles of length at least six. Direct cubic-cubic, leaf-leaf and cubic-leaf counts are $(3t-l)/2$, $d=0$ and $j-z$ respectively. A path with $a_i$ inner rows contributes $\min(2,a_i)$ K-rows that cannot be heavy. Generate using the group minimum heavy count, then **retain a common arithmetic profile** at subsequent tests. On each graph require enough eligible rows for its $V_5$ and require its $x$ not to exceed
$$
 X=\sum_{w\in T}\begin{cases}
 l_w &\text{if a leaf touches }w,\\
 \min(1,l_w)&\text{otherwise}.
 \end{cases}
$$
This is a relaxation of Section 2.1. In particular if two leaves touch the same cubic, they are not counted as two distinct exceptional cubics.

Let $M=I+\operatorname{Adj}$ over $\mathbf F_2$ on arms alone in $W$, $\nu=\dim\ker M$. Use the following rank facts from cc1e11b Section 3 and 17cb397 Section 2.

1. Necessarily $\nu\ge D_0=14-E-v+\min(2,\lceil r/3\rceil)$. This comes from deleting the H-ends of crossing contacts in the binary Gram matrix, and budgeting at most $2v$ rank loss from inserting the remaining contacts into $W$. Thus the **updated** matrix needs nullity at least $D_0+2v$.
2. A separate six-cycle of arms requires $\nu\ge D_0+2$ by the six-cycle penalty. It suffices to check for the set-aside cycles of length six.
3. Call a coordinate inactive if all kernel vectors vanish there. For $\nu<D_0+2$ every W-contact must use only inactive endpoints: otherwise put it first, and the two-coordinate kernel argument shows zero rank loss, leaving too few updates. They must also be disjoint. If two share an endpoint the combined update has fewer than $2v$ nonzero rows; since this symmetric zero-diagonal matrix is alternating, its rank is even and hence at most $2v-2$. Even rank follows by splitting off a nonsingular two-by-two block whenever there is a nonzero entry. Thus at least $2v$ inactive coordinates are needed even when $\nu=D_0+1$.

The graph files list every assignment after the girth check, with endpoints, inner counts, separate cycles, actual heavy capacity, $X,\nu$, inactive coordinates and level reached. Level 1 is the girth list; levels 2, 3, 4 and 5 pass successively the actual cubic and heavy requirements, the ordinary rank test, the separate six-cycle test and the inactive-count test.

| $E$ | Generated | Girth | Actual capacities | Ordinary rank | Six-cycle | Inactive count |
|---:|---:|---:|---:|---:|---:|---:|
|10|3,778|3,346|1,075|31|17|0|
|11|129|121|47|5|4|2|

These count expanded assignments and need not be numbers of isomorphism classes.

## 5. The last two assignments

Both have $(j,k,t,l,z)=(1,12,3,7,0)$ and $(V_5,D_0,v,x)=(6,2,3,5)$. In the edge order 00,01,12,12,23 the inner counts are as follows; labels start with cubics 0,1,2 and leaf 3, then inner labels in edge order from smaller to larger endpoint.

| Inner counts | Inactive coordinates | Updated nullity (count) |
|---|---|---|
|5,0,2,5,0|0,1,2,3,6,13|2 (9), 3 (6)|
|8,0,2,2,0|0,1,2,3,6,9|2 (9), 4 (6)|

In each $\nu=D_0=2$. Three disjoint contacts on the six inactive positions require a perfect matching. File graphs.py tries all fifteen matchings, even allowing toggles at positions that could not be contacts. None gives updated nullity at least $D_0+2v=8$. This finishes the exclusion of $K=76$.

## 6. The discrete energy conclusion

For distinct words of the original 44 let $D_{xy}=(\operatorname{dist}(x,y)-10)/2$, with zero diagonal. Four108 Section 1 gives
$$
 K=4\sum_{x,y}\binom{D_{xy}}2-1716 .
$$
Since the sum is even, $K\equiv4\bmod8$. In the four-pair case its identity $3b+h+q+e=130-K/2$ and nonnegative terms give $K\le260$. Thus the only candidate values above 68 are $76,84,92,100,108$ and $116,124,\ldots,260$. The earlier exclusions, in dependency order, are:

* $116,124,\ldots,260$ and then $108$ (Four108, Four100 at d4bf565dc8279714fbfb5506d689b38e16950fa1).
* $100$ (Four92 at abd63f2778a88ced18a538cff535ec18a175ae85), then $92$ (Four84 at 3101c24304c60ec369cbfba553f5e816e3ec5ddc).
* $84$ at 98af8fd0fb0295458756c44fc9d9bd4b342e320c, **both** the short reduction and all 303 nine-mark charts, archive SHA-256 f4a3131da4671bc18e41e89b5b9dc2d514310c51addbdb1f21ce8f222cd11cf5 and 38ac00cc89254eed4ff68d5f72f4cc037a02d515e6f4bb9b9d316af7cb1c9d8c respectively.

The remaining value above 68 was 76, now excluded. This uses previous results as inputs, not a claim to rerun their complete searches here.

## Replay

Use Python 3.10+, cmp and sha256sum. **sh replay.sh** verifies the original source and receipt binding and reruns all new arithmetic and graph work, comparing every ledger, including the 30 matching updates. **sh replay.sh yc12** independently regenerates and reruns the budget-12 old mode-3 entry with GNU C++20. **sh replay.sh all** does both. Keep assertions enabled. The complete earlier archive is included, but only this one prior search is singled out for optional replay.
