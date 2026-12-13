# Pricing repeated images by the satellite grid

Let $\Gamma$ be the number of induced $3\times3$ rook grids in an SRG$(99,14,1,2)$; a line is a triangle, and $n_d$ counts lines of degree $d$ (contained in $d$ grids). Put $Z=n_0$ and $e=n_1-126$.

**Theorem.** If $\Gamma=63,\ Z=3$, then $e\le3$, i.e. $n_1\le129$. If any grid has a marked corner then $e=3$ and the marked grids are the three grids of a single clean triangle at one point. Three unused lines have not been excluded.

## 1. What changes in the signed matching

Use the [signed two-turn proof](https://github.com/mxym/math/commit/cb47342f173e94fb1c5061f0dc594e05bb4bb37b), including its inputs, notation and branch numbers. Shared means degree at least two; high means degree three or four. Two axes (lines at one point) are clean neighbours if a grid contains them. Their corner is marked if this edge belongs to a clean triangle in the point's clean graph.

In the unmarked case the earlier proof already gives $e\le2$. The remaining branches are:

* 1: a single marked point, with three marked grids;
* 4, 5, 6: two points with three marked grids each, two of them common. Their common line has degree $d_0=2,3,4$ respectively.

Every marked point here has exactly one clean triangle. In the last three branches the four different marked grids already force $e=4$ by the earlier upper bound.

Recall the ordered cores $(i,E,j,P,K)$ with high ends $i,K$, $d_j=2$ and two perpendicular, unmarked turns at different points. Conflict of a retained strong path at $(G,K)$ with another strong path or old charge gives a choice of $Q$ on $K$:
$$
\begin{array}{ll}
G,i,E,j,P,K &\longrightarrow Q,K,P,j,E,i,\\
G,u,R,v,Q,K &\longrightarrow Q,v,R,u,G,i .
\end{array}
$$
Write $U_h$ for the sum of positive forward-minus-reverse retained-start differences at $d_K=h$. To lower bound isolated paths from $U_h$ one subtracts an upper bound for the number of bad images (reverse starts not retained) and for the excess multiplicities of images. We change only those two upper bounds.

For bad images use the local ordered-tuple test of §3.1 there. Instead of bounding each point's count by twice its number of clean triangles, use its maximum over the graphs in the local list having the same multiset of shared axis degrees and signed neighbour words. All actual clean graphs are included, and the degrees $h=3,4$ are tested separately. Call the sum of these maxima $B_h$. In these branches $B_4=0$.

## 2. The extra shared line

Fix a core and a $Q$ with two preimages. By §3.2 of the signed proof these are the only preimages. Besides the reversed strong path there are a merely weak path and an A1 path with the same start line $v$:
$$
               Q,v,R,u,G,i,\qquad Q,v,R,u',G',i.
$$
In particular $u$ gives the unique contact $qt$ of $v$ with $i$ ($q\in v,\ t\in i$), $u'$ is parallel to $v$ in $R$ and meets $i$ at $t$. The three axes $i,u,u'$ form a clean triangle at $t$, witnessed by $G,G',R$. The turn of the weak path at $q$ in $R$ is unmarked.

The grid $R$ is marked, so it has at most three shared lines. It already has the three distinct shared lines $u,u',v$: each belongs to $R$ and one of $G,G',Q$ respectively. It has **exactly one** marked corner. Indeed a mark needs two shared axes, and the only two intersections of these three lines are $t$ and $q$, the latter unmarked. Thus $R$ is a singly marked grid with private excess one. The unique shared line not through its mark is $v$. Call such an $R$ a satellite.

A satellite determines $t$, the two lines $u,u'$ (distinguished by $u'\parallel v$), and the remaining triangle axis $i$, since at $t$ there is only one clean triangle. Consequently it also determines $G$ and $G'$. For an actual $Q\ne R$ on $v$, the original conflict at $G'$ has the A1 arm $G',u',R,v,Q,K$, so $K$ is **perpendicular** to $v$ in $Q$. Once $R,Q,K$ are fixed, this A1 arm is fixed and has at most one strong partner by the overlap result. This determines the core. There can be at most one duplicate loss for these data; the two preimages do not give two orderings to be charged.

