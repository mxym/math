# Exactly four distance-20 pairs: excluding column energy 100

**Theorem.** In an even binary code of length 21, size 44 and minimum distance at least ten with **exactly four** unordered pairs at distance twenty, the column energy $K$ is at most **92**. This does not exclude four such pairs, and is not an improvement to the unconditional bound of 44.

Use **Four100**, README SHA-256 d1157fade0bb4064f0122c43be70b80e2ef08606fe0e0f624b23b9a6e088fcc0, and **Four108**, README SHA-256 7d5afe58d9755a92f9344a3429771ea937a3b54d89e4566b9f709802c5fd63e7, with their listed prior inputs. They give $K\le100$ and $K\equiv4\bmod8$. We suppose $K=100$.

## 1. The 36 rows

Write $V$ for the signs of the original 44 words (zero positive), $W=[\mathbf1,V]$, $W^\top W=44I+2P$, $K=\sum_{i<j}P_{ij}^2$. Delete the eight endpoints at distance twenty to give $Z$ of size 36. Among distinct rows, write $D=(d-10)/2$ and call defects one through four contacts, marks, arms, and H-pairs. No triangle has defect sum exceeding six. We use Four108 Sections 1–2 for:
* All degrees below are in $Z$. Write $h=2s$ for the H-endpoints, $i,j,k,t,f$ for the counts of arm degrees zero through four among the $w=36-h$ non-H vertices. H-endpoints have no arms; degree-four stars are isolated components. For row $v$, let $\delta_v,\eta_v,p_v,q_v$ be the arm degree, H-indicator, mark degree and contact degree.
* Put $b=3i+2j+k-f$, $a=\tfrac12\sum_Zv$, $e=\|a\|^2$. Then $j\ge4f$; $b,e$ are even. At this energy
$$
d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,\qquad
P_*=\sum_Zp_v=50+3b+3h,\quad q=\sum_Zq_v=80-3b-h-e.
$$
In particular **$q$ is ordered**, while all edge budgets in the programs are unordered.
* For a cubic vertex $v$ let $l_v$ count its arm neighbours of lower degree. Put $l=\sum_{v\ {\rm cubic}}l_v$, $N=j+2k-4f$. Then $0\le l\le\min(N,3t)$, $l\equiv N\bmod2$, $p_v\le3$ on cubic vertices, and $p_v\le l_v$ when $p_v\ge2$ there. Call $v$ full if cubic with $l_v=0$.

**Girth.** As in Four100 Section 1 a four-cycle would be an isolated component with no marks, one contact per exterior word, and $b\ge4,\ q\ge64$. Hence $3(b-4)+h\le4$, forcing $b=4,\ h\le4$. Every non-H vertex outside the four-cycle must be full by $j\ge4f$. The full-vertex bound $p_v\le1$ applies since no cubic vertex is on a square. The H-pairs have at most ten marks per pair. Thus $62+3h=P_*\le32-h+5h$, impossible. As before, no triangle is possible and a five-cycle gives exactly one agreement at each slot instead of 25 agreements. The arm graph therefore has girth at least six. The special $(i,j,k,t,f)=(0,0,6,2,0)$ exclusion of Four100 Section 1 depends only on this girth and sign distances.

## 2. Two tests on cubic vertices

### 2.1. Small $q$

When $q\le18$, no full vertex exists, and a cubic vertex with marks has $l_v\ge2$. If no arm neighbour has degree one, such a marked vertex must have $l_v=3$ and $p_v=1$.

To verify this use Four100 Section 1.2: a full vertex cannot be marked at $q\le52$, and $2p_v\le1+l_v$ for a cubic vertex with no degree-one neighbour at $q\le28$. The remaining configurations to exclude are exactly as covered by the table. Translate the root to zero. The first four anchors are the root and its three neighbours, in order, with disjoint five-slot agreement blocks, followed by the specified further neighbours (grandchildren) grouped by branch and then the selected marks of the root.

| Mode | Neighbour degrees | Grandchildren taken | Marks taken | Charts | Largest pool | Nodes | Hits |
|---|---|---|---:|---:|---:|---:|---:|
| 0 | 3,3,3 | 2,2,2 | 0 | 23 | 552 | 67,644 | 0 |
| 1 | 3,3,1 or 3,3,2 | 2,2,0 | 1 | 7 | 858 | 4,594,920 | 0 |
| 2 | 3,2,2 | 2,1,1 | 1 | 140 | 949 | 51,833,625 | 0 |
| 3 | 2,2,2 | 1,1,1 | 2 | 132 | 957 | 101,864,624 | 0 |

