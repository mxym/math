# Single-field populations of genuine 230 and native 016 root eligibility

Zhang, Yongxian

Fix one genuine charge-positive 230, denote its four positive sites by 0,1,2,3, and place their j internal matching edges at 01,23 taken in order. For every S⊆{0,1,2,3} count by n_S and z_S its negative and zero stations seeing precisely S. The complete 26-negative and 69-zero populations have a short joint list. Testing possible native positive-pair roots against their *two* actual sixteen-site parent decks cuts this list as follows.

|j|complete candidate population rows|rows compatible with at least one root projection|retained root slots (row, pair, number of negative agreements)|
|---:|---:|---:|---:|
|0|148|94|322|
|1|43|26|60|
|2|1|1|4|

The table includes all genuine 230s, independent of their actual root count. Two root projections retained for one field need not coexist. A retained row can represent no real graph, and even a locally eligible root need not exist. One substantive special case is that **any true 016 root of type b20 (no common negative)** gives 2 to 4 negative sites with no positive neighbour when j=0, 2 to 3 when j=1, and is impossible when j=2. Thus a family charged by such roots can use only these populations and not every genuine 230. There is no claimed rank-38 branch closure.

## Complete joint populations

For a positive site i of degree r_i in its four-set, its number of positive, negative and zero neighbours is r_i, 8+r_i and 6−2r_i. A positive pair i,h has no positive common neighbour, so its negative and zero common neighbours sum to 2−[i~h]. For an edge all are negative by the actual 022 transfer. For a nonedge there are at least r_i+r_h negative common neighbours: the [036 switch](https://github.com/mxym/math/commit/a7acad6ca9f98a1a0dd35253d4b4818081197aea) has two high positive coordinates and at most two negative doubles, of which r_i+r_h are the two endpoints' positive partners and the rest are their common zero stations. The same switch proves all zero stations have |S|≤2 if j>0. The direct argument is to take a purported zero site hitting three positives, among them an endpoint of a positive edge. If the chosen pair contains its positive partner the zero cannot hit both by the negative-cap rule. Otherwise a mixed nonedge switch with their common zero and a positive partner forces the third hit impossible. These are the existing switch theorem's hypotheses and conclusions.

For each of n and z enumerate mask multiplicities with |S|≥3. Every such entry uses at least three of the at most twelve common-neighbour pair slots, hence at most four in total; each one is at most two. Choose the allowed total negative-pair counts for each of the six pairs. Subtract high masks to obtain every size-two negative mask; the singletons and empty mask follow from marginals and total. Do the same for the zero population using residual pair slots. Two distinct physical stations cannot have three common positive neighbours, so prune any occupancy contradicting that rule. Canonicalize n under the whole automorphism group of the positive matching. We deliberately need not quotient z by its remaining stabilizer: this changes the number of printed rows but cannot lose any actual w.

## Native two-parent projection

For a possible nonedge root ab relabel it 01 and write w=D_ab−f−g, where f,g are true 016s positive at a,b and f·g=2. At each other positive t the two parent values sum to −1−|N(t)∩{a,b}|, so individual parent signs there are only 0 or −1. Generate every such pair of sign assignments, modulo only swapping the two parents. For each parent individually embed its nonzero named sites into the known 016 native 8-by-8 C8 deck, with positive rows in the bit order (53,77,83,106,154,166,169,212); this is the same [physical deck as the signed payment census](https://github.com/mxym/math/commit/3dc27a90efcf71ecfdc0122af0f1e0b287913359). The checker verifies each of its eight shore-preserving permutations against every adjacency. For every exterior named site choose its 016 neighbour mask. Such a mask has an equal number k on each shore by the field equation, and k≤2: a triple on one shore has some pair already sharing two native opposite sites (verified directly on the deck), so it cannot see any common exterior station. Retain the 113 masks compatible with single-station and pairwise graph codegree bounds on the native deck. Two exterior named sites must share at most their ambient codegree many native neighbours. This gives the (positive sign, negative sign) physical multiplicities of the parent at each P-neighbour mask, excluding the four named sites.

At a remaining site with mask S put t=|S∩{a,b}|. Its combined sign equals −t−w(x); the demanded sum over this cell is (1−t)n_S−t z_S. The test joins two signed deck histograms with exactly that sum. The sign multiplicities are also checked:
* If t=0, every negative parent coordinate must oppose a positive coordinate of the other parent, all such oppositions use zero sites, and a lone positive uses a negative site.
* If t=1, no parent can be positive there because it sees one of its own positive anchors. An unmatched negative uses a zero site; the negative sites see neither parent sign.
* If t=2, again there are no positive parent coordinates. Every zero site requires a negative in **both** parents; every negative site consumes one of the remaining unshared negatives.

The total number of negative agreements (including the named sites c,d) must equal the total number of oppositions since the two positive agreements at a,b already yield f·g=2. There are at most two negative agreements, by the two-double 036 theorem applied to f+g. A successful test records the pair and this number 0,1,2 (type b20,b21,b22). This is a *necessary histogram projection*: it does not yet identify the actual vertices simultaneously across the complete two native decks. No sufficiency or realization is inferred from a positive test.

Reproduce with `python3 -IB rooted_population.py --dump rooted_population.json`. The pure-standard-library checker regenerates the complete mask tables and root projections without a graph input, fixture list or solver.

