# At most 127 private lines with four unused lines

Let $\Gamma$ count induced three-by-three rook grids in an SRG$(99,14,1,2)$. A line is a triangle, its degree is its number of grids, and $n_d$ counts degree-$d$ lines.

**Theorem.** Suppose $\Gamma=63$ and $Z=n_0=4$. The possibilities satisfy
$$
\begin{array}{c|c}
 \text{private lines }n_1 & \text{degree-four lines }n_4\\ \hline
 126 & 6\le n_4\le12\\
 127 & 7\le n_4\le11 .
\end{array}
$$
This does not assert either case realizable or rule out 63 grids.

## 1. Inputs

Write $e=n_1-126$. We use $0\le e\le3$ from the [signed crossing proof](https://github.com/mxym/math/commit/c9729be8fb1d93dea4840dcdbb4af959d56c1cf8), and absence of marked corners from the [one-triangle proof](https://github.com/mxym/math/commit/132c26939224fc99d545c41d96abf05faff75381). Hence the clean graphs at points, joining two incident lines if they lie in one grid, have no triangles. Each grid has at least two private lines; only when it has exactly two do we infer one per direction. All line degrees belong to $\{0,1,2,3,4\}$. A shared line has degree at least two and a high line degree at least three. No disjointness of degree-four lines is imposed.

The proof reuses the unmarked count of the [degree-three crossing argument](https://github.com/mxym/math/commit/6e0b087f520a360dd8f886994484a9b4cbae8222), including its geometric inputs. Here it is essential to remove both its $e=0$ restriction and all registration shortcuts that needed it. We describe the resulting system, including how each changed count is obtained. The earlier files pairs.py, target.py and priced.py are unchanged.

## 2. Capacity rows at 63 grids

For a precise statement of the old charges see the [physical-line count](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §2. For each high terminal line $K$ put $S(K)=63-T(K)$ where $T(K)$ counts grids meeting $K$, parallel first steps and the three old terminal paths A0, A1 and B. With no marks these are disjoint as charges at each grid $G$. Write $S_h=\sum_{d_K=h}S(K)$.

A terminal path $G,i,E,j,P,K$ starts on a line $i$ shared by $G,E$, uses the line $j$ shared by $E,P$ and ends on $K$ in $P$. Consecutive grids and consecutive lines are different. The old turns A0, A1, B are parallel-parallel, parallel-perpendicular, perpendicular-parallel respectively. C* uses two perpendicular turns at **different** points $x,y$. For the ordered core $(i,E,j,P,K)$ of C* with both $i,K$ high, write $a=d_i-c_x$ and $b=d_K-c_y$, where the $c$ values count the common neighbours of the two perpendiculars to $j$ at the given point in the clean graph there. These are the numbers of retained (C+) choices in the two orientations. The geometric reversal argument gives at least $(a-b)_+$ isolates in the forward direction. This uses only unmarked turns in the absence of marks, the fold and seven-grid obstructions and the actual lines and grids of the paths, not one private line per direction.

Let $U_{rh}$ sum these positive parts with $d_j=r$, $d_K=h$. The two sums with $r=2,3$ can be combined because the isolated paths belong to distinct pairs $(G,K)$, and each determines its middle line. With $D$ counting retained paths with $(d_i,d_j,d_K)=(4,2,4)$ and $L$ the ordered A1 allowance of the [same-column proof](https://github.com/mxym/math/commit/d18b5ac7c4f543fe0a849dc5953658cb475693d3), §§1–3, the seven capacity rows are
$$
\begin{aligned}
 \mathrm{load}_h&=-3S_h,\\
 \mathrm{single}_3&=3(U_{23}+U_{33}-S_3),\\
 \mathrm{single}_4&=3(U_{24}-S_4),\\
 \mathrm{proj}_h&=3\left(\sum_{d_K=h}(C^*(K)-A_1(K)-B(K))+U_{2h}-2S_h\right),\\
 \mathrm{same4}&=3(D-L+3U_{24}-4S_4).
\end{aligned}
$$
Each is at most zero, with $h=3,4$ in the load and projection rows. In particular the degree-three middle-line supplement is used only in single3. The projection and matching arguments are those of the [unmarked extension](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7), §§1–2 and the same-column proof. These are simultaneous upper bounds, not an addition of separately available capacities.

## 3. Exact registration with excess lines

**Base columns and positions.** Use position.py with $3Z=12$ and leave $e$ free. A physical line record has sorted perpendicular triples $X$ for its grids and sorted words listing the perpendicular degrees across these grids at a fixed point of the line. Each assignment joins a triple to its list $H$ of other shared parallels in that grid. Filter using the unmarked base records and permit up to three excess private lines per grid. The excess in a row is $m_1(X)-|H|$, since the two parallel positions besides the given line contain $2-|H|$ private lines. In each assignment bound the **sum** of these excesses by three: the grids on the actual line are distinct, and all excesses are nonnegative. This includes assignments with several exceptional grids. The standard elimination on zero-right-side equalities with a single nonzero sign gives
$$
                 126390\longrightarrow15889\longrightarrow15322
                       \longrightarrow14834 .
$$

The unmarked projection formula and actual degree-two common-neighbour tickets of the unmarked extension give the rows through single4 and proj4 before $U_{33}$. Each degree-two line uses all permutations of its second row compatible with the same three point words, counting ordered pairs of distinct positions. Both $U_{2h}$ and $D$ therefore include all the actual choices. The A1 allowance $L$ uses one ticket per shared parallel, not one per grid or per distinct parallel degree. The two tickets on two degree-two parallels keep the columns of eligible degree-four perpendiculars, allowing every permutation consistent with the point words. Only an unavoidable common column, as proved in the same-column argument, reduces the allowance. The other pairs use the minimum of eligible counts for each pair of alternative grids. No companion gives no ticket; two equal-degree companions give two. This step gives 1,677 position and 304 partner columns, reaching 17,149 in total.

**Endpoint links.** At a degree-three axis its three-letter word lists the degrees of its clean neighbours. Use link.py with the same point labels as in the degree-three crossing proof: the word, maximum common-neighbour overlap with another nonadjacent axis (zero below two), number of such axes reaching overlap at least two, and sorted degrees of the maximizing witnesses when the maximum reaches two. The label multiset is checked on all point graphs before merging. Match every physical degree-three line's three words to its three labels. At most one end has overlap three by the [covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d). In its presence **each** end of overlap two must have just one witness, by the direct-match theorem as applied in the signed crossing proof, §2. We do not limit the number of overlap-two ends to one. In particular there is no test for the old $033/123/222$ profiles or a single private entry in each triple. There are 541 links. The seven covered-word inequalities and the [point F quota](https://github.com/mxym/math/commit/ec5effe6aec386d7e668e31e077ad0330d592749) remain valid for arbitrary grid degree triples.

**Common order and crossings.** Use colors.py. Take all three endpoint lists in the same grid order, sorting the first endpoint's degrees, retaining every tied order there and all permutations elsewhere. For each end record the whole crossing-axis word at each degree-three perpendicular as well as the common-neighbour counts of its three perpendicular pairs. Match the resulting sorted triple multiset and endpoint word multiset to an actual available physical line record. This replaces the earlier test of exactly one private perpendicular per grid. As in §§2–3 of the degree-three crossing argument, for each ordered pair of different grids and ordered pair of different points add the positive part above with terminal degree three to $U_{33}$. The 925 alignment columns retain the ordered pair of endpoint words at each degree-three crossing, grouped in tickets by perpendicular triple. Repeated positions are counted with multiplicity. The separately recorded degree-four sum from these columns is not used.

Every grid having a degree-three line in both directions is now registered, even if its excess is positive. A shared slot $(d,X,H)$ recovers the two triples as $X$ and
$$
                 Y=\operatorname{sort}(\{d\}\cup H\cup\{1^{\,2-|H|}\}),
$$
with multiset union. In particular $Y$ is not reconstructed by inserting exactly one private line. There are $m_3(Y)$ row tickets and $m_3(X)$ column tickets. Take every multiset of row tickets with the right triple and every permutation of entries in each. Transpose the rectangular matrix of ordered pairs of endpoint words and interchange the two entries at each crossing. Require matching column tickets. This matches both descriptions at the same point, allowing repeated rows and columns. A grid with no degree-three crossing needs no such tickets. This adds 176 columns.

## 4. Seven exact certificates

The common relaxation has 18,791 nonnegative columns, 6,840 equalities and 15 upper bounds. For a fixed $e$ append that statistic as one equality. For each objective $f$ the files dual0.json through dual6.json give integer multipliers $y$, signed on equalities, nonnegative on upper rows and zero elsewhere. With scale $s=10^9$, matrix $A$ and right side $b$, the checks are:

| Extra condition | Objective | $\min(A^\top y-sf)$ | $y^\top b$ |
|---|---:|---:|---:|
| none | $e$ | 885 | 2019118005 |
| $e=2$ | $n_4$ | 933 | 9751802826 |
| $e=2$ | $-n_4$ | 853 | −9241939028 |
| $e=1$ | $n_4$ | 888 | 11920171024 |
| $e=1$ | $-n_4$ | 994 | −6841089877 |
| $e=0$ | $n_4$ | 919 | 12740096400 |
| $e=0$ | $-n_4$ | 981 | −5634714504 |

For a nonnegative count vector $z$, $sf^\top z\le y^\top Az\le y^\top b$. First $e<3$ forces $e\le2$. At $e=2$ we would have $9<n_4<10$, impossible. At $e=1,0$ the remaining bounds round to the intervals in the theorem.

## 5. Controls and replay

Two count vectors pass every row. At $e=0$ the control has 209 positive integer entries and $n_4=10$. At $e=1$ the control has 200 positive rational entries, common denominator 1,269,384 and $n_4=12719976/1269384$. It is verified by clearing that denominator. These are controls of the counting relaxation, not graphs. The bounded searches for an integer control at $e=1$ timed out without one; this says nothing about feasibility.

Use standard Python 3.10+ with assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py searches for dual multipliers and integral controls. Optional nearby.py uses count0.json to search for a nearby control at $e=1$, falling back to a rational vector. Both use SciPy and SymPy and can overwrite files. The verifier uses none of their numerical decisions.
