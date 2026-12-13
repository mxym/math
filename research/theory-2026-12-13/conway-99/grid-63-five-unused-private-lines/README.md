# Five unused lines: exactly two private-line counts remain in the relaxation

Suppose an SRG$(99,14,1,2)$ has exactly 63 induced three-by-three rook grids. A triangle line has degree $d$ if it occurs in $d$ grids, and $n_d$ counts these lines. If $Z=n_0=5$, then the following alternatives are necessary:

| Private lines $n_1$ | $n_4$ |
|---:|:---|
| 126 | $6\le n_4\le12$ |
| 127 | $n_4=9$ or $10$ |

In particular $e=n_1-126\le1$. Three integer controls of the relaxation meet the two displayed private-line counts, not necessarily every $n_4$. No graph is constructed or excluded by their existence. The case $Z=5$ and the 63-grid bound remain open for attainment.

## 1. Reusing the unmarked count

The [signed covered-ends bound](https://github.com/mxym/math/commit/3e46b7dd73efc6d6c801f97b8644a284219c4851) gives $0\le e\le2$ and no marks. We use §§1–2 of the [unmarked path count](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7), **not** its numerical conclusion or its six-unused-line or one-excess-line restrictions. We include the same signed physical-line input files and use the same no-mark path arguments: old charges at fixed starting grid and terminal line do not repeat; there are at most two perpendicular-perpendicular C* paths there and at most one with an old charge, possible only with A1 or B. On ordered cores with high first and last lines and degree-two middle line, reversal of conflicts forces the positive difference of retained start counts to be isolated. These statements require no marks, not a particular $Z$ or $e$, and count only paths on actual grids. Thus the same load, proj and single inequalities apply, two per terminal degree $3,4$, with terminal capacity 63. No disjointness of degree-four lines is assumed.

Here are all changes and reductions.

* Keep all unmarked points and unmarked grids of excess at most **two**. A private line belongs to one grid, so $e$ is the sum of the excess of private lines over two per grid. This allows two different grids each with three private lines, or one with four, as well as smaller excess. A physical shared line has distinct grids as rows. Keep positive entries only, and in an assignment allow up to **two rows** with $m_1(X)+2-|H|>2$, where $X$ is its perpendicular triple and $H$ its list of other shared parallel degrees. This counts private lines on that grid. The two-row test is only a relaxation if their total excess would exceed two. Do not require any partner to be present or unique. No marked-seat or payment records are needed in the absence of marks.
* As in the unmarked count, delete columns touching a zero-right-side equality whose remaining nonzero coefficients have just one sign; take simultaneous rounds. The original 126,390 columns become $12433\to11093\to8772$: 67 points, 46 grids, 456 line and 8,203 assignment columns. Include the same degree-two tickets and all their compatible orderings. This yields 9,106 columns. Set the unused-axis count to $3Z=15$, not 18.
* Use the seven covered-end subset bounds of the signed count for the remaining words $222,223,233$. These unsigned words are the only ones possible at covered ends in this no-mark domain. In the zero-based point numbering, columns 31 and 59 supply one $222$ each, 53 and 54 supply two $222$ each, 56 supplies two $223$ and 57 supplies four $233$. All others supply none. These are checked from actual axis neighbourhoods. For each nonempty subset, subtract one per physical degree-three line with **any** point word in that subset; subtract nothing on its assignments.
* Record $b$ as the count of point column 31. This is exact type B in the [earlier A1 note](https://github.com/mxym/math/commit/88c16b2): the four degree-two axes have neighbour-degree pairs $14,34,34,34$, the unique degree-three axis has word $222$ and the unique degree-four axis $2222$. The remaining axis has degree one. Thus the degree-four axis is adjacent to all four degree-two axes, the degree-three axis to the three with pair $34$, and the last degree-two axis to the degree-one axis. In particular the edges are exactly $02,03,04,12,13,14,05,56$ after relabelling. The count is identified by an exact point record, not a degree sequence alone.

The basic system has 4,598 equalities and 13 upper bounds with right side zero. Code variable eq includes an index for e; domain removes it for the basic system, and adds it back only in fixed-$e$ tests. At fixed $n_4$ add that equality as well.

## 2. Exact integer certificates

Use $Aw=r$ on equalities and $Aw\le r$ on upper bounds, for nonnegative count vectors $w$. In each test let $q^\top w$ denote the signed objective. Multipliers $y$ are signed on equalities, nonnegative on upper bounds and zero elsewhere. With $s=10^9$ the table shows $\min_j(A^\top y-sq)_j$ and $y^\top r$, and the strictly larger comparison target.

| Fixed $e$ | Fixed $n_4$ | Objective | Minimum | Right side | Target |
|---:|---:|:---|---:|---:|---:|
| – | – | $e$ | 948 | 1551575901 | $2s$ |
| 1 | – | $-n_4$ | 973 | −7989351847 | $-7s$ |
| 1 | – | $n_4$ | 969 | 10894792976 | $11s$ |
| 0 | – | $-n_4$ | 974 | −5999484972 | $-5s$ |
| 0 | – | $n_4$ | 958 | 12019771386 | $13s$ |
| 1 | 8 | $-b$ | 984 | −7470075209 | $-7s$ |
| 1 | 8 | $b$ | 985 | 7588748296 | $8s$ |

Always $s q^\top w\le y^\top Aw\le y^\top r$. First $e<2$ without a split. For $e=0$ we have $5<n_4<13$, and for $e=1$ we have $7<n_4<11$. The latter case with $n_4=8$ forces $7<b<8$, impossible by integrality. No constraint on $b$ from any 64-grid calculation has been used.

The nonnegative integer controls satisfy all the inequalities and equalities at their parameters. Their $(e,n_3,n_4,b)$ are $(0,38,7,7)$, $(1,35,9,9)$ and $(1,33,10,10)$. They are controls of this model only.

## 3. Replay

Run with Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

Optional discover.py uses SciPy to search for multipliers and integer controls; run it in a scratch copy only, as it writes proof.json. No numerical optimization status is used by the verifier.
