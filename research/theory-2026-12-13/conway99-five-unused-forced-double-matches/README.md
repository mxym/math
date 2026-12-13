# Two forced pairs of ends at five unused lines

Let $\Gamma$ count induced three-by-three rook grids of an SRG$(99,14,1,2)$, let $n_d$ count triangle lines occurring in exactly $d$ grids, and put $Z=n_0$. At $x$ the clean graph joins axes (lines through $x$) occurring together in a grid. Write $N_x$ for its neighbourhood function.

For a degree-three line $L$ and a point $x$ of $L$, define
$$
 c_x(L)=\max_{U\ne L,\ U\notin N_x(L)} |N_x(L)\cap N_x(U)|,
$$
where $U$ ranges over axes at $x$ and the empty maximum is zero. The axes attaining the maximum are called witnesses.

**Theorem.** If $\Gamma=63$ and $Z=5$, there are at least two distinct ordered triples $(L,x,y)$ with $d_L=3$, $x,y$ distinct points of $L$, $c_x(L)=3$ and $c_y(L)=2$. For **every** such triple and **every** choice of witnesses $U,V$ at $x,y$, the two nonroot points of $U$ are perfectly matched by adjacency with the two nonroot points of $V$.

The two triples need not use different lines. The perfect-matching case is **not** excluded. This does not exclude five unused lines, 63 grids, or the graph itself.

## 1. Charging actual axes

