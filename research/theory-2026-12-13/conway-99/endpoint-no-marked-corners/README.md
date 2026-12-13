# No marked corner at the 64-grid endpoint

**Author:** Zhang, Yongxian

**Theorem.** Suppose a strongly regular graph with parameters $(99,14,1,2)$ has exactly 64 induced $3\times3$ rook grids. Then every corner of every grid is unmarked. Equivalently, at every point the clean graph on its seven incident triangle lines is triangle-free.

In particular all the forced five-grid cycles, not just three consecutive grids on each, must be completely unmarked. This is a conditional exclusion of the two marked cases. It neither rules out 64 grids nor settles existence. There is no assumption of symmetry or of an exterior five-cycle search.

## 1. Inputs and notation

A physical line is a triangle of the underlying graph. Its degree $d_i$ is the number of grids containing it. A private line has degree one, a shared line degree at least two, and a high line degree at least three. Write $g_x$ for the number of grids containing a point $x$. Every edge lies in a unique triangle, so a point is on seven lines. Join two lines through $x$ in its clean graph if they lie in a common grid. They determine that grid uniquely. Thus the degrees in this clean graph are the actual line degrees, its edge count is $g_x$, and a corner is marked precisely when its edge belongs to a triangle of the clean graph. A grid is marked if it has at least one marked corner. Each marked grid-point occurrence counts only once.

Use these pre-existing results, in the same repository:

