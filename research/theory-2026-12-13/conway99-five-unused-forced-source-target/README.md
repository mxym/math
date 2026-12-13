# A forced source and target at five unused lines

Let $\Gamma$ count induced three-by-three rook grids in an SRG$(99,14,1,2)$, and $Z$ count unused lines. A line is a triangle; its degree is the number of grids through it. At a point $x$ the seven axes are its incident lines. The clean graph on them joins axes contained together in a grid. Use $N_x$ for the clean neighbourhood.

For a line $L$ of degree three and $x\in L$, set
$$
 c_x(L)=\max_{U\ne L,\ U\notin N_x(L)} |N_x(L)\cap N_x(U)|,
$$
with empty maximum zero. A maximizing axis is a witness. Count a line if it has both a **source** $x$ with $c_x(L)=3$ and a **target** $y$ with $c_y(L)=2$.

**Theorem.** If $\Gamma=63$ and $Z=5$, the following are necessary:

1. At least **16 distinct lines** are counted. On each, the source and target are unique.
2. At least **four** counted lines have source of type F: the exact clean graph is a $K_{3,3}$ minus an edge, and an isolated vertex.
3. At least **one** counted line has source of type F and target of type 51: the exact clean graph at the target consists of a four-cycle with one leaf attached to each of two adjacent vertices, and an isolated vertex.

For every counted line the source witness and the target witness are unique, and the two nonroot points of each are matched by adjacency with those of the other. We do not require the sources of different lines to be different points. The specified F-to-51 matching is **not excluded** here. In particular this does not rule out five unused lines or 63 grids.

## 1. Why the three ends must be treated together

