# A three-page obstruction at the three ends of one line

A **line** is a triangle in a hypothetical strongly regular graph with parameters $(99,14,1,2)$. A **grid** is an induced $3\times3$ rook graph. The degree of a line is the number of grids containing it. At each point, its seven lines are called axes; their clean graph joins two axes if they lie together in a grid.

**Theorem (distinct page pairs).** Let $K$ be a line of degree exactly three. Call its three grids pages. At each point $x$ of $K$ select two pages, using all three different page pairs as $x$ varies. It is impossible that **at every** $x$ there are two distinct axes through $x$, outside the three pages, each making a grid with both selected perpendiculars at $x$.

Here an axis outside the pages has neither of its two other points in any page. No global grid count, absence of marks or restriction on the degrees of the auxiliary axes is required. We do not assume that the two auxiliary axes selected at $x$ are the only possible ones.

**Corollaries.**

1. Even if the page pairs may repeat, at most two points of a degree-three line can have such a pair with two outside auxiliary axes. A repeated pair at two points is already forbidden by the [two-page theorem](https://github.com/mxym/math/commit/1add25f54ec7d4207cd5d68b78237f9b2d6c010d). In the triangle-free clean-graph setting it suffices to have a page pair whose two perpendiculars have at least three common clean neighbours: one is $K$ and neither of two others can be a page perpendicular, as that would create a triangle with $K$.
2. In the [three-unused-line theorem](https://github.com/mxym/math/commit/cf84da74e0a7b40ec1d17711c1ab499e410560c7), a T line has precisely this obstruction. At each endpoint the two high page perpendiculars have axes 3 and 4 of type H as outside auxiliary axes. The page pairs are different, by the bijective private-perpendicular labelling. Consequently if there are exactly 63 grids and exactly three unused lines then **there is a B point**: its exact seven-axis clean graph has edges $02,03,04,12,13,14,05,56$ up to relabelling. Otherwise that theorem forces at least one T line, without any split on the numbers of F points or degree-four lines. The [B/F theorem](https://github.com/mxym/math/commit/ef653ff754d80a2a97b1b7649f5e6b9ae64f77bf) already gives at least two B points in the subcase of 127 private lines.

Neither three unused lines, 63 grids, nor the graph itself is ruled out.

## 1. Coordinates

A point outside any grid has a unique neighbour in it, its projection: adjacent and nonadjacent pairs in the grid have all their common neighbours there, and its 90 outgoing edges account for all 90 outside points. Two axes determine at most one grid since the four cross pairs off the root each have a unique second common neighbour. Distinct grids on the same line meet just in that line: an extra point would give two common axes at its projection on the line. All other sites are anticomplete between these grids since they project onto the shared line.

Label the points of $K$ by $0,1,2$ and label each page by the point **omitting** it. At root $x$ let $V_x=N(x)\setminus K$. The three $V_x$ are disjoint by $\lambda=1$; each has twelve sites, in six adjacent pairs (axes other than $K$), with no other internal edges. For different $x,y$ adjacency gives a perfect matching from $V_x$ to $V_y$: a point of $V_x$ has $x$ and precisely one further neighbour in common with $y$, and conversely. Three pairs of $V_x$ are **visible**, one on each page. Within a page the two non-root sites of its perpendicular at $x$ match the corresponding pair at $y$. Hence the other six sites of each $V_x$, the **hidden** ones, match across the roots.

Label these six sites separately at each root by $0,\ldots,5$, with pairs $\{0,1\},\{2,3\},\{4,5\}$. Call the first two pairs active (the designated auxiliary axes), and use $u^*=u\mathbin{\mathrm{xor}}1$ for the mate inside a pair. Write $\pi_{xy}$ for the hidden matching from $x$ to $y$. The whole registration is
$$
                  (p,q,r)=(\pi_{01},\pi_{12},\pi_{02});
$$
reversing direction inverts a permutation.

The remaining $99-3-36=60$ points form $D$, with no neighbour on $K$. Each $d\in D$ sees exactly two sites in each $V_x$ by $\mu=2$, from different pairs by $\lambda=1$. It sees exactly one visible site of each page by projection, so exactly three hidden sites in all.

For active pair $a$ at $x$ and page $i\ne x$, the satellite $S(x,a,i)$ is the grid between that pair's axis and the perpendicular of page $i$ at $x$. It consists of $x$, the four sites of the two axes off $x$ and four **children**, each with a hidden and a visible parent, one from each axis. Every child lies in $D$ by projection to page $i$. Conversely, seeing a site of the active pair and a visible site of that page at $x$ makes $d\in D$ the corresponding child: these parents already have $x$ and the child as common neighbours.

## 2. Two local rules

**Opposite match.** If a child occurs in satellites at two distinct roots with hidden parents $u,v$, then $\pi_{xy}(u^*)=v^*$. Indeed the page labels must differ by projection. All intersections of these two grids are children on both sides. Two adjacent common children would have a common nonchild parent by $\lambda=1$, impossible since the root groups are disjoint. Two nonadjacent common children would have both common neighbours in both grids, giving an adjacent common pair. Thus a shared child is the sole intersection.

Of the sites in one grid not adjacent to the shared child, the four other than the child project bijectively to the analogous four in the other grid. A projection to a neighbour of the shared child would give that neighbour two projections back, and projections are reciprocal on these four sites. Roots correspond. Among the remaining three sites on each side are the opposite hidden sign, the opposite visible sign and one diagonally opposite child. Among the first two sites only opposite hidden to opposite hidden is possible across sides: different pages have no cross edges off $K$, and the hidden sites see only their own roots on any page. The single child cannot receive both projections. This proves the rule.

**No-direct saturation.** Suppose active pairs at $x,y$ have no edge between them. The two hidden signs at $y$ project into each of the two satellites of that pair at $x$ at children: they cannot see the root, the visible pair, or the active pair. These four projections are distinct. The two signs cannot project to the same child since their unique common neighbour is their own root. The two satellites share their auxiliary line and no children. The four reverse projections are distinct by the same argument, and no projection can be used in both directions by the opposite-match rule. All eight points are in $D$ and supply common neighbours to the four cross pairs, using all $4\cdot2$ places. In particular no site in the third root group can be common to one of these cross pairs.

## 3. Covering hidden matchings

At each root there are 16 allowed relabellings: independently swap signs in three pairs and optionally exchange the active pairs. The set of these permutations is $H$. For fixed root labels a change $(h_x,h_y,h_z)$ sends each matching to $h_y\pi_{xy}h_x^{-1}$ in the indicated direction. These are changes of coordinates, not assumed graph automorphisms. No identity between orderings of different visible sites is used.

The function reps in hidden.py groups $p$ by left and right multiplication by $H$, keeping an orbit representative and all changes bringing each input to it (fix). There are eight representatives. After $p$ is so chosen, we can normalize $r$ by left multiplication by $H$ at the third root (zr), giving 45 choices. Retain all $6!$ choices of $q$; the $8\cdot45\cdot720=259200$ triples cover the domain, including any ties.

For an ordered matching $\pi_{xy}$ and hidden labels $u,v$ at different roots let $z$ be the other root. The number of common neighbours in $D$ is
$$
 b_{xyuv}=2-[\pi_{xy}(u)=v]-[\pi_{xy}(u^*)=v]-[\pi_{xy}(u)=v^*]
            -[\pi_{xz}(u)=\pi_{yz}(v)].
$$
The first indicator subtracts adjacency, the next two count the possible common sites inside $V_x,V_y$, and the last counts the one possible common site in $V_z$. No point of $K$ is common. The code rejects a third-root coincidence if the first three indicators already sum to two or if the no-direct saturation rule applies. In the masks the indirect permutations for pairs $01,02,12$ are $q^{-1}r,qp,rp^{-1}$, respectively. Also reject when any full hidden pair at root 0 maps to full pairs at both other roots and the two resulting triples match transitively on all three sides: those three pairs and $K$ would make a fourth page.

There are 4,146 remaining triples. For each, canonical tries all six root orders, relabelling the omitted pages simultaneously. In the new order it tries each normalization of the first matching and the third-root normalization above, carrying along the transformed middle matching. Keep the lexicographically first result, skipping a first matching already larger than the best. Every retained tuple is checked to be among the 4,146, and every input maps by an allowed coordinate change to one of 426 registrations. A uniqueness claim about all possible isomorphisms is unnecessary.

## 4. Remote-site columns

Fix any remaining registration. Use one nonnegative variable per **type** of a remote site $d\in D$, with multiplicity allowed. The type records:

* A map $f:\{0,1,2\}\to\{0,1,2\}$ sending each page to the root group where the site sees that page. Omit the three constant maps since only two sites of one root group are seen.
* At each root $x$, the set $L_x$ of hidden labels seen there, of size $2-|f^{-1}(x)|$. For size two use all unordered choices from different pairs. For size one use all six choices.

The visible signs are not recorded. Before any restrictions there are $6\cdot 6^3+18\cdot12\cdot6=2592$ types. If $L_x=\{u\}$ with $u<4$ and $f^{-1}(x)=\{i\}$ with $i\ne x$, the site is a child of $S(x,\lfloor u/2\rfloor,i)$ by §1. Call this an active occurrence. If there are two or three active occurrences, impose the opposite-match rule of §2 on **each** pair. In particular we allow children shared by three satellites if they meet every test.

Rows below are equalities. A column counts one for each of the specified events it realizes; remaining coefficients are zero. The notation $V_{y,j}$ means the two visible sites in group $y$ on page $j$.

|Row|Number|Event at a remote site|Required total|
|---|---:|---|---:|
|pair|108|$u\in L_x,v\in L_y$, $x<y$|$b_{xyuv}$|
|pages|18|$f(i)=x,f(j)=y$, $x<y,\ i\ne j$|8|
|double|36|two specified hidden labels in $L_x$ from distinct pairs|1|
|contact|162|$u\in L_x$ and $f(i)=y$|2 if $x=y$, 4 otherwise|
|sat|144|child of $S(x,a,i)$ and $v\in L_y$, $y\ne x$|1 if $\lfloor\pi_{yx}(v)/2\rfloor\ne a$, else 0|
|satp|48|child of $S(x,a,i)$ and $f(j)=y$, $y\ne x,\ j\ne i$|2|

Here is the justification of the totals.

* The first row family was derived in §3. For pages, each of the four choices of a site in $V_{x,i}$ and a site in $V_{y,j}$ is nonadjacent with both common neighbours in $D$. Indeed the groups are different, and partners and matches of visible sites stay within their page. There is no common root. A remote site sees only one site per page, so there is no overcount.
* Different pairs in one $V_x$ have the root as one common neighbour and no other common site in $K$ or the three root groups: adjacency within $V_x$ is a matching, as are the cross-group edges. This gives double, and also contact for $x=y$ by summing over the two visible signs. For $x\ne y$ a hidden and a visible site have both common neighbours in $D$, since mates and matches preserve hidden versus visible. Again sum over both visible signs.
* A hidden sign of $V_y$ projects onto the satellite at $x$ at its matched site if this lies in pair $a$, otherwise at precisely one child. Indeed it cannot see the other root or a visible site there. A site of $V_{y,j}$ with $j\ne i$ can only project to a child. The two visible signs cannot project onto the same child since they already have their root as unique common neighbour. These arguments give sat and satp.

Any type incident to a zero-right-side row can be discarded, by nonnegativity; the checker verifies nonnegativity of the full right side. These are necessary equations only. The actual 60 sites counted with multiplicity solve all six families in the same hidden coordinates. In particular the sum of pair and double coefficients is three in every column, counting the three unordered pairs among its three hidden contacts.

## 5. Integer contradictions and control

Write $M$ for the matrix and $b$ for the right side of each registration. In duals.jsonl each record gives the matching triple and 516 signed integers $y$. On each of the 426 registrations, check.py verifies
$$
                       M^\top y\ge0,\qquad b^\top y<0.
$$
The comparison is entrywise with integer addition and multiplication. A nonnegative solution $w$ to the necessary equations would give $0\le w^\top M^\top y=b^\top y<0$.

| Registrations | Total columns tested | Columns per registration | Least column sum | Largest right side |
|---:|---:|---:|---:|---:|
|426|476,601|892–1,376|0|−1|

This proves the theorem. The raw search for multipliers ran on the two half-open ranges $[0,164)$ and $[164,426)$ using the same hidden.py. No search status is needed for verification; the verifier regenerates and checks every tuple from the beginning.

For a positive control keep registration 0, $012345/012345/042513$ (images in order), but omit the opposite-match restriction **only when generating remote-site columns**. Keep the preliminary registration filters and all 516 equations. This changes 1,094 columns to 1,214. The 278 nonzero entries of weak.json, divided by 20240787390725735702863, satisfy every resulting equation, with total 60. Of those entries 50 have columns absent from the strong list. This is a rational control of the weakened relaxation only, not a graph.

## Replay

Use standard Python 3.10+ with assertions enabled; no external package is needed. The verification took about six seconds on one reference CPU core.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

The optional discover.py and control_search.py use NumPy, SciPy and (for the control) SymPy. The former is a single-loop version of the discovery step without the two time slices. Both programs may overwrite data files. Floating-point output is not used as a proof.


## Archived verifier

```
printf '%s  %s\n' 06886b11389d1cee8f150ba219ef2a6273dcc608044790aab3f84a390cc05fa3 conway99-three-pages-v1.tar.gz | sha256sum -c
tar -xzf conway99-three-pages-v1.tar.gz
cd conway99-three-pages
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
```