In branch 4 there is no such loss at all. Indeed the single mark of $R$ means that the other two grids $G,G'$ of the triangle at $t$ would be precisely the two common, doubly marked grids. Their shared line $i$ is the common line of the marked points, of degree two, whereas $i$ must be high.

For the other branches an upper bound on the repeated-image losses at degree $h$ is therefore
$$
 J_h=\sum_{R\text{ satellite}}\ 
      \sum_{\substack{Q\ni v(R)\\Q\ne R}}
      \#\{K\subset Q:K\perp v(R),\ d_K=h\}.
$$
Take $J_h=0$ in branch 4. This bound uses the physical line $v(R)$, not independent choices of grids having the right degrees. Overcounting satellite grids that do not actually participate is safe. This argument does not require that the perpendicular turn of A1 be unmarked.

Replace $W_h$ in equations (1) and (2) of the signed proof by
$$
                     W'_h=U_h-B_h-J_h.
$$
All the other terms are unchanged. In particular the price of repeated **old** charges is not reduced. Neither defect bound uses the other to discard a case.

## 3. Registration and certificates

Start with exactly roles.build of the previous proof for each branch. For each point record replace the old bad-image and duplicate allowances by the local maximum for bad images alone. Then impose the following satellite matching.

In a grid record with one mark and excess one, look for a shared line of degree $d$ whose signed perpendicular triple $X$ is positive with two ones and whose other shared parallel list $H$ has length one. Such a grid has exactly three shared lines, a parallel pair and a perpendicular. Its mark lies on one of the parallels and the perpendicular. Hence exactly the other parallel $v$ qualifies. Issue one ticket $(d,X,H)$.

In every physical assignment of the signed proof, one row per grid on a shared line, select any subset of the rows matching ticket keys. Each selected row consumes one corresponding ticket. Charge the degree-$h$ coordinate by the number of entries of **absolute** degree $h$ over all *other* rows on that line. This is exactly the displayed summand for that satellite. When several rows are selected, take these sums separately; there is no requirement that all satellites be on different lines. In branch 4 still match tickets but omit the charges. Equal subsets in the sense of equal consumed multisets and both charge totals can merge. This relaxation contains the true selection for all assignments, since it can always take exactly the satellites.

Thus each unit of the new bad-image or duplicate allowance reduces $\mathrm{single}_h$ by three, and if $h=4$ also reduces $\mathrm{same}_4$ by six, after removing the preceding defect allowances. Each new assignment choice is matched once to the original column it refines; other costs are not copied.

As before let $A,b$ denote the constraint matrix and right side, $f$ the objective, $s=10^9$. In branch 1 use $3Z=9$ and bound $e$; in the other three use $e=4$ and bound $3Z$. Integer multipliers $y$ in the turn files are signed on equalities and nonnegative on upper bounds. The exact results are

| Branch | Objective | Columns | $\min(A^\top y-sf)$ | $y^\top b$ |
|---|---|---:|---:|---:|
|1|$e$|81905|982|3373491594|
|4|$3Z$|71249|871|8037876768|
|5|$3Z$|59774|474|8955293580|
|6|$3Z$|60569|862|8533600532|

For any feasible nonnegative count vector $w$ we have $sf^\top w\le y^\top Aw\le y^\top b$. Thus the first branch forces $e<4$ while the others force $3Z<9$, proving the assertion.

The two earlier rational controls at $e=4$ in branches 1 and 5 cannot extend to the new system. The new branch-1 control at $e=3,Z=3$ has 228 positive columns with denominator 1,306,722,930. All three two-turn capacity rows are tight; all constraints are checked after clearing denominators. This is only a relaxation control, not a graph.

Replay with standard Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py and ctrl.py use NumPy, SciPy and (for the control) SymPy and can overwrite the supplied JSON files. They are unnecessary for verification.


## Archived verifier

```
cat conway99-satellite-v1.tar.gz.part00 conway99-satellite-v1.tar.gz.part01 > conway99-satellite-v1.tar.gz
printf '%s  %s\n' 0ee818dc14bf6ed48975b43c8629a8af93f17d34f62383b26f26757237883ea3 conway99-satellite-v1.tar.gz | sha256sum -c
tar -xzf conway99-satellite-v1.tar.gz
cd conway99-satellite
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
```
