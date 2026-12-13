# A one-unit mark deficit at a four-mark root, and at most 24 contacts at energy 76

**Application.** In a binary even code of size 44, length 21 and minimum distance at least ten suppose there are exactly four pairs at distance twenty. Let $K=\sum_{i<j}P_{ij}^2$ where $U^\top U=44I+2P$ for the sign matrix with an added positive constant column. If **$K=76$**, deletion of the eight paired endpoints leaves $Z$ of size 36 with at most **24 unordered** pairs at distance twelve. Neither energy 76 nor size 44 is excluded.

Call distances twelve, fourteen, sixteen and eighteen inside $Z$ contacts, marks, arms and H-pairs. Let $p_v,q_v$ count marks and contacts at a row, and $E=\frac12\sum q_v$. A K-row has arm degree two and a cubic row degree three. A TT root is a K-row with two cubic neighbours. TT4 and TT5 specify the exact number of marks of the root. For a cubic $v$, write $l_v$ for the number of lower-degree arm neighbours. A side of a TT4 root $o$ is one of its two cubic neighbours, together with the ensuing branch of the arm graph. A side is saturated if its cubic neighbour has $p_v=l_v$.

**New local lemma.** With the four deleted pairs as above, independently of $K$ and $E$, suppose that the four grandchildren of a TT4 root are all cubic or K-rows. If one side is saturated, the other side cannot have $(l_v,p_v)=(2,1)$ or $(3,2)$. This does not include $(1,0)$ or a grandchild of degree one.

## 1. Inputs and profiles for $E=25$

Use these fixed results, with their stated dependencies:

* The two marked branches test, commit 8e0ee9b, archive SHA-256 83278e566258a9576b0ba36eb1b3aa99752345644b4dfb9cd918628f8ab71fa0, gives $E\le25$ in this application. Together with **A four-mark root cannot have two saturated branches**, commit f1a0326, archive SHA-256 7b10795aa5b1c634003a4ea7f05cafce40820fd8646e2b1a4986908f3876ce80, it rules out two saturated sides with the same allowed grandchildren as in the new lemma. Use only the local parts of those proofs for the latter assertion.
* The one-profile paper, 4278f08eb78f421a7d2e6c605e4fb4837583ea97, Sections 1, 2 and 5, and the 26-contact bound, 12a08fab6d27a80bb5115769cb6e668f47673b3c, Sections 1–2. We use the general tests and their prerequisites, **not** the numerical profiles at 26 or 27 contacts.

Suppose now $E=25$. The notation in screen.py follows those papers. The H-pairs form a matching with $h<36$ endpoints in class $H$; the strict inequality uses the energy-76 all-H exclusion. Arm degrees zero through four outside $H$ have counts $(i,j,k,t,f)$. Write $T$ for the cubic rows and $B_0$ for the other rows outside $H$, including any leaves. The mark/contact degree sums in $H,T,B_0$ are respectively $(A,y),(x,u),(B,R)$. Set $b=3i+2j+k-f$, $N=j+2k-4f$, $l=\sum_T l_v$, $a=\frac12\sum_Zv$ in ordinary signs, and $e=\|a\|^2$. As before,
$$
 e=92-3b-h-2E,\qquad A+x+B=44+3b+3h,\qquad y+u+R=2E .
$$
At arm degree $\delta_v$ and H-indicator $\eta_v$,
$$
 v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |v\cdot a|\le e.
$$
Use $p_v\le l_v$ on $T$ (valid for $E\le30$), and at most nine marks per H-pair by the ten-mark search (valid for $E\le26$). The seven classified lists in Section 1 of the one-profile paper exclude the same cases as there when $i=j=f=0$: the seven budgets used $e\ge0$ and $E=(92-3k-h-e)/2$, **not** $E=26$. They cover
$$
 (t,k,(2k-l)/2)\in\{(6,6,0),(6,6,1),(8,6,0),(8,6,1),(8,4,0),(10,6,0)\}.
$$

### 1.1. The TT5 deletion check

If $e\le6$, a TT5 root $o$ has $v_o\cdot a=-4-2q_o$, so $z=q_o\le1$. Its twelve anchors contain no contact of the root. Temporarily delete those $z$ exterior neighbours and let $c$ count contacts internal to the anchors. There remain $n=24-z$ exterior rows, all of weight ten relative to the root, costing at most $Q=25-z-c$ contacts including contacts to anchors. Then
$$
 n-Q=c-1\ge c-2,\qquad 2n-Q=23-z+c\ge22+c.
