# At least 91 shared lines at the 63-grid bound

Let $\Gamma$ count induced three-by-three rook grids in a strongly regular graph with parameters $(99,14,1,2)$. A **line** is a triangle. Its degree counts the grids containing it. Write $n_d$ for the number of lines of degree $d$. Call a degree-one line private, a line of degree at least two shared, and a line of degree at least three high.

**Theorem.** At $\Gamma=63$, put $Z=n_0$ and $e=n_1-126$. Then
$$
                      e+Z\le14.
$$
Equivalently, at most 140 of the 231 lines are unused or private, so at least **91** are shared. In particular the number of marked grids plus $Z$ is at most 14. If 14 grids are marked then $Z=0$, these 14 have exactly three private lines each and the other 49 have exactly two, by equality in the excess count below. The result does not rule out 63 grids or decide existence.

## 1. Scope of the inputs

Work throughout with $\Gamma=63$. Use the following results in this repository:

* The [two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), pairs.md §§1–6 including its cited inputs, for the local clean graphs, grid restrictions and A/B overlap lemmas. The parameter in its two-family count is now 63.
* The [six-line note](https://github.com/mxym/math/commit/5f09ada), §1, for the general restrictions used here, including the local exclusions of exact A, C and D and of marks on a grid with only two private lines. Use the [no degree six result at 63](https://github.com/mxym/math/commit/1390bde) as well. Hence the degrees available are $0,1,2,3,4$.

At a point $x$ join two of its seven incident lines if they lie in a common grid. These clean edges each determine a unique grid. The number $g_x$ of such edges counts grids on $x$, and the degrees of the seven axes are the actual line degrees. Let $\tau_x$ count triangles in this clean graph. A **mark** is a grid-point occurrence where the corresponding clean edge belongs to at least one triangle, regardless of the number of witnesses. Let $m$ count marks, and $g$ count grids with at least one mark. On each grid there are at most two marks, and two marks lie on a common line. Every grid has at least two private lines and a marked one at least three. Therefore $0\le g\le e$, by summing the excess over two.

We allow both marked corners and intersecting degree-four lines. We do not use the 64-grid restrictions on the absence of marks or unused lines, private-line counts, the disjointness of degree-four lines, or counts of points of a prescribed exact type. Only the original A/B paths are counted.

## 2. Reverse counts before paying for repetitions

For each shared line $j$ and grid $E$ on it write
$$
 r(E,j)=\sum_{i\parallel j,\ i\ne j}(d_i-1),\qquad
 b(E,j)=\sum_{i\perp j,\ \text{unmarked corner}}(d_i-1).
$$
Both sums are over lines in $E$. For a high terminal line $K$ count charges with starting grid $G$:

1. $G$ meets $K$.
2. $G,i,P,K$ with $G\ne P$ sharing $i$, and $K$ a different parallel of $i$ in $P$.
3. $G,i,E,j,P,K$ with consecutive grids distinct, and successive lines distinct, with $i$ on $G,E$, $j$ on $E,P$, and $K$ on $P$. In family A, $i,j$ are parallel in $E$. In family B they meet at an unmarked corner in $E$ and $j,K$ are parallel in $P$.

The total, with repetitions, is
$$
 T(K)=\sum_{x\in K}g_x-2d_K+
 \sum_{P\supset K}\left[
 r(P,K)+\sum_{\substack{j\subset P,\ j\ne K\\d_j\ge2}}
 \sum_{E\supset j,\ E\ne P}\big(r(E,j)+[j\parallel K]b(E,j)\big)
 \right].                                                     \tag{1}
$$
Indeed a grid meeting $K$ twice contains $K$, so its triple count needs correction by two. For a first step, each other parallel has $d_i-1$ choices of start grid. The last sum works backwards from $K,P,j,E$ and counts exactly the starts of the two families. The indicator concerns the turn in $P$, while the unmarked requirement is in $E$.

## 3. Pricing by the target triangle

The only repetitions left by pairs.md §§2–4 are A against A with different starting lines and a common last grid $P$, allowing a shorter first step as one of the two charges. For the shorter charge its terminal is itself one of the exits in $P$. The parallel rectangle case cannot have a high terminal. In the remaining case the two first grids $E,E'$ share a line $D=xy$ with distinct points $x,y$. The three grids $G,E,E'$ witness a clean triangle at $x$ and $P,E,E'$ witness one at $y$. Call $E,E'$ the centres, $P$ the target satellite, and the triangle at $y$ the target triangle. In particular both centres have two marks, necessarily along $D$.

**Uniqueness at the target.** Fix the triangle at $y$. Choosing which of its three grids is the satellite fixes both centres, their common axis $D$, and the only possible second point $x$ on it by the two-mark bound. The other two lines in $E,E'$ through $x$ determine $G$ uniquely. No second choice of the satellite can work: a grid common to the two centre pairs would need second marks on both of its different lines through $y$. For a fixed choice each terminal line of $P$ costs at most one repetition from this pair of arms. In fact the two exits are fixed; if the terminal equals an exit, that arm stops at the first step instead of also being a terminal path. This uniqueness argument is at the **target**, even if reversing the roles of $G,P$ would find no high terminal in $G$.

It suffices to allow one loss for each pair of repeated charges. This upper bounds the surplus even if a starting grid has more than two charges at a terminal. The bounds for the two terminal degrees are imposed together:

* If $\tau_y=1$, that point has exactly three different marked corners. Its sole triangle can be unused or assigned one of the possible central axes $D$. In the latter case consume its two centre corners, each on a grid having two marks **along that axis**, and its one satellite corner. Give an allowance of one for **each** actual degree-$h$ line of the satellite grid in the $h$ budget, for $h=3,4$. This never requires the high line to go through $y$.
* If $\tau_y>1$, different target triangles can use the same corner. Do **not** require distinct corner assignments at such a point. Instead allow up to $3\tau_y$ losses in total across both degrees: each target triangle costs at most three since the satellite is marked and has at most three shared lines. No corner of this point is needed for the first rule.

No grid is claimed to have one role globally. Two different marked points on one grid supply two different occurrences. Each actual charge collision has a target triangle, and the two rules together allow all its losses without using a corner twice at a one-triangle point.

## 4. Construction of integer records

The included target.py and pairs.py are unchanged; only the record lists, initial restrictions and shape tags are used, **not** an old endpoint model call. The script priced.py constructs new rows. Counts of actual objects are nonnegative integers. Equal descriptions can be merged by adding their counts.

**Points and grids.** Require 99 point and 63 grid records. Use the earlier point lists without the forbidden row KF, exact A/C/D or degree six; use the grid lists without degree six or marked two-private grids (tag M). Match clean edges to grid corners by unordered degree pair and mark bit, with multiplicity. The statistic named Z3 is $3Z$, the number of unused axes at points. The grid statistic e counts private lines minus two. The statistic m counts each marked corner once.

For a shared line of degree $d$ record a signed $d$-by-three matrix. Its rows are its actual grids, its columns are its points. Each entry is the degree of the perpendicular there, negated exactly when that corner is marked. At a point the axis supplies its sorted column of signed neighbour degrees, matched with $d$. At a grid the line supplies its sorted row $X$ together with $d$ and the list $H$ of degrees of its **other shared parallels**, which may be empty or contain two entries. Unsupported corners or entries can be dropped because every grid has to match the point data.

**Physical lines.** For each $d=2,3,4$, try all multisets $V$ of three available sorted columns. Sort the first column by reordering the incident grids, and try all permutations of the other columns. Keep every resulting multiset $W$ of sorted rows from the allowed grid rows. Each line record consumes its three point columns and produces $(d,W)$. Each assignment record consumes $(d,W)$ and the appropriate grid records $(d,X_i,H_i)$ for all its rows $i$. Try all partner lists $H_i$ permitted for each $X_i$, sorting the choices only among equal rows. That sorting loses no case since the columns have already been counted and the following costs use the row data only. In particular the matrix and its parallel partners concern the **same physical line**.

For $h=3,4$ let load$h$ start as three times $\sum_{d_K=h}(T(K)-63)$. Its coefficients are:

1. At a point add $3g_x-2h-63$ per degree-$h$ axis, distributing the constant and the correction in (1) across the three points.
2. At each grid row on a line of degree $h$ add $3r_i$, where $r_i=\sum H_i-|H_i|$.
3. On **every** shared line let $b_i=\sum_{s\in X_i}\max(0,s-1)$, $R=\sum_i r_i$, $B=\sum_i b_i$. For row $i$ considered as the last grid $P$, add
$$
 3\left((R-r_i)(m_h(X_i)+m_{-h}(X_i)+m_h(H_i))
                +(B-b_i)m_h(H_i)\right),
$$
where $m_a$ is multiplicity of entry $a$. This is the sum over all other rows considered as $E$ in (1). A counts every high perpendicular, marked or not, and high parallels; B counts only high parallels, with the restriction at its own earlier turn. Equal rows still describe different grids.

**Payments.** At a point with one triangle, the three axes with some negative neighbour entry are exactly its three triangle axes. Supply their degree triple. A free record discards it, or a choice record selects the centre-axis degree $d$, leaving the other two degrees $a,b$. Demand two centre tokens $(d,a),(d,b)$ and one satellite token with unordered pair $a,b$. Equal demands count twice. Degrees are sufficient for these matches as a relaxation, not as a converse realization claim.

Each marked corner supplies one seat. A double-mark grid records the degree of its common marked line first and the transverse degree second at each seat. A single-mark grid uses the unordered pair. Each seat may be unused or supply its satellite token, subtracting three times the actual counts of degree-three and degree-four lines on **that grid** from the respective loads. Only a double-mark seat may instead supply its ordered centre token. Thus for one-triangle target points, the satellite and centre options compete for the same seats. The use of pooled matching equations allows more formal choices than an actual graph, which is safe. All unused multi-triangle seats may be discarded.

Finally the two paid variables subtract three per loss from the corresponding loads for multi-triangle targets. The third upper bound is their sum minus $3\sum_{x:\tau_x>1}\tau_x$. The resulting load3, load4 and paid have upper bound zero. The other enforced rows are equalities. The statistics $g,e,3Z,m,\sum_x\tau_x,n_2,n_3,n_4$ are not fixed.

## 5. Exact reduction and last three certificates

There are 4,392 equalities, three upper bounds and eight statistics, on 126,390 columns. Write $w$ for the record counts, $A,r$ for the coefficient matrix and right side, and $q^\top w=3e+3Z$. Put $s=10^9$. The multipliers $y$ in the first certificate are signed on equalities, nonnegative on upper bounds (4264241, 25083590, 75250869 respectively), zero on unused statistics. The verifier checks
$$
    \min_j \delta_j=0,\qquad \delta_j=(A^\top y)_j-sq_j,\qquad
    y^\top r=45179720676<48s .
$$
Thus $3(e+Z)<48$ and $e+Z\le15$ by integrality.

Suppose $e+Z=15$. Then $\sum_j\delta_j w_j\le45179720676-45s=179720676$. For **every** record class a column with $\delta_j>179720676$ has count zero since the counts are nonnegative integers. Equality at the threshold is not a rejection. Next, on a zero-right-side equality whose remaining nonzero coefficients have only one sign, remove every column having a nonzero coefficient there. Iterate in simultaneous rounds until unchanged. The column counts are
$$
 126390\ \longrightarrow\ 7024\ \longrightarrow\ 686\ \longrightarrow\
 401\ \longrightarrow\ 301\ \longrightarrow\ 251\ \longrightarrow\ 245.
$$

| Record class | Initial | After strict slack test | Final |
|---|---:|---:|---:|
| Point | 125 | 18 | 15 |
| Grid | 103 | 49 | 19 |
| Line | 8650 | 3014 | 67 |
| Assignment | 117375 | 3827 | 112 |
| Free | 7 | 7 | 2 |
| Choice | 13 | 13 | 3 |
| Unused | 44 | 35 | 11 |
| Centre | 27 | 24 | 6 |
| Satellite (terminal) | 44 | 35 | 8 |
| Paid | 2 | 2 | 2 |

Retain all required rows on the remaining columns, with the additional equality $q^\top w=45$. Each check below uses signed multipliers on the equalities, the listed nonnegative multipliers on the three upper bounds and a signed extra multiplier on that equality. For the objective $f^\top w$ shown, the minimum includes subtraction of $s f$ on the left. All right sides include the extra multiplier times 45.

| Objective | load3 | load4 | paid | Extra | Minimum | Right side |
|---|---:|---:|---:|---:|---:|---:|
| $3Z$ | 7931435 | 54991457 | 164975372 | −2247392934 | 979 | 673472970 |
| $-m$ | 0 | 109947497 | 329843492 | −3806278314 | 966 | −24832085643 |
| $m$ | 31647195 | 94941584 | 284825752 | −4418456161 | 945 | 26951617440 |

Hence $3Z<1$, so $Z=0$, and $24<m<27$. But every available point record without a zero-degree axis has at most one clean triangle, and precisely three marked edges per triangle. The script checks this directly on **all** such point records before either reduction. With $Z=0$ this applies at every point. The corner matching equations give $m=3\sum_x\tau_x$, impossible in that open interval. This proves $e+Z\le14$.

## 6. Control and replay

The supplied nonnegative rational control on 75 columns, with denominator 58119, satisfies every original equality and all three upper bounds at equality. It gives $q^\top w=2625798/58119>45$; thus the first linear relaxation alone does not prove the conclusion and the integer reduction cannot be applied to that control. It has nonzero marked-grid count, and is not a graph.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

Use Python 3.10+ with assertions enabled. No optimizer is needed for verification. The optional discovery scripts use SciPy and SymPy; run discover.py then finish.py only in a scratch copy, as they overwrite the stored multipliers. Numerical discovery never certifies a rejection.
