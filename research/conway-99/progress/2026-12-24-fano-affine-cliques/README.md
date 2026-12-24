# Actual Fano lines: uniform site limits and exact single-angle limits at ranks 38 and 40

Zhang, Yongxian

Suppose a (99,14,1,2) graph has Seidel rank $r$ over $\mathbb F_7$. Count **unoriented true integral** norm-14 negative-four field lines. Use the graph-wide [exclusion of an orthogonal pair](../2026-12-24-no-orthogonal-fano/README.md) and the [physical intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md). For distinct lines the absolute inner product is 1, 2 or 4 and every common signed-support position is aligned when the product is positive.

| Hypothesis | Rank 38 | Rank 40 |
|:--|--:|--:|
| Lines through one physical site, with arbitrary allowed angles | **16** | **8** |
| Total lines if all pairwise absolute products equal one value $j\in\{1,2,4\}$ | **8** | **5** |
| Lines through one physical site with all pairwise absolute products $j$ | **6** | **3** |

Consequently rank 38 has at most $\lfloor 99\cdot16/14\rfloor=113$ lines globally (226 oriented fields); at rank 40 there are at most 50 lines globally, since two cannot use one projective isotropic point of the 50-point elliptic quadric. These are upper bounds on real fields, not constructions achieving the finite-geometry examples. In particular any earlier "only angles zero or two" face now satisfies the second row. No rank is excluded by these inequalities alone.

**The finite quadratic space.** Let $L$ be the marked lattice and $V=L^*/L$. It has dimension $d=44-r$ over $\mathbb F_7$, one anisotropic plane and $(d-2)/2$ hyperbolic planes, by the [marked lattice construction](../../maximal-marked-lattice/README.md). Normalize its bilinear form $B$ by $B([b_f],[b_g])=7(b_f,b_g)\bmod 7=f\cdot g\bmod7$, with $b_f=\sum_i f_i u_i/7$ as in the exclusion proof. All $[b_f]$ are isotropic. When there are at least two lines, none is zero and no two are proportional: either would give orthogonal lines. Choosing the sign of $f$ chooses the same sign of its residue. At a fixed physical site $x$ orient each line through $x$ positively there. The aligned-overlap theorem now gives literal positive products $1,2,4$ for every pair, all nonzero squares modulo seven.

**Affine chart with an actual line at infinity.** Fix one line with residue $e$. Choose an isotropic $h$ with $B(e,h)=1$, and denote the orthogonal complement of their hyperbolic plane by $T$. Every other isotropic vector scaled to product one with $e$ has a unique expression
$$u(t)=h+t-q(t)e,\qquad t\in T,\quad q(t)=B(t,t)/2.$$
Thus $B(u(t),u(s))=-q(t-s)$. The affine dimension $m=d-2$ is four or two. Up to isometry and overall scale the form is $xy+z^2+w^2$ in dimension four, $z^2+w^2$ in dimension two. The binary part is the norm on $\mathbb F_{49}$ since $-1$ is not a square in $\mathbb F_7$. Its multiplicative norm is onto, so each nonzero scalar is a similarity factor, also in dimension four by scaling one hyperbolic coordinate. Thus any common factor in allowable distances can be removed.

* **Arbitrary angles, through one vertex.** All $B(e,b_i)$ are nonzero squares for the chosen orientations, and so are the pairings of the other $b_i$. Dividing each by $B(e,b_i)$ therefore produces pairings in the nonzero square class. The affine set has all squared distances in one fixed quadratic class, equivalent by a similarity to $\{1,2,4\}$.
* **One absolute angle globally.** Change the individual signs so all $B(e,b_i)=j$. Pairings of the remaining original fields are $\pm j$, hence after normalization are $\pm1/j$. The affine distances, up to similarity, are in $\{1,-1\}$.
* **One absolute angle through one vertex.** The vertex orientations give positive products $j$ everywhere. The normalized affine distances are in a singleton, equivalent to $\{1\}$.

**Exhaustion.** Given any two different members of an affine set, translate the first to zero. A similarity with factor the inverse of their distance, preserving the relevant allowed set, makes that distance one. All unit vectors are isometric: from vectors $a,b$ of norm one, reflect in $a-b$ when this difference has nonzero norm; otherwise $a+b$ has norm 4, and a reflection in $a+b$ followed by negation suffices. Thus fix the second point to $(1,1,0,0)$ or $(1,0)$. Enumerate all common neighbors under the selected distance predicate, then find the exact largest clique by integer branch and bound. Each greedy color is an independent set; in the reverse color order, the prefix color count upper-bounds all remaining clique extensions. The found maximum is checked against its point coordinates. Cases with fewer than two affine points automatically obey the bounds. No symmetry of the original 99-site graph is postulated.

| $m$ | distances | common candidates after fixed edge | maximum affine size | search nodes |
|---:|:--|---:|---:|---:|
| 4 | $1,2,4$ | 455 | 15 | 177,566 |
| 4 | $1,-1$ | 210 | 7 | 2,741 |
| 4 | $1$ | 42 | 5 | 42 |
| 2 | $1,2,4$ | 11 | 7 | 6 |
| 2 | $1,-1$ | 6 | 4 | 4 |
| 2 | $1$ | 0 | 2 | 1 |

Add back the fixed Fano line at infinity. As an optional exact equality restriction, the checker also enumerates all cliques in the 49-site square-distance graph. It has 196 six-vertex and 28 seven-vertex cliques; every one lies on an affine $\mathbb F_7$ line. Consequently at rank 40 any seven or eight true lines with common physical site have residues lying in the corresponding projective plane conic (parametrize that affine line as $t=t_0+av$, add $e$; $u(t)$ spans at most a three-dimensional linear space). This is a necessary condition only.

Run `python -I verify.py` with Python 3.10 or newer. No third-party library is used.