Mode 0 uses Four108 charts.py plain; the six grandchildren meet their home block in all five positions, each other block twice and the residual set once, by disjointness of the sibling outside parts. As in Four108 Section 3.3 their six-tuples are covered up to sibling and branch exchanges and column permutations. Mode 3 uses the same two-mark generator two.py from that section: even if there are three marks we choose two. The 1,486 generated lists reduce by checked row and column maps to 132.

In modes 1 and 2 there is a cubic neighbour, so by Four108 Section 2 the mark agreement set has one slot in each block and four in the residual six. Normalize it to the first slot per block and first four residual slots. Each grandchild support has the home block and five more slots, meeting each other block at least twice and the mark agreement set at least three times. Programs weak.py and one.py try these supports, requiring sibling distance ten and all interbranch distances at least ten. After a branch the **whole** list may be normalized by sorting columns within the fixed classes of block and mark incidences. It is then extended using all raw possibilities on the next branch (not a separately normalized branch). In mode 2 one can also swap the two single-grandchild branches with their two blocks, or exchange siblings.

For $a_0$ anchors with $c$ internal contacts, at least $36-a_0-9+c$ exterior vertices can be taken with no contacts to the anchors or each other: discard one exterior endpoint per remaining contact. In clean.cpp use weight ten, and in mode 3 also weight fourteen to allow a third mark. Require all distances at least ten, not twelve or twenty. Disallow distance eighteen to anchors known on arms, and sixteen to the root and the exhausted children (all children in modes 0 and 2, the first two in mode 1, no child restriction used in mode 3). On the exterior graph search for a clique of the required size by the following exact rule. When $L$ more vertices are needed, remove $L-1$ independent sets from a copy of the available vertices. Any clique meeting the target must meet the remainder. Branch on its first used vertex there, removing earlier choices and intersecting the original pool with its neighbours. This gives the four terminal zeroes in the table.

### 2.2. Adjacent full vertices at $q\le60$

At this threshold **two full vertices with marks cannot be arm neighbours**. Use 34 lists (charts.py edge) for the full marked root $x$, with its three arms, six grandchildren and unique mark. Take any arm neighbour $y$ as the second full marked vertex. These are the unreduced marked charts from Four108. To see why the lists can be enlarged to sixteen anchors, note that the mark of $x$ has distance ten to each of its grandchildren by the equality case of Four108 Section 2. It also has distance ten to each of its arm neighbours. Relative to $y$, its three neighbours and two of its grandchildren, those through $x$, have been specified. Its other four grandchildren are new by girth and the distances just noted. The mark of $y$ is also new: $y$ has distance ten to the other two neighbours of $x$, to the mark of $x$, and to the four grandchildren through those other neighbours (their supports use two slots of its block).

In edge.cpp compute the three blocks at $y$ by complementing its differences to its three neighbours. Try all marks there by the one-slot-per-block and four residual rule, at distance ten to $x$ and the other two neighbours of $x$. On each of the two new branches take both grandchildren by the whole-block plus two-plus-two-plus-one rule in coordinates translated by $y$. Require distance ten within branches, at least ten throughout, and only ten or twelve for these new grandchildren to $x$ since all its larger distances are fixed. This gives 23,318,549 branch choices before adding the mark and 2,393,171 lists after it, including repetitions. In the initial universe against eleven anchors, require weight ten or twelve, distances at least ten but not twenty, no eighteen to anchors on arms and no further sixteen to $x$ and its three neighbours. The five additional anchors are required to be in this universe. For the remaining vertices of $Z$ also test distances at least ten, not twenty, to all five.

For a sixteen-anchor list let $c$ be the internal contact count. Give each exterior word weight two less its number of contacts into the list. The score of a set of compatible exterior words is the sum of these weights minus its number of internal contacts. We need a score at least
$$
2(36-16)-30+c=10+c .
$$
Discard nonpositive weights since removing such a word cannot decrease score. Branch on the last used word, intersect with its compatible predecessors and decrement each predecessor weight by one for a contact to that word, again discarding nonpositive weights. The remaining positive weight sum bounds all further score. There are 4,131,466 recursive calls and zero successes. This test uses no bound on the distance-20 pairs other than the size 36 and absence of distance twenty within $Z$.

## 3. Nine and ten marks

