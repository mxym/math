# Five-grid cycles with separated hinges and with three hinges

Use [the first five-cycle notation](hinge-five.md): in a hypothetical SRG$(99,14,1,2)$, the distinct grids $G_i$ share the distinct lines $L_i$ with $G_{i+1}$ in cyclic order. A hinge is an index $i$ with $p_i=L_{i-1}\cap L_i$ nonempty. Two consecutive hinges are **aligned** when their hinge points coincide.

**Theorem.** There is no such cycle with exactly two nonconsecutive hinges, nor one with exactly three hinges.

This does not exclude cycles with four or all five hinges. It uses no symmetry of the graph.

## 1. Shorter cycles and chords

As in [the projection argument](hinge-five.md#1-exactly-thirty-sites), two distinct grids on a common line share just that line, and points outside a grid have a unique neighbour in it. Thus the neighbours of any nonhinge grid in a cycle are disjoint. The neighbours of a hinge grid $G_i$ share $p_i$; any further intersection forces a common line $D$ through $p_i$, since the extra point projects to $p_i$ and belongs to the unique triangle on the resulting edge in both grids. Call this a chord.

For a cycle of **four** distinct grids on four distinct lines, the two grids neighbouring a hinge also neighbour the opposite grid, so opposite positions have the same hinge status. In the two-opposite-hinge case the hinge grids are disjoint and the other two grids therefore share their two distinct hinge points and the line through them. In the four-hinge case all hinges are at one point. Indeed, consecutive hinge points are equal or adjacent along the common line. If two consecutive hinge points coincide, this point is in all four grids and hence on all four shared lines. Otherwise, the hinge points two steps apart cannot coincide: two different intervening shared lines would coincide. Nor can these two points be adjacent, since the triangle through the intermediate hinge point would require two different lines on one edge. Yet they lie on both neighbouring grids, so must lie on a common line. This proves the four-cycle assertions.

Consider the five-cycle with **no alignment**, with hinge mask $h=\sum_i 2^i[i\text{ is a hinge}]$. Up to dihedral relabeling the new masks here are $5,7,11$. If there is a chord at $i$, delete $G_i$ and join its neighbours using $D$. This gives a four-cycle: $D$ is distinct from the two shared lines beside the deleted pair since at each adjacent hinge the intersection would otherwise equal $p_i$. At a nonhinge it is distinct because it is perpendicular to the deleted shared line. It cannot be the remaining opposite shared line either, since then two consecutive grids would share two lines. In the shortened cycle the two neighbours of $G_i$ switch hinge status (inside either of these grids, $D$ is the perpendicular through $p_i$). The other statuses stay unchanged.

These switches leave the following cases, up to reflection.

| Mask | Chord index | Hinges after shortening | Obstruction |
|---|---:|---|---|
| 5 | 0 | $1,2,4$ | three |
| 7 | 0 | $2,4$ | see below |
| 7 | 1 | none | rectangle |
| 11 | 0 | $3,4$ | adjacent pair |
| 11 | 3 | $0,1,2,4$ | all concurrent forces $p_0=p_1$ |

For the rectangle row, the shortened cycle is a [rectangle of parallel blocks](isolated-grid-cycle.md). Its transversals are private, whereas in $G_0$ the transversal $L_0$ belongs to $G_1$ as well.

For $h=7$ and a chord at 0, the two surviving hinges at $2,4$ force a shared line of $G_1,G_3$ at $p_2$ by the four-cycle observation. Thus there are chords at both 0 and 2 in the original cycle. In $G_1$ they give marked corners at $p_0$ and $p_2$: at each of them the chord and the shared line there have a common clean neighbour, namely the other shared line at the deleted hinge. But $p_0$ and $p_2$ are nonadjacent in $G_1$, on the perpendicular lines $L_0,L_1$ respectively and both off $p_1$. This contradicts the [diagonal obstruction](diagonal.md).

Thus in the unaligned cases there is no further identification of sites beyond the shared-line gluings. This gives the usual thirty-site chart.

## 2. Alignment

If $p_i=p_{i+1}=y$, four consecutive grids contain $y$. The fifth, $G_{i+3}$, is necessarily a hinge since its neighbours both contain $y$. In the cases at issue it cannot also contain $y$, which would force all five hinges. Put $x=p_{i+3}$. The neighbours $G_{i-1},G_{i+2}$ share the line $D$ through $x,y$, because $y$ projects to $x$ in the fifth grid. If $G_{i-1}$ is a hinge, $L_{i-1}$ contains $y$ and meets $L_{i-2}$, so the meeting is $x$ by projection and $L_{i-1}=D$. Likewise if $G_{i+2}$ is a hinge, $L_{i+1}=D$. They cannot both be hinges with distinct shared lines. Hence with three, the only aligned case up to relabeling is mask $11$, with $p_0=p_1=y$ and $p_3=x$.

Here $G_2,G_4$ are nonhinges. The chord $D$ at 3 is the only one. Indeed, a chord at 0 would be perpendicular to $L_4$ in $G_4$, thus meeting $L_3$ there and giving an intersection between $G_1,G_3$, impossible at nonhinge 2. Similarly at 1. In the shared-line gluing the point $y$ occurs in four consecutive grids, $x$ in three, and the only additional identification is the third point of $D$. This leaves 29 sites.

## 3. Registration and tests

Follow [the first five-cycle checker](hinge-five.md#2-registration-and-adjacency). Incoming lines have first coordinate 0 and outgoing lines have first coordinate 1 at nonhinges, second coordinate 0 at hinges. Each hinge-to-hinge chain contributes either the identity or a transposition $(0\,1)$ at its start, recorded with bit mask $f$. Consecutive unaligned hinges force the transposition. The unaligned tests therefore use exactly
$$
 (5,0),(5,1),(5,4),(5,5),\quad (7,3),(7,7),\quad
 (11,1),(11,3),(11,9),(11,11).
$$
In aligned mask 11 the two chains through nonhinges run along $D$ between $x$ and $y$, so both send the zero label to zero. The direct chain also sends zero to zero. Hence $f=0$. The third point of $D$ has coordinates $(2,0)$ in both $G_2,G_4$, index 6 with zero-based row-major numbering. The [folded variant](fold5.cpp) adds just this identification, changes the asserted site count to 29 and runs the aligned mask pair $(11,0)$.

Both tests use exactly [the projection, trace, deficit and star search](hinge-five.md#3-exterior-test) with 69 or 70 exterior sites respectively. In particular no point is in all five grids, so a trace always uses at least two sites; a two-site trace is allowed twice. A surviving star would stop the search with nonzero status.

## 4. Exhaustion

The [terminal output](hinge-rich-run.txt) uses the column format of [the earlier receipt](hinge-five.md#4-replay) without interval splits. The seven omitted mask pairs in the table below give no chart (incompatibility at initialization); their zero rows are included in the terminal file. The row with masks 11 and 0 is from the aligned case. Both kinds of exterior failure are shown separately; their sum is the full cover count in every case.

| Hinge | Flip | Charts | Supported | With covers | Covers | Cover nodes | No pivot | No star |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 5 | 1,528 | 1,428 | 950 | 694,620 | 111,020,926 | 587,362 | 107,258 |
| 7 | 7 | 48 | 48 | 48 | 1,458,589 | 777,332,476 | 1,276,408 | 182,181 |
| 11 | 11 | 448 | 448 | 423 | 1,342,942 | 653,730,578 | 1,223,707 | 119,235 |
| 11 | 0 | 3,456 | 3,456 | 2,744 | 952,376 | 46,616,927 | 545,953 | 406,423 |
| Total |  | 5,480 | 5,380 | 4,165 | 4,448,527 | 1,588,700,907 | 3,633,430 | 815,097 |

Replay in a scratch directory containing the first five-cycle package as well, with GNU C++17 supporting unsigned 128-bit integers and assertions enabled:

~~~sh
set -eu
sha256sum -c HINGE-FIVE-SHA256SUMS
sha256sum -c HINGE-RICH-SHA256SUMS
g++ -O3 -march=native -std=c++17 cycle5.cpp -o cycle5
g++ -O3 -march=native -std=c++17 fold5.cpp -o fold5
{
  for f in 0 1 4 5; do ./cycle5 5 "$f"; done
  for f in 3 7; do ./cycle5 7 "$f"; done
  for f in 1 3 9 11; do ./cycle5 11 "$f"; done
  ./fold5 11 0
} > hinge-rich.out 2> hinge-rich.log
diff -u hinge-rich-run.txt hinge-rich.out
~~~
