# A necessary five-grid-cycle count at the 64-grid endpoint

**Claim.** Suppose an SRG$(99,14,1,2)$ has precisely $\Gamma=64$ induced three-by-three rook grids. There are at least **ten** unordered path conflicts as defined below. Each determines a cycle of five distinct grids on five distinct shared lines, with exactly four or five hinges, no aligned consecutive hinges and no chord. At least **two** such cycles occur up to rotation and reversal. More precisely, summing the numbers of high shared cycle lines over these cycles gives at least ten. Thus if there are only two such cycles then all five shared cycle lines of each are high.

The cycles are counted as cyclic arrangements of actual grids, **not** as labelled coordinate charts. We do not claim that they have disjoint grids or even different underlying five-element supports. This is a necessary condition only; no terminal exclusion of the remaining charts, new global bound or existence claim is made.

## 1. Pinned inputs

Use the [two-family proof](https://github.com/mxym/math/tree/b0aab90e4c405de4cf50f34201ca465a470cd9f8/research/conway-99/grid-bound-64) (commit b0aab90e4c405de4cf50f34201ca465a470cd9f8, archive conway99-grid64-direct.tar.gz, SHA256 ca117749469a484fa61164bf920fcdfedadb0f04f37aa33c6e0feff383ee4d18). In that archive use pairs.md §§1–6, hinge-rich.md §§1–2 (shorter cycles, chords and alignment), hinge-five.md §§1–2 (registration), and their cited inputs, including the exclusions of five-grid cycles with zero through three hinges. Use pairs.py verbatim. We retain both original path families without changing their weights or their overlap allowance.

Use also the following results in the same repository:

* [Exact-type definitions and square-two](https://github.com/mxym/math/commit/d0a358415672bccab52b1cc1d4a2c55c4c3b4665): use target.py and the no-mark conclusion for grids with two private lines.
* [Exact D](https://github.com/mxym/math/commit/c51cfc413047b689e8995078aeb3a781ee467591), [exact C and no degree six at the endpoint](https://github.com/mxym/math/commit/51594ab710313fe2087a0e9ad64685ff7c3ca684), and [exact A](https://github.com/mxym/math/commit/82d1201c486d95b6236bc93b62f2fc474d8be54f).

The names of point types are separate from the names of path families. There is **no constraint fixing or bounding the count of exact B** in the calculation here.

A line is a triangle of the SRG. Its degree is the number of grids containing it, and it is shared if this degree is at least two, high if at least three. The clean graph at a point has the seven incident lines as vertices and joins two if they occur together in a grid. A corner is marked when its two lines have a common neighbour in this clean graph. We say an entire grid is unmarked if none of its nine corners is marked. Two intersecting lines determine at most one grid. A point outside a grid has just one neighbour in it (its projection), and two distinct grids on a line share exactly that line, with their parts off it anticomplete.

## 2. A third family

At a starting grid $G$ write the old paths as
$$
                  G,\ i,\ E,\ j,\ P,\ K,
$$
with different successive grids, different successive lines and high terminal line $K$. Use A0 for the two parallel turns, A1 for parallel then perpendicular, and B for an unmarked perpendicular then a parallel turn. A also counts a high first-step line $j$ once, not once per continuation. The original count includes high lines meeting $G$.

For a new path **C**, require the following.

1. $E$ and $P$ are both entirely unmarked. **There is no such requirement on $G$.** Use any shared starting line $i$ and shared exit $j$, with $i\perp j$ at $x$ in $E$.
2. $K$ is a high perpendicular to $j$ in $P$ at $y\ne x$. This is a choice of an actual line, not an extra multiplicity for a choice of $y$.
3. Write $j'$ for the perpendicular to $j$ in $P$ at $x$. In the clean graph at $x$ require $N(i)\cap N(j')=\{j\}$. Equivalently, do not use the path if $i,j,j'$ can be completed to a clean quadrangle by a fourth axis. Here $j'\ne i$, since otherwise $E=P$.

The last grid of C meets $G$ just at $x$, by the same projection argument as for B: a second common point, outside $E$, must project to $x$ in $E$, giving a common line of $G,P$ through $x$ and marking the turn in $E$. Thus $K$ misses $G$. Among the points of $K$, exactly $y$ sees $i$, and its contact there is $x$. Indeed $K$ off $j$ is anticomplete to $E$ off $j$, while $x$ projects to $y$ on $K$ inside $P$. In particular $xy=j$.

## 3. Shorter repetitions

A **conflict** is an unordered pair of different terminal paths from the same $G$ to the same line $K$, at least one path being C. An old A first-step charge is not a terminal path.

A C terminal never equals an A first-step line, even via a different starting line $i'$. Such an equality puts $K$ parallel to $i'$ in a grid $E'$. The point $x$ contacts $K$ at $y$ and meets or sees $i'$ inside $G$. Hence $x$ must be in $E'$ by projection to $E'$, so $P,E'$ share $K$ and $x$ off it and coincide. This is impossible since $P\cap G=\{x\}$.

Here is the complete overlap table for terminal paths. Primes denote data of the second path; the first path is C.

| Starts and last grids | Other family | Reason |
|---|---|---|
| Same start, any last grids | A0 | Its terminal is anticomplete to $i$. |
| Same start, any last grids | A1 | A mark at $y$ in $P$; see below. |
| Same start, any last grids | B or C | Unique contact and unmarked turn force the same path; see below. |
| Different starts, same last grid | A0 or A1 | A's last grid is disjoint from $G$. |
| Different starts, same last grid | C | Two different exits through $x$ cannot both be perpendicular to $K$. |
| Different starts, same last grid | B | The forbidden quadrangle at $x$. |
| Different starts and last grids | A0, A1, B or C | Five distinct grids and five distinct shared lines; see §4. |

For a same-start A1 the intersection of its parallel exit with $K$ projects to $i$, hence equals $y$. The first grid of A1 contains $x,y$ and $i$, so it contains $j=xy$ and is $E$. Its exit, say $a$, and $j,K$ now form a clean triangle at $y$, witnessed by $E$, the A1 last grid and $P$. This contradicts the unmarked $P$.

For a same-start B or C the unique contact again forces the same $x,y$, hence the same $P$ (it contains $K$ and $x$). Two different exits in $P$ through $x$ would form a triangle with $i$ at $x$ using the two first grids, marking $E$. Thus the exit is $j$, determining $E$, and only the identical C path remains.

For different starts and a common last grid, both non-A paths turn at its unique point $x$ on $G$. Different starts $i,i'$ go through $x$. Equal exits would give a clean triangle on $i,i',j$ at $x$, marking $E$. Distinct exits are the perpendiculars through $x$ in $P$; so the second exit must be $j'$, parallel to $K$. The four axes $i,j,j',i'$ are distinct and form the excluded quadrangle using $E,P,E',G$. This step uses neither a uniform direction of starts nor an unmarked $G$.

## 4. Nonfolded five-grid cycles

In a conflict the starts and last grids are different. The first grids are distinct, since each meets $G$ in just its starting line. A last grid cannot equal either first grid, because it meets $G$ in at most one point. Equal exits of the two first grids would have to pass through the common point of the starting lines, by projection to $G$, marking $E$. Also each exit has at most one point of $G$ and differs from $K$. Thus we have five distinct grids
$$
                       G,E,P,P',E'
$$
with five distinct shared lines $i,j,K,a',i'$ in this order, where $a'$ is the exit of the second arm. A hinge means the two cycle lines in that grid meet. The two hinges of C are at $x$ and $y$ and these points differ by construction.

| Other arm | Its two hinge bits (first, last) | Total if starts parallel | Total if starts meet |
|---|---|---:|---:|
| A0 | 00 | 2 | 3 |
| A1 | 01 | 3 | 4 |
| B | 10 | 3 | 4 |
| C | 11 | 4 | 5 |

The cases of two and three hinges are impossible by the pinned five-cycle results. There is no need here to assume the absence of cycles with four or five hinges.

**No alignment, even though $G$ may be marked.** Suppose two consecutive hinges are at a common point $p$. Four consecutive grids then contain $p$. If the fifth also contains it, all five shared lines pass through $p$ and both C turns are there, impossible. Otherwise that fifth grid is a hinge: its two neighbours share $p$, so they cannot be on parallel lines in the fifth grid. At its hinge point $q$ the neighbours share the further line $pq$, by projection. In particular the fifth grid and both its neighbours all have marks at $q$, since the two shared lines and $pq$ form a clean triangle. Neither $E$ nor $P$ can be among those three grids. They must be the original consecutive aligned pair, again impossible because $x\ne y$.

**No chord.** In an unaligned cycle a further intersection of the two neighbours of a hinge gives a common line through that hinge, called a chord. By the shortening argument in hinge-rich.md §1, deleting that hinge leaves four distinct grids with four distinct shared lines, toggling both neighbouring hinge bits and keeping the other two. With four initial hinges this gives either one or three hinges. With five it gives two consecutive hinges. All violate the opposite-position condition for four grids. Neighbours of a nonhinge are disjoint. There can therefore be no extra identifications beyond the shared-line gluings.

**Counting without orientation multiplicity.** Fix one cyclic arrangement up to rotation and reversal, and fix the starting grid $G$ in it. The shared line of any consecutive pair is unique. The two arms are now forced as unordered paths by walking two grid steps in each direction from $G$; the seam of the remaining adjacent pair is $K$. The turn bits determine each arm's family. Reversing the arrangement just swaps the arms. If both are C, count them together once, not once for each choice of a first C. Neither a choice of a high-line witness nor a quadrangle witness is part of a path. Thus there is at most one conflict for this cycle and this start. As $G$ runs over the five positions the opposite seam runs bijectively over the five shared lines. Only a high seam is eligible, and any such seam must in fact lie in a third grid outside this five-cycle, since a chord is impossible.

Let $J$ count the conflicts over all starts. If $Q$ ranges over these actual unoriented cycles and $h(Q)$ counts high shared cycle lines, then
$$
                     J\le \sum_Q h(Q)\le 5\,\#\{Q\}.
$$

## 5. Exact price of the new paths

Count unordered pairs $\{E,P\}$ of grids on each shared line $j$ of degree $d$. Its three points give three entries $(s_x,t_x,c_x)$: $s_x$ and $t_x$ are the degrees of the perpendiculars to $j$ at $x$ in $E,P$, respectively; $c_x$ is 1 if these two perpendiculars have a common clean neighbour other than $j$ at $x$, and 0 otherwise. Using degree rather than the actual axis for this bit would be incorrect. Compute it on the actual seven-axis graph.

Let $h_s,h_t$ count the entries with $s_x\ge3,t_x\ge3$, respectively. If either grid has a mark, the price is zero. Otherwise the total C count for this pair is
$$
 W=\sum_{x:c_x=0}
 \left[(s_x-1)(h_t-[t_x\ge3])+
       (t_x-1)(h_s-[s_x\ge3])\right].
$$
The first summand takes $E$ first. Pick any of the $s_x-1$ other starting grids on its perpendicular at $x$. In $P$ pick a high perpendicular, deleting the one at $x$ if high; this forces the distinct turn point $y$. The second summand takes the reverse order. There is no ambiguity because from a path we recover the pair, its order, $x$, the starting grid and $K$. Write $W_{\rm tot}$ for the sum.

Let $F$ denote the old coefficient sum in the row named all of pairs.py, evaluated at 64; its scaling is **twice** the old demand net of capacity and of the old repetition allowance. If $m$ paths or older charges end at one line, the repeated unit costs at most $\binom{m}{2}$. More explicitly one can keep the old union count, then add C paths and subtract all pairs involving C at that line: with $r$ old and $t$ new occurrences the extra subtraction is $rt+\binom t2$, enough whether $r$ is positive or zero. By §§2–3 these new pairs are exactly conflicts, not meetings or A first-step charges. Consequently
$$
                        F+2W_{\rm tot}\le 2J.                    \tag{1}
$$
There is no claim that different choices of a single unlabelled grid-line pair have independent counts.

## 6. Nonnegative columns and a single integer multiplication

Use the pinned pairs.py at fixed $64$, restoring grid-count equality. Delete columns that are zero by the old forbidden row KF, the point exclusions in §1, the absence of degree-six axes at points and the two-private no-mark input. Any remaining grid column with degree six is already zero by corner matching. There are 24,592 retained base columns; no solution counts are imported from an optimizer.

Extend the old counts by one column per possible description of an unordered grid pair through a shared line. A point column supplies a ticket $(d,\min(s,t),\max(s,t),c)$ for every unordered pair of clean neighbours of a degree-$d$ axis. A grid column supplies $d-1$ tickets per occurrence of a degree-$d$ line, labelled by $d$, its sorted triple of perpendicular degrees and the bit saying whether the entire grid has any mark. Each new pair column consumes the three point tickets and the two grid tickets. All these matches are equalities.

Enumerate the three entries as an unordered multiset; interchange the two grids simultaneously if necessary to retain the lexicographically smaller multiset. The degrees within a position are not reordered independently. Try both grid-mark bits using all available labels, even in ties. This retains every actual pair, allowing extraneous combinations. Put twice its $W$ in the path row, as in (1). There are 2,701 pair columns and 1,188 rows overall.

For this system $Az=b$ on equality rows and $Az\le b$ on upper-bound rows, the only nonzero unknown right side is the **replacement** of zero by $2J$ in the path row; $b_0$ denotes the original right side with zero there. With the supplied integer vector $u$, the verifier checks its signs on upper-bound rows and obtains

| Minimum coefficient of $u^\top A$ | $u^\top b_0$ | $u$ on path row |
|---:|---:|---:|
| 9,996 | −1,850,983,178 | 100,000,000 |

Hence $0\le u^\top Az\le-1,850,983,178+200,000,000J$. The count $J$ is integral, so $J\ge10$. Section 4 gives the announced conclusion. Nothing in this multiplication proves an empty set of charts or zero admissible cycles.

## 7. Diagnostic boundary and replay

The pinned hinge chart coordinates apply since the cycles in §4 are unaligned and chord-free. The four-hinge mask 15 permits flips 7 and 15, and the five-hinge mask 31 only flip 31. The first case has zero charts at initialization. For the others the numbers below count the generated complete internal adjacency charts, **before** any exterior search, not orbits and not successful global lifts.

| Hinge, flip | Catalogue entries | Internal recursion nodes | Internal charts |
|---|---:|---:|---:|
| 15, 7 | 0 | 0 | 0 |
| 15, 15 | 1,271 | 78 | 24 |
| 31, 31 | 1,454 | 11 | 1 |

These diagnostic counts are not needed to infer $J\ge10$. The last two commands deliberately use empty half-open chart intervals $[1,1)$ after generation. Their trailing zeroes do **not** reject those 25 charts. No third-grid pilot, deferred search or reported earlier timing serves as a rejection.

Use Python 3.10+ with assertions enabled. The integer multiplication is standard-library only. The short checks enumerate the turn arithmetic, local exit and quadrangle conventions, deletion masks, orientation splits and ordered transverse counts; they supplement rather than replace the geometric arguments. Optional find.py requires NumPy and SciPy and rewrites the vector, so run it only on a scratch copy.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S conditional.py > verify.out
cmp conditional.out verify.out
python3 -B -S short.py > verify-short.out
cmp short.out verify-short.out
g++ -O3 -std=c++17 cycle5.cpp -o cy5
{
  ./cy5 15 7
  ./cy5 15 15 1 1
  ./cy5 31 31 1 1
} > verify-registered.out
cmp registered.out verify-registered.out
~~~


Author: Zhang, Yongxian.

[Original archive](conway99-ten-conflicts-v1.tar.gz), SHA-256 `1fe6bc3ad23da1351c3f28b079c96f8a01d77bb74801f6686acd37548ec2b3bd`. The [separate replay](root-replay.log) checked the integer multiplication, short checks and the registered **initialization** counts. It is not a terminal search of the 25 remaining charts.
