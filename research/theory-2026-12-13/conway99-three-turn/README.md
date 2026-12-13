# No marked grid and at most 127 private lines when three are unused

Let $\Gamma$ count induced $3\times3$ rook grids in an SRG$(99,14,1,2)$. A line is a triangle; write $n_d$ for the number of lines in $d$ grids. Put $Z=n_0,\ e=n_1-126$.

**Theorem.** If $\Gamma=63,\ Z=3$, then there is no marked corner and
$$
                  e\in\{0,1\},\qquad n_1\in\{126,127\}.
$$
The branch with three unused lines is not excluded. This theorem does not imply a total grid bound of 62.

## 1. Two branches with different assumptions

Use the [signed matching](https://github.com/mxym/math/commit/cb47342f173e94fb1c5061f0dc594e05bb4bb37b) and its [satellite refinement](https://github.com/mxym/math/commit/3b641db671dd0a40e12be8c5d9a5ebc436ba44fb), with their inputs and notation. The clean graph at a point joins two axes (lines on that point) when they lie in a grid. A mark means that the corresponding clean edge belongs to at least one clean triangle.

There remain only the following branches:

* **Unmarked.** Use branch 0 of the signed matching. We do not assume $e\le1$.
* **Marked.** Use branch 1 of the satellite refinement. Here there are exactly three marks on three distinct grids, all at the same point and coming from one clean triangle. We have $e=3$, so each marked grid has exactly three private lines, every other grid exactly two.

In both cases $3Z=9$. No assumption is made about how many degree-four lines can intersect.

## 2. Adding physical three-page lines to the same counts

As in the signed matching, use ordered strong cores
$$
                (i,E,j,P,K)
$$
with high ends $i,K$ (degrees three or four), the two grids $E\ne P$ on the middle line $j$, and two unmarked perpendicular turns at different points $x,y$ of $j$. **Now use both $d_j=2$ and $d_j=3$.** The three-page lines are not counted as independent choices of page pairs. We keep one order of all three pages at all three points of each such line.

Recall the matching inequality. Write $c_x(E,P)$ for the common-neighbour count in the clean graph at $x$ of the two perpendiculars through $x$ to $j$ in $E,P$, and analogously for $c_y(E,P)$. The retained start counts in opposite directions are
$$
               a=d_i-c_x(E,P),\qquad b=d_K-c_y(E,P).
$$
At terminal degree $h$ let $U_h$ sum $(a-b)_+$ for the selected ordered cores ending at degree $h$, and let $D$ sum $a$ when both ends have degree four. A path determines its core, so adding new middle lines cannot count the same path twice.

The signed matching argument gives at least
$$
                    W_h=U_h-B_h-J_h
$$
isolated retained paths, where $B_h,J_h$ price bad and repeated reverse images. Both are zero in the unmarked case. In the marked case make just these changes to the satellite refinement:

1. For the bad-image tuples $(j,K,k,\ell)$ from §3.1 of the signed matching, take $d_j=2$ **or** 3. The same tuple fixes the three grids $E,P,Q$ by $jk,jK,K\ell$. In $E$ the shared perpendicular $k$ leaves at most one possible high $i$ away from $y$, since a shared line has at most two shared perpendiculars. No uniqueness of the other page on $j$ is needed. Take the maximum of the **joint** tuple count at each degree over local clean graphs with the same signed axis data.
2. Use the satellite allowance $J_h$ once, not once for each middle degree. Indeed each repeated image specifies the satellite $R$ and an alternative $Q$ on its extra shared line $v$, with high perpendicular $K$ in $Q$. Given these, the A1 arm from the other marked grid is fixed. Its strong partner is unique across *all* cores, hence determines the middle line and both pages. The argument does not use its degree.

The overlap lemmas and reversal do not constrain the degree of $j$; the earlier factor fixing $P$ via $d_j=2$ in the *coarser* duplicate allowance is not being used. In particular, for each terminal degree we retain $W_h\le\widehat S_h$, where $\widehat S_h=-\mathrm{load}_h/3$ bounds the number of free pairs from above. Also
$$
                    D-L+2W_4\le4\widehat S_4,                         \tag{1}
$$
with $L$ the A1 matching allowance. Its proof uses the uniqueness of a strong arm at a specified old charge, so the allowance is shared by both middle degrees. As before, no reverse retention of a strong arm is assumed.

### Same-position registration

The file turns.py uses forms and the physical fg records of the [signed two-page model](https://github.com/mxym/math/commit/40de0b258672ed3b3c1534bf02f802c50f348311). For each available triple of endpoint labels, take all their local forms in a common page order. As in that model, only the first endpoint's signed degrees must be sorted, retaining ties. The forms include the signed degrees, degree-three crossing words and unsigned common-neighbour matrix. For each page pair enforce the two-page obstruction at every two different endpoints. Recompute the signed row multiset and all crossing tickets, including the empty pair at marked crossings. Match the resulting key to the old record. This iterates over every original registration giving a surviving key, not just its first representative.

For an ordered pair of **different** endpoints with signed rows $X,Y$ indexed by pages, and different pages $r,s$, choose $d_i=X_r,\ d_K=Y_s$, taking only entries at least three (positive). Use the respective endpoint matrices at $(r,s)$ for $c_x,c_y$. Add the contributions to $U_3,U_4,D$ over all such choices. Identical totals at the same key can merge, but each physical record must choose one whole pattern of totals. Equal endpoint forms still use different actual positions; all ordered pairs are taken with multiplicity.

## 3. The four-degree gate

Write $w$ for the number of point-axis occurrences where the axis has degree four and lies in a clean triangle. Equivalently, at each point count its degree-four axes having a negative entry in their signed word. This is a nonnegative integer. In the unmarked branch $w=0$ outright. In the marked branch a first certificate, using (1) only and **not** the stronger bound below, gives $w<1$.

When $w=0$, any B conflict counted in $D$ reverses to **two strong arms**. In the notation of the signed matching, the reverse first arm $Q,K,P,j,E,i$ is strong as usual. The second arm $Q,v,R,u,G,i$ is weak: its first turn is unmarked by the original B rule, and nonalignment makes the two turns different. Its only possibly marked turn is now in $G$ through $i$. Since $d_i=4$ and $w=0$, this corner is also unmarked. This proves the claim without imposing any sign on a different corner of $G$.

Two strong arms cannot coexist with an old charge. Their free pair cannot be occupied by an isolated retained path, since it already has two strong paths. As before, the reverse first arm determines the other arm at that pair and thereby the whole B conflict. The B image count is thus at most $2(S_4-W_4)$ instead of $2S_4-W_4$. The original free-pair count is still at most $2S_4-W_4$, and A1 still costs $L$. Adding these bounds gives
$$
                   D-L+3W_4\le4\widehat S_4.                          \tag{2}
$$
Equation (2) is used only after the zero gate. Its row is the old same4 row for (1) plus single4 minus load4; this adds $3W_4$. In the unmarked branch this strengthening is immediate.

## 4. Filters and certificates

In the marked branch every grid's private excess equals its mark bit. On an assignment row $X$ with other shared parallels $H$, put
$$
           v_X=m_1(X)-|H|-[\min X<0]
$$
where $m_1$ counts ones. It is one if this grid is marked off the shared line and otherwise zero. As in the one-triangle argument, two such grids cannot share a line away from the marked point: the two grids already share their axis of the clean triangle. If the physical line itself carries a negative occurrence then all its marks are at the marked point on it, so no off-line occurrence is possible. Thus $\sum v_X\le1$ and the sum vanishes in the presence of a negative entry. Apply these tests and the simultaneous one-sign deletion on zero-right-side equalities. For the two final tests delete point columns with a positive $w$ contribution, repeating one-sign deletion. These deletions use the integer gate, not a fractional equality inferred from a bound.

Set $s=10^9$. For each test the sparse integer vector $y$ has signed entries on equality rows, nonnegative entries on upper rows and zero elsewhere. Write $A,b$ for the matrix and right hand side, $f$ for the objective. The files dual0.json through dual3.json give:

| Test | Branch | Assumptions | Objective | Columns | $\min(A^\top y-sf)$ | $y^\top b$ |
|---|---|---|---|---:|---:|---:|
|0|Unmarked|$w=0$ automatic, (2)|$e$|32632|881|1981221426|
|1|Marked|$e=3$, (1) only|$w$|12653|678|241042848|
|2|Marked|$e=3,\ w=0$, (2)|$n_4$|8832|862|8389731414|
|3|Marked|$e=3,\ w=0$, (2)|$-n_4$|8832|791|−8249156592|

Any feasible count vector $z$ has $sf^\top z\le y^\top Az\le y^\top b$. Test 0 implies $e<2$ for the unmarked branch. Separately Test 1 proves $w=0$ for the marked branch; only then Tests 2 and 3 give $8<n_4<9$. This rules out the marked branch.

The two controls are rational relaxation points, not graphs. Test 0 allows $e=1$ with 208 positive entries of denominator 1,324,260. The marked system **after** the gate admits 195 positive entries with common denominator 72 and $n_4=604/72$. The latter shows why the last integrality step matters. All constraints are checked after clearing denominators.

To replay with standard Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

Optional discover.py uses NumPy, SciPy and SymPy. It can overwrite supplied JSON files and is unnecessary for verification.


## Archived verifier

```
printf '%s  %s\n' 46ae9d9799d405c6452f5ed0024efe8b759ba9da20365126ffdd1a06eb624708 conway99-three-turn-v1.tar.gz | sha256sum -c
tar -xzf conway99-three-turn-v1.tar.gz
cd conway99-three-turn
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
```
