# Zero sum with 22 H-endpoints: excluding six cubics and eight degree-two vertices

**Theorem.** Take 44 even binary words of length 21 and minimum distance at least ten, with exactly four unordered pairs at distance twenty. Remove the eight endpoints to obtain $Z$. Assume that its ordinary sign rows sum to zero and it has at most 25 unordered pairs at distance twelve. It is impossible for $Z$ to have exactly 22 endpoints of distance-eighteen pairs and all its other fourteen rows to have degrees $3^6,2^8$ in the distance-sixteen graph.

Only this **no-leaf profile** is treated. In particular, this is not an exclusion of every 22-endpoint case, nor a change to the overall bound for 44 words.

Run **sh replay.sh** with Python 3.10+ (assertions enabled), sha256sum and cmp. It checks all 120 graphs, 1,668 integer certificates and the 171 uses of the two-mark lemma; then it extracts the original two-mark archive and verifies that theorem too. No floating-point packages or external files are required. The earlier analytic inputs in Section 1 are not rerun.

## 1. Reductions to a small graph family

Assume such a code. In $Z$ call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Count contacts by $E$ (unordered); write $H$ for the H-endpoints and $W$ for the remaining vertices. H-pairs are disjoint and incident to no arms by triangle perimeter 42. Hence $W$ has six cubic vertices $T$, eight degree-two vertices called K-rows, and 17 edges. All unqualified degrees and edges refer to arms. Put $q_v,p_v$ for the contact and mark degrees. Dotting each sign row with the zero sum gives
$$
 q_v=14-3\deg(v)-4[v\in H]-2p_v.
$$
For the total mark degrees $A,x,B$ on $H,T$, K-rows respectively, this gives
$$
 A+x+B=157-E,\qquad A'=A-(25-E),\qquad A'+x+B=132 .
$$
The program's allocation field named A denotes **$A'$**, not necessarily $A$. This lets the proof use only $E\le25$, without an energy test.

Use the following previous local results:

1. At the present assumptions $A\le93$ by 64cf6c2b33992927a8bc20a21bc3a3cef58dff4a. Each H-pair has at most nine marks, and a set $D$ outside an H9 anchor (the pair and its nine marked rows) satisfies $\sum_D(q_v-2)-c(D)\le E-23\le2$, where $c(D)$ is the number of contacts within $D$. See 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4 and its inputs.
2. At a cubic let $l_v$ count K-neighbours. Then $p_v\le l_v$ by Four108 Section 2 at d4bf565dc8279714fbfb5506d689b38e16950fa1 for $p_v\ge2$, and the full marked test of 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2 for $p_v=1$ at $E\le30$. Write $l=\sum_T l_v$, $r_v=l_v-p_v$ and $r=l-x$.
3. A TT4 is a K-row of mark degree four with both neighbours cubic. If the two other neighbours of each of those cubics have degree two or three, its two cubic neighbours must supply weights totalling at least two, with
$$
 \kappa_v=0\quad(r_v=0),\quad 1\quad(r_v=1,\ l_v\ge2),\quad 2\quad\text{otherwise}.
$$
  This is the local TT4 rule at eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1 and its inputs, recalled in d830af2f6d528224493b83fed287ea21974a2b5c Section 1. Here there are no leaves, so it applies at every TT4.
4. Every H-pair sends at most one mark and at least one mark or contact into a closed cubic star (a cubic with its three arm neighbours), by 8e5ecae82037e76388407e8d937915645cd7c22e.

The arm graph has girth at least six. Triangles violate the perimeter bound; siblings have distance ten by disjointness of the five agreement places on incident arms. Thus a square has both diagonals at distance ten and its four sign rows sum to zero by their squared norm. Every exterior row would have total defect $(d-10)/2$ of one to these four, forcing 32 contacts, impossible. In a pentagon each place has an odd number of agreements without consecutive ones, hence just one, contradicting 25 agreements on 21 places.

There are at least $l-8$ K-rows with two cubic neighbours. Since a K-row has at most four marks by zero sum, at most $32-B$ K-rows have fewer than four. Thus the number $n_4$ of TT4 satisfies
$$
 r+92-A'=l-8-(32-B)\le n_4\le \tfrac12\sum_T l_v\kappa_v\le 3r/2 .
$$
Here $l_v\kappa_v\le3r_v$ individually. Since $x\ge100-A'$ and $l\le16$, we have $184-2A'\le r\le A'-84$. This forces $90\le A'\le A\le93$.