$$
Thus a largest mutually clean set of the retained rows free of contacts to the anchors has size $s\ge c-2$, with at least $\max(0,22+c-2s)$ further mutually clean rows each meeting its union with the anchors in exactly one contact, by the single-contact calculation in the cited Section 5. Choose the lexicographically first maximum set among these retained rows for the ordering rule. These thresholds suffice for the old **TT5 with zero root contacts, budget 26** clean and single-contact test. That test found no compatible four deleted pairs even against just the anchors and the selected clean set, before any completion involving omitted rows. Our four deleted pairs would still work. The retained rows need not themselves complete to 36 without restoring the temporary deletions.

Consequently in this range every TT root has at most four marks, using also the general cap five. At most $N-l$ K-rows fail to be TT, by counting the lower incidences left after the cubic-to-lower arms. The K-row term in the mark bound in branches is therefore
$$
 4k+\min(N-l,\operatorname{bound}(4))+\min(N-l,\operatorname{bound}(8)).
$$
As before, if $e>6$ drop the first $N-l$ constraint. For $r$ rows each satisfying $v\cdot a\le-d$ one has $r=0$ if $e<d$; otherwise $r^2d^2\le e\,r(r+20)$ by the norm of their sum. This gives bound for $d=4,8$ on K-rows with at least five or six marks.

### 1.2. The saturated-side and H-pair tests

For $i=j=f=0$, $e\le6$, put $m=\min(6,\lfloor(16+e)/4\rfloor)$ and
$$
 D=B-3k-(m-3)(2k-l).
$$
This lower bounds the number of TT4 roots: charge three marks per K-row, up to $m-3$ extra per non-TT row and at most one extra per TT4. All grandchildren are cubic or K-rows. By the two-saturated-sides exclusion, each TT4 root uses an incidence of a cubic with positive deficit $l_v-p_v$. Hence $D\le3(l-x)$, since each such cubic has at most three incidences. This is strong in the script. No such deduction is made in the leaf case.

