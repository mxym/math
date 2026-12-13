# Five unused lines force exactly 126 private lines

Let $\Gamma$ count induced three-by-three rook grids in an SRG$(99,14,1,2)$, and let $n_d$ count triangle lines lying in exactly $d$ grids.

**Theorem.** If $\Gamma=63$ and $Z=n_0=5$, then $n_1=126$. In particular each grid has exactly two private lines.

This result does not rule out five unused lines, 63 grids, or the graph itself. We use neither disjointness of degree-four lines nor the separate quota for type F.

## 1. Counting matched arms at 63 grids

Let $e=n_1-126$. By the [five-unused-line result](https://github.com/mxym/math/commit/a2398ef2dfe96d5fb9dbf84ae535ee3a0e20c57d), $0\le e\le1$ and there are no marked corners. Use the unmarked paths of [the earlier note](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7), §1, including its geometric inputs. We recall how to specialize the [A1 capacity proof](https://github.com/mxym/math/commit/88c16b2), §§1–2. Capacity is **63**, and a shared line in a grid can have zero, one or two other shared parallels. We use no numerical restrictions obtained at 64 grids.

An ordered path $G,i,E,j,P,K$ uses consecutive distinct grids on seam lines $i,j$ and a high (degree three or four) terminal $K$ in $P$, with successive lines different. Its two turns in $E,P$ are parallel-parallel, parallel-perpendicular (A1), perpendicular-parallel (B), or perpendicular twice at **distinct** points (C*). The first three are old charges together with meetings and parallel first steps. With no marks, at a fixed $(G,K)$ there is at most one old charge, and at most two charges including C*. A C* path can conflict with an old charge only of type A1 or B. Retain C* as C+ if the other lines of $G,P$ through $x=i\cap j$ are not clean neighbours.

For $d_K=4$ let $T(K)$ count old charges. Let $S=\sum_{d_K=4}(63-T(K))$. Let $U$ be the sum of the forced isolated path counts from the unmarked path proof: for each core ending at degree four with $d_i\ge3,d_j=2$, take the positive part of its retained start count minus the reverse count. Write $D$ for the number of C+ paths with $(d_i,d_j,d_K)=(4,2,4)$. A path is counted here regardless of whether it has a conflict. The original degree-two meeting columns compute these directed counts (the last entry of their four-tuple), not a count of pairs.

Of the $S$ pairs $(G,K)$ free of old charges let $z_1$ count those with exactly one C* path. Then $z_1\ge U$, since the forced isolates are distinct and use such pairs. There are at most $2S-z_1$ paths of $D$ at free pairs. By the [reversal lemma](https://github.com/mxym/math/commit/92a692d), §1, a B conflict reverses injectively to a C+ path at a free pair carrying two C* paths, hence accounts for at most $2(S-z_1)$ more paths. The terminal stays of degree four in reverse because $d_i=4$. This argument uses the unmarked geometric reversal, not any limits on private-line counts or on zero axes. If $L$ bounds the ordered paths of $D$ having an A1 conflict, it follows that
$$
                         D-L+3U-4S\le0.                         \tag{1}
$$

## 2. When only one column is possible

The two arms and their reversals in an A1 conflict are
$$
\begin{array}{lll}
 G,i,E,j,P,K &\longleftrightarrow& Q,K,P,j,E,i,\\
 G,u,R,v,Q,K &\longleftrightarrow& Q,v,R,u,G,i .
\end{array}
$$
Thus $u,v$ are parallel shared lines in $R$, $G$ is another grid on $u$, and $Q$ another on $v$. The endpoints $i,K$ are perpendicular to $u,v$ in $G,Q$, respectively. For **fixed** $R,\{u,v\},G,Q$, these conflicts give a partial matching of the degree-four perpendiculars on the two sides. A given $K$ fixes the old arm and hence permits at most one C* conflict. In reverse, a given $i$ likewise permits at most one. The reversal is involutive. Each match contributes two ordered paths. Each path with this conflict determines one such unordered pair and its alternatives; we do not assume any joint capacity across different choices.

Call $u,v$ rows of $R$, and put $t=u\cap i$, $z=v\cap K$, $y=j\cap K$. Then $t,z$ must lie in **different columns** of $R$. Here is the projection argument used in the [63-grid proof](https://github.com/mxym/math/commit/cbcff0f789a8d22728c9cb3348279f1950c63814), §2, apart from any subsequent disjointness condition. Consecutive hinges at $P,Q$ are not aligned by the reversal lemma, so $z\ne y$. As $z\in K\subset P$, $E\cap P=j$ and $K\cap j=\{y\}$, the point $z$ is **outside** $E$. It sees $y\in E$ on $K$. The point $t$ belongs to $i\subset E$; it differs from $y$ because $i\cap j=\{x\}$ and $x\ne y$. The unique projection of an outside point into $E$ therefore forbids $z$ adjacent to $t$, so they cannot lie in a common column of $R$.

Let $X$ be the sorted triple of column degrees in $R$. Normally allow the minimum of the two counts of eligible degree-four perpendiculars for each $G,Q$. Only when $d_u=d_v=2$ change the allowance as follows. There is a unique alternative on each side. For each eligible perpendicular in $G$ record the degree of the column of $R$ at its intersection with $u$, forming a multiset $A$; similarly obtain $B'$ at $v$ from $Q$. Start with $\min(|A|,|B'|)$. Reduce to zero only when both nonempty and
$$
                A=B'=\{s\}\quad\text{and}\quad m_s(X)=1.
$$
Indeed this forces the same actual column, which we just excluded. The script tests equivalently that there is no $s\in A,t'\in B'$ with $s\ne t'$ or $m_s(X)>1$. Each position on a row supports at most one eligible perpendicular, so a forced unique column gives singleton multisets. If equal degrees occur on two or three columns, **keep the original allowance** whenever either endpoint could use a different column under a permitted permutation. This may overestimate a matching; it cannot underestimate it. This rule is independent of whether two distinct degree-four lines can meet.

## 3. Real-line accounting

Start from the previous private-line model, with the following explicit changes in position.py. Use the now established $e\le1$ in the initial grid/assignment filter instead of $e\le2$ (at most one excess grid on any physical line). With no marks this reduces the original 126,390 columns to $4159\to3026\to2158$ as in the unmarked note. Include its degree-two tickets and all its compatible orderings, giving 2,471 columns. Keep $3Z=15$ and the seven covered-word inequalities. Do not fix $e,n_4$ or any type count.

For each incidence $(u,R)$ use a ticket **for each** shared parallel $v$ in $R$. The key starts with $(d_u,d_v,X)$. An empty partner list supplies none, and two partners of equal degree still give two tickets. The rest of the key supplies the information for the allowance.

* For $d_u,d_v$ not both two, list in sorted order the number of degree-four perpendiculars in each other grid on $u$. These are the counts of fours in the other rows of the physical line. For pairs of tickets sum the minimum over the Cartesian product of the two lists, keeping every occurrence.
* At $d_u=2$, join a physical line record carrying its two sorted rows $W=(X,Y)$ and its three point words $V$ to an assignment with those same rows and partner lists. Require each such line and assignment to be used once by these position columns. Sort the first row by renaming the three points of the line; try **every permutation** of the second row giving $V$. When the two sorted rows coincide, the actual grids can first be ordered by their partner lists as in the assignment, and then the same enumeration applies. For either row and each degree-two partner record the entries of this row at the positions of the fours in the opposite row. This produces exactly $A$ or $B'$ from §2. For a higher-degree partner use just the number of such entries as above. Equal resulting ticket lists may be merged. Using another ordering of this same line in the earlier meeting rows would only relax the model: every real line can supply both using its true ordering.
* At a shared line of degree greater than two the assignment alone gives all its tickets. Finally match tickets with prefixes $(d,a,X)$ and $(a,d,X)$, consuming both, including identical copies. Sort the two degrees and then, when equal, the ticket lists to remove only exchange symmetry. Sum the allowances above, **doubling** each for the two orientations, to obtain $L$. The actual same-grid partner pairing always has matching $X$. No independent relative renaming can defeat the unique-column exclusion; all ambiguous cases are retained.

There are 872 position and 241 pair columns. The row called same4 is
$$
 3D-3L+3\,\mathrm{single4}+\mathrm{load4}
   =3(D-L+3U-4S)\le0
$$
because single4 is $3(U-S)$ and load4 is $-3S$. In particular the pair column coefficient is minus six times its undoubled allowance.

## 4. Integer proof and controls

For $Aw=r$ on the 5,186 equalities and $Aw\le r$ on 14 upper bounds, let $q^\top w=e$. The multipliers $y$ in cert.json are signed on equalities, zero on unused rows, nonnegative on upper bounds. The only nonzero upper multipliers are:

| Covered words $233$ | $223,233$ | $222,223,233$ | same4 |
|---:|---:|---:|---:|
| 40836247 | 42957593 | 73717112 | 3788150 |

With $s=10^9$ the exact check over all 3,584 columns gives
$$
     \min_j(A^\top y-sq)_j=978,\qquad y^\top r=946220127<s .
$$
Thus $se\le y^\top Aw\le y^\top r<s$ on nonnegative counts. Since $e$ is a nonnegative integer, $e=0$, as required. Each grid has at least two private lines, so the total of 126 forces exactly two on each.

An integer control on 139 columns satisfies the strengthened system at $e=0,n_4=9$ with same4 equal to zero. Without the unique-column rule, 12 pair columns change and six become negative under the original certificate. A second control of the **relaxed linear system**, with denominator 896 and 111 columns, gives $e=1,n_4=7280/896$. It has weak same4 equal to zero but actual same4 equal to $80220/896>0$. Neither control is a graph; the second is not an integer count vector.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

Use Python 3.10+ with assertions enabled. Optional discover.py uses SciPy and SymPy and overwrites cert.json; no numerical optimizer is used to verify a rejection.
