# A common difference of repeated contact rows cannot occur in the all-H case

**Author:** Zhang, Yongxian

**Statement.** Consider an even binary code of length 21, size 44 and minimum distance at least ten. Suppose there are exactly four unordered pairs at distance twenty. Remove their eight endpoints $Y$; suppose every remaining word in $Z$ has a distance-eighteen mate (the **all-H** case). Let $E$ count the **unordered** contacts, i.e. pairs at distance twelve **in $Z$**. Let
$$
 M=I+\operatorname{Adj}(G)\quad\text{over }\mathbf F_2,\qquad G=\text{contact graph on }Z .
$$
If $E\le27$, then the differences $x+y$ of all pairs of distinct words with **identical rows of $M$** span a binary space of dimension at least two. More precisely, that dimension must be two or three, with dimension three possible only at $E=27$.

This includes the energy-76 all-H case by the separate result **Exactly four distance-20 pairs and column energy 76: at most 27 contacts**, README SHA-256 1b2247004f124cf7d53713a44266b86555ed8348b30886f628d197321158ca83. For that application the energy is $K=\sum_{j<l}P_{jl}^2$, where adjoining a positive constant column to the 44 sign rows gives $U^\top U=44I+2P$. No energy assumption is used in this proof. Neither the all-H case nor a size-44 code in general is excluded here.

## 1. Binary contact labels

Distances in a triangle sum to at most 42. Thus distance-twenty pairs are disjoint, each endpoint has distance ten or twelve to all other words outside its pair, and distance-eighteen pairs in $Z$ form a matching. In the all-H case the only positive distances in $Z$ are ten, twelve, fourteen and eighteen.

