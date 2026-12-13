# A signed two-page budget for 63 grids

Suppose an SRG$(99,14,1,2)$ has $\Gamma=63$ induced three-by-three rook grids. A line is a triangle. Let $n_d$ count lines on exactly $d$ grids. Put $Z=n_0$ and $e=n_1-126$.

**Theorem.** In this domain,
$$
                            e+3Z\le 15.
$$
In particular, if three lines are unused, at most 132 lines are private (degree one), and at most six grids have a marked corner. The bound does not exclude three unused lines, reduce the grid bound to 62 or decide existence.

## 1. All signs retained

Start with the signed model of the [covered-word argument](https://github.com/mxym/math/commit/3e46b7dd73efc6d6c801f97b8644a284219c4851), including the [physical line budgets](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1). The four base files pairs.py, target.py, priced.py and cover.py, and the integer vector cost1.json, are unchanged. These inputs use $\Gamma=63$, degrees $0,1,2,3,4$, at least two private lines per grid and at least three per marked grid. They allow marks and intersecting degree-four lines. If $g$ is the number of marked grids, summing excess private lines gives $0\le g\le e$.

We use only §§2–3 (signed endpoint registration and grid registration) of the [earlier signed crossing proof](https://github.com/mxym/math/commit/c9729be8fb1d93dea4840dcdbb4af959d56c1cf8), **not** any hypothesis or filter for $Z=4$, any small upper bound on marks, or any one-per-direction assumption. At a point $p$ its seven lines are axes. Join two in the clean graph when they occur on one grid, and mark the corner if the edge belongs to a triangle of that clean graph. For an axis $j$ the word $w_p(j)$ is the sorted list of degrees of its clean neighbours, negating an entry precisely when its corner with $j$ is marked. On the whole line $j$ the endpoint words form a multiset $V$; its grids give a multiset $W$ of signed perpendicular triples.

Apply the [two-page theorem](https://github.com/mxym/math/commit/1add25f54ec7d4207cd5d68b78237f9b2d6c010d), valid with arbitrary marks and with extra pages permitted. For distinct grids $i,k$ on $j$, let $X_{p,i}$ and $X_{p,k}$ denote their respective perpendiculars through $p\in j$. Write
$$
             c_p(i,k)=|N_p(X_{p,i})\cap N_p(X_{p,k})|
$$
in the clean graph at $p$, including $j$ itself. The counts are **unsigned** even when the degrees in the words are signed. It is impossible that one of the three counts is at least three and another at least two.

## 2. Degree-three and degree-two records

**Degree three.** In model.py, through the formation of the gridways columns, use the signed crossing proof with the following change. Each ordered local record in forms now retains also the three-by-three matrix of the counts $c_p(i,k)$, by taking the actual clean neighbour sets of the axes in this order. Try the three endpoint records in one common page order. Before merging any results, reject a registration if some **same pair of pages** violates the two-page test at **two different endpoints**. The program tries both orders of the endpoints and one order of each page pair, the count being symmetric. Thus if even one ordering leading to a summary passes, that summary is kept.

All other tests here are unchanged. In particular the label includes the signed word, maximum overlap of its clean neighbourhood with a different nonadjacent axis (zero if below two), and number of such axes reaching overlap two or more. The restrictions for an overlap-three end and a second end with multiple witnesses are those of §2 of the signed crossing proof. Each endpoint uses all permutations; only the first endpoint's signed degrees must be in sorted order, retaining all ties. A registration must give an available physical $(W,V)$, and gives the old tickets for degree-three crossings, using an empty-word pair at a marked crossing. The grid registration uses all actual row and column sign patterns: transpose, exchange the entries in each crossing, and require the matching tickets with multiplicities, using each parallel's own signed perpendicular triple. This yields 8,394 degree-three alignment and 2,245 grid registration columns in addition to the 126,390 base columns.

**Degree two.** In d2 use all original surviving point graphs of the signed model. For each degree-two axis $j$ its two clean neighbours specify its two grids. Make one ticket consisting of $w_p(j)$ and the overlap size of these neighbours' actual clean neighbourhoods. A price column consumes one point of the original key and issues the entire multiset of its degree-two tickets. All such possibilities are tried before merging. In fact each of the 125 point keys gives just one ticket multiset.

For a physical degree-two line with endpoint words $V$, independently try each available count for each word. Reject just the triples of counts violating the two-page test. A meeting column consumes one specified line record and the three corresponding tickets, including repeats. Order between the two grids does not matter here: their two-axis overlap is symmetric, and the physical record already requires the signed words to fit the two triples. We impose no extra agreement with a separately chosen assignment of parallel partners. In a real graph the local tickets may always be matched to their actual lines, all of which satisfy the two-page condition.

The new 125 price and 555 meeting columns bring the system to 137,709 columns and 8,956 recorded rows (including statistic rows). All columns can be taken to have nonnegative **integer** multiplicities for a real graph.

## 3. Exact reduction at the threshold

Let $A,b$ be the extended matrix and right side, $f$ the coefficient vector of $e+3Z$ and $s=10^9$. Extend the old cost1.json vector by zero on new rows. The script checks the old sign restrictions (nonnegative on upper rows, signed on equalities, zero off these) and recomputes on all columns
$$
 v=A^\top y_0-sf\ge0,\qquad y_0^\top b=17704893636 .
$$
The first 4,434 indices are the original ones; the new rows do not enter this multiplication.

Suppose $f^\top w\ge16$ for actual counts $w$. Then
$$
            v^\top w\le17704893636-16s=1704893636 .
$$
Therefore a column costing **more** than 1,704,893,636 cannot be used even once. This step requires integrality. On the remaining columns delete nonzero entries' columns from every equality of right side zero whose remaining coefficients have only one nonzero sign: each such variable must vanish by nonnegativity. Repeat in simultaneous rounds. The counts are
$$
     137709\longrightarrow58354\longrightarrow54505
                         \longrightarrow53116\longrightarrow52422.
$$

On these final columns $J$ the 6,521 integer multipliers in dual.json have the same sign rules and give
$$
  \min_{j\in J}(A^\top y-sf)_j=987,\qquad
                         y^\top b=15974292807<16s .
$$
Consequently $16s\le sf^\top w\le y^\top Aw\le y^\top b<16s$, impossible. This proves the claim without fixing $Z$.

## 4. Control and replay

The file control.json has 165 positive rational entries of common denominator 20,362,200. Clearing denominators checks every original and added equation and all upper rows with $Z=3,e=6,g=6$ and twelve marked corners. This is only a control of the counting relaxation, not a realizable arrangement or evidence that equality is attainable. The verifier checks it against the full system, not as a hypothetical integer vector under the contradiction hypothesis.

Use Python 3.10+ with assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py uses NumPy, SciPy and SymPy for discovery and may overwrite the multipliers and the control. No floating-point decisions are used by the verifier.

