# Four unused lines: at most three excess private lines

Suppose an SRG$(99,14,1,2)$ has $\Gamma=63$ induced three-by-three rook grids. A line is a triangle, its degree is its number of grids, and $n_d$ counts lines of degree $d$. Write $Z=n_0$ and $e=n_1-126$.

**Theorem.** If $Z=4$, then $0\le e\le3$. In particular, if there is any marked corner, then $e=3$, there is just one marked point with one triangle in its clean graph, its three marked grids each have three private lines, and each other grid has exactly two.

This does not exclude $Z=4$, the marked alternative or 63 grids. The proof retains marked corners; it uses **neither** the two-turn C+ count **nor** a requirement of one private line in each grid direction.

## 1. Marks and the cases to check

Use the [signed physical-line count](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §§1–4, and the [covered-word count](https://github.com/mxym/math/commit/3e46b7dd73efc6d6c801f97b8644a284219c4851). The latter gives $e+3Z\le17$, so $e\le5$. The possible line degrees are $0,1,2,3,4$. A **private** line has degree one, a shared one degree at least two.

At a point $p$, two incident lines (axes) are joined in the clean graph when they lie in a common grid. Each clean edge determines a unique grid. A grid corner is marked if this edge belongs to a triangle in the clean graph. Count such a grid-point occurrence only once even with multiple witnessing triangles. Let $g$ count grids having at least one mark, $m$ count all marked corners, and $\tau$ count all clean triangles at all points. Each grid has at least two private lines, and a marked grid at least three, giving $g\le e$. There are at most two marks on a grid and if two, they are adjacent.

For clarity, the argument in [the earlier marked-grid proof](https://github.com/mxym/math/commit/06af37b74afc7cf545bc1a50930a15e58f70eef6), §§2–3, up to the point-count and triangle-overlap statements only uses $g\le5$, not its numerical inequality for 64 grids. Here is the argument in this setting.

At any marked point choose a clean triangle. Its three edges give three distinct grids marked there. Three marked points would give nine chosen occurrences on at most five grids, requiring at least four repetitions. Each pair of points must occur together in a chosen grid, since otherwise each repeated grid would need one of the third point's three occurrences. Thus each pair is adjacent, by the two-mark rule, so the three points form a line $L$. Any grid containing two of them contains $L$ by uniqueness of the triangle on an edge. Each chosen clean triangle therefore involves axis $L$, hence exactly two of its three grids use $L$. The six occurrences on $L$ require at least three grids. The three off-line occurrences need three further different grids, since sharing a grid would force it to contain $L$. This is impossible.

If there are two marked points and one has more than one clean triangle, that point uses at least five marked grids, exhausting the budget. The other point's three chosen grids would all contain the first point and thus their common line, impossible for three edges of a clean triangle. So with two points each has exactly one triangle, giving $m=6$; with at most one point trivially $m\le5$. Thus **$m\le6$**. With $g\le3$ there can be only one or zero marked points: two triples could not coincide on all three grids by the same common-line argument. In this case $m\le3$ and $\tau\le1$. With $g=4$ there must be two points and $\tau=2$, since two triangles at one point use at least five grids and a single triangle there gives exactly three.

The five certificate domains are therefore:

* Case 0: $e=5$, $m\le6$.
* Case 1: $e=4$, $g\le3$, $m\le3$, $\tau\le1$.
* Cases 2, 3 and 4: $e=g=4$, $m=6$, $\tau=2$, partitioned by the degree $d=2,3,4$ of the common line of the two marked points, respectively.

All five fix $3Z=12$. Ruling them out proves $e\le3$. Any mark then needs at least three marked grids, forcing $g=e=3$ and the equality case of the private-line budget, proving the extra statement.

## 2. Signed end labels on the same physical line

Start from the 126,390 columns, 4,392 equalities and 34 upper rows of the covered-word proof. The four Python dependency files and cost1.json are unchanged. Extend the two-sided registration of the [crossing proof](https://github.com/mxym/math/commit/6e0b087f520a360dd8f886994484a9b4cbae8222) as follows. We permit arbitrary available signed triples and **do not** apply its $033/123/222$ profile restriction.

At an end $p$ of a degree-three line $j$, the **word** $w_p(j)$ lists the three perpendicular degrees in sorted order, negating them separately where the corner at $p$ is marked. For every other axis $u$ not joined to $j$ take the size of the intersection of their clean neighbourhoods. Record the word, the largest such overlap $k$ (zero if none reaches two), and the number $h$ of overlaps reaching at least two. Test these quantities on actual clean graphs before merging. The checker verifies that every one of the 125 old point keys receives just one multiset of these labels. Each point record supplies its label counts once per degree-three axis. There are 40 different labels.

On a single physical degree-three line, there is at most one end with $k=3$ by the [covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d). If there is such an end, **each** other end with $k=2$ must have $h=1$. Indeed §§2–4 of the [direct-match theorem](https://github.com/mxym/math/commit/970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc) use no assumption on the marks. For arbitrary witnesses at the two ends their nonroot pairs must match by adjacency. Fix the witness at the overlap-three end $x$. A nonroot point of it is not adjacent to the other end $y$ of the line, and already has $x$ as a common neighbour with $y$. Its second common neighbour with $y$ fixes the matched point, and hence the witness axis at $y$ by uniqueness of triangles. All $h$ choices at a $k=2$ end are witnesses, proving the condition. No restriction to one such end is imposed.

A physical line record of degree three has a multiset $V$ of its three endpoint words and a multiset $W$ of its three signed perpendicular triples, one per grid. For each $V$ try all compatible endpoint label triples, up to ordering the three points by label. For each label take every actual point graph realizing it and every permutation of the three clean neighbours of the corresponding axis. Record the ordered signed degrees together with the full signed words of the crossing axes wherever their degree is three. Take all combinations of the three endpoint lists in **one common order of the three grids**. The first point's signed degrees may be sorted by renaming the grids, with ties retained. Reading down each grid position now gives a signed triple; the three sorted triples must give $W$ for an available physical line.

For each grid position with a degree-three crossing, issue a ticket consisting of:

* the sorted signed perpendicular triple on this grid;
* the sorted multiset, one per degree-three crossing there, of ordered word pairs $(w_p(j),w_p(i))$ for the actual perpendicular $i$ at the same point $p$, **except** that at a marked crossing the pair is replaced by $((),())$.

This last placeholder forgets word information at the marked corner; the mark and its multiplicity are retained. Negative signs arising from other corners are retained in every word that is used. Each alignment consumes three endpoint labels and one original physical line ticket $(W,V)$, supplied by the corresponding original line column. It produces all of the crossing tickets above, including repeated copies. The 8,562 additional columns merge only registrations with equal summaries.

## 3. Signed grid registration

Return to the original grid candidates with their actual row and column degrees and mark sets. Keep the same filters as the prior model and reconstruct the old grid key; take the union of registrations over every realization of that key. A grid needing tickets has at least one degree-three row and at least one degree-three column. Compute the individual signed perpendicular triple on **each** of these lines. In particular we do not infer the signs on one parallel line from another.

In actual row order, pick a ticket of the corresponding signed triple for each degree-three row. Try all permutations of its word pairs in the degree-three columns. The pairs must be placeholders exactly at the marked intersections. Derive the column-side pairs by transposing this matrix and swapping the two entries at each crossing. Sort within each column and require availability with that column's own signed triple. Thus an unmarked intersection is checked at the same point from both sides; a placeholder stays a placeholder. All simultaneous choices are tried, even with repeated degrees. A registration consumes one grid of its original key and its row and column tickets, with multiplicity. Original grids needing no tickets are left unchanged. There are 2,621 grid registration columns and 137,573 columns in total.

This procedure uses the actual geometry only to obtain necessary linear equations. The reverse implication is not required: an integer solution of the count system need not be a graph.

## 4. Two exact reductions

### 4.1. A budget in cases 0 and 1

Write $A$ for the extended count matrix, with right side $b$. On original equalities take the old signed multipliers and on original upper rows their nonnegative multipliers from cost1.json. Extend by zero to every new row. With $s=10^9$ and $q$ the coefficient vector for $e+3Z$, the script verifies on **all** columns
$$
         v=A^\top y-sq\ge0,\qquad y^\top b=17704893636.
$$
Here the right side is evaluated before fixing any branch statistics. Consequently a nonnegative integral count vector $w$ in the indicated case would satisfy
$$
             v^\top w\le 17704893636-s(e+12).
$$
Remove a column only if its individual price exceeds the entire budget: 704893636 in case 0 or 1704893636 in case 1. Such a column cannot occur even once. This argument uses integrality at this step. It is not used in cases 2–4.

### 4.2. Four marked grids in cases 2–4

The two marked points $p,q$ have a common line $L$. Their two triples of grids overlap in exactly two grids $A,B$, both containing $L$. The other two grids $C,D$ are marked at $p,q$ respectively and do not contain $L$. They share no line: if they shared one it would not contain $p$ or $q$ since otherwise one satellite would contain $L$. The outside point $p$ would see a point on that line within $C$ and also see $q$ in $D$, contradicting unique projection to $D$. These are the general intersection facts used in the earlier marked-grid proof.

Because $e=g=4$, every marked grid has exactly three shared lines; each unmarked one has four. In each of $A,B$ the three shared lines are $L$ and the two perpendiculars at $p,q$ (each also occurs in its point's satellite). In $C$ the two shared lines at $p$ come from $A,B$, and similarly in $D$ at $q$. The four perpendiculars to $L$ at the two marked points in the centres are all distinct: the two through one point are different by the clean triangle, and a line through both points would be $L$. Thus a shared line has one of three roles:

1. $L$ itself has two marked grids, both with two marks on it, and degree $d$.
2. Each of those four perpendiculars lies in a centre and a satellite. It has just one marked end, with exactly two marked occurrences there; one of its negative entries is $-d$ from meeting $L$. At that centre it has exactly one other shared parallel, the perpendicular at the other point. It cannot occur in the other satellite, which would then contain $L$, nor the other centre, which already meets its centre in $L$.
3. Any remaining shared line can lie in at most one marked grid, as it misses the centres and the satellites have no common line. It has no negative entry.

This gives the filters in active. At each marked point require one triangle involving an axis of degree $d$. A double-mark grid needs a degree-$d$ line carrying both. On line records check the numbers of signed ends and their negative counts from the roles above. For an assignment on a shared line, one grid has perpendicular triple $X$ and other shared parallel list $H$. Its excess private count is $m_1(X)-|H|$: the other two parallel positions supply $2-|H|$ private lines. This excess is 0 or 1 and equals the indicator that this is a marked grid. Counting over the **whole physical line**, zero negative entries allow at most one such grid, four negative entries require degree $d$ and two double-mark grids, and two negative entries require two such grids and a row with first entry $-d$ and $|H|=1$. These conditions are only necessary; no uniqueness of a full registration is assumed.

### 4.3. Zero equations

In every branch delete any remaining column that has a nonzero coefficient on a zero-right-side equality whose remaining coefficients have just one nonzero sign. Repeat simultaneous rounds until stable. A nonnegative count vector must vanish on all such columns. No branch statistic with a nonzero right side is used for this deletion.

## 5. Integer contradiction and control

For each branch, fix the stated statistics as equalities or upper bounds as in §1, with $3Z=12$ in every branch. The checker calls one fixed statistic $f$ but it is an equality like any other: it is $e$ for the first two cases and $3Z$ for the last three. For the resulting equalities and upper rows, the multipliers in proof0.json through proof4.json are signed on equalities, nonnegative on upper rows, and zero on all other indices. Direct multiplication gives:

| Case | Surviving columns | Minimum column sum | Combined right side |
|---:|---:|---:|---:|
| 0 | 12,387 | 950 | −390798866 |
| 1 | 52,281 | 903 | −9562360 |
| 2 | 4,085 | 972 | −482601274 |
| 3 | 4,339 | 912 | −295038545 |
| 4 | 2,045 | 932 | −248812886 |

In every case this contradicts $0\le y^\top Aw\le y^\top b<0$ for the corresponding multiplier. Thus only $e\le3$ remains.

For contrast, a rational count vector at $3Z=12,e=g=m=3,\tau=1$ has support 144 and denominator 242870508. The checker tests all base and added matching equations and the 34 upper rows directly after clearing the denominator, without invoking any branch filter. It is not an integral vector or a graph.

Replay using Python 3.10+ and assertions enabled:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > actual.out
cmp check.out actual.out
~~~

The optional discover.py and control.py use numerical optimization to look for multipliers and a rational example and may overwrite files. They are not part of the verifier.