On $\mathbf F_2^2$ plus the even subspace of $\mathbf F_2^{21}$ define
$$
 \lambda_x=(1,|x|/2\bmod2,x),\quad
 B((b,c,x),(b',c',x'))=bb'+bc'+cb'+x\cdot x',\qquad F=bc+|x|/2\bmod2 .
$$
The form $B$ and the polarization $B'=B+bb'$ of $F$ are nondegenerate: their first two coordinates are nonsingular, and the all-one vector is not even. All labels have $F=0$. Their $B$ products are $1+d(x,y)/2$ modulo two, exactly $M$. Write $\rho$ for its binary rank.

Let $D_0$ be the span of label differences from equal rows, and put $d_0=\dim D_0$. They belong to the radical on the label span and their first coordinates vanish. They are singular for $F$: the equal rows have mutual entry one in $M$. Therefore $D_0$ is totally singular and perpendicular to all labels under both forms. Projection to ordinary word differences is injective because $(0,1,0)$ is not perpendicular to any label. Thus $d_0$ has precisely the meaning in the statement. Since the label span is in $D_0^\perp$ and $D_0$ in its radical,
$$
 \rho\le22-2d_0 .
$$

A connected component of order $n$ and size $m$ has block rank $r\ge n-m/2$ except for a single edge or triangle. This is the component bound in the preceding energy-76 result, Section 2, proved by an induced forest and an identity shore; that bound has no degree-parity restriction. If $d_0=0$ there are no repeated rows, hence neither exceptional component. This would give $\rho\ge36-27/2>22$.

To see the upper restriction on $d_0$, there are at least fifteen independent vertices: sixteen unless $E=27$, by Turán on the complement (to have independence at most fifteen costs at least $6\binom32+9\binom22=27$, at most fourteen costs at least $8\binom32+6\binom22=30$). An even number $s$ of independent vertices gives a nondegenerate polar span with matrix $I+J$, so its polar complement has dimension $22-s$. The signed sum of $(-1)^F$ over the ambient space is $2\operatorname{Re}(1+\mathrm i)^{21}=-2^{11}$. On the independent span it is $\sum_k\binom sk(-1)^{\binom k2}$, positive at $s=16$. Thus in this case the six-dimensional complement has negative signed sum, so $d_0\le2$: a totally singular three-space therein would be its own perpendicular and summing on cosets would give a positive sum. If only fifteen independent vertices are available, use the eight-dimensional complement of the first fourteen. A four-dimensional $D_0$ would be its own perpendicular therein. But the sum of the fifteen independent labels lies in this complement, is perpendicular to $D_0$ and has nonzero first coordinate, impossible. Hence in this case $d_0\le3$.

For the remainder suppose $d_0=1$. All equal-row pairs then have one nonzero word difference $L$ of weight twelve; in particular no row occurs three times. We will force twelve such pairs, with **no contact between distinct pairs of the twelve**, and then rule out exactly that configuration.

## 2. Forcing twelve pairs

### Signed filter

Write
$$
 S=\sum_{T\subseteq Z}(-1)^{\binom{|T|}{2}+E_G(T)},
$$
where $E_G(T)$ counts internal contacts. This is the signed sum of $F$ on the subset sums of labels, with multiplicity, by polarization. The quotient $D_0^\perp/D_0$ has dimension twenty. Both forms descend nondegenerately and the signed sum becomes $-2^{10}$: all cosets outside $D_0^\perp$ cancel, and each coset inside contributes twice its quotient sign. The image of the label span has dimension at least $\rho$.

* At $\rho=20$ the image fills the quotient, so $S=-2^{10}\cdot2^{16}=-2^{26}$.
* At $\rho=19$ it is a hyperplane, since filling the quotient would give rank twenty for $B$. Write it as $z^\perp$ for $B'$ and some nonzero $z$. Translation by $z$ cancels the sum inside if $F(z)=1$, and outside otherwise. Thus $S=0$ or $-2^{10}\cdot2^{17}=-2^{27}$.
* At lower rank impose no sign test.

### Connected components and assembly

A connected component has cost $m-n+r\ge0$ by connectivity and rank at least one; total cost is $E-36+\rho\le E-16\le11$, so $16\le E\le27$. Besides isolates and isolated edges, no triangle component is possible and each component has at most twice its cost in edges by the component bound. In particular it has at most 22 edges.

In **class.cpp** (argument 11), build connected graphs from one edge by adding a new vertex joined to a nonempty subset of the old vertices. The cost and edge caps apply at every stage: deleting a non-cut vertex cannot increase the rank of the principal matrix and decreases $m-n$ by its degree minus one. For coverage choose the deleted vertex of minimum degree among non-cut vertices. In insertion, if the new degree is at least two, old non-cut vertices remain non-cut; hence it cannot exceed their old degrees plus one, and vertices of strictly smaller old degree among them must be joined. The routine checks minimality at the new graph, using actual binary elimination for rank. Until order sixteen we reduce only by equal reordered adjacency lists: refine classes by neighbour counts, individualize tied classes, and compare genuine permutation images (twins in a class are interchangeable). From order seventeen we need no isomorphism reduction. The equal-row multiplicity test is **only at output**, not an extension restriction.

For each block compute
$$
 z=\sum_{T\subseteq\text{block}}\mathrm i^{|T|}(-1)^{E_G(T)}
$$
in Gray order, maintaining the number of edges by updating the one changed vertex. The real and imaginary parts of the product over components add to $S$; factors for isolates and isolated edges are $1+\mathrm i$ and $2+2\mathrm i$ respectively. In **combine.py** keep $n,m,r$, the two parts of $z$, the number of repeated row pairs, and a flag for any edge between two such different pairs. There are 79,845 emitted graphs (repetitions allowed), 1,660 signatures. Take every multiset within cost $E-16$, filling with isolated edges and then isolates to give exactly $E$ edges and 36 vertices. Unused cost is $20-\rho$. Apply the signed filter.

When there are at least twelve isolated edges take any twelve. Otherwise the following counts are the only exceptional multisets to that easy choice; all have **no** extra edge between different repeated pairs. For $E\le23$ there is none.

| $E$ | Multisets with fewer than twelve isolated edges | Minimum total repeated pairs among them |
|---:|---:|---:|
|24|1|15|
|25|3|15|
|26|15|14|
|27|72|13|

This proves the claimed selection.

## 3. The twelve-pair geometry

Translate one selected endpoint to zero. Use the twelve positions of $L$ as a head and the other nine as a projection. A selected pair is a **block** represented by $(p,h)$, its words $(p,h),(p,\bar h)$. Here $p,h$ are masks on nine and twelve positions respectively. A row outside a block has distances to it summing to $12+2r$, where $r$ is its projection distance from the block. In particular $r\ge4$.

For any block endpoint its H-mate has distance ten from the opposite endpoint: the triangle bound allows at most twelve, and equality of contact rows forbids twelve. The projection distance to the mate is therefore eight. Two different blocks have only distances ten, fourteen, eighteen between them. Their projection distance is four, six or eight. If it is eight then **the two blocks must be joined by H-pairs**: an H-mate of an endpoint of the first block also projects at distance eight from it, hence within distance two of the second projection. It cannot be exterior to that block. Conversely any H-pair between blocks gives projection distance eight. The other two endpoints also form an H-pair by translation by $L$.

Call two such blocks a quartet. Distinct quartets are disjoint, and with twelve blocks in $Z$ there must be at least three quartets: at most twelve of the 24 endpoints can have mates outside. There are at most six quartets. The full allowed table, with $s$ the head distance in either orientation, is now:

| projection distance $r$ | head distance $s$ | relation |
|---:|---:|---|
|4|6|different groups|
|6|4 or 8|different groups|
|8|2 or 10|quartet|

Indeed the two distances are $r+s,r+12-s$, with no cross contact.

A block not in a chosen quartet is called single (among these twelve). One of its endpoints, in fact either one, requires an exterior H-mate at projection distance eight and head distance ten. Relative to any other chosen block the mate's two distances are ten or fourteen, or both twelve: it already has its H-pair, and the two contact indicators agree. Projection distance eight there is impossible since that projection would then be within two of the single's projection. Thus the allowed pairs $(r,s)$ for the mate against all other chosen blocks are
$$
 (4,6),\quad (6,4),\quad (6,6),\quad (6,8).
$$
This applies as soon as those blocks have been selected.

## 4. Exact coverage in duo.cpp

### 4.1. Enumerating the blocks

Normalize the first quartet as $(0,0),(255,3)$ by translation, head complementation of a representative if needed, and permuting the two sets of coordinates separately. All other blocks start in the literal pool of 82,320 oriented representatives passing the different-group table against both. Enumerate further quartets first, then singles, for each total from three through six. At an insertion, the pool is restricted by the different-group table against each new block. Its raw size, even if orientations repeat a block, must suffice for the remaining number required.

For clarity, **key** and **canon** are only used for valid reorderings. Encode a representative as $2^{12}p+h$. Positions of equal current column signature in each of the two parts are interchangeable; the initial four cells have lengths $2,10,8,1$ from low bit to high bit. Each insertion refines each cell by the new bits, sorted in nondecreasing order from low to high. The integer key of a block is the smaller of the two encoded representatives after sorting their bits within these cells. This is invariant under the current cell permutations and head complementation. Every block can have this form, since both orientations are present in the pool whenever one is present.

* For a new quartet choose as its first block the one with smaller current key, allowing either on equality. Give this representative its key form. To produce the second, change all but one projection bit and change exactly two head bits: its orientation can always be so chosen. Sort that row within the cells fixing the first, equivalently sort the two-bit patterns with first bit primary. Test that its key **before** refining is no smaller. The preliminary comparison using only projection bits is implied by this same order, since projection bits have higher significance. No order between different quartets is assumed.
* For a single choose the smallest current key of the remaining actual singles, and take this representative in key form. Keep subsequent candidates of at least this key, computed in the **old** cells. This cannot remove a true completion: the key is invariant under precisely the permutations just used, and both orientations have the same key. At each further step use the refined cells. Check the preceding necessary condition on H-mates of all singles so far; inside **mates** one may invert the proposed head since the allowed table is invariant under that inversion.

### 4.2. The four removed pairs

Every endpoint in $Y$ has distances ten or twelve to each block, so the possible $(r,s)$ are $(4,6),(5,5),(5,7),(6,6)$. The block projections and heads are all even after normalization. Hence all eligible $Y$ words are the union of two Cartesian products:
* even projections at distance four or six from all block projections, with heads at distance six from all block heads;
* odd projections at distance five from all block projections, with heads at distance five or seven from all block heads.

If no odd projection remains, there must be at least eight eligible even heads, since equal heads give distance at most nine. There must be at least two projections: three words on twelve head bits alone cannot have minimum distance ten, by the triangle bound. These are the only early Y tests.

At twelve blocks form every distance-twenty pair of eligible words. If its unique agreement slot is in the projection, the two projections differ in eight slots and the heads are complements in the same head set. Otherwise the projections are complements, one even and one odd, and the heads differ in eleven slots. Require four pairs with all cross distances at least ten, choosing the last pair recursively. No condition forbids different pairs from using the same agreement slot or sign.

For any positive hit with a single, select the **last** single and enumerate every possible H-mate of its recorded endpoint, not just a test of the two orientation classes. Now require all eight removed words also to be at distance at least ten from that actual mate. All completions fail.

| Quartets | Tested lists after necessary tests | Four-pair positive hits | Mate candidates tested on hits | Final hits |
|---:|---:|---:|---:|---:|
|3|1,724|0|0|0|
|4|13,032|12|12|0|
|5|21,240|0|0|0|
|6|1,860|0|0|0|

These are search counts, not numbers of isometry classes. The first twelve lines of DUO.txt retain every positive hit. As a control, **control.py** takes the first hit and independently enumerates all even 21-bit candidates against the 24 literal words, not the Cartesian-product test. It finds 304 $Y$ candidates, 252 pairs and **94,176** compatible choices of four pairs before the last mate. Direct enumeration of every three-slot agreement set gives the unique permitted mate 416314; none of the 94,176 choices accommodates it.

This rules out the twelve selected blocks, contradicting Section 2 and excluding dimension one.

## Independent checks

The original archive `binary-a21-all-h-one-repeated-difference-20261213.zip` has SHA-256 `0010ca3172dc5c375486cbbe20f84eff0a3326f95fc568641193e4682961274b`. The complete original replay matched its intermediate and terminal files. The extra checker, run as `python3 -B -S independent-all-positive-controls.py /path/to/unpacked/DUO.txt`, tests all twelve pre-mate hits by a literal scan on 21 bits. Each admits four distance-20 pairs before requiring the last mate. Each has only one possible last mate and no four compatible pairs after adding it. Both logs are included.

## Reproduction

Run **sh replay.sh** in a fresh directory with GNU C++20 (including GNU libstdc++ bitset search), Python 3.10+, sha256sum and cmp. Use **sh replay.sh components** or **sh replay.sh pairs** to repeat just that part plus the literal control. Leave assertions enabled. The table of component graphs is regenerated, with its SHA-256 pinned separately. The stored terminal files distinguish candidate lists from full hits.
