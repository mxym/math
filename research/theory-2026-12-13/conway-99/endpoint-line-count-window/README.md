# Six line-count cases and the exact-B window at 64 grids

**Author:** Zhang, Yongxian

Assume a strongly regular graph with parameters $(99,14,1,2)$ has exactly 64 induced $3\times3$ rook grids. For each physical triangle line let its degree count the grids containing it. Write $Z,P,n_4$ for the numbers of lines of degree zero, one and four, respectively; set $e=P-128$. Let $b$ count points whose clean graph is **exactly** type B of the [four types](https://github.com/mxym/math/commit/d0a358415672bccab52b1cc1d4a2c55c4c3b4665), not points selected by a degree sequence.

**Theorem.** The degree-four lines are pairwise disjoint, and
$$
       Z+e\le2,\qquad 11\le n_4\le16,\qquad 8\le b\le28.
$$
Here $Z,e$ are nonnegative integers. Moreover
$$
 5n_4+b\ge66,\qquad 4n_4\ge44+e,\qquad b\le2n_4.
$$
If $b=8$ or $b=28$, then $Z=e=0$ and $n_4=14$. In the case $b=28$ every degree-four line contains exactly two type B points. Its four perpendicular lines in the four incident grids at the third point are all private.

These are necessary conditions, not a proof of realizability or an exclusion of 64 grids. No symmetry is assumed.

## 1. Fixed inputs

Use the [unmarked endpoint theorem and reverse accounting](https://github.com/mxym/math/tree/a02d4f18dba49bab29027a51fec65f0bd58262db/research/theory-2026-12-13/conway-99/endpoint-no-marked-corners), archive conway99-reverse-v1.tar.gz (SHA256 d10ed87d7e455d4d3b4d4bef7836081f1c40a9b383101c4bda6e469020cf0d63), §§1–3 and the cited inputs there. The scripts pairs.py, target.py and reverse.py are verbatim inputs.

In particular, there are no marks, so each clean graph is triangle-free. At a point its seven axes are the seven lines through it; two axes are joined if they occur together in a grid, which is then unique. Their degrees in this graph equal the actual line degrees. The available degrees are $0,1,2,3,4$. All earlier point restrictions in the input model remain in force, including the exclusions of exact A, C and D. A grid has at least two private lines, hence $P\ge128$, as each private line belongs to just one grid. A shared line in a grid has at least one private perpendicular in that grid by the four-line obstruction in pairs.md §1 of the [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8). The temporary conclusions $Z=0$ and $P=128+g$ in the contradiction for **marked** grids are not assumed here.

With labels $0,\ldots,6$, exact B has edge set
$$
             02,03,04,12,13,14,05,56 .
$$
Relabellings are allowed; no extra edges are allowed. The original tag test in target.py uses the full edge set, with degree-preserving negative controls. At a B point the sole degree-four axis has four neighbours of degree two.

## 2. A small local system

The first calculation omits all path budgets. It retains only point columns, grid columns and matrices attached to actual shared lines. In each point column allowed by §1 the checker tests that at most one axis has degree four. This finite check is on a superset of the possible local graphs: the old enumeration sorts degrees nonincreasingly but tries every edge subset in each allowed size for that order, and any graph may be relabelled in that order. In particular two distinct degree-four lines cannot intersect.

The local system uses these equalities:

1. Count 99 points and 64 grids.
2. Match each unordered pair of positive endpoint degrees on a clean edge to the corresponding corner of a grid. Point columns supply these pairs; grid columns consume all nine corners with multiplicities.
3. For one physical shared line $j$ of degree $d$, consider its $d$ actual grids by its three actual points. Each entry of this $d$ by three matrix gives the degree class of the perpendicular line at that grid and point. The classes are private, degree two, and high (degree three or four). A point on $j$ has as clean neighbours of $j$ precisely its $d$ perpendiculars, and so supplies a column signature; each grid through $j$ supplies a row signature. A signature records $d$, the number of private entries and the number of high entries; the remaining entries have degree two. The matrix variables consume the three point signatures and supply the $d$ grid signatures. In particular the two lists are not chosen independently.

The matrix enumeration in pairs.py tries multisets of three possible point columns and all relative permutations of their entries up to ordering the first column; the resulting multiset of rows must be allowed. In local.py the original letters 1,2,5 denote private, two and high. Any other letter is marked and is not needed. Rows and columns absent from the unmarked point and grid sets are not needed either. Equal system columns with equal objective statistics can be merged by adding their counts. This gives 51 equalities on 464 count variables.

Let $D=3n_4$ count incidences of degree-four lines and points. Sum the grid contribution “number of private lines minus two” to count $e$. For equality system $Ax=t$, $x\ge0$, each supplied integer vector $y$ satisfies $a c-A^\top y\ge0$ columnwise for the indicated objective $c$. Thus $a c^\top x\ge y^\top t$. The exact margins and the integer counter-hypotheses are:

| Objective $c^\top x$ | $a$ | Minimum coefficient slack | $y^\top t$ | Counter-hypothesis | Its scaled upper limit |
|---|---:|---:|---:|---|---:|
| $D$ | 8 | 0 | 264 | $n_4\le10$ | 240 |
| $5D+3b$ | 4 | 0 | 792 | $5n_4+b\le65$ | 780 |
| $4D-3e$ | 2 | 0 | 264 | $4n_4-e\le43$ | 258 |
| $2D-3b$ | 12 | 0 | 0 | $2n_4-b\le-1$ | −36 |

There is also a direct check of the last bound: a degree-four line cannot have three B points, since each of its grids needs a private perpendicular, and none is available at a B point. Every B point belongs to exactly one such line.

## 3. Reverse budgets with no preassigned $Z$ or $P$

Return to the full common-source model of the fixed archive. There are 24,564 base and 6,048 pair columns. Use the 64-grid equality; set the marked-grid and marked-occurrence counts to zero. There is no satellite allowance in either split budget. To avoid a change of indices globalcheck.py starts from the no-satellite template, changes both mark counts to zero and **removes** the rows fixing zero-line and private-line counts before doing any test. The objective data for each column are $(3Z,e,3n_4,b)$, where the first and third count point-line incidences and the second counts excess private occurrences. Exact B tags are counted only on the original point columns.

The old all row and the two new reverse loads are upper bounds, not equality constraints. In particular the common-source equations still pair each grid on $j$ with all the other grids on that same physical line and tie their oriented totals to the slots by equation (3) of the fixed archive. No extra C paths or five-cycle counts are used.

All remaining certificates are integer contradictions. For $Ax=t$ on equality rows, $Ax\le t$ on the others, $x\ge0$, they check $A^\top y\ge0$, $y^\top t<0$ and $y_i\ge0$ on every upper-bound row. This directly contradicts $0\le y^\top Ax\le y^\top t$. The complete per-test minimum coefficients and right sides are in globalcheck.out and extra.out.

The first test adds only
$$
                     -3Z-3e\le -9.
$$
The minimum coefficient is 9980 and the combined right side is $-50272099090$. Thus $Z+e\le2$ by a **single** integrality step, not by rounding the variables separately.

For each of the following six possibilities fix $3Z$ and $e$ by equality. The next three contradictions in each case independently test $n_4\ge U+1$ by $-3n_4\le-3(U+1)$, $b\ge R+1$ by $-b\le-(R+1)$ and $b\le L-1$. The intermediate table is:

| $Z$ | $e$ | Upper $U$ on $n_4$ | Lower $L$ on $b$ | Upper $R$ on $b$ |
|---:|---:|---:|---:|---:|
| 0 | 0 | 16 | 8 | 29 |
| 0 | 1 | 15 | 10 | 25 |
| 0 | 2 | 13 | 13 | 18 |
| 1 | 0 | 16 | 9 | 24 |
| 1 | 1 | 14 | 10 | 21 |
| 2 | 0 | 12 | 11 | 13 |

## 4. The two endpoints of the B count

Only the first row can have $b\ge28$ or $b\le8$. In this row the four extra certificates exclude:

| $n_4$ test | $b$ test | Minimum coefficient | Right side |
|---|---|---:|---:|
| $n_4=15$ | $b\ge28$ | 9998 | −74991569982 |
| $n_4=16$ | $b\ge23$ | 9998 | −74991559983 |
| $n_4\le13$ | $b\le8$ | 9998 | −74991587467 |
| $n_4\ge15$ | $b\le8$ | 9982 | −74991572515 |

Thus $b\ge28$ forces $n_4\le14$; then $b\le2n_4$ forces $(n_4,b)=(14,28)$. The last two tests force $n_4=14$ for $b=8$. If $b=28$, every degree-four line must have two B points. In any one of its four grids the required private perpendicular can then occur only at the third point, which proves the final assertion.

## 5. Arithmetic controls and replay

The original archive is `conway99-window-v2.tar.gz` (SHA-256 `99ffa118e70055331fde1be28661d5ba425527afa98e6941af2ad3565292f78e`). All four scripts were independently rerun; their output matched the original exactly. See `independent-replay.log`.

There is also a short check of the disjointness conclusion. Two degree-four vertices of a triangle-free graph on seven vertices cannot be adjacent, since adjacent vertices would have disjoint four-element neighbor sets. If nonadjacent, they have at least three common neighbors; four would give the forbidden degree-four twins. Three common and one exclusive neighbor each force the exact A or D shape, depending on whether the exclusive neighbors are adjacent. All other extra edges would form triangles. Both shapes are prohibited at the endpoint.

All controls satisfy the full unmarked count system **without** any contradictory extra hypothesis. They are not graphs. The exact diagnostics below give a common denominator, the number of nonzero columns and the three residual numerators in order (old all, load3, load4); every other active residual is zero. All have $Z=e=0$ by their values, not by assumption.

| $(n_4,b)$ | Denominator | Nonzero columns | Residual numerators |
|---|---:|---:|---|
| $(11,11)$ | 1 | 28 | $(-276,-411,-3)$ |
| $(16,16)$ | 3 | 71 | $(-108,-162,0)$ |
| $(14,28)$ | 1 | 50 | $(-104,-156,0)$ |
| $(14,8)$ | 1 | 51 | $(-36,-54,0)$ |

These show in particular that just imposing integrality on these model columns does not itself exclude either B endpoint. The degree-four upper endpoint is only a fractional control here.

Use Python 3.10+ with assertions enabled. All four replay scripts use only the standard library.

~~~sh
set -eu
sha256sum -c SHA256SUMS
for f in local globalcheck extra controls; do
  python3 -B -S "$f.py" > "verify-$f.out"
  cmp "$f.out" "verify-$f.out"
done
~~~

The optional localfind.py, globalfind.py, extrafind.py and samples.py use NumPy and SciPy for discovery and can overwrite the stored JSON data. Use them only in a scratch copy. No floating-point calculation is part of the proof.

