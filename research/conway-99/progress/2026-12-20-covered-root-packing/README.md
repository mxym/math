# At least 1,614 two-crossing pairs by packing marked grids

Zhang, Yongxian · 20 December 2026

**Theorem.** In a strongly regular graph with parameters $(99,14,1,2)$, at least **1,614** unordered pairs of disjoint triangles are joined by exactly two edges. Thus there are at most **848** triangular prisms and at least **210,900** induced hexagons. This strengthens the [1,608 bound](../2026-12-20-crossing-bound/README.md) with no assumption on rank or symmetries. It leaves existence open.

There are three ingredients. We bound how many vertices can meet uncovered squares by counting leaves in small graphs at the vertices. We raise the cost of a covered vertex using integral certificates. Finally, vertices of the lowest cost use grids in groups of three or four.

## Basic counts

Use the [square counts and crossing identity](../2026-12-20-crossing-bound/README.md), including the exact elimination there of the weights from [Andrew Buchanan, note 7, §§6–7](https://github.com/andrew-buchanan/Conway99/blob/abd188d6b1c6cdbf8f39d9c7a72859ca66d761f6/notes/crossings1602.html). Write $n$ for the pair count, $g$ for the number of induced rook grids, $U$ for the number of squares in no prism and $V$ for the number in two prisms but in no grid. We have

$$3\mid n,\qquad \delta=U-V=n+9g-2079\ge0.$$

Let $h(x)$ count induced copies of the nine-site graph consisting of three independent centres and two private independent common neighbours for each centre pair, with no other edges, having $x$ as a centre. Equation (2) in the linked proof, dropping its nonnegative diagonal term, gives

$$\sum_x h(x)+12V\ \le\ 9(2n-2772-8g). \tag{1}$$

## 1. A leaf count

Let $u_x,v_x$ count squares of the two exceptional kinds $U,V$ through $x$. Call $x$ covered when $u_x=0$. At every $x$ we have $r_x=u_x-v_x$ even and nonnegative, and $\sum_x r_x=4\delta$. In the four-site chart on any two axes at $x$, a nongrid square with two prism directions corresponds to a site with two incident flips. The only possibility is a pair of touching flip edges. The opposite site has no flip. Hence switching both axis signs maps every $V$ occurrence at $x$ injectively to a $U$ occurrence, preserving both axes. Exactly $r_x$ occurrences are unmatched.

Form the simple graph on the seven axes at $x$ with one edge for each local $V$ occurrence. Simplicity follows from the touching-flip description. Let $\ell_x$ count its vertices of degree one. We claim

$$\sum_x\ell_x\le8\delta.$$

Fix a line (triangle) $ijk$, and write $p_{ij},m_{ij}$ for the global counts of $V,U$ squares using the edge $ij$, and likewise for its other two edges. A leaf on this line at $i$ means $p_{ij}+p_{ik}=1$. Switching at $j$ maps occurrences on $ij$ to uncovered squares on $jk$, and switching at $k$ maps occurrences on $ik$ to uncovered squares on $jk$. The unmatched counts there at the two ends are exactly $m_{jk}-p_{ij}$ and $m_{jk}-p_{ik}$. They are nonnegative and their sum is at least one for such a leaf. Different possible leaves use different opposite edges, since an edge determines its triangle. The total supply of unmatched incidences is $2\sum_x r_x$ since each unmatched occurrence has two sides at its root. This proves the claim.

If $v_x>0$, then $3\le v_x+\ell_x$. A simple graph with one edge has two leaves, and one with two edges has at least two. If $y$ counts vertices that are not covered, at most $2\delta$ have $r_x>0$. The others counted by $y$ have $v_x>0$. Consequently

$$y\le \min\left(99,\ 2\delta+4V,\ \left\lfloor\frac{14\delta+4V}{3}\right\rfloor\right). \tag{2}$$

## 2. Higher local costs

At any point the clean graph has its seven axes as vertices. Two axes are joined when they lie in a common grid. For a **covered** point the following bounds hold.

| Clean graph | Number of chart codes in the two tables | Lower bound on $h(x)$ |
|---|---:|---:|
| Contains a four-clique | 151 | excluded |
| Four-clique free with a triangle as a whole connected component | 267 | 2 |
| Contains a triangle, neither previous case | 2,808 | 7 |
| Triangle-free | 7,927 | 13 |

The table counts orientation codes, independent of whether they can arise. We use the [clean four-clique exclusion](https://github.com/mxym/math/blob/f3c75aaec08c6c1f43c3d064af69a3bad85809c6/research/conway-99/unpublished-neighbor-sieve/grid-bound-12.md) at an arbitrary point. For completeness of the orientation lists use the [at least six dirty pairs lemma](../../../conway-99-involution/partner-regular-kg/GridDefectVectors.md), the [9,057 charts for at least fifteen dirty pairs](../../../conway-99-involution/uncovered-squares/covered-root/Theorem.md) and the [2,101 charts for six to fourteen](../../../conway-99-involution/uncovered-squares/nice-triangle/Theorem.md). Five codes omitted by the second table of multipliers all have a clean four-clique, checked directly. These inputs are local and apply for every $n$.

Here are details of the strengthened certificate. Keep the [row and motif equations](../../../conway-99-involution/uncovered-squares/covered-root/Theorem.md) of the covered-root argument. For the bipartite graph of dirty arcs, choose the forest greedily in triangular pair order. Its $k$ chords determine a row $w=Ft$ by zero sums at every split vertex, with chord entries $t$. The checker constructs $F$ by leaf elimination. At a site of cell $i$, take every ternary $t$ for which $w$ is ternary, with own dirty entry $-1$. Intersecting other cells have zero entries except that a common tail or common head permits $0,1$. Clean coordinates are zero. For cell $j$ write

$$d_j=2[i=j]+[i\cap j=\varnothing]+w_j,\qquad
p_j=2[i=j]+[\text{same head}]\,w_j.$$

Here the same-head indicator includes the dirty cell itself. These are the numbers of neighbours and of signed-parent triangle partners in $j$. For disjoint $a,b$ use column entry $Q_{ab}=([i=a]+p_a)d_b+p_b d_a$. If $z$ counts actual rows, then $h(x)\ge\sum_{ab}\max(0,16-(Qz)_{ab})$ by the union bound in the cited proof.

Use homogeneous moments $Az=0$. In chord order $c_l$ and lexicographic nonchord order $j$ their column entries are
$$
 t_a\left([i=j]-\sum_l F_{jl}[i=c_l]\right),\qquad
 (t_a+7[i=c_a])t_b.
$$
For integer multipliers $\mu$, $0\le\alpha_{ab}\le s$ and positive integer $s$ the checker verifies

$$
s h(x)\ \ge\
16\sum\alpha_{ab}+4\sum_i\min_{t\text{ in }i}
(-A^\top\mu-Q^\top\alpha)_{i,t}
\ >\ s(B-1),
$$

where $B$ is the table bound. This suffices by integrality. The first inequality uses exactly four rows per cell. Existing multipliers suffice except for 506 charts. Their [new vectors](supplement.b64) are zlib-compressed text in base64. Each row is the code, $s$, then $21k$ entries of $\mu$ in the displayed order with first index outermost, then 105 entries of $\alpha$ ordered by second cell then first. For discovery one may maximize the displayed lower bound with scale one and $|\mu|\le100$, replacing each minimum by a variable bounded above by all its row values, then scale and round. Only the exact inequalities are used. All sums fit signed 64-bit integers since $k\le10$, each moment coefficient has absolute value at most eight, $|\mu|\le102400000$, each $Q$ entry is at most ten and $\alpha\le100000$.

## 3. Packing vertices with an isolated triangle component

A mark on a grid is a point where its two lines have a common neighbour in the clean graph. Marks of any grid lie on one line, and there are at most two of them. We use the [local grid inputs](../../grid-bound-64/pairs.md#1-local-inputs), specifically the diagonal obstruction and the exclusion of three extended rows together with any extended column. Both are in the [69-grid supplement](../../grid-bound-66/conway99-grid69-extra.tar.gz), files **diagonal.md** and **chart4-0.md**. Indeed three collinear marks would extend all three perpendiculars and their common line. Neither global grid bound is needed here.

At each covered point whose clean graph has a triangle select one such triangle, preferring an isolated triangle component when available. Its three edges specify three distinct grids, all marked there. Hence at most $\lfloor 2g/3\rfloor$ covered points have a clean triangle.

Now restrict attention to the $t$ covered points selecting a triangle component. Each of its three axes belongs to exactly two grids, because its clean degree counts all grids through that line. Suppose two such points $x,y$ select a common grid $G$. They are collinear in $G$ by the mark property. The line $xy$ is one of the selected axes at each point. The unique other grid on this line must also be selected at both points. They cannot share a third grid, since any grid containing both points contains their line.

Thus any sharing uses exactly two of a point's three grids. It cannot share with two different partners, since that would put three marks on some grid. The sharing pairs form a matching. A pair uses four grids, a singleton three, and different groups use disjoint sets of grids. Therefore

$$3t-2\lfloor t/2\rfloor\le g.$$

Let $b(g)$ be the largest such $t$. For $X=99-y$, the local table and both packing bounds give

$$
\sum_x h(x)
\ \ge\ 2X+5\max(0,X-b(g))+6\max(0,X-\lfloor 2g/3\rfloor). \tag{3}
$$

## 4. Conclusion and exact check

The [previous inequality](../2026-12-20-crossing-bound/README.md#two-terms-of-the-crossing-identity) already gives $n\ge1605$ before any exceptional-square intersection test. For $n=1605,1608,1611$, substitute the upper bound (2) for $y$ in (3). In each case (1) fails for every nonnegative $g,V$ with $\delta\ge0$. The check uses $9g\le2079$ from counting grid squares and $12V\le9(2n-2772-8g)$ from (1). Hence $n\ge1614$. At $n=1614$ these conditions alone leave the following outer ranges.

| $g$ | 53 | 54 | 55 | 56 |
|---|---:|---:|---:|---:|
| $V$ | 9–21 | 5–18 | 1–12 | 0–6 |

Run **python3 check.py** in this directory with Python 3.10+ and a C++17 compiler. [check.py](check.py) authenticates the input tables, decodes the five omitted cases and checks the endpoint arithmetic. [bound.cpp](bound.cpp) independently reconstructs the integer inequalities for the new local table. The checker uses the established orientation lists and the cited geometric inputs. It does not repeat the older enumeration of diagrams or grid exclusions.