There are at least $A-88\ge2$ H9. A cubic with zero marks or a K-row with at most one misses one of those anchors and has $q_v\ge5$, contradicting the singleton exterior bound. Thus cubics have one or two marks, K-rows two through four. In particular every cubic has a K-neighbour.

Write $b$ for the number of direct arms joining two cubics. Then $l=18-2b$ and there are $b-1$ K-K edges. Thus $b\ge1$. If $A'\le91$ then $184-2A'\le r\le A'-82-2b$, giving $b\le3$. If $A'\ge92$ then at least four H9 exist. The graph on $T$ has maximum degree two, with each degree-two vertex having just one mark. Three consecutive one-mark vertices would have no internal contact (the ends are siblings), miss some H9 anchor and give $3(3-2)>2$. Thus there are no cycles on $T$ and each path has at most four vertices. There are at least two components, so $b\le4$.

## 2. All 120 graphs

A component of K-rows alone would require at least six K-K edges, but there are at most three. Suppress K-chains to edges on the six cubics, retaining their lengths $m$ measured in **K-rows**, including zero on direct arms. This is a three-regular multigraph with nine edges, $\sum m=8$, exactly $b$ zeros and $\sum (m-1)_+=b-1$. Cubics isolated within $T$ still have three incidences; no such vertex is discarded.

* A loop needs $m\ge5$ and so at least four K-K edges.
* Two parallel edges require $m_1+m_2\ge4$, consuming at least two K-K edges. There cannot be two separate double pairs.
* A triple edge uses both entire cubic degrees and must have $m_1+m_2+m_3\ge6$ by summing its pairwise bounds. The other four cubics would then have at most two K-rows available. A simple graph on at most six vertices with minimum degree at least two and girth at least six must be a six-cycle (it has a cycle, with no room for more vertices or a chord). This contradicts those cubic degrees. Nor can a disconnected cubic base be missed: a component has an even number of vertices, and one on two vertices would require a triple or loop.

In six.py, validate lists all labelled bases by taking nine distinct pairs from the fifteen possible, or eight distinct pairs with one doubled, testing degree three. They are precisely the images of the three supplied bases under all permutations: 70 simple and 180 with one double. The two copies of a doubled edge are interchangeable. For each base the program computes actual automorphisms (actions), retaining the order of parallel copies. It requires the shorter of two parallel chains first, and tests their length sum. A length assignment can be skipped only as the image of an earlier one under a base automorphism, or by these parallel conditions. The induced map sends each expanded chain to its corresponding chain, reversing if necessary.

For $b=1,\ldots,4$ choose a multiset of $b-1$ edge indices. Each index used $s>0$ times gets $1+s$ K-rows, then choose enough other indices to get one K-row each and make $9-b$ positive lengths. The other edges are direct. This covers all allocations, including bridges. Expand to actual rows (cubics 0 through 5, K-rows 6 through 13), rejecting nonsimple graphs, any cubic without a K-neighbour and girth below six. For girth, at each vertex the second shell must have no repeats, no first-shell vertices and no internal edge. The counts are

| direct cubic edges $b$ | 1 | 2 | 3 | 4 | total |
|---|---:|---:|---:|---:|---:|
| graphs | 2 | 12 | 47 | 59 | 120 |

The earlier exploratory total 110 was a mental addition error, not a graph range. The verified zero-based indices here are 0 through 119.

For each graph, allocations tries all cubic mark degrees between one and $\min(2,l_v)$. Start each K-row at four marks, except that if it has two cubic neighbours of total weight below two, start it at three. Subtract a multiset of additional units to realize total $132-A'$ for every $A'=90,\ldots,93$; reject entries below two. This produces 5,663 allocations before the tests below.

## 3. Necessary linear systems

Complement each column to make the bit at row 0 zero. Its agreeing arms form a matching by the sibling argument. File six.py assigns each next bit both ways; reject only two or more agreements to earlier neighbours or an agreement to a vertex already used by such a matching. This produces every permissible cut, without requiring distinct columns in an actual code.

A pair not joined by an arm has at most eleven agreements. Siblings have exactly eleven; so do the ends of a path of length three with both internal vertices cubic, by the three-edge rule in 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4. Both interiors have a mark here. To see this directly, translate one internal cubic to zero, with disjoint agreement five-blocks for its three neighbours. A mark of that cubic has seven zeros meeting each block in at most one point. At the other internal cubic, its two other neighbours have supports equal to its block plus five points each (by the sibling distances), these extra five-sets disjoint and meeting each other block in at least two by minimum distance. Each support must meet the seven zeros in at least three points, so the two extra five-sets must account for at least four such meetings. At most two are available on the other blocks and at most one per extra set outside all blocks. Equality forces each extra set to meet each other block exactly twice. This gives distance ten to both other neighbours of the translated cubic.

