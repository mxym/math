# Five grids with one hinge or two consecutive hinges

Let a **line** be a triangle and a **grid** an induced three-by-three rook graph in a hypothetical SRG$(99,14,1,2)$. Consider five distinct grids $G_0,\ldots,G_4$ and five distinct lines $L_0,\ldots,L_4$ with $L_i$ in $G_i$ and $G_{i+1}$, indices modulo five. Call $G_i$ a **hinge** when $L_{i-1}$ and $L_i$ intersect; otherwise these two lines are parallel in $G_i$.

**Theorem.** Such a five-cycle cannot have exactly one hinge, nor exactly two hinges in consecutive positions.

This concerns cycles of incidences between lines and grids, not ordinary five-cycles of vertices. It does not exclude arbitrary incidence five-cycles or determine existence of the graph.

## 1. Exactly thirty sites

Any point outside a grid is adjacent to exactly one grid point: every pair of grid points has all its common neighbours internally, and there are $9(14-4)=90$ outgoing edges to 90 points. Distinct grids sharing a line have no other point in common. Indeed any such point would have a common perpendicular to the shared line in both grids, forced by uniqueness of a triangle on an edge. Two intersecting lines determine a grid uniquely when it exists, since a pair consisting of one off-intersection point from each line must have exactly one more common neighbour than their intersection.

If $G_i$ is not a hinge then $G_{i-1},G_{i+1}$ are disjoint: any common point off $G_i$ would already project onto both disjoint lines $L_{i-1},L_i$. If $G_i$ is a hinge let $p=L_{i-1}\cap L_i$. Its two neighbours meet at $p$, and their intersection with $G_i$ in common is exactly that point. A further common point off $G_i$ would have to project to $p$ and hence force a shared line $K$ through $p$ on both neighbouring grids. This cannot occur. Indeed, reversing the cycle about $G_i$ if necessary, both $G_{i-1}$ and $G_{i+2}$ are nonhinges in the cases of the theorem. In $G_{i-1}$, the line $K$ is perpendicular to $L_{i-1}$, hence also meets its parallel $L_{i-2}$. This makes $G_{i+1}$ and $G_{i-2}$ intersect, contradicting their disjointness at the nonhinge $G_{i+2}$.

In particular the points of two consecutive hinges are different, since otherwise $G_{i-1}$ and $G_{i+2}$ would meet despite the intervening nonhinge $G_{i+3}$. All identifications between the five grids are now accounted for by gluing the five shared lines. Each hinge point belongs to three consecutive grids and is removed twice in this subtraction. There are exactly $5\cdot 9-5\cdot 3=30$ different sites.

## 2. Registration and adjacency

Use coordinates $(a,b)\in\{0,1,2\}^2$ on each grid, with its incoming line at $a=0$. The outgoing line has $a=1$ at a nonhinge and $b=0$ at a hinge. Carry labels on a line by its varying coordinate. At each nonhinge the common labels on the two parallel lines give their matching; at a hinge the label zero marks the intersection on both lines, but the other two labels on each can be interchanged independently.

Along a chain from a hinge to the next (possibly the same) hinge, the matching labels propagate through every intermediate nonhinge. Thus up to those independent permutations of the nonzero labels the composite on each chain is the identity if zero goes to zero, and the transposition $(0\,1)$ otherwise. Place this permutation at the initial gluing, and use the identity at the rest by labeling successively. On a chain between consecutive hinges the transposition is compulsory by Section 1. These are chart label choices, not a graph automorphism assumption.

The [checker](cycle5.cpp) uses bit masks for hinge positions and for transpositions on outgoing gluings. Hence the pairs of masks to test are $(1,0),(1,1),(3,1),(3,3)$. No other masks are needed or asserted here. It takes the quotient of the 45 original sites by the chosen gluings and inserts all prescribed grid edges. Denote a site's set of member grids by $B_x$. For every site $x$, maintain the set $U_x$ of grids not containing $x$ to which $x$ still lacks its single contact. Start by subtracting the contacts already present, rejecting any repetition. A new edge $xy$ requires
$$
                    B_y\subseteq U_x,\qquad B_x\subseteq U_y.
