# Every positive root of a unit 232 hits every negative cycle; a genuine 022 receiver test on forced sites

Zhang, Yongxian

Assume independent positive roots for a genuine 232 and absence of genuine (not necessarily raw) 026. For every one of its five positive roots p, deleting the eight negative neighbors of p from its 27-site negative graph leaves an induced **forest on nineteen sites**. This is stronger than meeting each cyclic *component*: a cycle missed by p is forbidden even inside a large component with other branches touching p. The hypotheses apply in particular to the exactly-seven rank-38 face. The test at the end works directly on the signed 022 board and the proposed center pair, before treating an arbitrary 232 as a usable ticket.

## A single fixed station witness excludes every longer missed cycle

Use the notation and [small cycles and whole-component proof](https://github.com/mxym/math/commit/640abf5a416c1e640089b3f60f0bab99f3fa14ea). Any missed cycle has a shortest cycle on the remaining negatives, and that cycle has no chord. Lengths 3,4,5,6 have already been excluded on these precise hypotheses. Let C be an induced cycle of length k≥7, t the number of negative edges leaving it, and h the number of these edges ending in the eight negative neighbors H of p. The six other neighbors Z of p are zeros and A is the set of the four other positive roots. Let e be the edges inside Z, and a the edges from A to H. As in the cited proof there are 6−2e H-to-Z edges, 1+e H-to-H edges, and 8−a Z-to-A edges.

For s on C let t_s be its extra negative degree outside C. Its number of A-neighbors is 2+t_s, since its negative and positive degrees agree and it misses p. The four A-sites have at most 12 common-neighbor incidences from their six pairs. Therefore
    k+2t ≤ ∑_(s∈C) binomial(2+t_s,2) ≤ 12.
This bounds k≤12, t≤floor((12−k)/2), and 0≤h≤t. The number of C-to-Z edges is 2k−h from the two p-common neighbors of each ring site. The negative sites R outside C∪H, numbering 19−k, have total degree 32−a−2k−t in the negative graph. They must pay 6+a−2e−h edges to H and t−h to C. Hence a+k+t−h≤13+e.

Take just one actual integer field F=2D_C+D_A+D_Z, where D_X is the sum of the station fields (3I−adjacency)e_x over X. Its charge is 2k+10. We have D_C²=2k²+7k, D_C·D_A=−6k−7t and D_C·D_Z=−2k+7h. Its square is
    8k²−4k+298−14e+14a−28t+28h.
Its coordinate sums on seven disjoint parts are as follows:
   
|part|size|sum of F coordinates|
|:--|--:|:--|
|C|k|−2k−t+h|
|{p}|1|−6|
|H|8|−a−6+2e−2h|
|A|4|4+a−4k−2t|
|Z|6|10+a−2e−4k+2h|
|R|19−k|−64+2a+4k−2e−t+h|
|remaining zeros|61|−11(2k+10) minus the six preceding sums|

For example the counts from R to C, A, and Z are respectively t−h, 32−a−2k−t and 32−2k−a+2e+h. These give the sixth line. On each part a balanced integer distribution minimizes the squared norm. Over all 517 tuples satisfying the displayed bounds with e∈{0,1,2,3}, a∈{0,...,8}, the resulting lower bound strictly exceeds the explicit squared norm. This uses no external solver or guessed graph. For comparison, the remaining forest on nineteen points has exactly 13−a+e edges (remove the H internal and boundary edges from the twenty negative edges), and hence 6+a−e connected components. If true 026 is allowed, the same proof leaves only the previously identified isolated hexagon as a possible missed cycle, requiring a genuine 026 exchange.

## Application to actual 022 × 232 availability

Let f have independent eleven-site shores, W its bipartite signed support, x,t the two exterior centers of a two-high or high-plus-satellite 022 switch. In the [actual inverse](https://github.com/mxym/math/commit/640abf5a416c1e640089b3f60f0bab99f3fa14ea), a genuine 232 w must satisfy
    w(s)=−1+[s~x]+[s~t] for s∈W.
Thus F₀=W outside both neighborhoods is forced negative; U=W in both is forced positive. Centers are not positive in w. For any exterior positive candidate q other than the centers, the original 337 value at q would be h_f(q)−3+[q~x]+[q~t], so it must lie in {−1,0,1}. The following are necessary tests on the physical board:
* Each u in U must hit every cycle of F₀. The five positive sites must form an independent set containing U among U and the above eligible exterior candidates q for which F₀ outside N(q) is a forest. For every v in F₀, that five-set has at least deg_(F₀)(v) neighbors of v, by the 232 row. If no such five-set exists, the proposed center pair supports **zero** genuine 232 receivers regardless of the total 232 population. This does not discard nonunit (335) receivers by mistake.
* If |U|=2 and C is any square entirely inside F₀, the old switch to 335 forces C to be isolated in the 232 negative graph, and the other three positive roots must be three of its four real edge hats. In fact each u∈U can see only one corner: it has to see at least one, but two corners in the opposite signed shore already have their two common neighbors on the square, and same-signed corners cannot be its neighbors. The one-attachment square alternative has only one positive single contact, whereas both U sites are singles. The unique positive y of the reflected 335 is the remaining (zero) hat. Hence **at most four possible positive five-sets** remain for this physical board, regardless of the signatures at other sites.
* In that last case, mark such a physical C. For a fixed f and a fixed reciprocal 335 v with unique positive y, the number of source tickets marked by C is at most the number of negative-negative mate pairs in N(y) consisting of opposite signed W-sites. This number is at most min(3,h_f(y)) under no 024 (zero when y is not exterior). Indeed y is the unused hat, so one of its negative-negative pairs is an edge of C and h_f counts its signed W neighbors per shore. The [no-024 square theorem](../2026-12-24-232-335-negative-squares.md) rules out two 335 negative squares on that edge; there are only three negative-negative mate pairs in N(y). Given v and C its 232 inverse w is unique; given w and f the original high pair and 337 exchange are unique by the cited unmarked inverse. No count of all 022 sources is claimed from this restricted price.

Run verify.py for the exact 517-profile replay. These are physical restrictions on real short exchanges, not proof of nonexistence of the seven-family face or of a Conway graph.
