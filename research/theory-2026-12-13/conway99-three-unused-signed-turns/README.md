# Signed two-turn matching with three unused lines

Let $\Gamma$ count induced $3\times3$ rook grids in an SRG$(99,14,1,2)$, and $n_d$ count lines (triangles) belonging to $d$ grids. Set $Z=n_0$ and $e=n_1-126$.

**Theorem.** At $\Gamma=63,\ Z=3$ we have $e\le4$, so $n_1\le130$. Moreover:

* If no corner is marked then $e\le2$.
* If $e=3$, precisely three grids are marked at a single point.
* If $e=4$, either three grids are marked at a single point, or two points have three marks each and share two of their marked grids.

This is a conditional restriction, not an exclusion of three unused lines or of 63 grids. The main change is to price the two ways that a matching can fail when turns have signs: a forbidden reverse start and two forward choices using the same reverse start.

## 1. Branches

Use the [signed two-page model](https://github.com/mxym/math/commit/40de0b258672ed3b3c1534bf02f802c50f348311) and [previous bound at three unused lines](https://github.com/mxym/math/commit/0ed664ccede41018954b6ec4d4437de892f35443) including their inputs. The possible degrees are $0,1,2,3,4$. A line is private at degree one, shared at degree at least two, and high at degree at least three. Each grid has at least two private lines. If there are four shared lines they split two and two between the directions.

In the clean graph of a point, join two of its seven incident lines (axes) if they lie in a common grid, necessarily unique. A corner is marked if this edge belongs to at least one clean triangle. Count a marked occurrence only once regardless of witnesses. Write $g$ for the number of grids with marks, $m$ for the number of marked corners, and $\tau=\sum_p\tau_p$ for the number of clean triangles over all points. Every marked grid has at least three private lines. It has at most two marks, and if two, they lie on one line in that grid.

We have $g\le e\le5$. By the local tables and the marked-point multigraph in §1 of the previous bound, the possible marked points are a **triple** (one triangle on three axes), a **five** (two triangles sharing an edge), or a pair of triples. Indeed, a marked point has three or five marked grids here; two fives share at most three and a five and a triple at most two. Three triples require at least six grids by the line and two-centre counts there. Four triples would already exceed $2g$. Two triples share at most two marked grids, all on their common line. Thus the branches $(m,g,\tau)$ are
$$
(0,0,0),\quad (3,3,1),\quad (5,5,2),\quad (6,5,2),\quad (6,4,2).
$$
Split the last by the degree $d_0=2,3,4$ of the common line of the two points.

## 2. Prices and turns

Use the old charges at a pair $(G,K)$ (start grid and high terminal line) from the [signed line count](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §§2–3. They are a meeting of $G$ with $K$, a first step $G,i,P,K$ across a parallel, or paths
$$
                     G,i,E,j,P,K
$$
with turns in $E,P$ respectively parallel-parallel (A0), parallel-perpendicular (A1), or unmarked perpendicular-parallel (B). Consecutive grids are distinct, on their intervening line, $P$ contains $K$, and successive lines are distinct.

Let $S_h$ denote the number of pairs free of old charges at terminal degree $h=3,4$. Let $\widehat S_h=-\mathrm{load}_h/3$ for the **actual** counts and allowances of the signed line count. Before allowances this is the number of pairs minus the count of old charges with repetitions. Its target-triangle rule pays at least the surplus over distinct occupied pairs, simultaneously at both degrees. Hence there are actual feasible choices with
$$
                  S_h\le\widehat S_h .
$$
No equality is assumed in branches where old repetitions can occur.

A **weak** path turns twice perpendicularly, at distinct $x=i\cap j,\ y=j\cap K$, with the first turn unmarked. A **strong** path is weak with the second turn also unmarked. Neither condition constrains unrelated corners. Let $j'$ be the other line in $P$ through $x$. A strong path is **retained** if the other line in $G$ through $x$ is not a clean neighbour of $j'$.

### 2.1. Which overlaps survive

We use the [one-triangle proof](https://github.com/mxym/math/commit/132c26939224fc99d545c41d96abf05faff75381), §§2–3, with two changes spelled out below. Its inputs are the [overlap table](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be), [seven-grid obstruction](https://github.com/mxym/math/commit/914012f) and [six-grid fold](https://github.com/mxym/math/commit/d1b9fcc). Only the intersection arguments and finite obstructions are used, not any old global endpoint assumptions.

The short collisions of §2.1 there use the two specified turn signs only. In particular, the first turn gives $G\cap P=\{x\}$, and the sole contact of $i$ with $K$ is $xy$. No weak path can repeat a meeting or first step. A weak path cannot have the same starting line as another weak path or B. It can share a start line with A1 only if the second turn is marked. For distinct starts with the same last grid the only remaining partner is B using the two other lines at $x$; retention excludes it.

With distinct starts and last grids, a weak and another weak or old terminal give five distinct grids on five distinct seams, at least four hinges (meeting seam pairs). This part is as in §2.2 there. In particular A0 cannot be the partner; for A1 or B the two starts must meet.

**Alignment with several marked points.** Suppose two consecutive hinges are at $r$. Four consecutive grids then contain $r$. Not all five do, since otherwise all seams pass through $r$ contrary to $x\ne y$. Write the cycle in order $X,Y,Z,D,F$ with $Y$ outside $r$ and the two hinges in $D,F$ at $r$. Write $XY$ etc. for seams. Projection from $r$ to $Y$ forces $XY,YZ$ to meet at $q$ and $X,Z$ both contain the line $rq$. Indeed $r$ sees a point of each seam and has at most one neighbour in $Y$. The two seams and $rq$ give a clean triangle at $q$.

If neither $FX$ nor $ZD$ is $rq$, each of $X,Z$ has two seams perpendicular to $rq$ at different points, hence parallel. This leaves at most three hinges. Otherwise suppose $FX=rq$, so $ZD\ne rq$. Then $Z$ is not a hinge; the hinges in $X,Y$ at $q$ are marked by the triangle just found. Those in $D,F$ at $r$ are both marked by the triangle on $FD,DZ,rq$ witnessed by $D,Z,F$; these lines are distinct by seam distinctness. Thus all four hinges are marked, impossible because the weak path supplies an unmarked hinge. The alternative $ZD=rq$ interchanges the sides. This proves nonalignment and the chord exclusion of the cited proof applies as before.

**Repeated old charges.** The only old repetitions at a high terminal come from two A exits in the same last grid through a common point, allowing one arm to be shorter (the signed line count, §3). Unless there is a shorter arm one exit must be parallel to the terminal: the two exits meet and cannot both be perpendicular to it. Neither a first step nor A0 can coexist with a weak path by the short cases and hinge count above. Thus at a pair with a weak path there is at most one old charge.

Consequently the arguments of §2.3 of the one-triangle proof apply. There are at most two weak paths per pair, and two strong paths cannot coexist with an old charge. More precisely, in the presence of a strong and another weak path, the only possible old charge is A1 sharing its start line with the merely weak path. To see this, for three distinct starts and three distinct last grids the CC-old registration applies: the old start is transverse to both others by the hinge count. A common last grid forces B and the six-grid fold of that proof. Neither registration uses marks elsewhere. With a repeated start line only the stated A1 exception survives. For **parallel** weak starts even this exception is impossible, since A1 must be transverse to the strong start.

## 3. Reversing with two defect allowances

Only count ordered strong cores $(i,E,j,P,K)$ with $i,K$ high and $d_j=2$. Write $k$ for the other line at $y$ in $E$. In the clean graphs at $x,y$ respectively put
$$
 c_x=|N(i)\cap N(j')|,\quad c_y=|N(K)\cap N(k)|,\qquad
 a=d_i-c_x,\quad b=d_K-c_y .
$$
There are $a$ retained starts on $i$, and $b$ on $K$ for the opposite core. Indeed the common neighbours are precisely the forbidden choices, including $j$ itself.

A retained path has a **conflict** if it shares its pair with another strong path or an old charge; a merely weak partner does not count. A conflict partner is unique by §2.1. Starts and last grids are distinct. The reversal and hinge table from §3 of the one-triangle proof are
$$
\begin{array}{ll}
G,i,E,j,P,K &\longrightarrow Q,K,P,j,E,i,\\
G,u,R,v,Q,K &\longrightarrow Q,v,R,u,G,i,\\[2pt]
(G,Q,R) & \text{forward partner}\ \to\ \text{reverse partner}\\
011 & \text{strong}\to\mathrm B\\
101 & \mathrm B\to\text{weak}\\
110 & \mathrm{A1}\to\mathrm{A1}\\
111 & \text{strong}\to\text{weak}.
\end{array}
$$
The reverse first arm is strong; the partner's perpendicular turn in $R$, if present, remains unmarked, but the second turn in $G$ can be marked. The turns in any weak arm remain distinct by nonalignment.

Map each conflicting start of a fixed core to its $Q$ in this display. It need not be a retained start in reverse, nor must this map be injective. Put
$$
 U_h=\sum_{\text{cores ending at degree }h}(a-b)_+.
$$
For each $h$ separately, we bound the two defects in summing this expression.

### 3.1. Bad images

If the reverse first arm is not retained, the other line $\ell$ in $Q$ through $y$ is a clean neighbour of $k$. Their grid $S$ gives
$$
                           Q,\ell,S,k,E,i .
$$
Indeed $E\cap Q=\{y\}$ by chord exclusion, so $S$ is distinct from $Q,E$; $k$ is parallel to $i$ in $E$. If $k\ell$ were unmarked this would be a B arm with last grid $E$, different from the reverse partner's $G$. A reverse old partner would give two old charges alongside a strong path. A reverse weak partner would give two weak paths including a strong one together with B. Both are impossible by §2.1. Thus $k\ell$ must be marked.

Count ordered local tuples $(j,K,k,\ell)$ at $y$ with
$$
 d_j=2,\quad K\in N(j),\quad d_K=h,\quad jK\text{ unmarked},\quad
 k\in N(j)\setminus\{K\},\quad
 \ell\in (N(k)\cap N(K))\setminus\{j\},\quad k\ell\text{ marked}.
$$
This fixes $E,P,Q$ by the pairs $jk,jK,K\ell$. There is at most one choice of high $i$ transverse to $j$ in $E$ away from $y$. Indeed $k$ is shared, and there are at most two shared perpendiculars to the shared $j$, by the four-shared-line split. Thus the tuple identifies at most one (core, image). The local check at the top of roles.py enumerates every retained clean graph with $\tau_y\le2$. The possible triples $(\tau_y,\#_3,\#_4)$ are
$$
 (0,0,0),(1,0,0),(1,1,0),(1,2,0),(2,0,0),(2,2,2),(2,4,0).
$$
For either degree there are at most $2\tau$ bad images, counting once per image and core.

### 3.2. Multiple preimages

For fixed core and $Q$, different preimages give reverse partners with different last grids $G$. Alongside the reverse first strong arm there is at most one other weak arm and at most one old charge. If both occur they must be a merely weak arm and an A1 with the same start line $v$ by §2.1.

Their two last grids come from a clean triangle through $i$. In detail, the weak arm from $v$ to $i$ uses the unique contact $qt$ with $q\in v,\ t\in i$ as its exit $u$. The A1 exit $u'$ parallel to $v$ in its first grid meets $i$ and gives a contact with $v$ there, so it meets $i$ at $t$ and its first grid contains $qt$. That grid is $R$, since $v,qt$ determine it. Thus $u,u'$ meet at $t$ in $R$, and the two last grids are those of $i,u$ and $i,u'$ there. These lines are distinct.

For each point $t$, clean triangle $T$ and axis $i\in T$, the two candidate starting grids are fixed. There are at most $d_i-2$ choices for $E$ outside them, at most two shared perpendiculars $j$ in $E$, then $P$ is fixed by $d_j=2$, and at most two shared perpendiculars $K$ in $P$. For each such core each of the two starts has just one possible partner if conflicted, hence this pair of preimages can cost at most one duplicate. The total number beyond one per image is bounded by
$$
                      H=\sum_{t,T}\sum_{i\in T}4(d_i-2).
$$
This does not count an extra loss for exchanging the two preimages.

### 3.3. Capacities

For each core, conflicting starts number at most $b$ plus the number of bad images and the duplicate losses. The number of isolated retained paths with terminal degree $h$ is therefore at least
$$
                 W_h=U_h-2\tau-H .
$$
The positive part in $U_h$ is valid since each core contributes a nonnegative count before subtracting defects. Each isolated path uses a distinct free pair $(G,K)$, since the path determines its core and conflicts with any other strong path at that pair. Hence
$$
                       W_h\le\widehat S_h.                          \tag{1}
$$
Negative lower bounds are harmless. The defect allowances are used separately in the two inequalities, not subtracted from an unrelated population.

Let $D$ count retained strong paths with $(d_i,d_j,d_K)=(4,2,4)$, each eligible core contributing $a$. At free pairs there are at most $2S_4-W_4$ such paths: the isolated pairs allow only one strong path, even if there is also a merely weak one. A B conflict reverses to a strong path with another weak path on a parallel start, hence at a free pair by §2.1. The reverse strong arm determines the partner there as the unique other weak arm and therefore determines the original conflict. So the same $2S_4-W_4$ bounds these images, counting *all* strong paths at free pairs, not requiring reverse retention. The two allowances are added, not presumed disjoint.

For A1 use the matching bound of the one-triangle proof, §3.2. For fixed $R$, unordered parallel shared pair $u,v$ and alternatives $G,Q$, the selected fours $i,K$ form a partial matching even in the union of orientations. A fixed $K$ fixes the old arm and hence at most one strong partner; the same holds for $i$ in reverse. Each matched pair can pay twice. The points $u\cap i,v\cap K$ must be in different columns of $R$: $v\cap K\ne y$ by nonalignment, so it is outside $E$ and sees $y$ there. It cannot also see $u\cap i\in E$, which is different from $y$. This uses no sign of the A1 perpendicular. If $L$ sums twice the matching allowances, the three sources give
$$
                 D-L+2W_4\le 4\widehat S_4.                          \tag{2}
$$

## 4. Records

The five Python dependencies and cost1.json in this directory are unchanged from the signed two-page model. Start with all 137,709 columns, without its price truncation or endpoint filter. Match the point, grid, physical-line, assignment and simultaneous page records as there. No assumption of disjoint degree-four lines is made.

### 4.1. Branch filters in active

Fix $m,g,\tau$ as above. The number of triangles at a point is at most one, except for the five where it may be two. For a grid the excess over two private lines, minus the mark indicator, lies in $[0,5-g]$; double marks require $m>g$. For unmarked branches just disallow marks.

On a shared physical line of degree $d$ use the old signed rows $X$, one sorted triple of perpendicular degrees per grid. Negatives mark the corresponding corners. Write $M$ for the total negative count and $T$ for the number of rows with two negatives, so $T\le m-g$. Each triple contributes either zero or two negatives at its endpoint; a five can contribute zero, two or three. At most one endpoint is active for $m\le5$, two otherwise. In the two-triple cases $M=4$ forces the common line of the two points, so $T=6-g$ and for $g=5$ the line has degree at least three (four negative occurrences with one overlap). For $g=4$ every double mark uses the degree-$d_0$ line, so $T>0$ forces $d=d_0,T=2,M=4$. Each marked point uses such an axis and each doubly marked grid has both marks along such an axis.

For the grid in row $X$ write $B_X$ for its list of other shared parallel degrees. Its private excess is $m_1(X)-|B_X|$, where $m_1$ counts ones. Subtract $[\min X<0]$ to get $v_X$. We have $0\le v_X\le 6-g$ and $\sum v_X\le 5-g+\tau$: apart from the $5-g$ slack, a grid counted here must be marked away from this line. At most one such grid comes from any clean triangle since any two of the triangle's grids already share an axis through its point. A marked point on this line cannot supply such an off-line occurrence. Thus for $m\le5$ and $M>0$ keep $\sum v_X\le5-g$; for $m=6$ keep $\sum v_X\le 5-g+2-M/2$. In the unmarked case the sum is at most five.

Only $m=6,g=4$ can have two doubly marked centre grids with the same two marks, so only this case needs the target-triangle choices. Both points there have one clean triangle each and the original centre/terminal seat rule suffices. The unrestricted multiple-triangle payments are never needed (even the five has no centres). Use actual choices as in §2. After filtering, drop columns nonzero on zero-right-side equalities with only one nonzero sign, iterating simultaneous rounds until stable. Such columns must vanish in any nonnegative solution.

### 4.2. Extra rows

The point record gives $H$: on each shared axis with a negative entry in its endpoint word, the number of clean triangles using it is the negative count minus one. This follows from the single triangle and the two triangles sharing an edge.

A degree-two line already has a meeting record with its three endpoint tickets. Each ticket gives the signed degrees of the two crossing axes and their common-neighbour count. Order the first row of the physical line as its sorted triple and try all permutations of the tickets consistent with that row and the multiset in the other row. In both orientations take distinct positions $x,y$ and read $s,t$ at $x$ in the first and $y$ in the second row. Require both at least three, so the two turns are unmarked. With the corresponding ticket counts $c_x,c_y$, add $(s-c_x-t+c_y)_+$ to $U_t$ and, if $s=t=4$, add $s-c_x$ to $D$. Equal totals can merge. Each meeting record is matched to one such order.

For $L$ use the same A1 tickets as in §4 of the one-triangle proof. For each shared parallel partner of a line in a grid issue a ticket keyed by both degrees and the absolute perpendicular triple. For each alternative on the line list the number of perpendiculars of absolute degree four. Match to the opposite ticket, with exchanged degrees and the same triple. Sum the minimum of the two counts over all pairs of alternatives. When both parallel lines have degree two, each has one alternative; refine its ticket to the list of absolute column degrees in the common grid at the positions of the alternative's fours. Join a line record and assignment with the same two signed rows, trying all orders consistent with the three endpoint words, before making these lists. If no pair from opposite lists has distinct degrees or an equal degree repeated in the triple, put the matching allowance at zero by the different-column test of §3.3. Otherwise retain the minimum. Count both signs as fours; repeated equal columns are never forced to coincide. A pair consumes two tickets even if identical and contributes twice this allowance to $L$. The meeting and A1 registrations may relax one another's orders; the real orders work simultaneously.

The zero-right-side upper rows are
$$
 \mathrm{single}_h=\mathrm{load}_h+3W_h,\qquad
 \mathrm{same}_4=2\,\mathrm{load}_4+2\,\mathrm{single}_4+3D-3L.
$$
These are (1) and (2) multiplied by three.

## 5. Integer verification

With $s=10^9$, the sparse multipliers $y$ in dual0.json through dual6.json are checked integer by integer. For the branch matrix $A$, right side $b$ and objective vector $f$ the multipliers are signed on equalities, nonnegative on upper bounds and zero elsewhere. All record weights $w$ are nonnegative. Thus $sf^\top w\le y^\top Aw\le y^\top b$. In rows with $g=5$ we must have $e=5$, so we fix that and bound $3Z$ instead of fixing $3Z=9$ and bounding $e$.

| Case | $m,g$ | $d_0$ | Objective | Columns | $\min(A^\top y-sf)$ | $y^\top b$ |
|---|---|---:|---|---:|---:|---:|
|0|0,0| |$e$|32103|963|2320300998|
|1|3,3| |$e$|45083|945|4085647938|
|2|5,5| |$3Z$|14721|971|8394462910|
|3|6,5| |$3Z$|18612|850|8449281064|
|4|6,4|2|$e$|37169|914|4572210468|
|5|6,4|3|$e$|33281|908|4874364228|
|6|6,4|4|$e$|31270|898|4680194247|

The first line gives $e<3$, the two $3Z$ bounds are strictly below nine, and every other upper bound on $e$ is strictly below five. Integrality and $g\le e$ give the theorem.

Two positive controls with $Z=3,e=4$ satisfy every row after clearing denominators. Case 1 has 171 positive entries with common denominator 56,712, and case 5 has 238 with denominator 251,160. Neither is a graph.

Replay with standard Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py and ctrl.py use NumPy, SciPy and (for controls) SymPy. They may overwrite stored files and are not part of verification.

