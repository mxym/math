# Switching a hinge, and a limit of the physical counts

**Author:** Zhang, Yongxian

We give a local restriction on unaligned five-grid cycles at 64 grids and use it to rule out **one specified** integral count vector. The vector remains a positive control for the earlier count equations. No claim is made here that other vectors, the entire $b=23$ case or the 64-grid endpoint are excluded.

## 1. Switching the middle of three consecutive hinges

Use the [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), including hinge-rich.md §1 and the exclusions of five-grid cycles with at most three hinges. The [unmarked endpoint theorem](https://github.com/mxym/math/commit/a02d4f18dba49bab29027a51fec65f0bd58262db) rules out triangles in the clean graph at every point (axes joined when they occur together in a grid). Recall that each point outside a grid has exactly one neighbour in it, its projection. Two grids on a line intersect in that line alone.

Consider an unaligned, chord-free cycle of five distinct grids in order
$$
             G,E,P,Q,R
$$
on five distinct lines $i,j,K,a,i'$ respectively: e.g. $i$ joins $G,E$ and $j$ joins $E,P$. A hinge is a grid where its two cycle lines meet; consecutive hinges are unaligned if their hinge points are different. Assume four or five hinges, with $E,P$ hinges at $x=i\cap j$, $y=j\cap K$. Write $k$ for the line other than $j$ at $y$ in $E$, and $\ell$ for the line other than $K$ there in $Q$.

**Switching lemma.** If $k,\ell$ occur together in a grid, then $Q$ must be a nonhinge.

Indeed $E\cap Q=\{y\}$ by the no-chord condition, and $y\notin G$ since $x\ne y$. Also $y\notin R$: either $K,a$ are parallel in $Q$, or their meeting is not $y$. Thus $k,\ell$ are distinct, and neither is in $P$ by its intersections with $E,Q$. If a grid $E'$ contains both, it contains $y$ and so is different from $G,R$; it is different from $P,E,Q$ by the preceding intersections. The cycle
$$
            G,E,E',Q,R
$$
has successive lines $i,k,\ell,a,i'$, all distinct since just the middle two pass through $y$. The hinge at $P$ is replaced by one at $E'$ at the same point. Grid $E$ becomes a nonhinge because $k$ is parallel to $i$ in $E$. The status at $Q$ also changes because $\ell$ is perpendicular to $K$ and $a$ does not contain $y$. The other statuses are unchanged.

If $Q$ was a hinge, the count drops by two, which is forbidden. Explicitly $G,E'$ are disjoint by the nonhinge $E$, and $E',R$ disjoint by the new nonhinge $Q$; $E\cap Q=\{y\}$ as before. No consecutive hinges become aligned. If $Q$ was parallel, the new cycle still has four hinges. Its new hinge at $Q$ is $z=\ell\cap a\ne y$, different from the hinge at $R$ since $G,E'$ are disjoint. If $E',R$ have another common point $t$, then $t\notin Q$ and its projection to $Q$ lies in both $\ell,a$, hence is $z$. Thus $t,z$ are adjacent in both grids and their unique triangle $m$ belongs to both. The three distinct axes $\ell,a,m$ then form a clean triangle at $z$ via $Q,E',R$, impossible. Thus this switch does not create a chord either, but does not by itself exclude the parallel case.

## 2. A test for an extra terminal charge

Use the [three-family proof](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be) §§2–4. For a fixed starting grid $G$ the old A/B charges count distinct high lines (degree at least three), including those meeting $G$, because all marks are absent. For an extra C path
$$
                   G,\ i,\ E,\ j,\ P,\ K,
$$
the shared lines $i,j$ meet at $x$ in $E$, and $j,K$ at $y\ne x$ in $P$, with $K$ high. At $x$ the other line of $P$ must have no common clean neighbour with $i$ except $j$. This holds in particular when that other line is private. Such a terminal misses $G$, cannot repeat an A first step, and any repetition with a different terminal path of A, B or C must give precisely a cycle as in §1 with second arm $G,i',R,a,Q,K$. In particular $i\ne i'$. These facts use the full C conditions; arbitrary two-turn paths are not covered.

Suppose all shared lines of $G$ are parallel. A repetition would make $G$ a nonhinge, so $E,P,Q,R$ must all be hinges. If **every** clean neighbour of $K$ at $y$ is also a neighbour of $k$, the switch rules out every choice for $Q$. Indeed each grid on $K$ gives a distinct such neighbour, since two intersecting lines determine at most one grid. One neighbour is $j$, corresponding to $P$; the other choices give exactly the lines $\ell$ of §1. Hence a C path with this property gives an additional distinct terminal. The conclusion holds simultaneously for any number of such paths: a repetition of two is itself one of the forbidden conflicts. It does not use the mere existence of some favourable neighbour in place of the universal condition.

## 3. A fixed integral control

Take exactly the 24 nonzero columns of the vector h3 in control.py of the [all-lines verification](https://github.com/mxym/math/commit/3dcd8578f9c256818e21cba5f3a58b04b5000c10). It has $(Z,e,p)=(0,1,3)$ and $b=23$. All column numbers below are zero-based in the pinned model. Digits in a string denote the sorted degrees in one triple. A point column records for each shared axis the degrees of its clean neighbours. A physical line column lists the perpendicular triples of its grids, the degrees of all its shared parallel partners per grid, and the three point lists on that line. The script prints every positive record and checks the relevant supports without any graph search.

The counts $n_2=64,n_3=25,n_4=13$ follow by summing the physical lines, **not** from a claim about every vector at $b=23$. The grid columns are one $111\times333$ grid $M$, two $122\times124$, eleven $122\times133$ and fifty $122\times134$ grids. All three shared lines $i$ of $M$ are parallel and of degree three. Each has a $111$ perpendicular triple in $M$, forcing line column 324; its other two grids are both $122\times134$ with the four parallel to $i$. Its three point lists are $112,112,122$.

### Old charges at $M$

At each of the three $122$ points of those lines, the only positive point columns allowing a degree-three axis with this list are 12 and 25. Each has another degree-three axis. Its line meets $M$ just at this point, since the other line there in $M$ is private. The three additional lines are distinct since any two points of a line in $M$ would force that entire line in $M$. Together with the three lines of $M$, **at least six** degree-three lines meet $M$.

For each of the six choices of $i$ and another grid $E$ on it, take its parallel degree-four partner $k$ and then the other grids on $k$. These are A paths. Each gives a degree-three parallel terminal when the partner there has degree three. Line columns 665,667 have all four partners of degree three. Column 639, occurring only once, has two partners of degree two and two of degree three. Thus each ordinary choice contributes three terminals, and an exceptional choice contributes one. There can be at most two exceptional choices: the exceptional physical four has just two incidences with a three as partner, and each incidence specifies the grid $E$ and the actual partner $i$ uniquely. No shorter cycle exclusion is needed here. This gives at least $6\cdot3-2\cdot2=14$ distinct A terminals of degree three, disjoint from the meeting lines by the old proof.

### Six further charges

For each of the **six** $112$ points $x$ on the three lines $i$, there is a unique perpendicular $j$ of degree two in one of the other grids $E$ on $i$. The sole positive point column allowing a degree-three axis with this list is 13; the two clean neighbours of that $j$ have degrees one and three. Thus in the other grid $P$ on $j$ the perpendicular at $x$ is private. Among the positive degree-two line columns only 274 permits the pair $1,3$. It has perpendicular triples $134,134$ and point lists $13,14,34$.

With $E$ first, the $13$ position is $(3,1)$. Consequently the $34$ position is $(4,3)$ and the $14$ position $(1,4)$. At the $34$ point $y\ne x$ let the two perpendiculars be $k$ in $E$ and $K$ in $P$, of degrees four and three. This gives a C path from $M$ as in §2. Its exit at $x$ is valid because the other perpendicular there is private.

The only positive point record with a degree-two axis having clean-neighbour degrees $3,4$ is column 16. This record includes the **exact** B indicator (tested against all relabellings), not just a list of degrees. In the labelling $02,03,04,12,13,14,05,56$ the unique four is 0, the unique three is 1 and the clean neighbours of 1 are $2,3,4$, all also neighbours of 0. The extra edges $05,56$ are included. Thus the condition of §2 holds for every choice of the next grid on $K$. The six paths are distinct because the starting line and the first turn recover $x$. All six degree-three terminals are new and pairwise distinct.

This forces at least $6+14+6=26$ different degree-three lines, contradicting 25. The proof excludes this count vector as a graph realization, not the underlying relaxation as a whole.

## 4. Replay

The original `conway99-switch-v1.tar.gz` has SHA-256 `e3c7150c5ba266518055904cca4a89588a8e288372288d626e0b18b284b556be`. The switching argument was independently reviewed against the original geometric conditions on C paths. Both scripts reran exactly; the inherited model inputs also matched the preceding published archive byte for byte. See `independent-replay.log`.

The earlier verify.py and control.py and its fractional.json are retained unchanged; none of the original equality or load tests has been altered.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S verify.py > old.out
cmp run.out old.out
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