Use a vector for each cut with entry 0 equal to one, then 91 entries of agreement indicators in nested order $(i,j)$, increasing outer index $i=0,\ldots,13$, inner $0\le j<i$. The target $B_0$ consists of 21, then fives on arms and elevens elsewhere. On each free pair not fixed as above include a unit slack column for that entry. The true multiplicities and slacks yield a nonnegative solution: each slack equals $d-10$. Only distances ten, twelve and fourteen are possible there, since every row has an arm and no row of $W$ is in an H-pair. The unrestricted real systems used to exclude solutions are relaxations.

All tests in verify.py use integer price vectors. A certificate $y$ for target $B$ and the indicated slack columns checks
$$
 y\cdot X\ge0\quad\text{for every cut column }X,\qquad
 y_j\ge0\quad\text{at every allowed slack index }j,\qquad y\cdot B<0 .
$$
These conditions exclude every nonnegative solution.

## 4. From prices to the two-mark theorem

The file certificates has one JSON object per graph in order. Its d entries store sparse signed integer prices keyed by the test below. The verifier requires exactly one record per graph and consumes every price.

* **base.** Use the full system with target $B_0$.
* **4/j and 2/j.** Subtract the indicated amount times the unit vector at free index $j$ from $B_0$ while still allowing all free slacks. A solution with slack at least that amount would survive by reducing this slack. The same price can exclude slack at least $a$ on **any** free pair $k$ with $ay_k>y\cdot B_0$. At $a=4$ this excludes a mark; at $a=2$ it forces slack zero.
* Each non-base graph with allocations has at most four possible mark positions left. Consider all subsets of size at most four. Indeed if there are $m$ marks and $c$ contacts inside $W$, the squared norm of its sign sum is $14(20+14)-24\cdot17-16m-8c=68-16m-8c\ge0$. A subset specifies **all** internal marks, not a lower bound.
* For that subset, subtract the internal mark degree from $p_v$ to obtain the mark count to $H$; discard negatives. On every closed cubic star the total to $H$ must be at most eleven, and adding **all** its contact degrees must give at least eleven. This is input 4 from Section 1, allowing extra contacts internal to $W$. There are 529 surviving combinations of graph, allocation and subset.
* **all:** Subtract four at each marked position of $B_0$ and drop its slack. Also drop every slack already forced zero. An exact price may reject this entire group (49 combinations). Otherwise **sub:** further drop free slacks incident to any four-mark K-row, since $q_v=8-2p_v=0$ and all its marks have already been specified or go to $H$. Identical slack sets for the same graph and mark subset require only one certificate. This accounts for 309 combinations. The remaining slack variables are allowed arbitrary nonnegative values, not rounded or capped.
* **Graph 2.** For 171 combinations, verify.py checks the exact labelled arm list and checks that both $(10,9)$ and $(11,8)$ are marked in **each** case. File ROWS preserves those inputs with graph number, $A'$, the ordered mark degrees and every internal mark. The groups of 27, 42, 42 and 60 use subsets of pair indices $\{55,64,74,85\}$ containing 55 and 64. Apply 8de7a374c877adedd505ceff468d15ba8416c752: these two marks alone on that graph force at least 34 contacts between $W$ and $H$, impossible. All its hypotheses hold: zero sum, eleven H-pairs, every other row on an arm, and the specified graph and marks. This use is independent of its exploratory list of 17 profiles. The theorem with the original 99-column system, two 21-column realizations and extension checks is replayed from the embedded unmodified ZIP.

The exact prices number 57 base, 1,154 mark, 315 contact, 10 all-group and 132 restricted-group certificates. These and the two-mark case cover the required domain. The proof does not infer infeasibility from any solver status.

For transparency discover.py and discovery.log record the single numerical discovery run, using SciPy/HiGHS with a single thread. Discovery is **not** an input to verification. The 2,425 exploratory solver calls include attempts with no negative price; no rejection is based on those attempts. Different solvers need not reproduce these particular prices.

Reproduction archive: `binary-a21-zero-sum-22-six-eight-20261213.zip`, SHA-256 `70ea167d0a1d4a9a791e71fd4de8a1f1cf1501bc2e741cdb4999234506057099`.
