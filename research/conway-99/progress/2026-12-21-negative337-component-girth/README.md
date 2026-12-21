# Separated negative 337 components force short cycles

Zhang, Yongxian

Assume a hypothetical SRG(99,14,1,2) has no signed-unit 026. Let \(b\) be any true337 and \(N\) its 35 negatives. No \(\theta\) assumption or rank hypothesis is needed for these conclusions:

* With two negative connected components, the negative girth is at most seven.
* With three components, there are at least **four distinct** negative cycles of length at most six (strengthened in the last section).
* With one negative component, the negative girth is at most ten.

Thus in the all-triangle-free branch a three-component field contains at least four actual negative quadrilaterals, pentagons, or hexagons, counted without a disjointness assumption.

## Setup and exact walk bounds

By the prior [component theorem](../2026-12-20-conway-337-negative-density/COMPONENTS.md), every component meets the two positive roots at distinct sites and there are at most three components. By the [seven-site closure](../2026-12-20-conway-337-negative-density/COMPONENT-HEIGHTS.md) each component has at least eight sites. Negative degrees are \(2+\eta\), where \(\eta\) is the number of positive-root neighbors. There are exactly two degree-four negatives, sixteen degree-three negatives, and seventeen degree-two negatives. A component with \(n\) vertices and \(m\) edges has excess \(\rho=m-n=\frac12\sum\eta\ge1\) by the distinct contact sites. The total is \(45-35=10\).

For completeness, the two average-degree Moore bounds used here have a short walk proof. If a graph with minimum degree at least two has average degree \(d\), a uniformly sampled oriented edge is stationary for the process that chooses uniformly among nonbacktracking extensions. Let \(N_i(e)\) be the number of \(i\)-step extensions of that edge. The conditional entropy of \(i\) random choices, averaged over the initial oriented edge, is \(i\sum_v d_v\log(d_v-1)/(2m)\); the entropy from each edge is at most the logarithm of its number of possible extensions. Hence Jensen gives
\[
\mathbb E_eN_i(e)\ge
\exp\!\left(i\frac{\sum_vd_v\log(d_v-1)}{2m}\right)\ge(d-1)^i .
\]
For the second inequality use convexity of \(x\log(x-1)\) for \(x\ge2\), with second derivative \((x-2)/(x-1)^2\). The ball of walk length at most \(s\) rooted at a vertex has all endpoints distinct when girth is at least \(2s+1\); a collision yields a cycle of length at most \(2s\). The two trees of extensions of lengths \(0,\ldots,s-1\) off the two orientations of an edge are disjoint, with all endpoints distinct, when girth is at least \(2s\). Averaging gives respectively
\[
 n\ge 1+d\sum_{i=0}^{s-1}(d-1)^i,\qquad
 n\ge 2\sum_{i=0}^{s-1}(d-1)^i .
\tag{1}
\]
No regularity of the component is assumed.

For girth at least eight, the exact counts of nonbacktracking walks of lengths \(1,2,3,4\) are \(L,S_1,S_2,S_3\), where \(L=2m\) and, putting \(a_v=d_v-1\),
\[
\begin{aligned}
 S_1&=\sum_vd_va_v,\\
 S_2&=\sum_{(u,v)\in\vec E}a_u a_v,\\
 S_3&=\sum_v\Big(\sum_{w\sim v}a_w\Big)^2-\sum_v d_v a_v^2.
\end{aligned}
\]
For the last formula take the middle vertex of the length-four walk and an ordered distinct pair of its neighbors, then the available extensions at those two neighbors. The edge-root trees imply \(2(L+S_1+S_2+S_3)\le nL\). For girth at least seven the vertex-root balls of radius three imply \(L+S_1+S_2\le n(n-1)\). In a lower bound on \(S_2\) we may pair the list of all stubs, sorted by \(a_v\), with that same list in reverse order (the rearrangement inequality, dropping all adjacency constraints). A lower bound on \(S_3\) follows by distributing the integer sum \(S_1\) as equally as possible among the \(n\) terms inside its squares.

Every connected component of positive excess contains a subdivision of a theta graph, two cycles with one shared vertex, or two disjoint cycles with a joining path. Indeed take a minimal connected subgraph of cycle rank two; it has no leaves, and the total degree in excess of two is two. Suppressing its degree-two vertices leaves one branch vertex of degree four, or two of degree three, giving exactly these three options. In girth \(g\), a theta graph has three path lengths with each pair summing to at least \(g\), hence at least \(\lceil3g/2\rceil-1\) vertices. The two other cases are no smaller. In particular a positive-excess component has at least ten vertices in girth seven and at least eleven in girth eight.

## Two components

Suppose the negative girth is at least eight. Each component's \(n\) is at least 11. With \(d=2+2\rho/n\), the even bound (1) gives the following maximum excesses, checked by the displayed formula at consecutive integers (the right-hand side increases with \(\rho\)).
 
| smaller \(n\) | larger \(n\) | smaller cap | larger cap |
|--:|--:|--:|--:|
|11|24|1|9|
|12|23|1|8|
|13|22|2|8|
|14|21|2|7|
|15|20|3|6|
|16|19|3|5|
|17|18|4|5|