The following tests explicitly use the **four** deleted pairs. Fix an H-pair with $p=9$ or $10$ marks between its endpoints. Its anchors are the two endpoints and these $p$ marks. There are no internal contacts, by Four108 Section 3.4 or the following argument. The signed half-sum $g$ of the endpoints has support their agreement triple and each mark is opposite on this triple. The sum $r$ of the mark rows plus $pg$ satisfies
$$
\|r\|^2=20p-2p^2-8\sum D,
$$
with the last sum internal to the marks. For $p=10$ this forces zero and for $p=9$ the eighteen coordinates off the triple are odd, forcing squared norm at least eighteen, hence also $\sum D=0$. The auxiliary tenth row $-g-r$ in the latter case is used only for chart generation, not as an actual anchor.

Use design.cpp, pointed.cpp, unpointed.cpp from Four108, giving 303 pointed and 33 unpointed charts, respectively. After normalization the two H-endpoints have tail 111 and complementary eighteen-bit heads, and all marks have tail 000. At $p=10$ the zero row is an actual mark; at $p=9$ it is the auxiliary row and **is omitted**. We test $L$ additional exterior words in $Z$ clean to the anchors and mutually clean, i.e. no contact to any anchor or one another. The results of extend.cpp are:

| $p$ | $L$ | Charts | Clean leaves | Four-pair trials | Largest residual pool | Completion tests | Hits |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 4 | 33 | 1,092,847 | 245,135,337 | 86 | 19,768,099 | 0 |
| 9 | 7 | 303 | 1,756,054,528 | 33,761,803 | 75 | 266,337 | 0 |

* Form exterior candidates from even words at distances at least ten but not twenty to all anchors. Use only ten or twelve to the two H-endpoints because all their marks are listed and arms and further H-pairs are impossible. For the clean pool additionally disallow twelve to every anchor. Then both H-endpoints have distance ten to the word, forcing two ones in its tail.
* Separately form all possible deleted pairs. An endpoint has distances ten or twelve to all anchors, by the triangle bound. Complement all but one slot to obtain the other endpoint. That slot must be a disagreement with every anchor at distance twelve from the first endpoint, and this suffices. Keep one ordering. Compatibility with either another pair or an exterior word requires all cross distances at least ten.
* Choose clean words in increasing order of head, requiring distances at least ten, not twelve or twenty. Heads are distinct because the tails have length three. By permuting the last three slots (fixing the anchors), the first tail can be mask 3 and the first differing tail, if any, mask 5. Retain potential deleted pairs compatible with every chosen word and prune only if fewer than four remain or too few clean extensions remain. At a leaf enumerate four mutually compatible pairs in descending index order. Intersect their exterior pools with those of the clean choices, using distances at least ten and not twenty inside $Z$. Demand $34-p-L$ further mutually compatible words by last-index recursion. No contact budget is used at this last stage.

Consequently $p\le9$ at $q\le40$, and $p\le8$ at $q\le36$, by deleting one exterior endpoint of each contact and using $34-p-q/2\ge L$ at the respective bounds. We use the stronger clean-set interpretation again below.

## 4. Integer screen and non-H cases

Use the loops, inequalities and notation of Four100 Sections 1–3 with the **new totals of Section 1 here**. In particular $0\le h\le36$ is even, every nonnegative $i,j,k,t,f$ of sum $36-h$ with $j\ge4f$ and even $b$ is tested, and $e$ takes all even values from 0 to $80-3b-h$. For each allowed $l$ we test all class sums $(A,y),(x,u),(B,R)$ of mark and contact degrees on H, on cubic vertices, and on the rest, respectively, with the same closed-star, norm, and degree-two tests. These tests use only the row formula for $d_v$, the actual class sizes, totals $P_*,q$, contact thresholds, and girth; none use the earlier numerical value of the energy. The following are all further changes in screen.py.

* The H mark cap is $5h$, reduced to $9s$ if $q<\max(h-2,2h-24)$ (as before) **or** $q\le40$, and to $8s$ if $q\le36$.
* For $q\le60$, if $m$ full vertices have marks, Section 2.2 gives $3m\le3(t-m)-l$ by counting cubic arm incidences into their complement. Since every other cubic vertex has $p_v\le l_v$, require $x\le\lfloor(3t+5l)/6\rfloor$.
* For $q\le18$, Section 2.1 gives $l\ge t$. At most $j-4f$ cubic vertices have a degree-one neighbour. Each of these has $p_v\le3$, and each other marked cubic vertex needs three lower neighbours and has just one mark. Therefore $x\le t+2j$ and $x\le\lfloor l/3\rfloor+2(j-4f)$: a marked exception consumes at least two lower incidences, and when it has three marks it consumes three. More precisely for such an exception $p_v\le l_v/3+2$. Also each marked cubic vertex consumes at least two units of the total $l-t+j-4f$, counting $l_v-1$ and one bonus if exceptional. Thus at least
$$
n_0=\max(0,t-\lfloor(l-t+j-4f)/2\rfloor)
$$
cubic vertices have no mark. At least $n_0-u$ of these also have no contact, hence $d_v=10$; require $n_0-u\le M(10,e,t)$ for the sign threshold cap of Four100 Section 3. First use $u\le q$.

