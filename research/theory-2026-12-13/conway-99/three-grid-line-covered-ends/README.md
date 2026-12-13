# A three-grid line cannot have two covered ends

In an SRG$(99,14,1,2)$ call a triangle a **line**, and count induced three-by-three rook graphs as **grids**. The degree of a line counts its grids. At $x$ the clean graph has the seven lines on $x$ as axes, joined when in a common grid. Write $N_x(L)$ for the neighbours of axis $L$.

**Theorem.** If a line $L$ has degree three, then at most one of its three points $x$ admits a different axis $U$ such that
$$
                             N_x(L)\subseteq N_x(U).
$$
Call this a covered end. Equality of neighbourhoods is not required. In particular $U$ may have degree four. There is no assumption on the total grid count, absence of marks or symmetries.

At a point of type F (local $K_{3,3}$ minus one edge, with a seventh isolated axis), each degree-three axis has an equal-neighbourhood partner. Thus two such points cannot share a degree-three line. The result does not forbid all pairs of F points.

## 1. The three pages and their projections

Use the elementary [root and cell facts](https://github.com/mxym/math/commit/c51cfc413047b689e8995078aeb3a781ee467591), §1 of the exact D proof. A point outside a grid has a unique neighbour in it. Intersecting axes at a root determine at most one grid. At a dirty pair of axes (no common grid), the four children indexed by one nonroot point of each axis have at most two internal edges. Each such child is the unique other common neighbour of its two parents. These facts, not any particular local type, are the only earlier inputs.

Suppose $L=xyz$ has two covered ends $x,y$. Write its three different grids as $G_i$ for $i=0,1,2$. In $G_i$ the three lines perpendicular to $L$ are $X_i,Y_i,Z_i$ at $x,y,z$. Distinct $G_i$ meet just on $L$, and their parts off $L$ are anticomplete by projection. Give the two other points of each of $X_i,Y_i,Z_i$ signs 0 and 1, so equal signs match across these lines within $G_i$. These sign names can be interchanged independently per page $i$, simultaneously on its three lines.

At each end six of the twelve neighbours outside $L$ lie in the pages. Call the other six **hidden** at that end. For any two ends the hidden sets are disjoint and matched perfectly to each other: a hidden point at $x$ has with $y$ exactly two common neighbours, one being $x$, and the other must be hidden at $y$ since its sole projection in every page is $x$. The converse holds as well.

Call a point outside $L$ seeing no point on $L$ **remote**. For a remote point let $k_x,k_y,k_z$ count its page projections on the respective sides, e.g. on $X_i$ off $L$. Then
$$
               k_x+k_y+k_z=3,\qquad 0\le k_x,k_y,k_z\le2 .
$$
There is one projection per page, and two neighbours at most in the neighbourhood of each end. In particular if it sees hidden points on both the $x$ and $y$ sides, then $k_x,k_y\le1$ and at least one of them is one. It sees at most one hidden point on each side for which the corresponding count is one.

Choose covering axes $U,V$ at $x,y$ respectively, with their two nonroot points denoted by $u_0,u_1$ and $v_0,v_1$. Neither covering axis is among the page axes since an axis is not its own clean neighbour; therefore their nonroot points are hidden. The six additional grids are
$$
                    H_i=(U,X_i),\qquad J_i=(V,Y_i).
$$
This notation specifies two lines in each grid. The other four sites of $H_i$ are its children, one on each pair of signs of $U,X_i$. They are remote because they project in $G_i$ onto $X_i$ off $L$. Conversely, any remote point seeing $u_a$ and a point of $X_i$ off $L$ is that child by uniqueness. Similarly for $J_i$. The three $H_i$ meet each other just on $U$ (likewise on the other side); children of different $H_i$ are distinct.

## 2. Direct matches and mixed points

No point of $U$ or $X_i$ belongs to $J_j$: $x$ projects to $y$ in $J_j$ and none of its neighbours there is any of these points. Similarly for $V,Y_j$ in $H_i$. Thus an intersection is among children on both sides. For $i=j$ even this is impossible by projection to $G_i$. For $i\ne j$ the intersection has size at most one. Adjacent common children would place their entire line, hence a point of $U$ or $X_i$, in both grids. Nonadjacent common children would force their two common neighbours in both grids, hence an adjacent common pair.

**Opposite signs.** Suppose $r\in H_i\cap J_j$ has parents $u_a,v_b$ on the hidden axes. The four points nonadjacent to $r$ in $H_i$ match perfectly to the four such points in $J_j$. Indeed their projections cannot be adjacent to $r$, or the projected point would have two neighbours back in $H_i$. These sets include $x,y$, paired together. On the first side the remaining three points are $u_{1-a}$, the other sign of $X_i$, and the diagonally opposite child in the two-by-two child array of $H_i$. On the second they are $v_{1-b}$, the other sign of $Y_j$, and a child. Among the two nonchildren on each side only $u_{1-a},v_{1-b}$ can match: different pages are anticomplete off $L$, and hidden points project to their own end in every page. One child on the other side cannot receive both nonchildren. Consequently
$$
                               u_{1-a}\sim v_{1-b}.              \tag{1}
$$

There is at least one direct match between the $u$ and $v$ pairs. Otherwise each of $v_0,v_1$ projects to a child on every $H_i$: it sees neither $x$, nor a point on $X_i$, nor a point on $U$. This supplies six distinct remote points, each common to some $u_a,v_b$. The projections across pages are distinct, and at a single child two $v$ points cannot both be seen, since they are adjacent and already have $y$ as common neighbour. The six reverse projections likewise give six points. Any coincident forward and reverse points would be in $H_i\cap J_j$ and would give a direct match by (1). This would require 12 different points whereas four pairs admit at most eight.

For any direct match $u_a\sim v_b$ its unique common neighbour is hidden at $z$. It cannot be on $L$ or a page, by projection. Nor can it neighbour $x$ or $y$: for example the common neighbours of $x,v_b$ are already $y,u_a$. If remote, $k_x=1$ would make it a child in an $H_i$. Its edge to $u_a$ would then have its unique triangle wholly inside $H_i$, contrary to the third point $v_b$ outside. So $k_x=0$ and similarly $k_y=0$, impossible. This proves the assertion about $z$.

Two direct matches would give two different such hidden points at $z$, by the hidden matchings. The four children at the pair $L,U$ rooted at $x$ would then be the two $v$ points and these two points at $z$. The edge $v_0v_1$ and the two edges to their respective triangle mates give at least three internal edges. But $L,U$ is dirty since $G_0,G_1,G_2$ are **all** grids on $L$, none using $U$. This contradicts the dirty-cell bound.

Name the unique direct match $u_0v_0$. The three projections of $v_1$ onto $H_i$ are distinct children. At most one has parent $u_0$, since $u_0,v_1$ already have common neighbour $v_0$. At most two have parent $u_1$. Thus exactly two are common neighbours of $u_1,v_1$. The reverse three projections of $u_1$ onto $J_j$ likewise use exactly two such neighbours, and hence the **same** two. They are the only mixed points (children on both sides), by (1). The remaining projection on each side has parent $u_0$ or $v_0$ respectively and is not mixed.

## 3. The sixteen 47-point registrations

Relabel pages so the mixed points belong to $H_0,H_1$ respectively. Their two $J$ indices $(j_0,j_1)$ are distinct and $j_i\ne i$. This gives $(1,0),(1,2),(2,0)$, the last equivalent to $(1,2)$ by interchanging 0 and 1 throughout. No permutation of the three points of $L$ is required. Use each page's sign swap so the child receiving $v_1$ in each $H_i$ uses sign zero on $X_i$. All three sign choices on the $Y$ side are still tried: two for the mixed children and one for the remaining child receiving $u_1$. This is a relabelling of the coordinate **axes**, not a graph automorphism assumption.

The chart consists of $3+18$ page sites, four hidden sites and $12+12-2$ children, 47 in total. In register.py the three ends have labels $0,1,2$. On page $i$, the site on side $a=0,1,2$ with bit $b$ is $3+6i+2a+b$. The hidden labels $21,22,23,24$ are $u_0,u_1,v_0,v_1$. In each added grid the first row is its root and the two visible sites, the first column its root and the two hidden sites. Children are ordered first by side, then page, then hidden sign and visible sign, reusing the two mixed labels. Besides all grid edges impose just $u_0v_0$ and the two remaining single projections from §2. The high bit of the input number chooses the $J$ index pair; the other three bits specify the $Y$ signs just described.

**Scope check.** We needed exactly three grids on $L$ for the three projections, the hidden sets and dirtiness of $L,U$. For $U,V$ we only selected three known grids each; we never require these to be their only grids. Their other clean neighbours are not registered as new pages. A hypothetical fourth grid on $U$ or $V$ is therefore not forbidden. Constraints on the 47 sites and exterior traces below refer only to these nine specific grids. We do not specify the degree of any other axis, any other projection, or the number of grid incidences left for a chart site. In particular no half-active axis of the F diagram is part of the proof.

## 4. Internal graphs and an exterior support obstruction

Write $A$ for the current internal graph and $c(i,j)=[i\sim j]+|N_A(i)\cap N_A(j)|$ for distinct chart sites. We require $c(i,j)\le2$. For each site track the grids not containing it to which it still needs one contact. Initialize from the nine grids and three additional edges. An extra edge must satisfy all corresponding missing contacts in both directions without creating a duplicate or changing any grid. Check the pair bound on the edge itself and all pairs of one endpoint with a current neighbour of the other. These are exactly the potentially increased entries. Branch on one missing site-grid contact, trying each feasible neighbour in that grid. A low number of choices affects order only. Every vertex is in a registered grid, so no further internal edge is possible when all missing contacts are filled. This generates the induced internal graphs with no isomorphism test or cutoff.

An exterior point's trace $T$ is its set of neighbours in the chart. It must meet each of the nine grids exactly once. To enumerate these sets, pick the first unmet grid and branch on each of its sites whose grid memberships are still unmet, removing all those memberships. For a completed internal graph form the demands
$$
 D_{ii}=14-\deg_A(i),\qquad D_{ij}=2-c(i,j)\quad(i\ne j).
$$
These count exterior neighbours respectively exterior common neighbours. A negative demand rejects. A trace containing $i,j$ with $D_{ij}=0$ is forbidden (including $i=j$). Every positive demand requires **at least one** remaining trace containing the specified sites. This last support test alone suffices. There is no claim that one copy of a trace is an upper bound on its multiplicity, no use of actual exact-cover decisions, and no neighbourhood-pair or rank test in this verifier.

All 16 cases finish. There are 53,952 candidate trace sets before the zero tests in the swap shape and 54,016 in the chain shape for each indicated sign choice. The log static.out records for each input the number of recursion calls, completed graphs, graphs with negative demand, graphs passing support, and the minimum, maximum and sum of retained trace counts.

| Cases | Nodes | Internal graphs | Negative demand | Pass support |
|---|---:|---:|---:|---:|
| 0 | 139439 | 176 | 0 | 0 |
| 1 | 143507 | 152 | 0 | 0 |
| 2 | 161171 | 144 | 0 | 0 |
| 3 | 173340 | 795 | 0 | 0 |
| 4 | 174466 | 144 | 0 | 0 |
| 5 | 180232 | 795 | 0 | 0 |
| 6 | 200353 | 168 | 0 | 0 |
| 7 | 207880 | 1504 | 0 | 0 |
| 8 | 204394 | 369 | 0 | 0 |
| 9 | 203609 | 335 | 0 | 0 |
| 10 | 201086 | 335 | 0 | 0 |
| 11 | 200073 | 266 | 0 | 0 |
| 12 | 211718 | 432 | 0 | 0 |
| 13 | 208247 | 367 | 0 | 0 |
| 14 | 205949 | 367 | 0 | 0 |
| 15 | 203240 | 303 | 0 | 0 |
| All | 3,018,704 | 6,652 | 0 | 0 |

The 6,652 internal graphs retain 1,637,384 trace sets in total after the zero bans, but each graph has some positive demand left wholly unsupported. This rules out the nine-grid chart, proving the theorem.

## 5. Controls and replay

For each input controls.dat contains the first completed internal graph, as 47 adjacency masks. Thus both shapes and every sign choice are genuine **internal** positives. The separate control.py checks the grids as coordinate arrays, the three required edges, projections and pair bounds. It reconstructs the trace sets of each such graph by an independent set-based recursion. For a missing positive demand it also constructs a trace through the specified sites when only the zero bans are dropped, and checks that the trace really violates a zero. These controls are not full graphs.

Use Python 3.10+ and GNU C++17 with assertions enabled. Input order matters; no external libraries or optimizer are needed.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S register.py > actual.dat
cmp cases.dat actual.dat
g++ -O3 -std=c++17 static.cpp -o audit
./audit <actual.dat > live.dat 2> live.out
cmp static.out live.out
cmp controls.dat live.dat
python3 -B -S control.py > fresh.out
cmp control.out fresh.out
~~~