Only \(11/1+24/9\) or \(13/2+22/8\) can sum to ten. In \(11/1\) the component has exactly two excess degree units and distinct positive contacts, so neither can be a double contact at one site. Thus both degree-four vertices occur in \(24/9\). Its degree sequence is \(2^8,3^{14},4^2\). Its \((L,S_1,S_{2,\min},S_{3,\min})=(66,124,216,388)\) gives \(2(66+124+216+388)=1588>24\cdot66=1584\).

For \(22/8\), the possible degree-four populations are \(f=0,1,2\); the degree-two and degree-three counts are \(6+f,16-2f\). They give \(2(L+S_1+S_{2,\min}+S_{3,\min})=1376,1388,1408\), respectively, each exceeding \(22\cdot60=1320\). Thus there are no two components of girth at least eight.

## Three components and deletion

In girth at least seven, the odd bound of (1) gives the following possible three size partitions with positive excesses; the listed sums are the sums of the three separate integer caps:
\[
(10,10,15):6,\quad(10,11,14):7,\quad (10,12,13):6,\quad
(11,11,13):7,\quad (11,12,12):6 .
\]
In particular girth at least seven is impossible with three unmodified components.

More strongly, suppose there were at most two distinct cycles of length at most six. Delete an edge of each such cycle that survives, one at a time. No deletion disconnects its component, and no new cycle is created. At most two deletions leave total excess at least eight. The 2-core of a residual positive-excess component is still connected with that excess and minimum degree two. It uses no more than its original vertex set, and has maximum degree four and at most two degree-four vertices. If all three residual components have positive excess, the preceding girth-seven size caps still give sum at most seven (smaller core size can only weaken an excess cap). If two have positive excess, their cores have sizes at least ten, total at most 27 because the remaining original component occupied at least eight, and the same odd bound gives a maximum sum seven: at total 27 the splits \(10+17,11+16,12+15,13+14\) give respective caps \(7,7,6,7\). Components of nonpositive excess cannot help that sum. If just one has positive excess, its core has at most 19 vertices, so by the odd bound the only candidate with excess at least eight is \(n=19,\rho=8\). At \(f=0,1,2\) degree-four vertices, the exact vertex-root inequality above would require \(348,350,352\le19\cdot18=342\), respectively. This too is impossible. All cases contradict the residual total excess at least eight, proving at least three short cycles.

## Connected case

With a single component the average degree is \(18/7\). Girth at least eleven would give
\[
35\ge 1+\frac{18}{7}\sum_{i=0}^{4}(11/7)^i>35
\]
by the odd bound, a contradiction.

The accompanying standard-library checker evaluates the few finite numerical comparisons from the proof as rational numbers or integers. No graph or program-generated adjacency has been assumed. Run `python3 verify.py`; the exact replay was independently reproduced.

## Stronger core consequence: at least four short cycles in a three-component shore

The [component-height theorem](../2026-12-20-conway-337-negative-density/COMPONENT-HEIGHTS.md) in fact says **each positive root has at least two neighbors in every negative component**. Thus every original component has \(\rho\ge2\), not merely the distinct-contact bound \(\rho\ge1\). In the two-component girth-eight proof above this already rules out the \(11/1+24/9\) option, though the numerical edge-root proof of that option also remains valid.

For girth at least seven, the same exact vertex-root inequality \(L+S_1+S_2\le n(n-1)\) further eliminates these coarse Moore endpoints (columns correspond to 0,1,2 degree-four vertices if realizable):
 
| \(n,\rho\) | lower bounds on \(L+S_1+S_2\) | \(n(n-1)\) |
|---|---|---|
| \(11,2\) | \(114,120,126\) |110|
| \(14,4\) | \(192,194,196\) |182|
| \(17,6\) | \(272,274,276\) |272|

The remaining equality in \(17,6\) has maximum degree three and a degree-two vertex (five degree-two, twelve degree-three). Its radius-three ball rooted at a degree-two site has at most \(1+2+4+8=15<17\) vertices. The exact vertex-root inequality came from summing this bound over all roots; if a single ball is smaller than 17, the inequality is strict. The apparent equality is therefore impossible too.

Suppose now a three-component shore had at most three distinct cycles of length at most six. Delete an edge from each surviving short cycle until none remain (at most three deletions, always from a cycle), preserving the original components and residual total excess at least seven. At most one component can become nonpositive in excess, since making any original component nonpositive uses at least two deletions. As in the preceding proof, pass positive-excess components to their 2-cores.

If all three cores have positive excess, the old five splits of total 35 suffice to bound all possibilities by monotonicity in total size. The only two coarse cap-seven splits were \(10+11+14\) and \(11+11+13\); these are reduced by the new \(11,2\) and \(14,4\) exclusions. Hence positive excess sums to at most six. If exactly two cores have positive excess, their total size is at most 27. The refined upper caps for sizes \(10,\ldots,17\) are \(1,1,2,3,3,4,5,5\), a nondecreasing list, so test only the splits of total 27. The caps on \(10+17,11+16,12+15,13+14\) are \(1+5,1+5,2+4,3+3\), respectively, all six. A nonpositive third component cannot increase the total excess. Both cases contradict residual total excess at least seven.

Therefore a three-component 337 negative shore contains **at least four distinct cycles of length at most six**. In the all-\(\theta=0\) case these are actual squares, pentagons or hexagons; in girth at least six all four are induced hexagons. No rank or absence of any extra marking beyond 026 is needed.

