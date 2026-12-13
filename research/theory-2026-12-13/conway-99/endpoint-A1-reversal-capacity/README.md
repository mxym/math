# Counting the two sides of an A1 reversal

In an SRG$(99,14,1,2)$ with precisely 64 induced three-by-three rook grids, let $n_4$ count triangle lines that belong to four grids and $b$ count points of exact type B. This type means that on the seven incident triangle lines the clean graph, which joins lines contained in a common grid, has exactly the edges $02,03,04,12,13,14,05,56$ up to relabelling.

**Theorem.** The only remaining parameter ranges are
$$
               n_4=11,\quad17\le b\le21,\qquad\text{or}\qquad
               n_4=12,\quad15\le b\le22 .
$$
These are necessary conditions. They do not exclude 64 grids or prove any listed combination realizable.

## 1. Reversal and unused starts

Use the [two-way matching theorem](https://github.com/mxym/math/commit/92a692d) and its cited inputs. The earlier lower bound $n_4\ge11$ and upper bound $b\le22$ are retained. There are exactly two private (degree-one) lines per grid, one per direction, so each shared line (degree at least two) in a grid has exactly one other shared parallel, its partner. Here the degree of a triangle line counts grids containing it, and high means degree three or four. The name of a path family B is independent of the point type.

For high $K$ and a starting grid $G$, consider paths $G,i,E,j,P,K$ as in that proof. Their two turns are parallel-parallel (A0), parallel-perpendicular (A1), perpendicular-parallel (B), or perpendicular twice at different points (C*). The **old** charges are A0, A1, B, meetings and first steps. At $(G,K)$ at most one old charge occurs, and at most two paths or charges including C*. We count C+ paths with both $i,K$ high and $d_j=2$; C+ means the other lines in $G,P$ through the first turn do not lie in a common grid.

Write $D_{s,h}$ for the number of these C+ paths with $d_i=s,d_K=h$. It counts paths, not conflicts. Let
$$
 S_h=\sum_{d_K=h}(64-T(K)),\qquad U_h=\sum_{d_K=h}U(K),
$$
where $T$ is the old count and $U$ is the previous sum of forced isolated paths on the selected cores. Thus $S_h$ counts pairs $(G,K)$ free of old charges, and at least $U_h$ different such pairs have an isolated C+ path. In the preceding verifier the rows load$h$ and single$h$ equal $-3S_h$ and $3(U_h-S_h)$ respectively.

For any counted C+ path its conflict, if present, is unique. With second arm $G,i',R,a',Q,K$, reversal gives
$$
        Q,K,P,j,E,i\qquad\text{and}\qquad Q,a',R,i',G,i.
$$
The first reversed arm is a retained C+ path with the same middle line $j$. From the reversal table, if the forward conflict is with a B path, the reverse conflict is with another C*. If the forward conflict is A1, the reverse conflict is also A1; here $R$ is a nonhinge and $i',a'$ are parallel in $R$. We use no assumption that the second C* in a conflict has high starting line or degree-two middle line.

Let $Z_h$ be the number of free pairs of terminal degree $h$ with just one C* path (restricted or not). Then $Z_h\ge U_h$. Among paths counted by $D_{3,h}+D_{4,h}$:
* At free pairs at most $Z_h+2(S_h-Z_h)$ of the paths can occur.
* Paths conflicting with B map injectively under reversal to individual C+ paths in pairs with two C* paths. For a reverse terminal degree $s$ at most $2(S_s-Z_s)$ such paths exist. This counts two slots in a doubly occupied pair, not one; injectivity is the earlier matching lemma applied to the whole paths, since each determines its core and unique conflict.

Let $M_h$ bound the remaining paths, those conflicting with A1. Then
$$
 D_{3,h}+D_{4,h}\le M_h+4S_h-3U_h+2(S_{7-h}-U_{7-h}).         \tag{1}
$$
For paths counted only by $D_{h,h}$, the B reversal always ends at degree $h$. With the analogous A1 bound $L_h$ this gives
$$
                   D_{h,h}\le L_h+4S_h-3U_h.                  \tag{2}
$$
Here $7-h$ is simply the other degree. If a path is counted both on a free side and as the image of some B conflict, the right sides allow both uses; no saving is asserted for their intersection.

## 2. A1 capacities on a single nonhinge grid

Fix an actual grid $R$ and one of its two unordered pairs of parallel shared lines $u,v$. Take any grid $G\ne R$ on $u$ and any grid $Q\ne R$ on $v$. Let $\alpha=(\alpha_3,\alpha_4)$ be the counts of high lines in $G$ perpendicular to $u$, by degree. Let $\beta$ be the corresponding counts in $Q$ perpendicular to $v$. Use $|\alpha|=\alpha_3+\alpha_4$, and similarly for $\beta$.

A forward A1 conflict of the specified kind through these choices has old arm
$$
                   G,u,R,v,Q,K,
$$
and reverse old arm $Q,v,R,u,G,i$. Indeed the original and reverse A1 path types make $G,Q$ hinges, so $i,K$ are counted in $\alpha,\beta$ respectively. For a fixed $K$ the old arm is fixed, and at most one C* path can conflict with it. For a fixed $i$ the reverse old arm is fixed and the reverse C* path conflicting with it is likewise unique. Reversing once more recovers the forward path. This proves a partial matching between the individual high lines counted on the two sides, **for these fixed grids and lines**.

Thus the forward contribution for degree $h$ is at most $\min(|\alpha|,\beta_h)$; if both ends have degree $h$, it is at most $\min(\alpha_h,\beta_h)$. Include both orientations, and sum over each unordered partner pair in each actual $R$ and all its other grid choices $G,Q$. The capacities used in (1) and (2) are respectively
$$
\begin{aligned}
 M_h&=\sum\big(\min(|\alpha|,\beta_h)+\min(|\beta|,\alpha_h)\big),\\
 L_h&=\sum 2\min(\alpha_h,\beta_h).
\end{aligned}
$$
An actual ordered path and its A1 conflict determine the ordered partner pair, $R$ and the other two grids. The formula permits two matched high lines per side when present, and does not assume any capacity shared across different $G,Q$ choices.

## 3. Enforcing the capacities

The original paired.py and verify.py are unchanged. Start with the preceding 267-coordinate, 809-column system on 128 private lines; the extra quantities are computed as follows.

* At a degree-two physical line $j$ recover the two perpendicular triples and the common-neighbour counts at its three points. As before, enumerate all permutations of the second triple and of the ticket multiset compatible with the first row, the three unordered pairs and the recorded two isolation costs. In both orientations, for any different positions $x,y$ with high perpendiculars of degrees $s$ in the first row at $x$ and $h$ in the second at $y$, add $s-c_x$ to $D_{s,h}$, where $c_x$ is the common-neighbour count at $x$. This is the exact number of retained starts. The script checks that for every old column the four resulting counts are identical for all versions of the ordering; it does not assume that merging records always has this property.
* For each row of a shared line of degree $d$ with partner degree $H$ and perpendicular triple $X$, supply one ticket $(d,H,X,A)$. The list $A$ contains the pairs $(m_3(Y),m_4(Y))$ over all **other** rows $Y$ of this same physical line, where $m_h$ counts entries equal to $h$. The row is viewed as the nonhinge grid $R$, so the list records the possible $\alpha$ or $\beta$ for the alternatives on this side, with multiplicities.
* Each additional column pairs tickets $(d,H,X,A)$ and $(H,d,X,B)$ of the actual partners in $R$. Both necessarily have the same perpendicular triple $X$. Remove the exchange symmetry by taking $d\le H$, and only when equal take $A\le B$ lexicographically. Consume both tickets, even when they are of identical type. Compute both capacities by iterating the Cartesian product $A\times B$. No other compatibility between tickets is required; every actual partner pair gives a permitted column.
* Call the rows for three times (1) and (2), with the right sides moved to the left, balanced$h$ and same$h$. In terms of the old rows they are
$$
\begin{aligned}
  &3(D_{3,h}+D_{4,h}-M_h)+3\,\mathrm{single}h+
          \mathrm{load}h+2\,\mathrm{single}(7-h),\\
  &3(D_{h,h}-L_h)+3\,\mathrm{single}h+\mathrm{load}h .
\end{aligned}
$$

There are 352 coordinates, 975 columns, 329 equality rows and 10 upper bounds. The remaining statistics are not imposed except for the tests below.

## 4. Independent integer checks

Each case starts from this same system. A fixed value of $n_4$ is an equality, not an optimization or rounding. A dash means no such equality is used. The ten upper-bound multipliers are nonnegative, listed in order load3/4, proj3/4, single3/4, balanced3/4, same3/4; the table shows only the four positions ever nonzero. The signed test multiplier is positive for an upper bound and negative for a lower bound.

| Test | Fixed $n_4$ | Signed test | Fixed coefficient | load4 | proj4 | balanced4 | same4 | Minimum | Right side |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $n_4\ge13$ | — | −31344 | — | 0 | 160 | 330 | 140 | 0 | −4608 |
| $b\le16$ | 11 | 4380 | 27504 | 1260 | 130 | 120 | 110 | 0 | −3720 |
| $b\le14$ | 12 | 15690 | 5736 | 2740 | 170 | 380 | 510 | 0 | −4644 |
| $b\ge22$ | 11 | −90 | 280 | 0 | 6 | 0 | 0 | 0 | −36 |

Each certificate contradicts nonnegative counts by an exact integer multiplication $0\le y^\top Az\le y^\top r<0$. The final row only needs the earlier system. Four nonnegative integer controls satisfy all 329 equalities and all 10 upper bounds with $(n_4,b)=(11,17),(11,21),(12,15),(12,22)$. They are controls of this relaxation and not graphs.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S passpairs.py > audit.out
cmp passpairs.out audit.out
~~~

The optional discover.py uses SciPy and rewrites dual.json. No optimization software is used to verify the proof.
