# An additional matching inequality for the single exceptional grid

Suppose an SRG$(99,14,1,2)$ has exactly 64 induced $3\times3$ rook grids. The degree of a physical triangle line is the number of these grids containing it. Write $n_d$ for the number of lines of degree $d$ and $b$ for the number of points of exact type B: the clean graph on their seven incident lines has precisely the edges $02,03,04,12,13,14,05,56$ up to relabelling. Two such axes are joined when they lie together in a grid, necessarily unique.

**Theorem.** If $n_1=129$, the unique grid with three private (degree-one) lines satisfies the following alternatives, up to interchanging its directions:

| Private lines in the two directions | Additional restriction | Exact B |
|---|---|---:|
| $(2,1)$ | | $12\le b\le20$ |
| $(3,0)$ | The three other lines all have degree three | $12\le b\le17$ |

In both cases $13\le n_4\le14$. Combining with the earlier $n_1=128$ case gives the unrestricted 64-grid window
$$
                    9\le b\le22,\qquad 11\le n_4\le15.
$$
Only the $n_1=129$ case is tightened here. This is not an exclusion of 64 grids or a proof of existence.

## 1. Fixed inputs

Use the [all-lines theorem and physical counts](https://github.com/mxym/math/commit/3dcd8578f9c256818e21cba5f3a58b04b5000c10), in particular its §§1–3 and its two systems $(Z,e;p)=(0,1;2),(0,1;3)$. Its verify.py is unchanged. The earlier theorem gives $n_0=0$, $n_1=128$ or 129, and the prior intervals in the statement. From now on assume 129. Every grid other than the exceptional one has one private line per direction. The clean graphs have the true line degrees, are triangle-free, have no $3,3$ edge here, and have at most one axis of degree four.

For a shared (degree at least two) line $j$ in a grid $P$ let $S_P$ be the list of degrees of its other shared parallel lines and $X_P$ the three perpendicular degrees, using the actual occurrences at $j$. Put
$$
            r(P,j)=\sum_{h\in S_P}(h-1),\qquad
            t(P,j)=\sum_{h\in X_P}(h-1).
$$
The empty list has sum zero. We use the per-line reverse inequality (2) of that reference, not just its sum. For a degree-four line $K$, writing $g_x$ for the number of grids at $x$, this says
$$
 \sum_{x\in K}g_x-8+
 \sum_{P\supset K}\left[r(P,K)+
 \sum_{\substack{j\in P,\ j\ne K\\d_j\ge2}}\sum_{E\supset j,\ E\ne P}
 (r(E,j)+[j\parallel K]t(E,j))\right]\le64 .                  \tag{1}
$$

## 2. Matching the shortfalls

Consider only physical lines $K$ of degree four satisfying **both** conditions:

* At its three points the sorted lists of degrees of the clean neighbours of $K$ are $1111,2222,2222$ in some order.
* In all four of its grids the parallel degrees are $134$ with $K$ the four, and the perpendicular degrees are $122$.

Let $D$ count these lines. At the $1111$ point the other two axes have to be joined, because the four leaves and centre are saturated and no axis is isolated. Thus $g_x=5$. At either $2222$ point the four neighbours cannot be joined to one another; their further four edges go to the remaining two axes. The latter cannot themselves be joined: since they have degrees at most three, this would give a $3,3$ edge. Thus $g_x=8$. Exactly $5+8+8-8=13$ grids meet $K$, since its four grids are counted three times each before the subtraction. A grid containing two points of a line contains the entire line by the unique triangle property.

Count these two classes of **actual** occurrences, without restricting their recipient to the $D$ class.

* $L$: a degree-three $j$, a grid $P$ on it, and a degree-four partner $K$ parallel to $j$ in $P$, for which
$$
             \sum_{E\supset j,\ E\ne P}(r(E,j)+t(E,j))\le8 .
$$
Count one per such partner. The sum uses the two other grids on this same $j$.
* $U$: a shared $j$, a grid $P$ on it, and a degree-four $K$ perpendicular to $j$ in $P$, for which some other grid $E$ on $j$ has $S_E$ empty. For this $j$ the cause of the discount can only be the unique exceptional grid, and only for $p=2$: the other two lines in its direction are private. For $p=3$ the three shared lines of the exceptional grid are parallel, so each has two partners and $U=0$. Count one per actual perpendicular four for the specified $(j,P)$, not just one per exceptional grid or per $j$.

Every $K$ in the $D$ class must receive at least one occurrence in $L$ or $U$. Otherwise each of its four brackets in (1) gives:

* $2$ for the degree-three parallel partner;
* at least $9$ through that partner, by absence of the first discount;
* at least $2$ through the two shared perpendiculars of degree two, each having another grid with nonempty partner list.

But $13+4(2+9+2)=65>64$. Each discount occurrence specifies its own recipient $K$. Even if one exceptional grid serves several different recipients, these are different counted occurrences. It follows that
$$
                              D-L-U\le0 .                      \tag{2}
$$
This is necessary even when some recipients have many discounts or are outside the $D$ class. There is no payment for a low cost on a different physical line.

## 3. Six exact contradictions

Add just the row (2) to the corresponding pinned count system. The line record contains all three point lists and all $(S_P,X_P)$ pairs, so each coefficient of (2) is fixed by that one record. In particular the first discount uses each occurrence of a four in $S_P$ and the second uses each four in $X_P$; the zero-cost test uses only rows **other** than $P$. The extra statistic $M$ counts grids of type $111\times333$. The two original upper-bound rows load3 and load4 keep their earlier scaling.

In this table a dash under $n_4$ means there is **no** fixed $n_4$ constraint. Each test uses its own counter-hypothesis and original counts, without using the outcomes of the other tests. The signed coefficient is positive for the added upper bound or negative for the added lower bound. The coefficient of a fixed $n_4$ equality can have either sign. Unused statistics have zero multiplier.

| $p$ | $n_4$ | Test | Signed coefficient | $n_4$ coefficient | load3 | load4 | (2) | Minimum column sum | Right side |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | — | $b\ge21$ | −36 | 0 | 0 | 6 | 18 | 0 | −18 |
| 3 | — | $b\ge19$ | −132 | 0 | 0 | 26 | 102 | 0 | −96 |
| 3 | 13 | $M\le0$ | 102 | −66 | 0 | 6 | 0 | 0 | −6 |
| 3 | 13 | $b\ge18$ | −18 | 30 | 0 | 4 | 18 | 0 | −6 |
| 3 | 14 | $M\le0$ | 102 | −66 | 0 | 6 | 0 | 0 | −72 |
| 3 | 14 | $b\ge18$ | −12 | −24 | 0 | 2 | 6 | 0 | −12 |

All six integer multiplications give $0\le y^\top Ax\le y^\top t<0$ for nonnegative counts $x$. The first two tests give $b\le20,18$ respectively without splitting. For $p=3$ the already established $n_4\in\{13,14\}$ gives the two remaining cases. The two $M$ tests happen to use identical coefficient vectors at different right sides, and need only the old rows. Since there is exactly one exceptional grid, $M\ge1$ forces that grid to be $111\times333$. The two distinct $b\ge18$ tests yield $b\le17$, **without** requiring $M=1$ as input.

## 4. Controls

The two earlier and two new controls are integral solutions of the original model. They are not graphs. The last column gives the signed residual of (2); only the old controls violate the added row. All four have $n_4=13$.

| Control | $p$ | Nonzero columns | $b$ | $M$ | load3 | load4 | $D-L-U$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| old | 2 | 31 | 22 | 0 | −159 | 0 | 9 |
| new | 2 | 33 | 19 | 0 | −147 | 0 | 0 |
| old | 3 | 24 | 23 | 1 | −84 | 0 | 10 |
| new | 3 | 35 | 17 | 1 | −114 | 0 | 0 |

The earlier 24-column vector also has a [separate switching obstruction](https://github.com/mxym/math/commit/b052263b7f33b83db87bca80964a305f476d2c11), not used here.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S prices.py > audit.out
cmp prices.out audit.out
python3 -B -S controls.py > audit-control.out
cmp controls.out audit-control.out
~~~

The old control.py and fractional.json are included so that the same vectors can be read unchanged. The originally printed matrix dimensions in the output precede the addition of the row (2) and the statistic $M$. The optional discover.py uses NumPy and SciPy and may overwrite prices.json. The checks use only integer arithmetic.

