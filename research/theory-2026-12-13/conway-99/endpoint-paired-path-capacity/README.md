# Reversing two-turn paths: a partial matching of actual grids

Suppose a $(99,14,1,2)$ strongly regular graph has precisely 64 induced $3\times3$ rook grids. A triangle line has degree $d$ equal to the number of grids containing it. Let $n_4$ be the number of degree-four lines, and $b$ the number of points of exact type B: on the seven incident lines the clean graph (join two when a grid contains both) has precisely the edges $02,03,04,12,13,14,05,56$ up to relabelling.

**Theorem.** Necessarily
$$
                       11\le b\le22,\qquad 11\le n_4\le14.
$$
The new bounds are $b\ge11$ and $n_4\le14$. They do not exclude 64 grids or settle existence. The matching argument in §§1–2 does not require an assumed value of $b$.

## 1. Two orientations of one core

Use the [all-lines model](https://github.com/mxym/math/commit/3dcd8578f9c256818e21cba5f3a58b04b5000c10), [seven-grid obstruction](https://github.com/mxym/math/commit/914012f), and [folded obstruction](https://github.com/mxym/math/commit/d1b9fcc), including their cited overlap lemmas. There are exactly 128 private (degree-one) lines, one in each direction of each grid, and no zero-degree lines. We also use the [seven-type window](https://github.com/mxym/math/commit/fd9e17d7e5c09fb826129af55ebefabc6bc65ecc) for the previous $b\le22$ and $n_4\ge11$ only. The name of the path family B is unrelated to the point type B.

A terminal path $G,i,E,j,P,K$ has distinct successive grids with seam lines $i,j$ respectively, $K$ a high (degree at least three) terminal in $P$, and different successive lines. In $E,P$ the turns are parallel then parallel (A0), parallel then perpendicular (A1), perpendicular then parallel (B), or perpendicular twice at distinct points (C*). The old charges of $K$ at $G$ comprise A0, A1 and B, a meeting, or a parallel first step; they have no repetitions. At each $(G,K)$ the old charges and C* paths together number at most two: two C* paths cannot coexist with any old charge by the folded and seven-grid results. In particular any C* path has at most one conflict, meaning another terminal with that start grid and terminal line. It cannot repeat a meeting or first step.

Fix the **ordered core** $(i,E,j,P,K)$ of C*, requiring **both** $i$ and $K$ high. Let $x=i\cap j$ and $y=j\cap K$ be distinct. Write $j'$ for the other line in $P$ through $x$, and $k$ for the other line in $E$ through $y$. In the clean graphs at $x,y$ respectively put
$$
 c_x=|N(i)\cap N(j')|,\qquad c_y=|N(K)\cap N(k)|.
$$
Keep a starting grid $G$ on $i$ if its other line through $x$ is not a neighbour of $j'$; this is C+ of the seven-grid proof. In particular $E$ is not kept since $j$ is a common neighbour. Intersecting axes determine at most one grid and each neighbour arises from a grid. Thus there are $a=d_i-c_x$ retained choices. For the opposite core $(K,P,j,E,i)$ there are $b'=d_K-c_y$ retained choices $Q$ on $K$ by the corresponding test at $y$.

**Matching lemma.** The choices having a conflict on one side correspond bijectively to the choices having a conflict on the other, giving a partial matching of the two sets.

Indeed, if the retained path has a conflict, write the two arms and their proposed reversals explicitly:
$$
\begin{array}{ll}
  G,i,E,j,P,K &\longrightarrow Q,K,P,j,E,i,\\
  G,i',R,a',Q,K &\longrightarrow Q,a',R,i',G,i .
\end{array}
$$
The first path was retained, so the conflicting arm has a different last grid, and both starts are different. By the overlap lemmas the five grids $G,E,P,Q,R$ and the five seams $i,j,K,a',i'$ are distinct within each list. There are at least four hinges, with consecutive hinge points never aligned. In particular $E,P$ are hinges. The possible hinge bits at $(G,Q,R)$ give:

| $(G,Q,R)$ | Forward second arm (turns $R,Q$) | Reverse second arm (turns $R,G$) |
|---|---|---|
| 011 | C* | B |
| 101 | B | C* |
| 110 | A1 | A1 |
| 111 | C* | C* |

The no-alignment condition justifies the distinct turns in every C* entry. The reverse first arm is C* and ends at the high $i$. To check **retention**, let $\ell$ be the other line at $y$ in $Q$. If $k,\ell$ are clean neighbours, the grid $S$ they determine gives another path
$$
                         Q,\ell,S,k,E,i.
$$
It is B: $k$ and $\ell$ meet, and $k$ is parallel to $i$ in $E$ since $y\ne x$. Here $E\cap Q=\{y\}$ by absence of a chord at $P$, so $k,\ell$ are distinct, $k$ is not in $Q$, $\ell$ is not in $E$, and $S$ differs from both. Its last grid is $E$, not $G$. If the reverse second arm is old, this gives two different old charges; if C*, it gives two C* paths and a B repeating the last grid of one, exactly the excluded fold. Both are impossible. Hence the reverse first arm really is C+.

The reverse retained path has a unique conflict too. The same construction reverses the displayed pair back to itself, proving the matching lemma.

## 2. Two different capacity rows

There are at least $(a-b')_+$ isolated choices on the forward side and at least $(b'-a)_+$ on the reverse, where isolated means having no conflict at all. The former consume starts at terminal $K$, the latter starts at terminal $i$. We never charge both differences to the same end. In summing we use ordered cores and charge only the forward difference each time, recovering the other direction from the reversed core.

For each fixed high $K$, let $U(K)$ sum the positive forward differences over any selected set of distinct ordered cores ending at $K$. For the calculation below take just $d_j=2$. Every real isolated choice occupies its own $(G,K)$: another choice from the same or a different core at that pair would be a distinct path since a path determines the core, contrary to isolation. No such pair has an old charge. The individual lower bounds therefore sum without a repeated charge. In particular, writing $T(K)$ for the old count at $K$, we get
$$
             U(K)\le64-T(K).                                    \tag{1}
$$
There is also a simultaneous refinement of the folded inequality:
$$
 C^*(K)+U(K)\le A_1(K)+B(K)+2(64-T(K)).                        \tag{2}
$$
At any old A1 or B charge there is at most one C*, and none at the other old charges. Of the $64-T(K)$ free pairs, at least $U(K)$ have just one C* instead of the allowed maximum two. No conflict is counted as an isolation. Equations (1) and (2) are separate necessary inequalities, not additive sources of new slots.

## 3. Integer model

Start from the unchanged verify.model(0,0,0) of the all-lines proof. It gives 48 coordinates and 313 columns: 32 point records, seven grids, and 168, 36 and 70 physical line records for degrees two, three and four. At a point the original record stores the exact B bit and number of edges, plus every shared axis by its degree and the sorted degrees of its clean neighbours. The line record for $j$ consists of the sorted perpendicular triples $W_l$, lists $S_l$ of other shared parallels, and the multiset $V$ of its three column lists (degrees of the perpendiculars at the same point across the grids). Its old matches and budgets are unchanged.

For $h=3,4$ the original load$h$ is $3\sum_{d_K=h}(T(K)-64)$. Append single$h$, the sum of (1) moved to the left and multiplied by three; start it at load$h$. Append proj$h$, the corresponding row for (2), starting it at twice load$h$ plus $3\sum_{d_K=h}(C^*(K)-A_1(K)-B(K))$. As in §3 of the folded proof, the latter difference before the factor three is the sum over shared lines $j$ of
$$
 \sum_{u\ne l}\big((t_u-r_u)m_h(W_l)-t_u m_h(S_l)\big)
       -\sum_{X\in V}m_h(X)(\sum X-d_j-h+1),
$$
with $r_u=\sum S_u-|S_u|$, $t_u=\sum W_u-3$ and $m_h$ the multiplicity of $h$. In each ordered grid pair on $j$, $t_u$ counts starts through perpendiculars, $r_u$ through parallels; the final term subtracts coincident turns for C*, using the same-point lists. The derivation is identical for $h=3$ and $4$.

The following columns compute $3\sum_{d_K=h} U(K)$ and add it to **each** of single$h$ and proj$h$.

1. Repeat the original generation of point graphs on seven axes, trying every compatible edge set at sorted degrees by selecting the remaining forward neighbours at each successive vertex. For each degree-two axis $j$, take its two neighbours $u,v$. Supply one ticket
   $(\operatorname{sort}(d_u,d_v), |N(u)\cap N(v)|)$
   computed on the actual clean graph, not inferred just from the degrees. Match the old point record exactly. This gives 32 enriched records.
2. For each physical degree-two line record, fix the order in the first triple and try all permutations of the second. Keep just those giving its multiset $V$ of unordered pairs of degrees at the three points. For each pair try all common-neighbour counts that occur with that pair in the point records, consuming one ticket. Hence the three actual points, in a common order in the two grids, are always included.
3. In each orientation, for each ordered pair of different positions $x,y$ with first-row degree $s\ge3$ at $x$ and second-row degree $t\ge3$ at $y$, add $\max(0,s-c_x-t+c_y)$ to $U$ at degree $t$. These two positions and the orientation pick the actual $i,K$ uniquely. Do not use pairs with either end low. Retain one column per distinct tuple of ticket multiset and the two costs for that original line record. The original record counts must match; actual lines supply the required columns even when different lines have equal descriptions. There are 464 such extra columns.

The combined system has 267 rows, 809 columns: 256 equalities, six upper bounds, and five unused statistics unless tested. The code stores the rows in order load3, load4, proj3, proj4, single3, single4 for the list of upper bounds.

## 4. Two independent certificates

Apply each counter-hypothesis separately. The signed coefficient is positive for the extra upper bound and negative for the lower bound. We check that the six upper-bound multipliers are nonnegative and that unused statistics have multiplier zero.

| Test | Signed coefficient | load3/4 | proj3/4 | single3/4 | Minimum column | Right side |
|---|---:|---|---|---|---:|---:|
| $b\le10$ | 17910 | 0, 0 | 0, 185 | 190, 1495 | 0 | −2700 |
| $n_4\ge15$ | −3636 | 0, 0 | 0, 4 | 24, 112 | 0 | −2088 |

These are exact integer multiplications $0\le y^\top Az\le y^\top r<0$ for nonnegative counts $z$. Three supplied nonnegative integer controls satisfy all 256 equalities and all six upper bounds with $(b,n_4)=(11,13),(11,11),(14,14)$ respectively. These are controls of this relaxation, not graphs.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S paired.py > audit.out
cmp paired.out audit.out
~~~

The optional discover.py uses SciPy and rewrites dual.json. No optimizer is necessary for verification.
