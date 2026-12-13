# A plane of repeated contact differences is impossible in the all-H case

**Author:** Zhang, Yongxian

**Theorem.** Let an even binary code of length 21 and minimum distance at least ten have 44 words and exactly four unordered pairs at distance twenty. Remove their eight endpoints $Y$, leaving $Z$. Suppose each of these 36 words has a distance-eighteen mate (all H), and that in $Z$ there are at most 27 unordered contacts (distance twelve) and **more than 72 unordered marks** (distance fourteen). In the binary matrix $M=I+\operatorname{Adj}(G)$ of the contact graph, the differences between words with identical rows of $M$ cannot span a binary space of dimension two.

**Application.** This covers dimension two for exactly four distance-twenty pairs at column energy $K=76$. Indeed the separate energy-76 result (README SHA-256 1b2247004f124cf7d53713a44266b86555ed8348b30886f628d197321158ca83) gives the contact bound. For the sign matrix with positive constant column adjoined put $U^\top U=44I+2P$, $K=\sum_{j<l}P_{jl}^2$. Write $D=(d-10)/2$ off the diagonal and zero on it. The diagonal entries of $(UU^\top)^2$ are $656+32\sum_y\binom{D_{xy}}2$, by the ordinary sign products $1-4D$ off the diagonal. Equating traces gives $\sum_{x,y}\binom{D_{xy}}2=(K+1716)/4=448$. Eight distance-twenty endpoints contribute 80, and the 36 distance-eighteen endpoints contribute 216 from their mates. A triangle has total defect at most six, so there are no distance-sixteen pairs, nor any marks to $Y$. This leaves 152 ordered marks, or 76 unordered.

Using **A common difference of repeated contact rows cannot occur in the all-H case** (README SHA-256 f5c955893f57adb934041fc543ac00834003ebc69485f7ef64ffdd3b5faff911, called **One**), this would leave only dimension three, with exactly 27 contacts, for this all-H application. That dimension is not assumed excluded.

## 1. The contact graph