The initial, cap, coarse, H and final counts are 49,426, 4,217, 772, 8,566 and 1,381. Both total and class count conventions are those of Four100. Only four rows have $h=36$; the others have $i=j=f=0$ and group as follows.

| $q$ | $h$ | Rows | Min $A-8s$ | Max $e$ | Min $u$ | Max $t$ |
|---:|---:|---:|---:|---:|---:|---:|
| 38 | 12 | 9 | 6 | 6 | 32 | 16 |
| 38 | 14 | 148 | 6 | 4 | 26 | 14 |
| 38 | 18 | 76 | 8 | 6 | 18 | 12 |
| 38 | 20 | 521 | 6 | 4 | 17 | 10 |
| 38 | 22 | 510 | 10 | 2 | 10 | 8 |
| 38 | 24 | 88 | 8 | 0 | 6 | 6 |
| 40 | 18 | 7 | 8 | 4 | 27 | 12 |
| 40 | 22 | 18 | 10 | 0 | 16 | 8 |

At least $A-8s$ H-pairs have nine marks since all have at most nine. Use **all** their eleven-anchor sets, one per pair. If a vertex lies outside one such set and has at least two contacts at $q=38$, or at least three at $q=40$, discard this vertex first. The remaining 24 exterior vertices lose at most another 17 vertices by removing one exterior endpoint per remaining contact. This provides the seven clean vertices forbidden by Section 3. Thus every vertex with at least the indicated contact degree must belong to **every** one of these anchor sets.

Yet vertex $v$ occurs in at most $\eta_v+p_v$ such sets. A cubic vertex occurs in at most three and there are at least six sets. Hence $u\le t$ at $q=38$ and $u\le2t$ at $q=40$, with $u\le t$ also at $q=40,e=0$ since then every cubic contact degree is odd by $d_v=0$. Only $h=24,e=0,q=38$ can remain. There are then at least eight sets while every vertex occurs in at most six: an H-endpoint has $p_v\le5$ individually by $d_v=0$, a degree-two vertex has at most four, and the others are cubic. Now every vertex has contact degree at most one, contradicting $q=38>36$.

## 5. The all-H boundary

Here $h=36$, $q=38,40,42,44$ with $e=44-q$. Put $E=q/2$ and let $M=I+\operatorname{Adj}(G)$ over $\mathbf F_2$ where $G$ is the contact graph on these 36 vertices. We give the changes required in Four100 Section 5, especially at $E=21$.

The rank-loss lemma of Four100 Section 5.1 gives repeated rows: without them, summing its rank bounds over components gives rank at least $36-E/2>22$. Thus the rank $\rho$ is at most 20 by the nonzero radical difference. There are still 17 independent vertices, now by Turán since $B(36,16)=24>E$. The common-difference proof there therefore applies unchanged. All repeated rows give the same nonzero binary label difference, hence no row occurs three times.

For each connected component of order $n$, size $m$ and block rank $r$, use cost $c=m-n+r$. The total cost is $E-36+\rho\le E-16$. Isolated vertices and isolated edges have cost zero. Every other component has $m\le2c$ by the rank-loss lemma, since triangles as components would give triple rows. Thus there are at least $32-E$ isolated edges, already enough at $E=19$. At $E=22$, $e=0$ forces all contact degrees even, impossible.

### 5.1. A small component check

For $E=20$ or $21$ every component with $n\ge3$ has $c\le5$, so $m\le10,\ n\le11$. Its rank $r$ is at least three. Indeed the row rank is the dimension of the binary space of component labels modulo the radical, with the induced symmetric form. Each label has self-product one. In dimension one all labels would coincide, and in dimension two the self-product-one vectors form an orthonormal basis: split off one such vector and its nondegenerate one-dimensional perpendicular. Connectedness would again force all labels equal, impossible. More generally self-product is a nonzero linear functional here, so there are at most $2^{r-1}$ distinct labels, and $n\le2^r$ by the multiplicity cap.

