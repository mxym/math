# A row-and-column quota for doubly covered corners

Let $\Gamma$ count induced three-by-three rook grids in an SRG$(99,14,1,2)$. Let $n_d$ count lines (triangles) occurring in $d$ grids. At a point the clean graph joins two of the seven axes (the lines on the point) when they occur together in a grid. Let $F$ count points where this graph consists of $K_{3,3}$ minus one edge, together with an isolated axis.

**Theorem.** If $\Gamma=63$ and $Z=n_0=5$, these are the only remaining alternatives:
$$
\begin{array}{c|c|c}
 n_1 & n_4 & F\\ \hline
 126 & 7\le n_4\le11 & 0\le F\le5\\
 127 & n_4\in\{9,10\} & 2\le F\le4 .
\end{array}
$$
The ranges are necessary conditions. Neither five unused lines nor 63 grids are excluded.

## 1. A general inequality

For a grid $G$ let $r_3(G),c_3(G)$ be the numbers of its rows and columns that occur in exactly three grids. Then
$$
                         4F\le\sum_G\min(r_3(G),c_3(G)).             \tag{1}
$$
This inequality does not require $\Gamma=63$ or $Z=5$.

Indeed, at a point of type F the four degree-three axes induce $K_{2,2}$. Each has a different axis with identical clean neighbourhood, so it is covered there. The four edges give four distinct corners counted as grid-point incidences: each edge determines one grid, and a given grid uses exactly two axes at the point. On any **single** grid the corners counted this way all have a degree-three row and column. Two of them cannot be in the same row, since then the physical degree-three line would have two covered ends, contrary to the [covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d). The same holds for columns. Thus these corners form a partial matching of the actual rows and columns, proving (1). The argument does not count all degree-three crossings indiscriminately.

## 2. Applying the quota at five unused lines

Use the [private-line bound and its model](https://github.com/mxym/math/commit/a2398ef2dfe96d5fb9dbf84ae535ee3a0e20c57d). With $e=n_1-126$, we have either $e=0$ and $6\le n_4\le12$, or $e=1$ and $n_4\in\{9,10\}$. The only change to its constraints is (1).

Point record 57, numbered from zero, is exactly type F. It has one isolated axis, two degree-two axes with word $33$, and four degree-three axes with word $233$. On the latter four axes the graph is 2-regular, hence a four-cycle. Each degree-two axis must join opposite corners of the four-cycle since the clean graph has no triangle. Each of the four cycle axes has exactly one remaining neighbour, so the two degree-two axes take the two different opposite pairs. This is precisely the stated graph. Conversely every point of that type has this record.

For each grid record choose a shared line of degree $d$. Its perpendicular triple $X$ and list $H$ of other shared parallel degrees give the two numbers in (1) as $m_3(X)$ and $[d=3]+m_3(H)$ in some order. Private parallels cannot contribute. The verifier checks the resulting minimum is independent of the chosen line and charges it only **once** on that grid. An empty shared-line list would contribute zero.

## 3. Six exact tests

Keep all 9,106 columns. The new model has 4,598 basic equalities and 14 upper bounds, plus equality rows fixing $e$ and, when specified, $n_4$. For a signed objective $q^\top w$, use the multiplier $y$ in caps.json on the system $Aw=r$ (equalities), $Aw\le r$ (upper bounds). The verifier checks zero multipliers on all inactive rows, nonnegative multipliers on all upper bounds, and the quantities below with $s=10^9$.

| $e$ | Fixed $n_4$ | Objective | Multiplier on (1) | $\min_j(A^\top y-sq)_j$ | $y^\top r$ | Strict target |
|---:|---:|:---|---:|---:|---:|---:|
| 0 | – | $-n_4$ | 60606000 | 997 | −6060090972 | $-6s$ |
| 0 | 12 | $-F$ | 0 | 920 | −3309136086 | $-3s$ |
| 0 | 12 | $F$ | 244283537 | 964 | 3592365573 | $4s$ |
| 0 | – | $F$ | 284377431 | 988 | 5997138408 | $6s$ |
| 1 | – | $-F$ | 0 | 974 | −1033576377 | $-s$ |
| 1 | – | $F$ | 254654403 | 949 | 4946396388 | $5s$ |

Since $w$ is nonnegative, $sq^\top w\le y^\top Aw\le y^\top r$. For $e=0$ the first test gives $n_4>6$, and the next two would give $3<F<4$ at $n_4=12$, impossible. The last three tests give the claimed bounds on the integer $F$.

## 4. Controls and replay

The three previous integer controls pass every previous row. In order $(e,n_4)$, their actual quota comparisons are $(0,7):24>19$, $(1,9):24>18$, $(1,10):16=16$. The last is a positive control of the strengthened relaxation, not a physical graph. Losing the second control does not rule out all cases at $(1,9)$.

Run with standard Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

The previous proof.json is used for its three controls only. The earlier seven tests are separately verified in the cited package. Optional discover.py uses SciPy to seek new multipliers and overwrites caps.json, so run it only in a scratch copy.
