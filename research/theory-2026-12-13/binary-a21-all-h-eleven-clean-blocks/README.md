# Eleven independent repeated contact pairs cannot have a common difference

**Theorem.** Consider an even binary code of length 21, size 44 and minimum distance at least ten, with exactly four unordered distance-twenty pairs. Remove their eight endpoints $Y$, leaving 36 words $Z$. Suppose every word of $Z$ has a distance-eighteen mate (all H). Let $M=I+\operatorname{Adj}(G)$ over the binary field for the distance-twelve graph $G$ of $Z$. We call its edges contacts.

1. There cannot be eleven pairs of words in $Z$, each with identical rows of $M$, with one common nonzero difference mask, and **no contacts between distinct pairs**.
2. If the number $E$ of unordered contacts in $Z$ is **28 or 29**, the dimension $d$ spanned by all word differences from identical rows of $M$ is not one.

The second statement uses the first and an exact signed component calculation. Neither statement assumes the column energy or even contact degrees. Combined with 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc this leaves, at four distance-twenty pairs, energy 68 and 29 contacts, only all H with $d=2$ or $3$. No exclusion of those cases is inferred.

## 1. Signed component calculation under $d=1$

All H excludes distance sixteen, since distances in a triangle sum to at most 42. Apart from distance twenty which has already been removed, the only distances in $Z$ are ten, twelve, fourteen and eighteen. We use the binary-label and component-rank arguments of **A common difference of repeated contact rows cannot occur in the all-H case** (One, README SHA-256 f5c955893f57adb934041fc543ac00834003ebc69485f7ef64ffdd3b5faff911), Sections 1–2, not its $E\le27$ numerical table. The following recalls the details needed.