Use the [signed covered-ends bound](https://github.com/mxym/math/commit/3e46b7dd73efc6d6c801f97b8644a284219c4851) to obtain no marks and $0\le e=n_1-126\le2$. Use the construction of the [9,106-column system](https://github.com/mxym/math/commit/a2398ef2dfe96d5fb9dbf84ae535ee3a0e20c57d), §1, including its cited unmarked path counts. Keep exactly the 4,598 basic equalities and the first six upper bounds load3, load4, proj3, proj4, single3, single4; **do not** fix $e,n_4$ or a point-type count. In particular we do not need any later endpoint reductions, the extra seven subset rows, the type F quota, or the same4 inequality.

Give a degree-three axis weight $\omega(c)$ equal to 3 for $c=3$, 1 for $c=2$ and zero otherwise. The script load8.py recomputes the actual clean neighbourhoods in every possible point graph before merging by the point key. For each point record use the minimum total weight of its compatible graphs, which cannot overestimate the true total. The nonzero weights, with zero-based column numbers, are:

| Weight | Point columns |
|---:|:---|
| 1 | 18, 25, 44, 45, 52, 60 |
| 2 | 26, 43, 48, 49, 51, 55 |
| 3 | 31, 59 |
| 6 | 53, 54 |
| 7 | 56 |
| 12 | 57 |

Let $q$ be this point vector with coefficient $-3$ added on every degree-three physical line record and zero on all remaining records, including assignments. For $Aw=r$ on the equalities and $Aw\le r$ on the upper bounds, take the signed equality and nonnegative upper multipliers $y$ in dual.json. Inactive rows have multiplier zero. The six upper multipliers in order are
$$
             0,\ 0,\ 0,\ 41907992,\ 20953996,\ 106396826 .
$$
At scale $s=10^9$ the check gives
$$
 \min_j (A^\top y+s q)_j=939,\qquad y^\top r=-1515131526<-s .
$$
Thus $-s q^\top w\le y^\top Aw\le y^\top r<-s$. Integrality gives
$$
             \sum_{d_L=3}\left(\sum_{x\in L}\omega(c_x(L))-3\right)
                       \ \ge\ q^\top w\ \ge\ 2 .                 \tag{1}
$$
The three old integer controls pass the retained rows and have $q^\top w=36,35,28$ respectively. These are count vectors, not graphs.

By the [covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d) there is at most one end with $c=3$ on any physical degree-three line. If there is none, the summand in (1) is nonpositive, including the possibility $(2,2,2)$ where it is zero. With one such source it equals the number of other ends having $c=2$. This proves the first assertion, counting actual triples, not choices of witnesses.

## 2. Eight grids and direct matches

The geometric part below uses no assumption on $\Gamma$ or on marks. Fix one triple and any witnesses. As in the covered-ends proof §§1–2 write $L=xyz$, and denote its three grids by $G_i$ for $i=0,1,2$, with perpendiculars $X_i,Y_i,Z_i$ at $x,y,z$. A point outside a grid has a unique neighbour in it. Distinct pages $G_i$ meet just in $L$ and their off-line parts are anticomplete. Within a page label the nonroot points of each perpendicular by signs 0 and 1 so equal signs match across the three perpendiculars.

The nonroot points $u_0,u_1$ of $U$ and $v_0,v_1$ of $V$ are hidden, meaning neighbours of the respective root outside all three pages. This follows from the non-neighbour condition in the definition. By relabelling pages the other chosen grids are
$$
 H_i=(U,X_i)\quad (i=0,1,2),\qquad J_j=(V,Y_j)\quad (j=0,1).
$$
Only two $J$ grids are required. The four remaining sites in each such grid are called children and have two parents: a nonroot point of the hidden axis and a nonroot point of its page perpendicular. They are remote from $L$ by projection into their page. Within each family the child sets are disjoint. An intersection of $H_i,J_j$ must be among children on both sides, since $x$ projects to $y$ in $J_j$ and conversely. It is impossible for $i=j$ by projection to $G_i$.

An edge $u_a v_b$ is called a direct match. These edges form a partial matching since two points of a hidden pair are adjacent and already have their root as their sole common neighbour. The following two facts of the covered-ends proof apply to any one $H_i,J_j$, requiring no third $J$ grid:

* For $i\ne j$ at most one child is common. Adjacent common children would give a common parent by the unique triangle. Nonadjacent common children would give their two common neighbours in both grids, hence an adjacent common pair.
* A common child with hidden parents $u_a,v_b$ forces the **opposite** direct match $u_{1-a}v_{1-b}$. In the two grids the four points nonadjacent to the common child match across by projection. The two roots pair together. Of the other three on each side two are nonchildren (the opposite hidden sign and the opposite page sign), and only the opposite hidden signs can match across among nonchildren. One child on the other side cannot receive both nonchildren.

If there were no direct match, each $v_b$ would project to a child of each $H_i$. These give six distinct points common to pairs $u_a,v_b$. At a fixed page two hidden signs cannot project to a single child by the common-neighbour limit on their edge. The reverse projections of $u_a$ to $J_j$ give another four distinct points. There is no overlap by the opposite-match fact, requiring ten points where four nonadjacent pairs allow at most eight. Thus there is at least one direct match.

## 3. Complete registration for exactly one direct match

Name the sole edge $u_0v_0$. The three projections of $v_1$ to the $H_i$ are distinct children. At most one has parent $u_0$ since $v_0$ is already common to $u_0,v_1$; at most two have parent $u_1$. Thus exactly two have parent $u_1$. Call their page set $A$. They exhaust the common neighbours of $u_1,v_1$. Similarly the two projections of $u_1$ to the $J_j$ are distinct children, at least one with parent $v_1$ since $u_0$ is common to $u_1,v_0$. Every projection with parent $v_1$ must coincide with one of those two children indexed by $A$. Every mixed child occurs this way by the opposite-match fact.

Record $B_j=i$ if this projection in $J_j$ coincides with the child at $i\in A$, and $B_j=-1$ if its parent is $v_0$. Nonnegative entries are distinct and $B_j\ne j$. At least one entry is nonnegative. Up to exchanging pages 0 and 1 simultaneously on all sides we have precisely these possibilities:

| Cases | $A$ | $(B_0,B_1)$ |
|---|---|---|
| 0–3 | 01 | $(1,0)$ |
| 4–7 | 01 | $(1,-1)$ |
| 8–11 | 02 | $(2,0)$ |
| 12–15 | 02 | $(2,-1)$ |
| 16–19 | 02 | $(-1,0)$ |
| 20–23 | 02 | $(-1,2)$ |

Indeed $A$ is $01$ or can be made $02$; in the first case the two orientations with just one mixed point are exchanged by the same page swap. In the second case $B_0$ can only be 2 or $-1$, and $B_1$ can only be 0, 2 or $-1$, with the stated restrictions. Independently swap signs on each whole page so the child receiving $v_1$ in $H_i$ has visible parent sign zero. Keep all four choices of visible signs at the two projections in $J_0,J_1$, in that order from the low two bits of the case number. These are coordinate relabellings, not graph automorphisms.

The program register.py uses roots 0,1,2, visible site $3+6i+2a+b$ at page $i$, side $a$, bit $b$, and hidden sites 21 through 24 for $u_0,u_1,v_0,v_1$. The children follow in side, page, hidden-sign and visible-sign order, reusing mixed sites. This gives $25+12+8-\#\{j:B_j\ge0\}$ sites, 43 or 44. All grid edges, $u_0v_0$ and the projections described above are imposed. The two-direct-match registration at index 24 is **not** part of the exclusion; the proof and replay stop at index 23.

## 4. Interior graphs and exact exterior demands

For a partial interior graph with adjacency sets $A_i$ require $c(i,j)=[i\sim j]+|A_i\cap A_j|\le2$ at distinct sites. Track the set of grids not containing each site to which it still needs one edge. For a candidate edge both endpoints must require all grids of the opposite endpoint. Check the pair bound on that edge and on every pair of one endpoint with an existing neighbour of the other. These are all potentially increased entries. Branch on a missing site-grid incidence over every permissible neighbour. Once no projection remains, no extra edge is possible since every registered site lies in a grid. There is no cutoff or isomorphism rejection in full.cpp.

For a completed interior graph let $D_{ii}=14-|A_i|$ and $D_{ij}=2-c(i,j)$ for $i\ne j$. These are the required numbers of exterior neighbours and exterior common neighbours, respectively. A negative entry rejects. A trace is the set of registered sites seen by an exterior point. It must meet every grid exactly once. Enumerate by choosing a site of the first unmet grid whose memberships are all unmet, removing all those memberships. In live, block sites with zero diagonal and any site with a zero demand to a previously chosen site. Memberships rule out taking a site twice. At completion the trace is allowed; require every positive demand to be covered by at least one such trace.

On a statically supported graph, fill the demands using a **multiset** of traces. Choose a positive demand with the fewest currently usable traces, rejecting zero choices. A trace is usable exactly when each pair in it (including diagonal) still has positive demand. At a single choice it is forced **once**; subtract one on every ordered pair in that trace, then recompute. At multiple choices branch over all. Traces are not removed and may repeat if the remaining demands permit. Any real extension supplies a multiset satisfying all these demands. Decreasing the positive diagonal total guarantees termination. The algorithm does not need to realize edges among the exterior points.

Across the 24 cases there were 31,546,715 interior search nodes, 987,318 completed interior graphs, 64,662 passing static support, and 277,627 exact-fill calls including 9,848 multiple-choice calls. None admits an exact fill. Thus a single direct match is impossible, leaving only two. The counts are over registrations, not claims of pairwise nonisomorphism. Individual node counts, trace statistics, controls and actual successful exit codes are included in the numbered files.

For each input control.py checks the first internal graph passing static support. It independently reconstructs all traces by sets, confirms every positive demand has support, and rechecks the exact-fill failure by recursion over unordered pairs and their diagonal. These are positive controls of static support only.

## 5. Replay

Use Python 3.10+ and GNU C++17 with assertions enabled. No optimization packages are required for verification. The optional discover.py uses SciPy and overwrites dual.json, so run it only in a scratch copy.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
python3 -B -S register.py > registrations.dat
g++ -O3 -std=c++17 full.cpp -o audit
for i in $(seq 0 23); do
    sed -n "$((i+1))p" registrations.dat > current.dat
    cmp "$i.dat" current.dat
    ./audit <current.dat > current.ctl 2>current.log
    cmp "$i.ctl" current.ctl
    cmp "$i.log" current.log
    test "$(cat "$i.exit")" = 0
done
python3 -B -S control.py $(seq 0 23) > live.out
cmp single-control.out live.out
~~~

On an x86 host supporting POPCNT, adding -mpopcnt to the compiler line is optional. It was used for the archived runs.