Program graphs.cpp builds all trees by adjoining a leaf in every position and identifying equal canonical tree strings. The string at a root is the parenthesized sorted list of its child strings; taking the minimum over roots therefore identifies only isomorphic trees. For each tree add arbitrary missing edges to attain any $n-1\le m\le\min(10,n+2)$ with $2^{n-m+5}\ge n$; these restrictions follow from $3\le r\le n-m+5$ and $n\le2^r$. Every connected graph is covered via a spanning tree. Compute $r$ by binary elimination, skip excessive cost and triple rows, and compute
$$
Z_b=\sum_{\substack{S\subseteq V(G_0)\\|S|\equiv b\bmod2}}
(-1)^{\binom{|S|}2+E(S)}
$$
for each parity in this component $G_0$ ($E(S)$ counts induced edges). The 66,748 trials give 41 signatures $(n,m,r,Z_0,Z_1)$. The maximum $m$ at costs $2,3,4,5$ is respectively $3,5,7,9$; no lower cost occurs. **Every** cost-five case with nine edges has signature $(7,9,3,0,0)$; uniqueness of a graph within a signature is not needed.

At $E=20$ there are at most seven edges in these nontrivial components. At $E=21$ there are at most eight except for this nine-edge signature. In the exceptional case the cost-five component exhausts the total cost bound, so $\rho=20$ exactly.

### 5.2. Why rank twenty excludes the last signature

Use the binary labels $\lambda_x=(1,|x|/2,x)$ with $x$ of even weight in 21 bits. The space has dimension 22. Recall the nondegenerate Gram form $B$ of Four100 Section 5 and the quadratic form $F(b,c,x)=bc+|x|/2$, with nondegenerate polar form $B'=B+bb'$. We have $B(\lambda_x,\lambda_y)=M_{xy}$, $F(\lambda_x)=0$. The difference $\Delta$ of any repeated pair has first coordinate zero, is nonzero and singular, and is orthogonal to every label for both forms.

When $\rho=20$, the label span has dimension at least 21 since it contains $\Delta$ in its radical for $B$. It lies in the 21-dimensional perpendicular of $\Delta$ for $B'$, so equals it. Modulo $\langle\Delta\rangle$ the span has a nondegenerate polar form and $F$ descends because $F(\Delta)=0$. Its signed sum cannot be zero: squaring the sum and changing variables to the difference leaves only the zero difference by character cancellation. Every quotient element is represented by the same positive number of subsets of labels. Thus
$$
0\ne\sum_{S\subseteq Z}(-1)^{F(\sum_{x\in S}\lambda_x)}
=\sum_{S\subseteq Z}(-1)^{\binom{|S|}2+E(S)} .
$$
But the complex sum $\sum_{S\subseteq Z}\mathrm i^{|S|}(-1)^{E(S)}$ factors by components, each giving $Z_0+\mathrm i Z_1$. Its real part plus its imaginary part is the last displayed signed sum. The exceptional component gives a zero factor, a contradiction.

### 5.3. Quartets

We have at least thirteen isolated edges for all remaining $E$. Thus Four100 Section 5.2 again gives at least four quartets of matched H-pairs. Its intersection argument still has a common contact-free row since $E\le21<32$. For distinct centres the energy contribution is at least sixteen, whereas here $e\le6$. For identical or mixed centres six quartets leave no room for even two exterior H-pairs with one matched endpoint. Five would require at least fifteen further contacts against $E-10\le11$, and four at least twenty against $E-8\le13$. This excludes all four all-H rows, proving the theorem.

## 6. Reproduction

Use Python 3.10+, GNU C++20 with 64-bit unsigned long long, sha256sum and cmp, assertions enabled. Supply binary-a21-four-pair-cap108-20261212.zip (SHA-256 93b915883094d7ff6e633d5b19525016067a01f74212becd7ce35ae19e46b87f) in the external input directory. In a clean directory containing this unpacked package run

    sh replay.sh /path/to/input

This runs every new test, including both H searches, and compares all terminal counts. To split the runs use these alternatives, each in a clean unpacked directory:

    sh replay.sh /path/to/input short
    sh replay.sh /path/to/input ten
    sh replay.sh /path/to/input nine

Each verifies the source manifest, fixed source ZIP, chart generators and all intermediate inputs. "short" runs the low-contact cubic, adjacent, component and integer parts, but neither H extension. "ten" and "nine" perform respectively the ten-mark and nine-mark extensions. All three parts are required, along with the prior Four100 and Four108 results; this entry point does not recompute the prior results. CPU costs depend on compiler and bit operations; on supporting machines -mprefer-vector-width=512 can optionally be added.
