# At most 63 induced three-by-three rook grids in a Conway graph

**Theorem.** If a strongly regular graph with parameters $(99,14,1,2)$ exists, it contains at most 63 induced copies of the $3\times3$ rook graph. A grid is counted once as a vertex set.

This improves the [64-grid bound](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8) by one. It does not decide existence or show that 63 is attainable. No nontrivial automorphism is assumed.

## 1. The two inequalities used

Suppose there are 64 grids. Use the following previous results, with their cited inputs:

* The [all-lines result](https://github.com/mxym/math/commit/3dcd8578f9c256818e21cba5f3a58b04b5000c10) and [128-private-line result](https://github.com/mxym/math/commit/d1b9fcc). A line is a triangle, and its degree counts the grids containing it. All degrees are 1 through 4. Distinct lines of degree four are disjoint. Every grid has one private (degree-one) line in each direction; its other four lines are shared. An outside point has a unique neighbour in a grid. Two different grids on a line meet precisely in that line.
* The [seven-grid obstruction](https://github.com/mxym/math/commit/914012f), the folded obstruction in the 128-private-line result, and the [reversal lemma](https://github.com/mxym/math/commit/92a692d). We use the latter's notation and its inequality (2).
* The [A1 capacity proof](https://github.com/mxym/math/commit/88c16b2), §§1–3. We refine **only** the degree-four, same-degree row. We do not use any restriction on the number of type B points or the number of degree-four lines.

Recall the path notation $G,i,E,j,P,K$. The starting grid $G$ shares $i$ with $E$, which shares $j$ with $P$, and $P$ contains the terminal line $K$. Successive grids and successive lines are distinct. We use degree-four terminals. The two turns are at $E,P$ respectively. An A1 path turns parallel then perpendicular, a B path perpendicular then parallel, and a C* path perpendicular twice with $x=i\cap j$ and $y=j\cap K$ distinct. For C+ retain C* when the other lines of $G,P$ at $x$ do not lie in a common grid. A conflict consists of two paths with the same $(G,K)$.

Write $T(K)$ for the old charges (meeting, first step and old terminal charges) at $K$, and put
$$
 S_4=\sum_{d_K=4}(64-T(K)),\qquad U_4=\sum_{d_K=4}U(K).
$$
Here $U(K)$ sums the positive forward differences of the retained counts on a core and its reverse, restricting to degree-two middle lines $j$ and starting lines $i$ of degree three or four. These differences force at least $U_4$ isolated paths. Write $D_{4,4}$ for the number of C+ paths with $d_i=d_K=4$ and $d_j=2$. Use $C^*,A_1,B$ alone for the total counts at all degree-four terminals, **not** restricting the degrees of the two preceding lines.

The two inequalities, in the units used in the code, are
$$
\begin{aligned}
 \mathrm{proj4}&=3(C^*-A_1-B+U_4-2S_4)\le0,\\
 \mathrm{private4}&=3(D_{4,4}-L'_4+3U_4-4S_4)\le0. \tag{1}
\end{aligned}
$$
For the second, $L'_4$ need only bound the number of paths counted by $D_{4,4}$ with an A1 conflict. Indeed among the $S_4$ pairs free of old charges, write $Z$ for those with just one C*; then $Z\ge U_4$. At free pairs there are at most $2S_4-Z$ paths. B conflicts reverse injectively into individual C+ paths at free pairs with two C* paths, allowing at most $2(S_4-Z)$ more. The only remaining possibility is an A1 conflict. This is exactly the same-degree count in the A1 capacity proof.

## 2. The position that cannot be matched

Consider a C+ path counted by $D_{4,4}$ with its A1 conflict. The reversal lemma gives the two pairs
$$
\begin{array}{ccc}
 G,i,E,j,P,K&\longleftrightarrow&Q,K,P,j,E,i,\\
 G,u,R,v,Q,K&\longleftrightarrow&Q,v,R,u,G,i .
\end{array}
$$
Thus $u,v$ are parallel shared lines in $R$, $G$ is another grid on $u$, and $Q$ is another grid on $v$. The lines $i$ in $G$ and $K$ in $Q$ are perpendicular to $u,v$ respectively. Put
$$
       t=u\cap i,\qquad z=v\cap K .
$$
By the no-alignment conclusion in the reversal proof, $z\ne y$. In fact the hinges in $P,Q$ are consecutive along $K$. Since $z\in K\subset P$ and $E\cap P=j$, it follows that $z\notin E$. Now $z$ already sees $y\in E$ along $K$. It cannot also see $t\in i\subset E$, since $y\notin i$ and the projection into $E$ is unique. **Hence $t,z$ lie in different columns of $R$**, calling $u,v$ rows.

For each unordered pair $u,v$ in $R$ and fixed alternatives $G,Q$ there is a partial matching of individual perpendicular degree-four lines $i,K$. A given $K$ determines the old arm at $G$, which admits at most one C* conflict. In reverse, a given $i$ similarly admits at most one. The reversal is involutive and keeps these C+ paths. A match contributes two ordered paths. For the general case we use the previous allowance $2\min(\alpha_4,\beta_4)$ where $\alpha_4,\beta_4$ count degree-four perpendiculars in $G,Q$. No assumption ruling out two matches is needed.

### Special pairs

Change the allowance only if

1. $d_u=d_v=2$; and
2. the perpendicular triple $X$ of $R$ contains a four.

The first condition makes $G,Q$ **unique**. In the second, neither $t$ nor $z$ can lie on a degree-four column of $R$: through $t$ there is already the degree-four line $i$, different from that column since $G\cap R=u$, and similarly for $K$ at $z$. Distinct degree-four lines are disjoint. Among the three columns exactly one is private, and at least one of the remaining two is degree four. As $t,z$ have different columns, at least one is on the private column. This covers both one and two degree-four columns; in the latter case there is no match at all.

For an incidence $(u,R)$ of such a pair allow **two** ordered paths if the perpendicular in $G$ at the point of $u$ on the private column of $R$ has degree four, and zero otherwise. Give the same allowance at $(v,R)$ with $Q$. Each match consumes at least one such endpoint; by partial matching no two use the same endpoint. Both endpoint allowances may be available without either being used. We retain their sum as an upper bound.

There is no hidden factor for the opposite line or the other grid. The partner $v$ of $u$ is the unique other shared parallel in $R$. Both alternatives are unique by condition 1. The perpendicular at the private-column point in $G$ is one actual line. Thus this endpoint incidence for $(u,R)$ can pay for at most one match including its two orientations, even when the grid has a second pair of shared parallels in the other direction. For the same physical $u$ its *other* incidence $(u,G)$ concerns a different nonhinge grid. A directed conflict determines its nonhinge grid and pair of shared parallels uniquely; the reverse uses the **same** nonhinge grid. Thus the two incidences on a physical line are correctly counted separately. We never add the old allowance to the new one on a special pair.

## 3. One exact certificate without splitting into parameter ranges

Use the unchanged model and 975 columns of the A1 capacity proof. To construct $L'_4$:

* On every nonspecial matching column retain the old $L_4$ contribution. Each such column pairs the two actual partner descriptions, summing the old allowance over the choices $G,Q$.
* Remove the entire $L_4$ contribution on a special matching column, identifiable by its key $(d_u,d_v,X)$. This cancels the old coefficient on that column in same4.
* On each degree-two physical line record with perpendicular rows $W_0,W_1$, partner lists $S_0,S_1$ and multiset of point pairs $V$, fix the first row in sorted order. Try every permutation of the second row giving $V$. For each row $X$ with partner degree two and a four in $X$, score two exactly when the opposite row has a four at the unique position of the one in $X$. Use the maximum **sum over the two rows** over these permutations. The actual ordering is included, up to renaming points. Maximizing separately per physical line can only increase the allowance.

The resulting row private4 subtracts three times these line scores after the cancellations above. All other terms agree with same4. An upper bound on $L'_4$ in this implementation is harmless because the coefficient is negative.

The original 329 equalities, **only** proj4 and private4 with respective multipliers 26 and 25, and nonnegative counts suffice. The signed integer multipliers in identity.json give column sums ranging from 0 through 9888 on all 975 columns, with combined right side $-456$. If $w$ were the nonnegative counts from a graph, the exact check therefore gives
$$
                     0\le y^\top A w\le y^\top r=-456.
$$
This excludes 64 grids. Together with the prior upper bound it proves the theorem.

As a control, restoring the old matching allowances with the same multipliers gives 15 negative columns, minimum $-300$. The four old integer controls (not graphs) satisfy every original equality and all ten old upper bounds. Each violates the new row:

| Degree-four lines | Type B points | proj4 | same4 | private4 |
|---:|---:|---:|---:|---:|
| 11 | 17 | 0 | −6 | 36 |
| 11 | 21 | −3 | 0 | 48 |
| 12 | 15 | −3 | 0 | 132 |
| 12 | 22 | −3 | −3 | 69 |

## 4. Replay

Use Python 3.10+ with assertions. The earlier model sources are included verbatim. This checks the new reduction, not the separate geometric computations in the cited proofs.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S private.py > audit.out
cmp private.out audit.out
~~~

The optional discover.py uses SciPy to find multipliers and overwrites identity.json; run it only in a scratch copy. No numerical solver, rounding or solver status is used for the certificate.