For $g=A-4h\ge4$, at least $g$ H-pairs have nine marks each. By the nine-mark deletion inequality of 98af8fd0fb0295458756c44fc9d9bd4b342e320c, short proof Section 1, any set $X$ outside one corresponding anchor satisfies
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X)\le E-23=2,
$$
where $c(X)$ counts contact edges inside $X$. This holds for **every** subset of cubic rows with at most one mark each. Indeed each such cubic belongs to at most one anchor, so every set of at most three qualifies. An inclusion-minimal violation with value $b'\ge3$ would have $F(X)-F(X-\{v\})\ge b'-2$ for each member, yielding $|X|(b'-2)\le b'-c(X)\le b'$ and $|X|\le3$ anyway.

For $e\le2$, cubic rows with $p_v\ge2$ have $q_v\le2$ by the product identity. Apply the last inequality to all cubics with $q_v>2$, so $u-2t-c_{TT}\le2$, with $c_{TT}$ the number of unordered contacts within $T$. This is the last test of screen.py. Since only $c_{TT}$ of the individual allocations enters, for each row TABLE.txt gives the count of passing three-class Gram allocations before this test, the largest $c_{TT}$ (or $-1$ for none), and the number after the test.

### 1.3. Totals

The class count and norm test with Section 1.1 gives 9,732 tuples. Requiring $h<36$, joint norm and projection gives 7,513. Removing the classified profiles leaves 3,959. The saturated-side bound leaves 702. The three-class Gram test leaves 477, and the $F$ test leaves **387**, with 83,886 surviving Gram allocations. No tuple is asserted realizable. Every survivor has $g\ge4$, $i=f=0$, and the following table is exhaustive.

|$h$|$j$|$k$|$t$|$e$|$l$|Tuples|
|---:|---:|---:|---:|---:|---:|---:|
|12|0|10|14|0|20|2|
|16|0|8|12|2|14|41|
|16|0|8|12|2|16|303|
|18|0|8|10|0|12|2|
|18|0|8|10|0|14|11|
|18|1|6|11|0|13|3|
|18|0|8|10|0|16|20|
|24|0|6|6|0|8|5|

## 2. Two elementary obstructions

**Short paths when $e=0$.** On $T$, $q_v=5-2p_v$. A zero-mark cubic would have singleton $F=3$, impossible. Thus every cubic has one or two marks and $l_v\ge1$. The arm graph induced by $T$ has degree $3-l_v\le2$. Each degree-two vertex is one-marked. Three consecutive one-mark cubics on a path or cycle are impossible: mutual contacts vanish because the outer two share an arm neighbour (the triangle defect bound is six), while each would have $q_v=3$, giving $F=3$. In particular cycles are impossible and each path has at most four vertices. Counting isolates as paths, the path count is $(l-t)/2$ by summing the shortfall from degree two. Thus $t\le2(l-t)$, excluding 23 tuples including all with a leaf. In the 20 remaining tuples with $e=0$ there are ten vertices in three paths, so none is isolated, as $1+4+4<10$; **every $l_v\le2$**.

**Deficit weighting.** In all remaining 364 tuples there are no leaves, and the earlier lower bound $D$ applies. For each cubic write $r_v=l_v-p_v$ and give it weight
$$
 \kappa_v=\begin{cases}
 0&r_v=0,\\
 1&r_v=1\text{ and }l_v\ge2,\\
 2&\text{otherwise}.
 \end{cases}
$$
Each TT4 root receives weight at least two from the two neighbours by the earlier saturated-side lemma and the new lemma below. A cubic contributes to at most $l_v$ such roots, and $l_v\kappa_v\le3r_v$ in every case (in particular $r_v=l_v=1$ costs just two). Thus $2D\le3(l-x)$. All 344 tuples at $e=2$ fail this inequality. In the 20 others $l_v\le2$ gives $l_v\kappa_v\le2r_v$, hence $D\le l-x$, again contradicted by every tuple. This will prove the application.

## 3. The six new local tests

We now prove the local lemma. Drop the energy and contact budget, retaining the four deleted pairs and the stated degrees.

### 3.1. Branches with one missing mark

Use exactly the TT4 anchor geometry from the two marked branches paper, Sections 2–3. The anchors are the root $o$, its two cubic children, their other two neighbours apiece, and its four marks. Translate the root to zero. The children agree with zero in the first and second five-bit blocks respectively. As in that paper, gen.py and reduce.cpp generate 421,150 lists and 18,986 charts by actual row and column permutations. A word in $Z$ outside the eleven has weight ten or twelve (root arms and marks exhausted), distances ten through fourteen to the children (arms exhausted), ten through sixteen to the grandchildren (each has an arm), ten through eighteen to the four marks. The pool before choosing sides uses these restrictions.

About a child $C$, let $u,v$ be its two neighbours other than $o$. Children of $u,v$ other than $C$ are called descendants on this side. For a saturated side we use the three types exactly as in the cited papers: I has two cubic neighbours $u,v$ and one mark of $C$; II has one cubic and one K-row and two marks; III has two K-rows and three marks. Each gives five additional words (the descendants and the marks of $C$). On the other side we use:

* **II minus** ($l_C=2,p_C=1$): one cubic and one K-row, with three descendants and one mark;
* **III minus** ($l_C=3,p_C=2$): two K-rows, with two descendants and two marks.

These prescriptions are **exact degrees**, not chosen subsets. To check their geometry, translate $C$ locally to zero. Its three arm neighbours agree on disjoint five-blocks, and each mark of $C$ on a seven-set meeting each of these blocks in at most one. A descendant via $u$ has support the $u$-block and five more positions, at least two in each other block, so its distances to $o,v$ are ten or twelve. If $u$ is cubic its descendants have disjoint outside five-sets, and their supports each meet the mark agreement set at least three times. At most two incidences come from the $u$-block, two from the other blocks combined, and two from the six residual positions (each descendant uses at most one). Equality forces the mark to use one position of each five-block and each descendant to use a residual position. Consequently these descendants are both at distance ten to $o,v$ and the mark; they are also at distance ten to each other. This proves the constraints in min2, which tries both choices of cubic neighbour. The K-row descendant is allowed both weights and both possible distances to the other neighbour. In III minus, two agreement seven-sets each use at least four of the six residual positions, and meet in at most two. Thus each uses exactly four and one position in each five-block, and they meet in exactly two. This proves the constraints in min3. In both cases the marks are at distance ten to $o,u,v$.

As in the two cited local proofs the added words lie outside the eleven. A descendant through either branch is distinct from any opposite grandchild by the arm pentagon exclusion. A mark of $C$ cannot be an opposite grandchild: viewed from the opposite child, $C$ is a descendant via $o$ and is at distance ten or twelve to both these grandchildren. Distances to $o$ and $C$ exclude the remaining anchors. Two descendants on this same side via different grandchildren cannot coincide since an arm square containing a cubic row is impossible. Within some lists distances twenty are not explicitly excluded; this only enlarges the search.

### 3.2. Two sides, four pairs and the remaining rows

Both choices of the minus side are used. Each list has length four or five. For each word of a list on one side cache a bit set of lists on the other side whose words are equal to it or have distances ten through eighteen to it. Intersect the sets. The two lists **can overlap**, so a word in both is kept only once for the final count. After a match each unshared word must also avoid distance fourteen to the opposite child and distance sixteen to either opposite grandchild: all the marks of that child and all the descendants through those grandchildren are already present. In join2, lIsFirst says whether the smaller, indexed collection belongs to child 1; taking the opposite child uses index 2 for a list of child 1 and conversely.

|Mode|Sides|Both lists nonempty (oriented)|Raw products|After cross distances, before exhaustion|
|---:|:---|---:|---:|---:|
|0|II minus, I|29,738|542,968,392,928|90,447,247|
|1|II minus, II|12,534|12,193,019,402|2,295,992|
|2|II minus, III|42|765,863|101|
|3|III minus, I|18,751|20,027,355,931|4,047,554|
|4|III minus, II|8,011|459,368,757|84,763|
|5|III minus, III|29|31,860|16|

There are 95,783,380 matches after that exhaustion test. These are search records, not equivalence counts. For each chart with a match enumerate every possible deleted pair. At least one end has weight ten: the weights are ten or twelve with sum at most 22. Take its complement retaining a single bit; for each anchor at distance twelve this bit must be a disagreement and at distance ten either choice works. If the mate has weight ten keep a single ordering, otherwise accept regardless of ordering. Cache for each additional word the bit set of pairs both of whose endpoints are at distance at least ten from it. Intersect over both lists. Enumerate all four-subsets with all six interpair comparisons passing the same minimum test. The triangle bound ensures distances ten or twelve to both ends in each test. The retained positions may repeat.

For a passing choice let $b'$ be the number of distinct additional words across both lists. The $25-b'$ further rows of $Z$ must be in the original pool with two additional restrictions: at most twelve to each child (marks exhausted) and at most fourteen to each grandchild (arms exhausted). They must have distances ten through eighteen to every additional word, ten or twelve to every deleted endpoint. If this pool has size at least $25-b'$, call the record dense. For dense records the function tail chooses a final vertex, restricting to earlier compatible vertices until the required number is attained or impossible. An independent coloring check is below.

There are 1,433,329 passing quartet records, of which 3,594 are dense; none allows enough mutually compatible words. This proves the local lemma and finishes the application.

### 3.3. Independent terminal check

The compressed dense.txt.xz contains all 3,594 dense records, SHA-256 df48d07ecb19624168687774e34c1dbef92680c8bd42ae5628c4184d28976843 after decompression. A line gives the one-based chart, mode, two list lengths, the two lists of masks (low bit first), eight masks grouped as four deleted pairs, required count, available count and available masks in increasing order. To check the terminal step, literal.cpp enumerates the weight-ten and weight-twelve masks by distance to each of the eleven anchors, verifies the partial distances and rebuilds each available list. It gives a greedy proper coloring of the graph of distances ten through eighteen on that list by taking independent sets in mask order. In all 3,594 records from 495 charts, even this upper bound on a clique falls short by **at least ten**. The largest pool has size 33. CHECK.txt gives mode, required count, color count and multiplicity, then the summary. This independent terminal check does not replace checking the upstream enumeration.

## 4. Replay

Use **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum and cmp in a new directory. This regenerates all arithmetic, the charts, the six searches and all dense records, compares the fixed terminal report and dense records, and checks those records literally. In total.log hist lines give the number needing each size and the number having each pool size; the latter bucket 29 includes every pool of size at least 29. The separate **sh replay.sh short** regenerates the arithmetic and charts and checks the recorded dense cases, not the six full searches.
