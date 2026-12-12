# Excluding the fourth endpoint type on a 33-site chart

A line is a triangle. The *clean graph* at a vertex has its seven incident lines as vertices (axes), two joined when together in an induced $3\times3$ rook graph (grid).

**Claim.** In an SRG$(99,14,1,2)$, no vertex has clean graph exactly
$$
             \{02,03,04,12,13,14,05,16,56\}.
$$
This is type D in the [four-type endpoint argument](https://github.com/mxym/math/tree/d0a358415672bccab52b1cc1d4a2c55c4c3b4665/research/conway-99). The argument here is local: it assumes no automorphism or global grid count. Combined with that endpoint result, it leaves at least four vertices of types A, B or C if there are exactly 64 grids. It does not exclude those types or change the global bound by itself.

## 1. Cells at a root

Write $o$ for the root. Since adjacent vertices have one common neighbour, each neighbourhood induces seven disjoint edges. Label the two neighbours on axis $i$ by $p(i,0),p(i,1)$, referred to as parents. A vertex at distance two has two parents, necessarily on different axes. Conversely, each pair of parents from different axes has exactly one common neighbour besides $o$. The resulting four children in cell $ij$ have coordinates $a+2b$ for parent signs $a,b$ on $i,j$ in that order.

For a child $u$:
* On either of its axes, it has exactly one **child** neighbour using each sign of that axis. For its own parent this follows from $\lambda=1$; for the opposite parent, one of the two common neighbours is its own parent, leaving one child.
* On any other axis it has two child neighbours using each sign, by $\mu=2$.

Within a cell each child thus has degree at most two. If there are four internal edges the cell is the square given by changing either bit: the two neighbours of each child must have complementary coordinates. Together with the parents and $o$ this is a grid. A grid on the two axes is necessarily this grid by the uniqueness of the child at each sign pair. Every outside vertex has exactly one contact with a grid: internal pairs already use all common neighbours and the grid sends $9(14-4)=90$ edges to the 90 outsiders. In particular a different cell has no contacts to a clean cell sharing an axis; if the axes are disjoint each of its sites has one contact there. Disjoint clean cells have a perfect matching between them.

A dirty cell has **at most two** internal edges. Here is a proof. Let $H$ consist of the cell, its four parents and $o$. If there were three internal edges the four cell degrees would be $2,2,1,1$: the only other possibility with maximum two is a triangle and an isolated vertex, but a triangle would contain two children sharing a parent, violating $\lambda=1$. The two degree-two vertices in this four-site path each have neighbours with complementary coordinates; hence the two endpoints differ in one bit and share a parent. Indeed the path has form $r,s,\bar r,\bar s$ with $s$ distinct from $r,\bar r$.

Let $P$ be the adjacency matrix of the whole graph, and $v=(P-3I)\mathbf1_H-\mathbf1$. The identity $P^2+P=12I+2J$ gives $Pv=-4v$, $\sum v=0$, and $\|v\|^2=-7\sum_H v=14$ since precisely the two endpoints have value $-1$ inside $H$ and the remaining seven sites there have value zero. The positive and negative masses are equal and at most seven by integrality. A coordinate of absolute value at least two would need opposite mass at least eight, so there are exactly seven entries of each sign, all of magnitude one. Every positive vertex has at least four negative neighbours. Thus the seven negative vertices have at least $7\binom42=42$ common-neighbour witnesses among positive vertices, counted over unordered pairs. This equals the entire upper bound $2\binom72$. But the two endpoints have a common parent of value zero, a contradiction.

## 2. The four-axis chart

Use the four axes $0,1,5,6$, calling $2,3,4$ the tips. Use these cell names:
$$
 T=01,\qquad X=06,\qquad Z=15,\qquad A=05,\qquad C=16,\qquad W=56.
$$
Here $A,C,W$ denote cells, not endpoint types. They are clean, and $T,X,Z$ dirty. The six cells from a hub $0,1$ to a tip are clean.

A site in $X$ must have two contacts in $X\cup T$ by axis 0: all other cells through 0 are clean and cannot contribute. By axis 1 it has four contacts, of which three are in the three clean cells from 1 to a tip and none in $C$. Thus exactly one is in $T\cup Z$. Its internal degree in $X$ is at least one, hence exactly one by the dirty-cell bound. So $X$ is a matching, all four sites send one edge each to $T$ and none to $Z$. The same holds for $Z$ with $X,Z$ interchanged.

Each matching on four positions is XOR by one nonzero mask. Every edge between $X$ and $T$ has the sign on axis 0 at the $T$ end determined by the sign at the $X$ end: it must be opposite to the axis-0 sign of that $X$ site's internal mate. Hence a given site of $T$ can see at most one site of $X$, since those it could see all have the same axis-0 sign. Thus $T$ to $X$ is a perfect matching, as is $T$ to $Z$. The two-contact rule at axis 0 now forces $T$ itself to be a matching.

In the [chart generator](ad.py), let $t,x,z$ be the masks on $T,X,Z$, and $j,k,l$ the permutations $T\to X,T\to Z,A\to C$. For a matched pair $r\in T,j(r)\in X$, the low bits of $r$ and $j(r)$ differ by one XOR the low bit of $x$; applying the same rule at $r$ shows that $t,x$ have equal low bits. Likewise the high bit of $t$ is the low bit of $z$, and the low bit of $k(r)$ differs from the high bit of $r$ by one XOR the low bit of $z$. Enumerate all such choices. Keep lexicographically least records under independent flips of the four sign labels and simultaneous exchanges of $0,1$ and $5,6$. This latter operation swaps bits only for $T$, exchanges $X,Z$, exchanges $A,C$, and inverts $l$. The resulting 172 records are enough because all 24 permutations from $T$ to $W$ are then tried at each record, regardless of the stabilizer. Every other edge in the chart is fixed by the cells and their parents.

The [checker](D.cpp) uses root 0, parents 1–8 in axis order $0,1,5,6$, and the six groups of four starting at 9,13,17,21,25,29 in order $T,X,Z,A,C,W$. Its compressed axis indices $2,3$ denote $5,6$ in this note. Only the root, eight displayed parents and all children on these four axes are included, giving 33 sites.

## 3. Exterior traces and the seven-pair check

There are six omitted parents, each seeing just the root in the chart. There are 60 omitted children. The **trace** of such a child is the set $S$ of its neighbours in the chart. For any tip $j$ and different tips $j,k$, the following table gives the visible parent, if any, and the numbers of contacts per cell. The variables $p,r$ indicate the alternative rows.

| Cell of omitted child | Visible parent axis | $T$ | $X$ | $Z$ | $A$ | $C$ | $W$ | Range |
|---|---|---:|---:|---:|---:|---:|---:|---|
| $0j$ | 0 | 0 | 0 | 1 | 0 | 1 | 1 | |
| $1j$ | 1 | 0 | 1 | 0 | 1 | 0 | 1 | |
| $5j$ | 5 | $1-p$ | $1+p$ | $p$ | 0 | 1 | 0 | $p=0,1$ |
| $6j$ | 6 | $1-p$ | $p$ | $1+p$ | 1 | 0 | 0 | $p=0,1$ |
| $jk$ | none | $r$ | $2-r$ | $2-r$ | 1 | 1 | 1 | $r=0,1,2$ |

The first two rows follow from the clean projections; each visible parent can have either sign. In row $5j$, axis 0 requires four contacts: two are in cells $0k$ for $k\ne j$ and none in $A$, leaving two in $T\cup X$. Axis 1 also requires four contacts, of which two are in cells $1k$ and one in $C$, leaving one in $T\cup Z$. This gives the indicated alternatives; interchange the pairs of axes for $6j$. For $jk$, of the four contacts on axis 0, one is in the cell from 0 to the third tip and one in $A$, leaving two in $T\cup X$. Likewise two are in $T\cup Z$. This proves the last row. The program enumerates every set of the indicated sizes. The smallest trace size is four, so two exterior children could not have identical traces by $\mu=2$.

**Extra demand.** Exactly two of the twelve children in the last row have $r=0$. To see this, count common neighbours still needed by pairs of distinct $T$ sites. Over the six pairs the total quota is $12-2=10$ since two are adjacent. Four pairs share a parent and no pair has another common neighbour in the chart: the internal edges and the contacts to $X,Z,W$ are matchings. So the exterior must supply six common neighbours counted by pairs. Only the last row with $r=2$ contributes, one each. Further, each $T$ site has twelve child neighbours. Four are in the chart, one each in $T,X,Z,W$. Of the remaining eight, two are in cells $5j$ (axis 5 needs four, one each in $Z,W$ already) and two in cells $6j$ by the same argument. This leaves four in the last row. Thus the last row gives a total of sixteen contacts to $T$, forcing six children with $r=2$, four with $r=1$ and two with $r=0$.

**Seven-pair test.** If an omitted child has $h$ omitted parents ($h=1$ or 2), the $|S|+h$ identified neighbours of this child induce precisely $e(S)$ edges, where $e(S)$ counts edges within the chart trace. Indeed the omitted parents have no chart contacts except the root, which is not in $S$, and if there are two, they are from different axes. The entire neighbourhood consists of seven disjoint edges, so the identified vertices touch $|S|+h-e(S)$ of these edges. Reject if this exceeds seven. In particular a last-row child with $r=0$ has seven chart neighbours and two omitted parents, requiring at least two edges on its trace.

## 4. Exact cover and receipt

Let $D$ be the chart adjacency matrix. For each site $i$ demand $14-\deg_D(i)-6[i=0]$ occurrences and for each distinct unordered pair $i,j$ demand $2-D_{ij}-(D^2)_{ij}$ occurrences. The omitted parents require only the indicated subtraction at the root. Discard negative-demand charts and zero-demand contacts. No trace can intersect a chart closed neighbourhood in more than two sites: this is the common-neighbour bound for a non-neighbour, or the adjacent common-neighbour bound plus the site itself. Apply this test and the seven-pair test. Besides the singleton and pair demands, require the extra demand of two from Section 3. Never select two traces with at least three common sites.

The recursion chooses an unmet demand and tries the first still-available trace at this demand used by a putative solution. Hide this trace, conflicts and all others using just-saturated demands; prune only when a demand lacks enough available traces. Restore for the next trial while keeping earlier first choices unavailable. The variable 'penalty' only affects the order of choices. There is no visit cutoff. Any complete cover would cause exit 4. Trace labels of the three tips and most mutual adjacency conditions were relaxed, so even a cover would not constitute a graph.

For each chart the unrestricted catalogue has 7,680 sets. Across 4,128 charts, 3,016,070 sets pass the individual filters; 1,584 charts cannot meet the extra demand and the remaining 2,544 go to the recursion. It makes 18,035,160 calls, at most 288,123 per chart, with **zero** covers. Hence type D is excluded.

For replay, use Python 3.10+ and GNU C++17 with assertions enabled. The chart file is generated, not an external input. Use a fresh directory.

~~~sh
set -eu
sha256sum -c D-SHA256SUMS
python3 -B -S ad.py > charts.out
diff -u charts-run.txt charts.out
sha256sum -c D-DATA-SHA256SUMS
g++ -O3 -march=native -std=c++17 D.cpp -o D
./D < ad.dat > D.out 2> progress.log
diff -u D-run.txt D.out
~~~


## 5. A live control after relaxing a block of pair equations

The main search above uses **all** pair demands. To exercise the positive branch separately, take chart 1,353 in the one-based order (record 57, permutation 9). In this control only, drop the equations for the $8\times8$ block of pairs from $X\cup Z$ to $A\cup C$. Keep even the bans for zero-demand pairs in that block.

The [control file](positive.txt) gives the chart number followed by 60 trace masks, bit $i$ denoting site $i$. The separate [Python check](control.py) rebuilds the graph and checks all 60 traces, their signatures, the seven-pair and closed-neighbourhood conditions, the extra demand of two, all 33 site counts, and the 464 unrelaxed pair counts. In the omitted block the differences (used minus demanded) are $-2,-1,0,1,2$ on respectively $5,11,29,17,2$ pairs. Thus this system really does pass the weaker test, but fails the full one; it is not a realization.

The original generated ad.dat and the original progress log are included in addition to stdout. To avoid overwriting the archived input during replay, one may first move the included ad.dat to a different path and compare the freshly generated file with that copy. To regenerate the live control, use a scratch directory with the original sources and ad.dat:

~~~sh
set -eu
sha256sum -c D-CONTROL-SHA256SUMS
python3 -B -S control.py > control.out
diff -u control-run.txt control.out
python3 -B -S control_build.py
g++ -O3 -march=native -std=c++17 weak.cpp -o weak
./weak < ad.dat > positive.out 2> weak-progress.log
diff -u positive.txt positive.out
~~~

The control builder emits a new source file with the specified change in constraints, skipping other charts and stopping at the first 60-trace solution. It neither modifies D.cpp nor supplies any input to it.