* [Two-family proof](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8), conway99-grid64-direct.tar.gz (SHA256 ca117749469a484fa61164bf920fcdfedadb0f04f37aa33c6e0feff383ee4d18): pairs.md §§1–6 and the unchanged pairs.py. In particular, use the old path overlap proof, not a claim that three-family paths cannot repeat.
* [Exact types and square-two](https://github.com/mxym/math/commit/d0a358415672bccab52b1cc1d4a2c55c4c3b4665), unchanged target.py; [exact D](https://github.com/mxym/math/commit/c51cfc413047b689e8995078aeb3a781ee467591), [exact C and no degree six at the endpoint](https://github.com/mxym/math/commit/51594ab710313fe2087a0e9ad64685ff7c3ca684), [exact A](https://github.com/mxym/math/commit/82d1201c486d95b6236bc93b62f2fc474d8be54f). The possible degrees here are $0,1,2,3,4$. Every grid has at least two private lines, and a marked grid at least three.
* [Marked-grid theorem](https://github.com/mxym/math/commit/06af37b74afc7cf545bc1a50930a15e58f70eef6), §§1–3. Write $g$ for the number of marked grids, not the point statistic $g_x$. Either $g=0$, or $g=3$ with three marked occurrences at one point, or $g=4$ with six occurrences at two points. In the four-grid case the two clean triangles correspond to triples of grids $A,B,C$ and $A,B,D$. The centres $A,B$ have two marks each. The satellites $C,D$ each have one, and share no line.

Assume henceforth $g=3$ or $4$. The earlier endpoint proof bounds the total demand on all high lines. We keep its constraints but compute separate demands for endpoints of degrees three and four. The grid pairs used to split those totals must be compatible with the original slots on the very same line.

## 2. One budget per physical high line

If $j$ is a shared line in a grid $E$, put
$$
 r(E,j)=\sum_{i\parallel j,\ i\ne j}(d_i-1),\qquad
 b(E,j)=\sum_{i\perp j,\ \text{corner unmarked}}(d_i-1),
$$
summing over lines of $E$. For a given high line $K$ count charges indexed by the starting grid $G$:

1. $G$ meets $K$.
2. A first-step charge: $G,i,E,K$ where $G\ne E$ share $i$ and $K$ is parallel to and different from $i$ in $E$.
3. A terminal charge: $G,i,E,j,P,K$ with distinct consecutive grids, distinct consecutive lines, and $i,j$ parallel in $E$ (family A), or $i,j$ perpendicular at an unmarked corner in $E$ and $j,K$ parallel in $P$ (family B).

These are exactly the old charges. The first kind numbers $\sum_{x\in K}g_x-2d_K$: a grid containing two points of $K$ contains its entire triangle and has been counted three times. Every other meeting is counted once. The other charges miss $G$ in the sense $K\cap G=\varnothing$, by pairs.md §2. Reversing the last two kinds gives the **total** with repetitions
$$
 T(K)=\sum_{x\in K}g_x-2d_K+
 \sum_{P\supset K}\left[
 r(P,K)+
 \sum_{\substack{j\in P,\ j\ne K\\ d_j\ge2}}
 \ \sum_{E\supset j,\ E\ne P}
 \big(r(E,j)+[j\parallel K]\,b(E,j)\big)
 \right].                                                     \tag{1}
$$
Here $j\in P$ denotes a line of $P$. For a first step the grid called $E$ in the definition is called $P$ in the first term of the outer sum. For a terminal, $P,j,E$ are fixed by the summation and the stated sums over $i$ count the $d_i-1$ choices of $G$. No choice of another grid on $K$ enters. Only B's turn in $E$ must be unmarked. No entire grid is required to be unmarked in (1).

**Repetitions.** By pairs.md §§3–4, same-starting-line repetitions are excluded, as are repetitions involving B and repetitions with different last grids. This uses the existing four-grid facts and exclusions of five-cycles with at most three hinges. The only remaining repetition for fixed $G,K$ is A against A via different starts and a common last grid $P$; this includes the case where one charge is an A first step. In that shorter case its endpoint is itself one of the two exits in $P$, and the other charge continues through $P$. In the old overlap proof the parallel rectangle cannot have a high terminal. In the other case two different first grids $E,E'$ share the line joining two different marked points, and $G,E,E'$ and $P,E,E'$ are the two marked triples. In particular:
* If $g=3$ there is no such pair.
* If $g=4$ then $E,E'$ must be the two centres, and $G,P$ the two satellites. The line $K$ is contained in $P$; at most one of the two satellites can contain it. Thus the ordered pair $(G,P)$ and unordered pair of centres are fixed for this $K$. All four shared lines are forced by the grid intersections. In either direction through a fixed centre there is just the terminal charge, or just the first-step charge if its exit equals $K$ (a terminal requires a different exit). So at most one unordered pair is repeated for this $K$, even as $G$ varies.

Set $\epsilon_K=1$ precisely for $g=4$ and $K$ in a satellite, and zero otherwise. Since there are only 64 starting grids, we have
$$
                    T(K)\le64+\epsilon_K.                     \tag{2}
$$
This is one allowance on the physical line, not one per orientation, point, centre, or grid through it. The original aggregate upper-bound row is retained separately as a necessary inequality, not added to (2) as another allowance.

## 3. Splitting by terminal degree without losing the common source

For each $h=3,4$, take the sum of (2) over $d_K=h$ and multiply by three. Denote its left side after moving everything to the left by load$h$, with upper bound zero.

* A point column of degree list $d$ and clean edge set $F$ contributes
  $\#\{i:d_i=h\}(3|F|-2h-64)$.
  Indeed each such physical line has three points; distributing the constant in this way subtracts $3(2h+64)$ once per line. Thus $g_x=|F|$ is the original point statistic, not a new variable.
* A grid $P$ contributes $3r(P,K)$ for each of its degree-$h$ lines. Subtract three for that occurrence if $g=4$ and $P$ has just one mark. Exactly these grids are satellites, so this subtracts $3\epsilon_K$ in total.
* For each shared $j$ in $E$ use the profile
  $X=(r,b,m_3,k_3,m_4,k_4)$
  where $m_h,k_h$ count the other parallel and the perpendicular degree-$h$ lines in $E$ relative to $j$. From the old grid column the two parallel degrees, three perpendicular degrees, and mark positions are all known. Set $\bar X=(r,b,m,k)$ with $m=m_3+m_4$, $k=k_3+k_4$.
  For each **unordered pair of distinct grids** $E,P$ through a physical line $j$ of degree $d$, introduce a count indexed by $d$ and the unordered pair $X,Y$ of profiles there, allowing equal profiles. The orientation $E$ to $P$ contributes
  $$
          3\big(r_X(m_{h,Y}+k_{h,Y})+b_Xm_{h,Y}\big)
  $$
  by (1). Add also the reverse, even when $X=Y$.

The following exact equalities link those pair counts to both old views of the same incidences.

1. For every shared $j$ in every grid with profile $X$, supply $d-1$ tickets $(d,X)$ and consume one for each end of each pair. The two orientations are not counted twice here: there are two ends even for an equal-profile pair.
2. In pairs.py each incidence $(E,j)$ has a slot. Its hit key specifies the parallel triple $L$ (including $j$), $k,d,b$ and a further unmarked-perpendicular count. Its service key specifies $(m,k,s)$ and totals
   $A_0=\sum_{P\supset j}(m_P+k_P)$ and $U=2\sum_{P\supset j}m_P$. The incident line degree and the individual counts agree in both keys, and $r=\sum L-d-2$. For each key $(d,\bar X)$ sum separately the slot values
   $$
              U/2-m,\qquad A_0-U/2-k.                          \tag{3}
   $$
   The first sum equals the sum of $m_Y$ over oriented pairs whose first profile coarsens to $\bar X$ and whose line has degree $d$; the second equals the corresponding sum of $k_Y$. Indeed for each actual $(E,j)$ these are precisely the other grids $P$ on that same $j$. Each unordered pair supplies the two oriented contributions. Thus rearranging transverse and parallel totals independently without these equalities is not the model.

No independence or unique gluing of the profiles is assumed. Actual grids give a nonnegative solution of these necessary equations. Extra fractional or non-geometric solutions in the relaxation are harmless.

## 4. Seven exact contradictions

Start with ag.model(64) in pairs.py and restore equality on the grid count. Keep the old upper bounds. Remove old columns known to be zero by KF, exact A/C/D, a degree-six point or grid, or a marked two-private grid, as in §1. No exact B count is imposed. There are 24,564 retained base columns. The set of profiles for each of $d=2,3,4$ has size 63. This adds $3\binom{64}{2}=6048$ pair columns. Set the marked-grid count and total number of marks to $(3,3)$ or $(4,6)$ as appropriate. Include the equalities and upper bounds of §3. With inactive placeholder rows left as zeros this gives 1,644 rows and 30,612 columns.

Let $Z$ be the number of physical lines of degree zero, $P_1$ the number of physical private lines, and $n_4$ the number of physical lines of degree four. The point columns count $3Z$ and $3n_4$ by point-line incidence. A private line lies in exactly one grid, so the sum over grid columns of private-line occurrences is $P_1$, not $3P_1$. The nonnegative integer
$$
       V=P_1-128-g=\sum_{\text{grids}}(\#\text{private lines}-2-[\text{marked}])
$$
is nonnegative term by term by §1.

In each row of the next table the displayed extra hypothesis is imposed on its own, on top of the model for the given $g$, except that the last three use $Z=V=0$ already established in the first four. For a system of equalities and upper bounds $Az=b$ or $Az\le b$ with $z\ge0$, the certificate $y$ has nonnegative entries on the upper-bound rows and unrestricted entries on the equality rows. The last two columns are $\min_j(y^\top A)_j$ and $y^\top b$. Positive minima and negative right sides contradict $0\le y^\top Az\le y^\top b$.

| $g$ | Extra hypothesis | Minimum | Right side |
|---:|---|---:|---:|
| 3 | $-3Z\le-3$ | 9965 | −131624008689 |
| 3 | $-V\le-1$ | 9977 | −64995965079 |
| 4 | $-3Z\le-3$ | 9926 | −146208577676 |
| 4 | $-V\le-1$ | 9968 | −62700662311 |
| 3 | $Z=V=0$ | 9997 | −1008516365247 |
| 4 | $Z=V=0,\ 3n_4\le45$ | 9960 | −90097767648 |
| 4 | $Z=V=0,\ -3n_4\le-48$ | 9977 | −2634497253 |

Consequently either marked case would have $Z=0$ and $P_1=128+g$. The fifth certificate then excludes $g=3$ outright. The sixth forces $n_4\ge16$ for $g=4$, while the seventh forces $n_4\le15$. These are integer thresholds, with no inference from rounded numerical optima. Both marked cases are impossible. This proves the theorem. The intermediate equalities for $Z,P_1$ are **not** asserted in the surviving $g=0$ case.

## 5. Exact diagnostics, not graph witnesses

At $g=4$ impose $Z=0$, $P_1=132$, $n_4=16$, using equality instead of the last test's bound on $3n_4$. There are 231 physical lines since there are $99\cdot7$ point-line incidences and three points per line. Also $\sum_K d_K=6\cdot64$. These equations give $n_3=22$ in this test. Two nonnegative **fractional controls** are supplied, checked by integer multiplication after clearing denominators.

| Disabled rows | Denominator | Nonzero columns | load3, load4 residual numerators | Violations of full test |
|---|---:|---:|---:|---|
| Only the two families (3) | 30 | 134 | −1278, −1362 | 31 of those equalities |
| Only the two split budgets | 255 | 156 | 1239, −321 | only load3 |

All enabled rows, including the old aggregate budget, pass. The complete violated row list, zero-based row labels and exact residuals (left minus right) are in controls.out. The second control would also pass if one mistakenly gave **one additional** unit to every degree-three line, since $1239<3\cdot22\cdot255$. Neither control supplies an integral incidence structure, let alone a graph.

As a local units check take a hypothetical degree-four $K$ with four grids of parallel/perpendicular degree triples $(1,3,4)$ and $(1,2,2)$. For each of the other shared lines in each grid assume that the other incident grids have the same directional degrees, with no marks. Each grid contributes $2$ as a first step, $2(3+2)$ through the parallel degree-three line and $1+1$ through the two perpendicular degree-two lines. If each point on $K$ lies in six grids, the resulting charge count is $3\cdot6-8+4(2+12)=66$. This is only a coefficient diagnostic. The proof does not rely on this local pattern existing.

## 6. Replay

The original archive is `conway99-reverse-v1.tar.gz` (SHA-256 `d10ed87d7e455d4d3b4d4bef7836081f1c40a9b383101c4bda6e469020cf0d63`). The seven certificates and the two controls were independently rerun and matched the original outputs byte for byte; see `independent-replay.log`.

Use Python 3.10+ with assertions enabled. The mathematical verifier and both controls use only the standard library. The pinned input scripts are reproduced unchanged.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S reverse.py > verify.out
cmp reverse.out verify.out
python3 -B -S controls.py > verify-controls.out
cmp controls.out verify-controls.out
~~~

The included find.py and sample.py are optional discovery scripts using NumPy and SciPy. They can overwrite the stored vectors if run in place. They are not used by the exact verifier; no solver status, floating-point value, five-cycle pilot or long terminal search is an input to these seven multiplications.