Use labels $(1,|x|/2\bmod2,x)$ in dimension 22 with even $x$ of length 21. The form $B((b,c,x),(b',c',x'))=bb'+bc'+cb'+x\cdot x'$ has label Gram matrix $M$. The quadratic form $Q(b,c,x)=bc+|x|/2\bmod2$ has polarization $B'=B+bb'$; the labels are singular. Both bilinear forms are nondegenerate. The repeated-row label differences are perpendicular to the label span in both forms, are singular, and project injectively to word differences; $(0,1,0)$ is not perpendicular to any label. Thus these differences span a line $D$ if $d=1$. No row of $M$ occurs more than twice. The quotient $D^\perp/D$ has dimension twenty and both forms descend nondegenerately there. In particular $\rho=\operatorname{rank} M\le20$.

For a graph let
$$
 z(G)=\sum_{S\subseteq V(G)} \mathrm i^{|S|}(-1)^{E_G(S)}
$$
where $E_G(S)$ counts contacts within $S$. It multiplies across components. The real part plus imaginary part equals the sum of $(-1)^Q$ over the corresponding label sums, with multiplicity, by polarization. On the full space the quadratic sign sum is $2\operatorname{Re}(1+\mathrm i)^{21}=-2^{11}$; translating by the nonzero vector of $D$ cancels the part outside $D^\perp$, so the quotient has signed sum $-2^{10}$. If $\rho=20$ the projected labels span the quotient, so require
$$
 \operatorname{Re} z(G)+\operatorname{Im} z(G)=-2^{26}.
$$
If $\rho=19$ their span is a hyperplane (the full quotient would have rank twenty). In the polar perpendicular description of the hyperplane, translation by its defining vector cancels either the inside or the outside according as that vector is nonsingular or singular. With fibers of size $2^{17}$ require zero or $-2^{27}$. No sign filter is applied below rank nineteen.

### 1.1. Complete generation

For a connected component of order $n$, size $m$ and binary block rank $r$, define its cost $m-n+r$. These costs are nonnegative and total $E-36+\rho\le E-16\le13$. Except for isolates and isolated edges, $r\ge n-m/2$ by the induced-forest bound of One (its other exception, a triangle component, gives three equal rows). Hence $m$ is at most twice its cost, in particular at most 26.

Program graph13.cpp with argument 13 generates connected graphs of these sizes and costs. Start with the single edge. In reverse, removing a non-cut vertex does not increase cost since the principal rank cannot increase and at least one edge is removed. One may remove a minimum-degree vertex among the non-cut vertices. Thus on adding a vertex of degree $j$ to the old graph:

* the new edge count is at most 26 and the old rank already gives a necessary lower bound on new rank;
* if $j\ge2$, all old non-cut vertices remain non-cut. Each old non-cut degree plus one must be at least $j$, and any old non-cut vertex of degree below $j$ must receive an edge. Use the actual new non-cut set for the last minimum test. For $j=1$ the initial degree-plus-one bound is automatic;
* try every remaining neighbour subset at that size. Use the actual rank by binary elimination. The multiplicity-at-most-two restriction applies only when recording graphs, not when extending them.

Through order sixteen reductions use actual adjacency permutations: partition refinement, individualization (interchangeable twins can be swapped), and then equality of reordered adjacency lists. At larger orders use equality of actual labelled lists, with no other isomorphism reduction. The last nonempty order is 25; insertion to order 26 gives zero, so no order 27 is reached.

Keep a signature $(n,m,r,\operatorname{Re} z,\operatorname{Im} z,k,p)$ with one representative adjacency list. Here $p$ is the number of pairs of equal rows, and $k$ the maximum number of those pairs with no contacts between distinct pairs. Indeed between two such pairs all four adjacency indicators agree. Function ind takes one endpoint per pair and computes the independence number on those endpoints by including or omitting the first endpoint. Thus the signature preserves exactly the quantities used below; there is no requirement that all $p$ pairs be mutually clean.

### 1.2. Exact signs and independent checks

During the generation, gauss computes the sum using a polynomial mod four with linear coefficients $l_i$ (initially one) and off-diagonal terms $2x_i x_j$ on edges. For odd $l_i$ eliminate that bit. For neighbour parity $U$ we have
$$
 1+\mathrm i^{l_i}(-1)^U=(1+\mathrm i^{l_i})\mathrm i^{-l_i U}.
$$
Thus subtract $l_i$ from each neighbour coefficient and toggle all edges on the neighbourhood: a parity is the sum of its bits minus twice the sum of their pair products modulo four. The bitsets odd and minus store the low and high bits of the coefficients. With all coefficients even, an isolated vertex gives factor two or zero. On an edge with endpoint coefficients $2a,2b$ and remaining neighbour parities $U,V$, summing its two bits gives $2(-1)^{(a+U)(b+V)}$. Toggle the indicated linear and quadratic terms; a variable common to both parities contributes a linear term. All factors use integer coordinates and all magnitudes are at most $2^{27}$. The code compares against direct Gray summation for every emitted graph through order eight.

In addition brute.cpp checks the representative of **each of the 3,720 signatures** by Gray-order direct summation, 332,806,072 subsets. This is a check on the stored representatives, not a second coverage proof for all generated graphs.

### 1.3. Assembly

Program assemble.py tries every multiset of nontrivial signatures within cost $E-16$; nonincreasing order avoids permutations. Supply the remaining needed contacts by isolated edges, then fill to 36 vertices with isolates, rejecting negative counts. Their factors are $2+2\mathrm i$ and $1+\mathrm i$ respectively. Unused cost is $20-\rho$, so apply the sign filters above. The attainable lower bound on the independent repeated-pair count for a signature multiset is the number of isolated edges plus the sum of $k$.

| $E$ | Passing multisets | Minimum independent repeated-pair count |
|---:|---:|---:|
| 28 | 385 | 12 |
| 29 | 757 | 11 |

These are necessary-condition signatures, not realizable codes. Under $d=1$ every selected pair has the same nonzero difference mask $L$ of weight twelve. Choose **eleven** independent pairs in either case.

## 2. The eleven blocks

Now assume only the hypotheses of statement 1. Use the twelve positions of $L$ as a head and the other nine as a projection. A block of two words is specified by a nine-bit projection $p$ and a twelve-bit head $h$; its words are $(p,h),(p,\bar h)$. A word at projection distance $r$ from a block has distances to it summing to $12+2r$, so $r\ge4$ for an exterior word.

An H-mate of a block endpoint has distance ten to the other endpoint: the triangle bound permits at most twelve and equal contact indicators exclude twelve. Its projection distance is therefore eight. If two blocks are at projection distance eight then they are joined by H-pairs. Indeed an H-mate of an endpoint of the first is also at projection distance eight from the first, hence within projection distance two of the second. It must lie in that block. The other two endpoints then form another H-pair by translation by $L$. The converse is immediate. Such two blocks form a quartet and all quartets are disjoint. There are at least two quartets because at most fourteen of the 22 endpoints can have H-mates outside these blocks. There are at most five; the other blocks are called singles.

Between distinct blocks, the two cross distances $r+s,r+12-s$ ($s$ a head distance) are among ten, fourteen and eighteen. Their full table is
$$
 (r,s)=(4,6),(6,4),(6,8),(8,2),(8,10).
$$
Only the last two types are quartets. An H-mate of a single endpoint must itself meet each other selected block at $(4,6),(6,4),(6,6)$ or $(6,8)$. It already has its H-pair, has identical contact indicators to the two members of the other block, and if the mate had projection distance eight to that other block, then the two block projections, both at distance eight from this mate, would be at distance at most two from each other. This is impossible.

### 2.1. Enumeration by actual symmetries

In ord11.cpp translate one endpoint of a first quartet to zero, permute head and projection coordinates separately, and choose the orientation of the second block to obtain $(0,0),(255,3)$. Start with every oriented block passing the different-group test against both (82,320). Add remaining quartets and then singles, with every total from two to five. After each choice retain only blocks of the different-group types against it. A raw pool smaller than the remaining number of blocks cannot suffice; allowing both orientations only relaxes this count.

Encode $(p,h)$ as $2^{12}p+h$. Within each part, positions with the same current column pattern are interchangeable; initial cell lengths from low to high are $2,10,8,1$. A block's key is the smaller of its two representatives after sorting bits within each current cell in nondecreasing order from low to high. This minimum is invariant under those permutations and block orientation.

* For a quartet choose first a member of smaller key, either on equality, and give it that key form. Its partner changes all but one projection bit and can be oriented to change exactly two head bits. Try all these choices, sorting two-row patterns within the previous cells with the first row primary. Test that the second block's key before refinement is no smaller (the projection-only comparison follows by high-bit priority). No ordering of different quartets is required.
* For singles order by the least current key, realizing the selected key via the current permutations. Retain blocks of at least that key computed in the **old** cells. Each such transformation fixes all prior blocks. Check the H-mate necessary condition above for all singles so far, against the current blocks. Inverting a proposed mate head is harmless here since the allowed cross table is invariant under that inversion.

### 2.2. Removed pairs and literal completion by H-mates

Distances of a removed endpoint to a block must be ten or twelve, giving $(r,s)=(4,6),(5,5),(5,7),(6,6)$. All block projections and heads are even in this normalization. Thus the possible removed endpoints split as two Cartesian products:

* even projections at four or six from every selected projection, with heads at distance six from all selected heads;
* odd projections at five from every selected projection, with heads at five or seven from all selected heads.

If the odd projection pool is empty we need at least eight eligible even heads since identical heads give distance at most nine; we also need at least two projections since three words on twelve head positions alone cannot meet minimum distance ten. At eleven blocks generate all pairs differing on twenty positions. Their projections differ on eight slots and heads are complementary, or projections are complementary and heads differ on eleven slots. There is no constraint on reusing a preserved position across different pairs. Require a four-clique of pairs having all cross distances at least ten, by last-index recursion. Record **every** surviving block arrangement before any further test. A separate diagnostic tries the mate of the displayed representative of the last single.

| Quartets | Block lists tested | Admit four removed pairs | Also admit one specified endpoint's H-mate |
|---:|---:|---:|---:|
| 2 | 2,652 | 0 | 0 |
| 3 | 19,450 | 36 | 8 |
| 4 | 60,944 | 96 | 12 |
| 5 | 21,720 | 0 | 0 |

These counts allow repetitions. In particular the last column is **positive**, not a contradiction. The terminal argument uses all 132 records from the middle column.

For each record literal.cpp scans all even words on **21 positions**, not the Cartesian-product calculation. It rebuilds the entire pool of words at distance ten or twelve from all 22 displayed words and generates the distance-twenty pairs by trying each preserved bit, checking both endpoints. It verifies a four-clique and stores its eight words. It separately enumerates the possible H-mates of **each endpoint of each single**: they need distance eighteen from that endpoint, distances ten, twelve or fourteen from the other 21 words, and identical contact indicators across each block. No such contact-indicator condition is imposed on the removed endpoints.

Take one H-mate per single endpoint, requiring all mutual distances among the new mates in $\{10,12,14\}$ since each already has its H-pair. All 3,924 resulting assignments are tested. Intersect the removed-pair pool with the pairs compatible with every chosen mate, using actual distances at least ten, and test for a four-clique as before. The largest such pool has 100 pairs, but **zero assignments admit four mutually compatible pairs**. This excludes the blocks before requiring any further completion to 36 rows; the assignments are not examples of full codes. LITERAL.txt records the individual pair witnesses, positive last-mate witnesses, mate-list lengths and per-record pool-size histograms.

## 3. Reproduction

Use a fresh directory with GNU C++20 including GNU libstdc++ bitset search, standard Python 3.10+ with assertions enabled, sha256sum and cmp. Run **sh replay.sh** for all stages; alternatively use **sh replay.sh graphs** or **sh replay.sh blocks**. The generated representative graph file is pinned by INTERMEDIATES. For only the last literal checks, **sh replay.sh literal** consumes the included ord11.log; this does not test generation of all block cases. G13.log records order, stored graphs, emitted graphs before signature merging, insertion trials and accepted insertions before adjacency merging. All recorded terminals are compared byte for byte.