$$
Choose an outstanding grid for a site and try each compatible partner, removing the sets in these inclusions. Reject if a pair is already over its quota, i.e. its common-neighbour count plus its adjacency exceeds two. On adding $xy$ it suffices to retest that pair, $y$ paired with the old neighbours of $x$, and $x$ paired with those of $y$. When all outstanding sets are empty every chart edge is fixed: adding any other edge would violate a grid projection or an induced-grid condition.

## 3. Exterior test

An exterior vertex has a trace $S$, its neighbours among the thirty sites. Their nonempty member sets $B_x$ must partition the five grids. Recursively cover the least remaining bit by any one site whose member set is contained in the remaining bits. Two identical copies are allowed for a two-site trace, since two common neighbours are possible; a larger trace cannot repeat. No site belongs to more than three grids, so there are no smaller traces.

Use the exact-cover and outside-star tests in [the rectangle proof](isolated-rectangle.md#4-exact-cover-and-outside-star-tests), with 30 chart and 69 exterior sites and **no** multiplicity demands beyond the ordinary singleton and pair deficits. In detail, if $M$ is chart adjacency, require $14-\deg_M(i)$ incidences at each site and $2-M_{ij}-(M^2)_{ij}$ at each pair. Reject a trace meeting any closed chart neighbourhood in more than two sites. Branch on a required incidence, hiding its chosen trace, newly forbidden incidences, and traces sharing at least three sites with the choice. Reject shortages of available traces. Equal copies of a two-site trace are interchangeable when trying the first selection for a requirement.

For any cover, an exterior site $y$ with trace $S_y$ must have an exterior row $R_y$ satisfying
$$
 |R_y|=14-|S_y|,\qquad
 |\{z\in R_y:i\in S_z\}|=2-|S_y\cap N_{\rm chart}[i]|.
$$
These are the common-neighbour equations with chart sites; summing them over any one grid also gives the row size. For the pivot with fewest eligible neighbours, try all possible rows; require simultaneous rows at its neighbours, with mutual adjacency symmetric and
$$
                |R_y\cap R_z|+|S_y\cap S_z|+[z\in R_y]=2
$$
for each tested pair. Every graph would supply such a star. A surviving star would stop the program with a nonzero exit status.

## 4. Replay

The [terminal receipt](hinge-five-run.txt) splits each mask pair into two runs. The first two columns below are the integer bit masks.

| Hinges | Transpositions | Charts | Supported | With covers | Covers | Nodes | No pivot | No star |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 1,062 | 1,010 | 680 | 83,720 | 35,458,779 | 72,210 | 11,510 |
| 1 | 1 | 1,065 | 980 | 805 | 2,413,464 | 173,242,102 | 1,886,984 | 526,480 |
| 3 | 1 | 108 | 107 | 102 | 362,954 | 75,272,261 | 298,237 | 64,717 |
| 3 | 3 | 108 | 102 | 99 | 6,314,184 | 890,630,855 | 5,371,368 | 942,816 |

Each receipt line gives the two masks, catalogue size, internal search nodes and complete chart count (all before the interval guard), then the counts within the interval: supported charts, charts with covers, covers, cover nodes, stars tested, no pivot, no simultaneous star, row routine launches, maximum pivot witnesses. Chart numbering starts at one and both cut ranges are half-open. The upper stop 1066 for both single-hinge masks includes all charts in each case.

Run with GNU C++17 supporting unsigned 128-bit integers, assertions enabled:

```sh
set -eu
sha256sum -c HINGE-FIVE-SHA256SUMS
g++ -O3 -march=native -std=c++17 cycle5.cpp -o cycle5
{
  for f in 0 1; do
    ./cycle5 1 "$f" 1 21
    ./cycle5 1 "$f" 21 1066
  done
  for f in 1 3; do
    ./cycle5 3 "$f" 1 4
    ./cycle5 3 "$f" 4 109
  done
} > hinge-five.out 2> hinge-five.log
diff -u hinge-five-run.txt hinge-five.out
```
