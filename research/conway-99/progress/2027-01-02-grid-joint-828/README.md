# Counting grid-path collisions at their marked endpoints

Zhang, Yongxian

Let G be the number of induced three-by-three rook grids in an SRG(99,14,1,2). For each of its 231 triangles L let d(L) be the number of grids containing L. Independently of rank, symmetry, and the presence of any short field,
~~~
K = Σ_L d(L)² ≤ 828,        and K ≤ 826 if G ≤ 62.
~~~
This improves the [two prior bounds 830 and 828](../2026-12-28-grid-joint-830/). As K=6G+2Dg for the number Dg of unordered line-sharing grid pairs, the [literal 042 identity](../2026-12-27-native042-grid-incidence-stock/) gives, in the notation of the [whole-rank price](../2026-12-31-whole-026-fano-ordinary/),
~~~
ℓ = 3696 − K − b₁ − 4b₂ + H₃ ≥ 2868 − 4I − J.
~~~
Here I,J count original genuine 339s with zero and one positive edge, respectively. For G≤62 one can use 2870 instead of 2868. This replaces the old 2866 reserve; the gains are not additive. No exclusion of a complete rank or proof of attainability is claimed.

## Price a collision at the other end

Use the definitions and path-intersection proof of [pairs.md §§1–5](../../grid-bound-64/pairs.md). The targets may be **any subset of high lines**, i.e. of lines of grid degree ≥3. Indeed we are just restricting the terminal or first-step line being counted; neither the shared intermediate lines nor the admitted paths change. We use the two targeting rules d∈{3,4,6} and d∈{4,6}. They give two inequalities on the same graph, not two disjoint demands.

Write h(Q) for the number of targets in a grid Q, m(Q) for its number of marked corners, τ(x) for the number of triangles of the clean graph at a point x, and c(x) for its number of distinct edges contained in those triangles. Thus a marked incidence (Q,x) corresponds to one such edge, which may lie in more than one clean triangle. In place of the original total loss bound 3Στ use
~~~
             Σ_x [ 2τ(x) + (3τ(x)−c(x)) ] + Σ_{Q:h(Q)=3} m(Q).        (1)
~~~
To see this, the only remaining repetitions in the proof of pairs.md are A against A in its §4, with start grid G₀, distinct first grids E,E′, and a common last grid P. This includes the overlap of a first-step target and a terminal: the two paths through P are available even though one target was counted before the final step. The parallel-block case cannot repeat a high target. In the other case E and E′ meet in a line D. The two starting lines and D make a clean triangle at x in G₀; the two exit lines and D make another at y in P. A collision configuration is counted once for these two competing routes, not once per possible target. The loss for it is at most h(P). A marked grid has at least three private lines, by the unrestricted two-private no-mark result used in the prior bound. Thus h(P)≤3.

The old proof assigns this charge at x, at most once per clean triangle. We may assign it at **y** instead. In fact the configuration reverses, swapping G₀ and P. At y the pair of grids E,E′ determines D, and x must be the unique other mark in each of E,E′; the two lines perpendicular to D there determine G₀. A different pair among the three grids at the same clean triangle cannot serve either: in a shared grid the second mark would have to be on two different lines through y, contrary to the collinearity of marks and the two-mark limit. This is a statement about the configuration, not an assumption that a particular high target occurs on the reverse path.

Pay two per clean triangle. Every remaining unit requires h(P)=3 at the marked incidence (P,y). For any one such incidence at most as many units are possible as there are clean triangles on its edge. The first is paid by m(P); all further units together at y are at most 3τ(y)−c(y), the exact number of edge occurrences in excess of one. This proves (1). As in the original proof it is safe to subtract a bound on pairwise repetitions even for higher multiplicities.

## Two projections of one incidence catalogue

Start from the [pinned six-line package](../../../theory-2026-12-13/conway-99/endpoint63-at-most-one-six-line/) and the same exclusions as in [the 830 proof](../2026-12-28-grid-joint-830/). In particular the A,C,D forbidden point types are excluded as exact shapes, not arbitrary subgraphs. For the second rule only, give a perpendicular of degree three the same target flag as one of degree two, preserving private, marked and unmarked distinctions. All actual degrees used in corner matches, multiplicities, parallel weights r and unmarked weights b stay unchanged. Every actual incidence still supplies one column of the corresponding kind in each projection. The two copies share point and grid columns exactly. They need not have independent realizations. The line, matrix and slot columns are kept separately for each rule. This relaxation needs no assumption of consistent pairings between the two sets of auxiliary columns.

Both path rows are doubled as in the original generator. Replacing 3τ by (1) adds 2(c−2τ) to each point coefficient and −2m to a grid coefficient when h=3. For G≤62 use 62 in the path rows, which only relaxes them since the number of targets is nonnegative. As previously, for any grid containing j>0 lines of degree six use the [degree-six tariff](../2026-12-27-native042-grid-incidence-stock/) with coefficient 6(Σd−16)+14j and upper bound zero. Its sum is nonpositive because the union of these grids has total excess at most −14 times the number of degree-six lines, and the sum of j is six times that number.

At [the 63-grid endpoint](../../../theory-2026-12-13/conway-99/grid-bound-63/), and only here, impose [no degree-six line](../../../theory-2026-12-13/conway-99/endpoint63-no-six-line/) and n₁+2n₀≤140 where nᵢ counts actual lines of degree i. This follows by adding [n₁+3n₀≤141](../../../theory-2026-12-13/conway99-three-unused-private-131/) and [n₁+n₀≤140](../../../theory-2026-12-13/conway-99/grid-63-at-least-91-shared-lines/) and rounding down after division by two. Each line appears at three points. No other endpoint rows are needed.

## Exact certificates

The objective counts each grid with weight the sum of its six actual line degrees, hence K. For each case the checker verifies all signs and multiplies 2,156 rows by integer weights. The smallest column surplus can be slightly negative. A graph uses at most 99+G+2(2·231+6G) columns with multiplicity: points and grids once, and in each copy at most one line and one matrix per physical line, together with at most six slots per grid. Subtract the minimum surplus times this upper bound. The resulting integer upper numerators at scale 10¹⁰ are:
~~~
case      minimum surplus    padded numerator     even upper bound
G ≤ 62          −38            8274824927856             826
G = 63          −69            8298951868833             828
~~~
K is even because d²≡d modulo two and Σd=6G. Run `python3 -IBu verify.py` in a full checkout, or pass the original `conway99-six-v1.tar.gz` as its only argument. The input generator and archive are hashed and all 32,721 columns are regenerated. The proof checker requires only Python's standard library, not an optimizer or a saved numerical basis.