Suppose the dimension is two. Use One Section 1 with $d_0=2$. In brief, the labels $(1,|x|/2\bmod2,x)$ live in dimension 22 (even $x$), with bilinear form
$$
 B((b,c,x),(b',c',x'))=bb'+bc'+cb'+x\cdot x'
$$
and quadratic form $F=bc+|x|/2\bmod2$ having polarization $B+bb'$. The binary Gram matrix for $B$ on the labels is $M$: the only distances are ten, twelve, fourteen and eighteen. Repeated-row label differences span a totally singular plane in the radical of the label span, perpendicular under both forms. Its projection to the ordinary word coordinates is injective. In particular every projected difference mask $w$ satisfies
$$
 w\cdot (x+x')=0\quad\text{for all }x,x'\in Z. \tag{1}
$$
The rank $\rho$ of $M$ is at most eighteen. Each identical-row class has size at most four since its labels lie in an affine plane.

There cannot be seventeen independent contact vertices. On sixteen such labels the polar matrix is $I+J$, and the signed sum for $F$ is $2^8$; the six-dimensional polar complement has signed sum $-8$, since the whole sum is $-2^{11}$. The sum of seventeen independent labels would be singular, perpendicular to the first sixteen and to the repeated-difference plane, with first coordinate one. This gives a totally singular three-space in that complement, impossible by summing over its cosets. Thus $\alpha(G)\le16$. Turán applied to the complement now gives $E=|E(G)|\ge12+4\cdot3=24$.

Use the component test of One Section 2 with the following explicit parameters. Total cost $E-36+\rho\le E-18\le9$. A connected component of order $n$, size $m$, binary block rank $r$ has cost $m-n+r$, and a component other than an isolate or isolated edge has $m$ at most twice its cost, including a triangle. In class.cpp use argument 9 (maximum multiplicity four, edge cap eighteen), with the same non-cut insertion, rank, genuine adjacency relabelling and Gray-order signed factors as in One. Its independence number is also the maximum cardinality of a subset with no internal edges. In combine.py fill all multisets of signatures within cost, adding isolated edges and isolates to reach $E$ edges and 36 vertices. Sum the independence numbers, rejecting totals above sixteen. At rank eighteen require
$$
 \sum_{T\subseteq Z}(-1)^{\binom{|T|}2+E_G(T)}=-2^{27}:
$$
the perpendicular quotient by the singular plane has full image, signed sum $-2^9$ by coset cancellation, and fibers of size $2^{36-18}$. No sign filter is applied below that rank.

Call a **pure component** a connected component that is a clique of order at least two. The complete finite table is SCAN.txt:

| $E$ | Multisets | Minimum number of components | Minimum pure components | Minimum pure components of order at least three |
|---:|---:|---:|---:|---:|
|24|1|16|16|4|
|25|2|16|15|3|
|26|7|15|14|2|
|27|20|14|13|2|

For clarity, all subsequent choices require only the lower bounds fourteen, thirteen and two in the last three columns. In each pure component the rows of $M$ agree. A component of order at least three gives all three nonzero vectors of the difference plane: differences of three distinct words yield three distinct nonzero vectors. Each has weight twelve.

## 2. A contact-free anchor of eleven

At least one H-pair $x,x'$ has nine or more marks between its endpoints, since their mark degrees sum to more than 144. Put $g=(x+x')/2$ now using sign rows; this is supported on their common triple. Each mark of the pair is opposite to $g$ there: the distances to the two endpoints are fourteen and ten. Thus $s$ such marks have summed squared norm at least $3s^2$, at most $s(s+20)$ by minimum distance. Hence $s\le10$.

At ten, equality means all mutual distances are ten and their sum is $-10g$. For any exterior $z$, the ordinary products give
$$
 5(D_{zx}+D_{zx'})+\sum_{\text{ten marks }v}D_{zv}=5.
$$
In $Z$ the only odd positive defect is one, so $z$ must have a contact to one of these twelve vertices. This holds also if $z$ is paired at eighteen to a mark. The anchor itself is contact-free. Its twelve vertices cannot meet fourteen contact components, contradicting this necessary domination. Thus some H-pair has exactly nine marks.

Use the 303 charts of **Four-pair boundary: the nine-mark test at contact threshold 22**, Section 2, at 98af8fd0fb0295458756c44fc9d9bd4b342e320c. This uses only the nine-mark geometry and chart generation, **not** its search threshold. The nine marks have mutually distance ten: subtract the common triple, and the eighteen remaining sums are odd, with squares summing to $18-8\sum_{i<j}D_{ij}$. They form a contact-free anchor together with $x,x'$. The original design.cpp and pointed.cpp regenerate all charts. The auxiliary tenth row in the design is not an anchor. Read a line as one central head followed by the nine mark heads; add tail 111 to that central head and its eighteen-bit complement, and 000 to each mark. All 21-bit masks use the head as the low eighteen bits.

## 3. Realizing thirteen pure components

The code in planes.cpp does not assume that a nonclique component contains at most one anchor.

Select any thirteen pure components including two of order at least three. A selected pure component meets the anchor in at most one vertex; choose a contact edge in it, containing that vertex if present. For each of the $t$ selected components disjoint from the anchor we can add one vertex to the eleven independent anchors and retain independence, so $t\le5$; also $t\ge2$. Thus at least eight anchors participate. All distances between different selected components, or from them to unused anchors, must be ten, fourteen or eighteen. A new word may not be at distance fourteen or eighteen from a central endpoint, as all nine marks of this pair have been fixed and it already has its H-mate.

In each chart enumerate every weight-twelve mask orthogonal to the ten anchor differences from the first mark, as required by (1). For each mask keep the possible single-anchor extensions: translate the chosen anchor by the mask and test the other ten distances exactly. Also generate every even nonanchor word clean to all anchors, i.e. with allowed cross distances as above. Group their unordered contact edges by their weight-twelve difference. That difference is in the enumerated list by parity of the distances to the anchor; this lookup is asserted.

For masks in increasing order try two and their XOR, requiring the XOR to be larger than both and of weight twelve. This takes every possible plane once. Keep only clean edges whose first endpoint differs from the first mark by a word orthogonal to both basis masks; the other endpoint then also passes, since the basis masks have intersection of size six. Take the union of the usable anchored options, requiring it to cover at least eight anchors and, with the candidate outside edges, have at least thirteen choices.

In **outside**, choose outside edges by their last index, retaining earlier edges mutually compatible with that edge. Restrict each anchor's choices by compatibility with the newly selected edge. At any depth, the number already selected plus the number of available anchors plus the number of available earlier edges must suffice for thirteen. Also the number of available anchors plus five must suffice. When possible, **anchors** chooses the rest in increasing anchor index, checking cross distances among the proposed companions. Overlap is impossible because distance zero is never accepted between different selected components.

The union of the eleven anchors and thirteen representative edges has $n=24+t$ words. Any $n$ words of $Z$ must contain at least $n-18$ actual H-pairs: the $36-n$ remaining words can cover at most that many of the $n$ words as mates. Count actual pairs at eighteen and discard failures. Choose two different representative edges in increasing order, and try a third vertex for each by adding any nonzero plane vector to its first endpoint. Require contact with both ends of that edge and the required cross distances to every other row, including any previously added third vertex. Test the number of H-pairs again for $n=26+t$.

| $t$ | Representative assignments | First mate test passed | Compatible two-triangle extensions | Second mate test passed |
|---:|---:|---:|---:|---:|
|2|63,396|38,532|116,976|58,512|
|3|63,000|25,620|8,868|624|
|4|5,700|624|84|0|
|5|204|0|0|0|

The first thirty charts alone have 1,026 assignments, 192 compatible extensions and zero passing the second count. That is **not** the result for the whole domain: there are 59,136 passing extensions in all.

## 4. Four removed pairs by literal compatibility

Each endpoint of $Y$ must have distance ten or twelve to all words under consideration. For each chart with a passing extension, removed.cpp first constructs all admissible **pairs** against the original eleven anchors. Enumerate every even word $u$ passing the distance test. Its partner must complement all but one bit. At distance $d$ from $u$ to a fixed row, that second distance is $20-d+2b$, with $b=1$ when $u$ differs from the fixed row at the retained slot. Intersect all such disagreement masks over distance-twelve rows, and try every surviving slot. Keep each unordered pair once. Different pairs need not have different agreement slots or signs.

For each extension, require both endpoints to be at distance at least ten from all additional words. This suffices since their two distances to any word sum to at most 22. Search for four pairs with all four cross distances at least ten between any two pairs, by choosing the last pair recursively.

| Chart | Extensions | At least one pair | Pool of size at least four | Largest pool | Compatible fours |
|---:|---:|---:|---:|---:|---:|
|121|7,752|192|192|6|0|
|122|5,376|48|48|6|0|
|137|5,784|240|240|6|0|
|241|336|0|0|0|0|
|293|23,712|2,880|768|13|0|
|296|576|0|0|0|0|
|298|15,600|2,544|1,392|13|0|

In fact **not even two compatible pairs exist** in any pool, checked separately in control.py. As an independent positive control at retained extension 19,355 of chart 293, the 28 actual masks and all thirteen candidate pairs are printed in CONTROL.txt. Direct enumeration of all even 21-bit words gives eleven usable endpoints and thirteen pairs, but all $\binom{13}2$ choices of two pairs have some cross distance below ten. Thus the maximum here is exactly one, e.g. $(287523,1678556)$. The script also independently scans all even words for the first and last retained extension of every active chart. This completes the contradiction for dimension two.

## 5. Replay and files

The original archive has SHA-256 `282ebe6a523b814151d6b6dc7d940a8c514fb902a97e443534d9584349da2c55`. The independent rerun includes all 303 original charts, their downstream candidates, the exact Y pools and the literal controls. See `independent-replay.log`.

Run **sh replay.sh** in a fresh directory with GNU C++20, Python 3.10+, xz, sha256sum and cmp, leaving assertions enabled. This rebuilds the full component domain, all 303 charts, all 132,300 assignments and their extensions, all 59,136 removed-pair pools and the independent controls. **sh replay.sh frozen** instead checks the stored physical assignment log and redoes all other steps, including chart regeneration. No prior long clean-set search is invoked.

* **cases.txt.xz** decompresses to the exact planes.cpp output. A line starting with **p** gives the chart (one-based), $t$, two basis masks, thirteen ordered endpoint pairs (the $t$ exterior ones first), then **h** and the actual H-pair count. The following **e** lines give the two added masks and new H-pair count. The first thirty charts' assignment and extension lines together have SHA-256 766c789ba0c19ae2e6d2be2db6dafb6af255dea70c280ad84306fc1315b2756f. PLANES.txt is the final summary of the same output.
* **y.tsv.xz** decompresses to the retained-extension ledger. Each line gives one-based extension and **p**-line indices (counting only **p** lines for the latter), chart number, two added masks, pool size and every admissible pair. The full list is compared after replay. Y.txt counts extensions, nonempty pools, pools of size at least four, maximum pool size, compatible fours and the initial anchor-only pool for each chart; the last rows give the pool-size histogram.
* The hashes in INTERMEDIATES bind the actual component list and both original chart stages. The original positive-control and terminal files are checked byte for byte.
