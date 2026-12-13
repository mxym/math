# Signed covered ends at the 63-grid bound

Let $\Gamma$ be the number of induced three-by-three rook grids in an SRG$(99,14,1,2)$. A line is a triangle. Write $n_d$ for the number of lines occurring in $d$ grids, $Z=n_0$ for the number of unused lines and $e=n_1-126$ for the excess of private lines at $\Gamma=63$.

**Theorem.** If $\Gamma=63$, then
$$
                              e+3Z\le17 .
$$
In particular if five lines are unused, then $0\le e\le2$ and no grid corner is marked. This result does not exclude $Z=5$ or $\Gamma=63$.

## 1. One word for each covered end

Use the [signed physical-line count](https://github.com/mxym/math/commit/cad986def82369a1b27506c7489e5acf3434d8f1), §§1–4, with its cited inputs and **before** any endpoint reduction. In particular the allowed line degrees are $0,1,2,3,4$. No restriction on the number of unused lines, on intersections of degree-four lines, or on the absence of marks is imposed. The original upper rows load3, load4 and paid all have right side zero. The included pairs.py, target.py and priced.py are unchanged. We do not use a numerical bound on $e+Z$ or $e+3Z$ as an input.

At a point $x$ the clean graph joins two of the seven axes (lines through $x$) if they lie in a common grid. Each clean edge determines a unique grid through $x$; it is marked if it lies in a triangle of the clean graph. A degree-three axis $L$ has a **covered end** at $x$ if some different axis $U$ satisfies $N_x(L)\subseteq N_x(U)$. Count the incidence $(x,L)$ once, not once per witness. A degree-four $U$ and proper containment are allowed. By [the covered-ends theorem](https://github.com/mxym/math/commit/cce669ec6b6682e89c27d3b674f384032365a01d), a physical degree-three line can have at most one such end, without assuming absence of marks.

The word at $(x,L)$ is the sorted triple of the degrees of its three clean neighbours, negating a degree precisely when the edge to that neighbour is marked. This is exactly the point column in the signed physical-line count: in each grid on $L$ the other line at $x$ is the corresponding clean neighbour. The following list of possible words for covered ends is obtained from **all** original admissible point graphs, not merely from their degree sequences.

| Identifier | Word |
|---:|:---|
| 1 | $(-4,-3,2)$ |
| 2 | $(-3,-3,2)$ |
| 3 | $(2,2,2)$ |
| 4 | $(2,2,3)$ |
| 5 | $(2,3,3)$ |

For clarity, cover.py recomputes the point key (sorted signed axis data for shared axes, corner multiset with mark bits, number of unused axes, grid count and triangle count). Before merging it computes the multiset of covered words by testing actual neighbourhood inclusions. The verifier checks every one of the 125 old point records is reached and that its multiset is unambiguous. The only nonempty multisets, written as strings of identifiers with multiplicities, are:

| Zero-based point column | 9 | 80 | 105 | 106 | 109 | 110 | 111 | 112 | 114 | 116 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Covered words | 4 | 3 | 33 | 33 | 44 | 5555 | 11 | 22 | 3 | 2 |

## 2. Capacity on physical lines

For each nonempty subset $S\subseteq\{1,2,3,4,5\}$ let $B(S)$ count covered incidences whose word has identifier in $S$. Let $L(S)$ count physical degree-three lines whose three point words include at least one of these words, **whether or not** it is covered. Then
$$
                               B(S)-L(S)\le0 .
$$
Indeed, the map taking an incidence to its line is injective on all covered ends. Each such line is included on the right for this $S$ by the signed column identity. Thus the coefficient on a degree-three line record with word multiset $V$ is minus one if $V$ contains any word of $S$, zero otherwise. In particular a repeated word or several matching words do not yield extra capacity. Point records contribute the count with multiplicity from the table above. All other records, including assignments of partner lists to the same physical line, have coefficient zero. There is no disjointness assumption between different subsets; these are 31 simultaneous inequalities on the same counts.

## 3. Exact certificate and contrast

This gives 4,392 equalities, 34 upper bounds and eight inactive statistics on all 126,390 original columns. Write $Aw=r$ on the equalities and $Aw\le r$ on the upper bounds. For $q^\top w=e+3Z$ use the sum of the e and Z3 rows, since unused axes are counted at three points. The multiplier vector $y$ in cost1.json is signed on equalities, zero on the unused statistics and nonnegative on upper bounds. Its only nonzero upper multipliers are:

| load3 | load4 | paid | $S=\{1,5\}$ | $S=\{1,4,5\}$ | $S=\{1,3,4,5\}$ |
|---:|---:|---:|---:|---:|---:|
| 991630 | 11461512 | 34385535 | 121315703 | 7479787 | 167817108 |

With $s=10^9$ the verifier computes
$$
 \min_j(A^\top y-sq)_j=969,\qquad y^\top r=17704893636<18s .
$$
Thus $s q^\top w\le y^\top Aw\le y^\top r$ for the nonnegative counts $w$. Integrality proves the stated bound. Each grid has at least two private lines, each marked grid at least three. Hence $e$ is nonnegative and at least the number of marked grids. At $Z=5$ there are at most two marked grids, but any marked edge witnesses a triangle whose three edges give three distinct marked grids through that point. A grid uses only two axes there, so it cannot serve two of the edges. Consequently there are no marks in this case.

The 78-column rational control (denominator 104680) satisfies all 4,392 original equalities and all three original upper bounds at equality. Its $e+3Z=2082717/104680$ exceeds 18 and it violates 16 subset inequalities; check.out lists all of them. This is a control for the earlier **linear relaxation**, not a graph. It has positive marked-grid count.

## 4. Replay

Use Python 3.10+ with assertions enabled, no optimizer or external libraries:

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

The geometric theorem and underlying signed count have separate proofs linked above. The script discover.py is optional numerical exploration using SciPy, not part of the proof; run it only in a scratch copy since it writes cost1.json.
