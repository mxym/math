# Four unused lines leave no marked corner

Let $\Gamma$ be the number of induced three-by-three rook grids in an SRG$(99,14,1,2)$. A line is a triangle; its degree is its number of grids. Write $n_d$ for the number of degree-$d$ lines, $Z=n_0$ and $e=n_1-126$. At a point, the seven incident lines are the axes of its clean graph: join two if they belong to one grid. Mark a grid corner if its clean edge belongs to a triangle of this graph.

**Theorem.** At $\Gamma=63$, if $Z=4$ then there are no marked corners.

This does not exclude $Z=4$, reduce the bound on $\Gamma$ or settle existence. We treat a single hypothetical marked point. Unlike the unmarked argument, the reversed pair can have a marked turn. We keep precisely the extra cases needed below. In particular we do *not* assume that a retained start is still retained in reverse.

## 1. The only marked case

By the [signed crossing result](https://github.com/mxym/math/commit/c9729be8fb1d93dea4840dcdbb4af959d56c1cf8), under the theorem's hypotheses any mark forces
$$
       e=g=m=3,\qquad \tau=1 .
$$
Here $g$ counts marked grids, $m$ marked corners, and $\tau$ clean triangles. These three marks belong to the three grids of a single clean triangle at a point $p$. Each of the three grids has precisely three private (degree-one) lines, and all other grids have one private line per direction. The latter uses the four-shared-line obstruction as in the earlier proof. A shared line has degree at least two, and a high line has degree three or four. There are no larger degrees. We allow intersecting degree-four lines. Write $w$ for the number of degree-four axes of this triangle at $p$.

For a high terminal $K$ and a start grid $G$, use the old charges of the [signed physical-line proof](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §§2–3. A meeting means that $G$ meets $K$. A first step $G,i,P,K$ has $G\ne P$ on $i$, with $i,K$ distinct parallels in $P$. Terminal paths have the form
$$
                         G,i,E,j,P,K ,
$$
where $G,E$ contain $i$, $E,P$ contain $j$, $P$ contains $K$, and successive grids and successive lines are distinct. The old terminal families are A0 (parallel then parallel), A1 (parallel then perpendicular), and B (perpendicular at an **unmarked** corner then parallel). The two turns are in $E,P$. In A1 the perpendicular turn can be marked.

At each pair $(G,K)$ there is at most one old charge: the only possible repetition in the cited proof requires marks at **two distinct points**. Thus if $T(K)$ is its formula (1) counting all old charges ending at $K$, then
$$
 S_h=\sum_{d_K=h}(63-T(K))
$$
counts the pairs free of old charges for terminal degree $h$. In the signed model no target payments can occur for this branch: each target would need two double-mark seats and there is no multiple-triangle point. Thus load$h$ is exactly $-3S_h$.

## 2. Two strengths of two-turn paths

A **weak** path has two perpendicular turns at $x=i\cap j$ and $y=j\cap K$, $x\ne y$, with the first turn unmarked. A **strong** path also requires the second turn unmarked. There is no restriction on other corners of $E,P$ or on $G$.

For the local intersection facts use the [three-family overlap table](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be), §§2–4, the [seven-grid registration](https://github.com/mxym/math/commit/914012f), §§1–4 and the [six-grid fold](https://github.com/mxym/math/commit/d1b9fcc), §§1–2. We use their internal and exterior impossibilities and their cited short-cycle results, *not* absence of marks or an endpoint count of 64. Here are the changes needed.

### 2.1. Short collisions

The unmarked first turn gives $G\cap P=\{x\}$. Indeed a second point outside $E$ would have to project in $E$ to the common point of $i,j$, giving a further common line of $G,P$ at $x$ and marking the first turn. The line $K$ misses $G$; the unique contact between $i$ and $K$ is $xy$. This follows from projection and anticompleteness of the parts of $E,P$ off $j$. A weak path cannot repeat a meeting or first step. For a first step via another line $u$ of $G$, the point $x$ sees $y$ on $K$ and meets or sees $u$; projection puts $x$ in the first-step grid containing $u,K$. It would then equal $P$ by containing $K$ and $x$ off it, impossible since $P$ meets $G$ only at $x$.

For collisions with the same start line, A0 misses all contact with that line. B or another weak path forces the same $x,y$ by contact, hence the same last grid by $x,K$. Different exits there through $x$ mark the first turn by their triangle with $i$; equal exits give only the identical two-turn path. For A1 with the same start, the contact again fixes $x,y$; its first grid contains $i$ and $xy=j$, hence is $E$. Its parallel exit and $j,K$ form a clean triangle at $y$, marking the **second** turn. This excludes a same-start A1 for a strong path. **We do not exclude this case for a general weak path.**

With different starts but the same last grid, A is impossible because that last grid for A misses $G$. Two weak paths would have the same $x$ and the same exit through it perpendicular to $K$, marking their first turns via the two starts. With B the exits through $x$ are necessarily different: B must use the other lines at $x$ of $G,P$. This is the fold. A strong path is called **retained** if these two other lines are not clean neighbours at $x$; this excludes its fold with B.

### 2.2. Distinct starts and distinct last grids

A weak path and a second weak or old terminal path in this case give five distinct grids on five distinct seams, as in the overlap table. The first grids meet $G$ just in their respective starts, the last grids in at most a point. Equal exits would force the common point of the starts and mark the first turn. The cited five-cycle results force at least four hinges (the two cycle lines in that grid meet). In particular A0 cannot be the other path, and for A1 or B the two starts must meet to supply the fourth hinge.

Here is a separate check excluding **alignment** when there is just one marked point. If two consecutive hinges are at $r$, four consecutive grids contain $r$. If all five do, all the seams go through $r$, contrary to the two different weak turns. Otherwise write the cycle in order $X,Y,Z,D,F$, where $Y$ is the fifth grid and $D,F$ the aligned hinges. The two seams in $Y$ meet at a point $q$: since $r$ is outside $Y$, it must see a point of each seam (in $X,Z$ respectively), and has only one neighbour in $Y$. Hence $X,Z$ also contain the line $rq$, and the two seams of $Y$ and $rq$ mark $q$. Neither seam $FX$ nor $ZD$ can be $rq$. For instance if $FX=rq$, then $F,Z$ share $rq$, which with $FD,DZ$ gives a clean triangle marking $r\ne q$; all three lines are distinct by seam distinctness. The other case interchanges the two sides. Now in $X$ its seam through $r$ and seam through $q$ are both perpendicular to $rq$ at different points, hence parallel. Likewise for $Z$. This leaves at most three hinges, impossible.

The chord exclusion from the cited overlap proof now applies: shortening across a chord toggles the two adjacent hinge bits and leaves the two others, giving a forbidden four-cycle with one or three hinges, or two consecutive hinges. Neighbours of a nonhinge are disjoint. These conclusions use no second-turn sign for a weak path.

### 2.3. Three consequences of the registrations

1. There are at most two weak paths at a pair $(G,K)$. Three have pairwise distinct starts and last grids by §2.1. Section 2.2 gives the exact intersections of the CCC registration of the seven-grid result, which excludes them.
2. At an old charge there is at most one strong path. More generally, two weak paths with **parallel starts**, of which at least one is strong, cannot occur with an old charge.
3. In particular, a strong path at a pair has at most one other charge among the old and strong charges combined.

For (2), the only additional short collision allowed in §2.1 is an A1 with the same start as a path that is not strong. In the parallel-start case it would then be parallel to the other, strong start. Its last grid misses $G$, so §2.2 applied to the strong path forces the starts to meet, impossible. With two strong paths the exception never arises. Thus all three starts are distinct. If the last grids are all different, (2) follows from the CC-old registration: the old start is transverse to the two others by the hinge count, and all pairwise intersections are the ones in §2.2. If a last grid repeats, necessarily a B shares that last grid with one of the two-turn paths. It has exactly the two other lines at $x$ from §2.1. Its start must meet the remaining weak start by §2.2, so the weak starts are parallel. This is the six-grid fold registration, including the empty same-column case. The additional first grid of B meets the corresponding weak first grid only at $x$: any further point outside $G$ would project to $x$, requiring a shared line there, although the two pairs of lines through $x$ are disjoint. Its remaining intersections follow from the other five-cycle. In all registrations the finite checks after these intersections use just grid incidence, projections, common-neighbour counts and exterior trace quotas, not absence of marks elsewhere. Statement (3) now follows from (1), (2) and old uniqueness.

## 3. Two capacity inequalities

For an ordered core $(i,E,j,P,K)$ with both turns unmarked and $x\ne y$, let $j'$ be the other line at $x$ in $P$. In the clean graph there write $c_x=|N(i)\cap N(j')|$. The number of retained starts is $d_i-c_x$. Indeed, a clean neighbour of $i$ specifies one grid on $i$, and the common neighbours are exactly the forbidden choices, including $j$ for $E$.

In a conflict of a retained path with another strong or old charge, §2 forces different start lines and last grids. Write the two arms and their reversals as
$$
\begin{array}{ll}
G,i,E,j,P,K &\longrightarrow Q,K,P,j,E,i,\\
G,u,R,v,Q,K &\longrightarrow Q,v,R,u,G,i .
\end{array}
$$
We use $i$ high so the reverse terminal is high. The reverse first path is strong because the two original turns are unchanged. For the second path the possibilities, in hinge order $(G,Q,R)$, are
$$
\begin{array}{c|cc}
 &\text{forward}&\text{reverse}\\ \hline
011&\text{strong}&\mathrm B\\
101&\mathrm B&\text{weak}\\
110&\mathrm {A1}&\mathrm {A1}\\
111&\text{strong}&\text{weak}.
\end{array}
$$
Indeed at least two of these three positions are hinges, and nonalignment keeps successive hinge points distinct. The reverse first turn in $R$ when perpendicular is unmarked from the forward first turn there. The possible issue in the reverse weak entries is the turn in **$G$**. A1 permits either sign on its perpendicular. No reverse retention test has been used.

### 3.1. One isolated charge with terminal degree three

Let $U$ count ordered cores with $(d_i,d_j,d_K)=(4,2,3)$, both turns unmarked, $x\ne y$, $c_x=1$. Each has three retained starts. Suppose first that $i$ is not an axis of the marked triangle. Each of these starts having a conflict with another **strong or old** charge gives an alternative $Q$ on $K$, not $P$. The reverse second path is old or strong since its turn in $G$, if perpendicular, uses $i$ and cannot be marked. Two different conflicting starts cannot give the same $Q$: the reverse first path would have two partners with different last grids $G$, contrary to §2.3(3). There are just two alternatives on $K$, so at least one of the three choices is isolated from all other strong and old charges. Different cores therefore consume distinct free pairs, as a path determines its ordered core.

If $i$ is a marked triangle axis, discard every such core through it. The two marked grids on $i$ each have just three shared lines, of which $i$ and the axis at its marked corner are two. Thus at most one further shared perpendicular is available as $j$ for an unmarked turn. The other two grids on $i$ are unmarked, each with two shared perpendiculars. This gives at most $1+1+2+2=6$ choices of $(E,j)$ per such $i$. Degree two of $j$ fixes $P$, and at most two points $y\ne x$ on $j$ can supply $K$. We have therefore discarded at most $12w$ cores, without making any assumption about their positions across different lines. We obtain
$$
                      U-12w\le S_3.                         \tag{1}
$$

### 3.2. Matching with terminal degree four

Let $D$ count the **retained strong paths** with degrees $(4,2,4)$; thus each eligible ordered core contributes $4-c_x$. Those at free pairs number at most $2S_4$. Those meeting an old charge have an A1 or B partner. A B conflict reverses, by the table, to a strong and a weak path whose starts $K,v$ are parallel in $Q$. By §2.3 this pair is free of old charges and it has exactly two weak paths, including the reverse first one. This gives at most $2S_4$ more paths: the reverse first path together with the unique other weak path specifies both reversed arms and hence the entire forward conflict. Terminal degree remains four in reverse. The two bounds may use the same free pairs: each permits two, so we add both allowances.

For A1 the reversed A1 and the reversed strong path always exist. Use the partial matching bound of the [same-column proof](https://github.com/mxym/math/commit/d18b5ac7c4f543fe0a849dc5953658cb475693d3), §2. In detail, fix $R$, an unordered pair of parallel shared lines $u,v$ there, and an alternative grid $G$ on $u$ and $Q$ on $v$. Each actual conflict matches one degree-four perpendicular $i$ in $G$ to one $K$ in $Q$. A fixed $K$ fixes the old path from $G$ and permits at most one strong partner. A fixed $i$ does the same in reverse from $Q$. This is a partial matching even for the union of orientations: every represented match gives both strong-path conflicts regardless of which orientation passes the retention test. Each match can thus contribute at most two to $D$. A counted path determines its partner and all these data.

The points $t=u\cap i$ and $z=v\cap K$ must be in different columns of $R$ (take $u,v$ as rows). By nonalignment at $P,Q$, $z\ne y$. Hence $z$ is outside $E$ since $P\cap E=j$ and $K\cap j=\{y\}$. It sees $y\in E$; it cannot also see $t\in i\subset E$ as $t\ne y$ by $i\cap j=\{x\}$. So the two points are not in one column.

Let $L$ be the sum of twice the upper bounds on those matching sizes, calculated in §4. We obtain
$$
                      D-L\le 4S_4 .                         \tag{2}
$$
This deliberately omits any improvement for isolated paths of terminal degree four. Neither row requires proving a reverse choice retained, nor interpreting every weak path as an extra charge.

## 4. Physical order and certificate rows

Run the signed crossing model unchanged through the creation of its 137,573 columns; none of its later branch filters is called. Impose $3Z=12,e=g=m=3,\tau=1$. The function active in triangle.py specializes to this case with input 3.

* Every point has at most one clean triangle. Every grid has at most one mark, and its excess over two private lines equals its mark bit.
* On a shared physical line there is at most one marked endpoint, and there are exactly two negative entries there if it exists. No grid row has two negatives.
* For a grid on that line let $X$ be the signed perpendicular triple and $H$ the list of other shared parallel degrees. Its private excess is $m_1(X)-|H|$. Subtract the indicator of a negative in $X$. The remaining amount is one if the grid is marked away from this line, otherwise zero. On any physical line the sum of these remainders is at most one: any two of the three marked grids share precisely their triangle axis. If there is a negative on this physical line, the sum must be zero: the third marked grid does not contain that triangle axis.

As before, delete nonzero positions on zero-right-side equalities of only one nonzero sign, repeating simultaneous rounds until stable. The result has 7,699 columns. Unused payment records are harmless: the paid upper bound forces the two paid variables to vanish; other required centre seats do not exist.

**Two-turn counts.** For each point record try every actual surviving clean graph giving the record. Each degree-two axis supplies one ticket with its sorted signed pair of perpendicular degrees and the common-neighbour count of these two perpendicular axes. Both degrees are negative precisely when these axes are clean neighbours: a triangle using either edge at this degree-two axis must use both. At a physical degree-two line order the first row by signed degree; try all permutations of the second row giving its multiset of three endpoint words. Match the three point tickets in these actual positions. Try both orders of the rows and each ordered pair of different positions $x,y$, taking $s$ from the first row at $x$ and $t$ from the second at $y$. Use only $s,t\ge3$, hence positive and unmarked. The entry $(s,t)=(4,3)$ with $c_x=1$ contributes one to $U$; $(4,4)$ contributes $4-c_x$ to $D$. Other stored directed totals impose no condition. Equal summaries can be merged after these counts, not before. The point and line matches add 516 columns in total.

**A1 allowances.** For a physical line $u$ in $R$ issue a ticket for every other shared parallel $v$, including repetitions. Its prefix consists of $d_u,d_v$ and the sorted **absolute** column degrees $X$ in $R$. This is the same triple from the other row even when the signs differ. Except for two degree-two parallels, list the numbers of perpendiculars of absolute degree four in each alternative on $u$. On matching to the opposite ticket, sum the minimum over the Cartesian product of the two lists, counting all $G,Q$ choices. The absolute test keeps marked A1 occurrences.

For two degree-two parallels there is just one $G,Q$ pair. Join each degree-two line record to an assignment of its same two signed rows, trying every permutation of the second row giving the endpoint words. When rows repeat they can first be ordered by the assignment's parallel lists. For each row now list the absolute degrees in that row at the positions of the fours (either sign) in the opposite row. This yields the possible column degrees for $t,z$. Begin with the minimum of the two list lengths. Set it to zero only if there is no choice of two entries of different degrees or of identical degree occurring at least twice in $X$. In that case a match would require the same physical column, forbidden above. All ambiguities from repeated degrees are retained. For a higher-degree partner the same registration gives the earlier count by taking just the list length. This registration need not use the same ordering as in the two-turn counts: both can use the true ordering of any real line.

Match opposite tickets with degrees exchanged and the same absolute triple, consuming two copies even if identical. This contributes twice the allowances to $L$. There are 808 position and 349 partner columns.

The new upper rows are therefore
$$
\begin{aligned}
 \mathrm{single3}&=\mathrm{load3}+3U-36w,\\
 \mathrm{same4}&=4\,\mathrm{load4}+3D-3L.
\end{aligned}
$$
Both have right side zero. The statistic $w$ is counted on the marked point record as the number of degree-four axes with a negative entry.

## 5. Three integer certificates

There are 9,372 columns, 9,641 equalities and 36 upper bounds. Write $A,b$ for their matrix and right side. The last two checks add $w=0$. With $s=10^9$ and objective coefficients $f$, the signed equality and nonnegative upper multipliers $y$ in dual0.json through dual2.json, zero on unused rows, give:

| Assumption | Objective | $\min(A^\top y-sf)$ | $y^\top b$ |
|---|---:|---:|---:|
| None beyond the marked case | $w$ | 945 | 775185218 |
| $w=0$ | $n_4$ | 812 | 10692351891 |
| $w=0$ | $-n_4$ | 828 | −10470687363 |

For nonnegative count vectors $z$ the objective obeys $sf^\top z\le y^\top Az\le y^\top b$. The first bound forces the nonnegative integer $w$ to vanish. The next two then give $10<n_4<11$, impossible.

A rational relaxation control at $w=0$ has 177 positive columns and denominator 50,704. It passes every row after clearing denominators, with both new capacity rows tight and $n_4=540420/50704$. Thus integrality matters. The control is not a graph.

Replay under Python 3.10+ with assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py uses SciPy and SymPy and rewrites the stored multipliers and control. It is unnecessary for checking.
