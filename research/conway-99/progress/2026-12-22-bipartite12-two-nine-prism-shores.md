# Two nine-point shores over a bipartite twelve-site triangle-wing component

Zhang, Yongxian

**Theorem.** In any hypothetical SRG(99,14,1,2), let the three twelve-site wings of a triangle T contain a connected bipartite component S of order twelve in their induced cubic graph K. Let F be the sixty vertices disjoint from T and its neighbors. The six sites of either bipartition class of S support a triangular prism of nine pairs: each pair is the pair of S-parents of a different far site, and these are all the far sites whose two S-parents have that color. Denote those two nine-sets by P,N. Both induce the same number of edges e, with 9 ≤ e ≤ 13. The two shores have at most eight edges between them, in fact exactly 2e−18. Each shore has minimum degree two. No marking or rank hypothesis is needed. In particular this applies to the remaining 12+24 case on the same-phase j=4 A,A face, where the matching signs alternate on S.

**Two parents and the six labels.** Each wing vertex has one mate in its own wing, one neighbor on each of the other wings, a unique neighbor in T, and ten neighbors in F. Each far vertex sees two parents on each full wing. Within S the cross-wing matchings are bijections, so there are four sites per wing; the within-wing mates show each wing has two sites of each bipartition color. For distinct s,t in S the number of their common far neighbors is exactly

    m(st) = 2 − [s~t] − |N_S(s)∩N_S(t)| − [s,t in the same wing].

Summing over all unordered pairs gives 132−18−36−18=60. The sixty nonnegative integer numbers d_S(x), x in F, sum to 120 and sum of their binomial coefficients C(d_S(x),2) is 60; hence every one equals two. Thus the m(st) are exact multiplicities of far parent labels.

The sibling standard-library verifier builds all sixteen normalized candidate marked matchings. Label each of X,Y,Z by 0,1,2,3, with X–Y and X–Z the identity. On X choose 0,1 on one side and 2,3 on the other; the X mate maps 0→2,1→3. On Y and Z the physical bipartition colors are opposite those of the same X label, hence either mate there is an arbitrary bijection between its two halves. The Y→Z permutation must exchange halves and is otherwise arbitrary. Reject only nonconnected candidates or an m(st)<0. The six survivors are listed below, encoding the Y and Z mate bijections by id (0) or swap (1), then the Y→Z permutation:

    0 0  3210
    0 1  3210
    1 0  3210
    1 1  2301
    1 1  2310
    1 1  3201

For each, the same-color labels are nine distinct pairs per color. The verify script checks each is a cubic graph whose six vertices split into two triangles; thus each is the triangular prism, regardless of the 99-graph completion. This conclusion concerns parent labels on S, NOT the induced graphs on the far P,N.

**Actual 18-site budgets.** Give S its ±1 coloring σ and extend by zero. Its sum on each wing is zero. Put r=1 on P, −1 on N and zero elsewhere. Since every far site has two parents in S, Aσ=−3σ+2r. Applying A and A²=12I−A+2J gives Ar=3σ+2r on all 99 sites. On either far shore each internal degree d is exactly two plus the opposite degree; the two internal edge totals are both e, cross total 2e−18, so e≥9.

Every one of the 24 remaining near sites and of the 42 other far sites sees equally many P- and N-sites; call the common count t. The 24 near t sum to 36 (each P-site has four near parents outside S). Within F each P-site has degree eight; the 42 far t therefore sum to 72−2e−(2e−18)=90−4e. Count all common neighbors of the 81 P×N pairs. T contributes nothing, and a site in S cannot meet both colors. The adjacency parameters and the formula above give exactly

    180−2e = ∑_{24} t² + ∑_{42} t² + ∑_{18} d(d−2).

The near sum of squares is at least 60 (sum 36 across 24 integer sites), the far term is at least 90−4e, and d(d−2)≥5d−12 for every integer d, since (d−3)(d−4)≥0. Since ∑_{18}d=4e, we get 180−2e≥16e−66, hence e≤13. This does not exclude a prism component or the final seven-type palette.


Independent check in JavaScript regenerated all sixteen normalized cases and the same six survivors; both parent-pair prisms passed in each. [Standard-library verifier](2026-12-22-bipartite12-two-nine-prism-shores.py).