By the [private-line theorem](https://github.com/mxym/math/commit/d18b5ac7c4f543fe0a849dc5953658cb475693d3), every grid has exactly two private (degree-one) lines. They are one per direction: if one direction has none the other has three, by the general four-line restriction of [pairs.md §1](https://github.com/mxym/math/commit/b0aab90e4c405de4cf50f34201ca465a470cd9f8). There are no marked corners, so the clean graphs are triangle-free. In particular the degree of an axis agrees with its number of clean neighbours; this last equality already follows from the uniqueness of the grid on a clean pair.

For each degree-three line $L$ and point $p\in L$ write $w_p$ for the sorted word of the three perpendicular degrees at $p$ on the three grids of $L$. Write $r_p$ for the number of entries of $w_p$ at least two. Every clean neighbour shared with a witness has degree at least two. Hence $r_p\ge c_p(L)$. Summing $r_p$ over the three points gives **six**, since each of the three grids has two nonprivate perpendiculars. The only sorted profiles are $033,123,222$. A source therefore permits at most one target, since $3+2+2>6$. There is at most one source, even without these profiles, by the [covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d).

Now use the [direct-match theorem](https://github.com/mxym/math/commit/970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc), for **each** counted line and **any** pair of witnesses $U,V$ at its source and target. The two other points of $U$ must match the two other points of $V$. Fix $U$. A nonroot point $u$ of it already has $x$ as one of its two common neighbours with $y$: $u$ is nonadjacent to $y$ since $x,y$ have only their third point of $L$ as common neighbour. Its second common neighbour with $y$ is therefore determined and must be its matched point on $V$. This determines $V$, because an edge on $y$ is in a unique triangle. Fixing $V$ gives uniqueness of $U$ in the same way. This last argument does not assert that a degree-three line with no source must have unique witnesses.

## 2. Recognizing the exact point graphs

Two endpoint labels used below suffice to recognize the indicated types. Word digits are written without punctuation.

* For a source with word $233$, the point table gives record 57 only. As in the [type F quota proof](https://github.com/mxym/math/commit/ec5effe6aec386d7e668e31e077ad0330d592749), its four degree-three axes of word $233$ form a four-cycle. The two degree-two axes each attach to an opposite pair, using complementary pairs by the degrees. The seventh axis is isolated. This is precisely F; conversely all four degree-three axes of F are sources of word $233$.
* For a target with word $123$, the point table gives record 51 only. Its two degree-three axes with word $123$ are adjacent. Its two degree-two axes have word $23$, so they are adjacent to each other and each attaches to a different degree-three axis. The two remaining incidences at the degree-three axes give separate leaves, and the seventh axis is isolated. Conversely in this graph each degree-three axis has word $123$ and shares its two nonprivate neighbours with the opposite vertex of the four-cycle; the private neighbour precludes $c=3$. The witness has degree two.

The recognition uses the **words**, not only the degrees. To see why the table applies, link.py goes back to every surviving clean graph in the underlying point enumeration, skipping degree six and triangles under the hypotheses of the private-line theorem. It recomputes the old point key: the multiset of shared degrees with their neighbour words, clean corner degree pairs with mark bit, isolated count, grid count and triangle count. For every graph of each retained key it records, **once per degree-three axis**, the label
$$
 (w,\ k,\ h,\ B).
$$
Here $k$ is the largest overlap at least two, or zero when all overlaps are less than two. The number $h$ counts all other non-neighbour axes with overlap at least two. The sorted list $B$ gives just the degrees of axes attaining $k$ among these $h$. Hence $k=2$ or 3 distinguishes precisely the targets or sources, respectively, while $k=0$ means $c\le1$. It is $|B|$, not necessarily $h$, that counts witnesses when $k\ge2$. In particular the record 57 source label has $h=2$ but only one witness attaining three.

All 67 point records are attained in this enumeration and the sorted **multiset** of labels is invariant for each key, verified by assertions. The assertions also check the two recognition statements for every label occurring. No axis with repeated label is deduplicated in a point's contributions.

## 3. Matching actual line occurrences

Begin with the 3,584-column system of the private-line theorem, its 5,186 equalities and 14 upper bounds. The files position.py, priced.py, pairs.py and target.py are unchanged. Set the excess $e=0$ by one more equality. Also impose the [general quota](https://github.com/mxym/math/commit/ec5effe6aec386d7e668e31e077ad0330d592749)
$$
 4F\le \sum_G\min(\#\text{ degree-three rows of }G,\#\text{ degree-three columns of }G).
$$
Here $F$ counts points of that type, not their axes.

Add an equality per axis label (19), supplied by the point records of §2. A physical line of degree three gives three perpendicular triples, one per grid. Each has exactly one 1 by §1. Supply a second kind of equality (43) from the old line records with this property, indexed by the multiset $W$ of the three **point words** on the line. Records with the wrong number of ones need not supply any such count, as a real graph cannot use them. These records were not used to discard any other columns.

For each such $W$ choose one possible label of the given word at each of its three positions. Use all combinations, quotienting only by sorting the three resulting labels. Forgetting the order loses nothing: the new constraints do not inspect the relative order of the grids on that line. Discard the choice if it has two or more sources. If it has both a source and a target, the target must have $h=1$ by uniqueness in §1 (at a target all $h$ choices attain two). The asserted at-most-one target in the presence of a source also follows from §1. A retained column consumes one $W$ and the three specified axis labels, with multiplicity. Each real degree-three line supplies and uses exactly one such record. No line of a different degree enters the new equalities.

This adds 237 columns, of which 60 count a source-target pair. On each such column score one in objective 0; score one in objective 1 if the source word is $233$; score one in objective 2 if in addition the target word is $123$. All other scores are zero. Thus each objective counts distinct physical lines as stated, not choices of matches, page orderings or multiple witnesses.

## 4. Three integer certificates

There are 3,821 nonnegative columns, 5,249 equalities and 15 upper bounds with right sides $b$. Write $A$ for the matrix and $q$ for a score vector. The multipliers $y$ in dual.json are signed on equalities, nonnegative on upper bounds, zero elsewhere. At $s=10^9$ direct multiplication gives:

| Score | $\min_j(A^\top y+sq)_j$ | $y^\top b$ | Strictly below |
|---|---:|---:|---:|
| All | 936 | −15699267195 | $-15s$ |
| F source | 891 | −3139586358 | $-3s$ |
| F to 51 | 939 | −185185632 | $0$ |

For actual counts $w$ we have $-s q^\top w\le y^\top Aw\le y^\top b$. The integral scores therefore satisfy the theorem. No approximate optimizer result is used in this implication.

Two integer positive controls satisfy every row, with scores $(25,9,6)$ and $(29,14,3)$, both at four F points, three points of type 51 and nine degree-four lines. They are controls of the necessary count system only, not physical graphs.

Replay with Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

The optional discover.py uses SciPy and overwrites files; use only on a scratch copy. Its bounded control searches need not return identical vectors; exact checking uses the saved vectors, independently of how they were found.
