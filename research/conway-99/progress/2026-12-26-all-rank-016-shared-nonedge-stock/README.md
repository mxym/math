# Real 022/018 prices for 016s through the same nonadjacent opposite pair

Zhang, Yongxian

Work in any one coherent **oriented station-residue class** of actual 016s of a hypothetical (99,14,1,2) graph. For a nonadjacent ordered pair (p,n), let d be the number of sources taking +1 at p and −1 at n. When summing over the graph take one orientation per projective class; a simultaneous negation merely exchanges the two marked roots. This is not an upper bound for sources from different residue classes combined at a fixed pair.

* Always d≤4. On either entire branch **without actual 018, d≤2**. Without actual 022, d≤1. No assumption on actual 026, positive 337s, or native 123s is needed.
* Put T_j=sum binom(d,j), summed over all physical nonneighbor slots and source classes above, and L022,e,L018,e for the numbers of unoriented true lines with e edges on either sign shore. Then
~~~
T2 ≤ sum_e (11+e)L022,e       (e=0,1,2),
T3 ≤ 40(L018,0+L018,1),     T4 ≤ 9(L018,0+L018,1).
~~~
These are inverse prices on distinct rooted source subsets, not loose products of two raw shells. Each source has 32 opposite-sign nonneighbor slots.
* Let N_i count distinct same-bin unordered 016 pairs whose native norm-28 difference has i double sites, i=1,2. No higher i exists. Additional whole-graph constraints are
~~~
T4 ≤ N2,
T3 ≤ 4L018,0+2L018,1 + 2N1+4N2.
~~~
In particular T4=0 whenever no two-double differences are available. The final section bounds N1,N2 by genuine native 123s/Fanos. No whole-rank nonexistence claim is made.

## Translation and the true output

Distinct 016s oriented in one bin have real Gram 14I+2J by the [absolute-angle-five exclusion](https://github.com/mxym/math/commit/c02386c65cdcf0f55eaad5355dbf1e7095578513). For j such fields sharing the marked opposite nonedge let S be their sum and d_x=(3I−A)e_x. Then
~~~
|S−k(d_p−d_n)|² = 2j²+14j−28kj+42k².
~~~
At (j,k)=(2,1),(3,1),(4,1) this gives 22,18,18; at (5,2) it gives eight, below the established nonzero neutral minimum 14 (and not zero). The first three outputs are actual signed-unit fields: in the neutral square-at-most-24 range any double of sign s would give a charged field w−s d_x of square at most 24+23−28=19, below the charge-one minimum 21. Compare the [all-rank short-field argument](https://github.com/mxym/math/commit/01072bff454ca417f0ba19af18a956e1abe4f503). This calculation does not require the original 016s to be clean or generically positioned. For j=4 the four j=3 subfields are W−f_i, each a true 018 of product ten with the central 018 W and product four with each of its three fellow leaves.

## Inverting the rooted 022s and 018s

Fix an orientation w of one output and j=2,3 or 4. Its residue fixes the source residue because multiplication by j is invertible modulo seven. For fixed ordered roots, S=w+d_p−d_n determines the source subset uniquely: a candidate source in this bin has product 2j+14 with S if included and 2j otherwise. For two such subsets their difference of sums has square 28(j−t), where t is their number of common sources. Orientation changes just turn every source over and swap the two roots of every receipt.

For j=2 we have w(p)=−1 and w(n)=+1. If two different n occur at one p, their pair must be adjacent, since the two sums differ by a station-pair difference of square 42 or 56, and only 56 is of the form 28(j−t). Their source pairs are disjoint. The same holds with positive and negative roles exchanged. A neutral signed-unit field on m+m sites has equal edge counts e on its shores; if k_x is the equal number of neighbors on either shore at a zero and B is the sum of binom(d,2) over internal degrees d on both shores, then
~~~
sum_zero k_x=10m−4e,
sum_zero binom(k_x,2)=m(m−7)−9e−B,
sum_zero (k_x−1)(k_x−2)/2=m²−19m+99−5e−B.
~~~
These follow by the degree-14 equation and double-counting common neighbors of pairs on one shore. At m=11 the last value is 11−5e−B, hence e≤2. The entire partner set of any marked root is a clique and therefore has size at most two. Nor can different p,q use the same two partners n,n': on the four corners the opposite sums satisfy S_pn+S_qn'=S_pn'+S_qn. The source Gram is positive definite, so the source multiplicities on the two sides coincide, impossible since any member on the first corner is absent from both corners opposite it in its row/column. Thus every degree-two root on one shore uses a distinct actual edge of the other shore. At most 11+e distinct physical pairs can be paid by this w.

For j=3, both marked roots are among the 81 zeros of w. Pairs cannot share their first (or last) endpoint: the squared difference 42 is impossible, and 56 forces t=1; a shared source cannot contain the two adjacent other endpoints on its independent same-sign shore. A shared endpoint in opposite roles would give squared difference 112 or 126 for a three-site vector with multiplicities 2,−1,−1 up to sign, since the doubled station misses both others; reversal gives 168. All exceed 84. Thus the marked pairs form an actual matching of zeros, of size at most 40. For j=4 the roots are respectively positive and negative in w, so opposite-role overlap is impossible. Common first/last endpoints would give the same impossible 42 or, at 56, t=2 with two common sources seeing adjacent same-sign roots. These pairs form a matching on the two nine-site shores, of size at most nine.

## Short native exceptions that genuinely pay

For two coherently oriented sources f,h let z=f−h, of square 28. Its double sites are exactly the opposite coincidences of the sources. They cannot include two of the same sign: orient two such doubles positively at x,y. The stations are nonadjacent on f's independent positive shore. Then z−d_x−d_y has ordinary sum +22 and square 22, so is zero or +1 at every station, yet it equals −1 at x. Thus there are at most two doubles, opposite in sign if both occur. At i doubles the sources have exactly 2+i same-sign agreement sites in all.

A one-double source pair can pay at most **one** shared opposite-nonedge slot and a two-double pair at most **two**, in the whole graph. The elementary finite bound uses the [canonical 016 core](https://github.com/mxym/math/commit/98c7b12cbd6fcc1d19203ae4d039cb0414534701). On f specify the 2+i agreements and i oppositions. There is no core edge between these groups because it would join same signs in h. Embed the common signed subgraph in the h deck if the looser one-sided necessary tests have not already proved the asserted slot cap. The common neighbors from both cores, counted once on the overlap, must not exceed the actual one/two bound. The verifier lists all labelled choices, not only representatives; it need not show that a retained local choice extends to a graph.

For four fields at a slot, each supplies four negative neighbors of p, and four positive neighbors of n. There are only 12 places on each side: the two common neighbors of p,n lie in none of these cores. The 16 choices on each side have at least four pair coincidences. The two sides cannot charge the same agreement station because their signs differ. Each source pair already agrees at p,n, so its remaining agree budget is just its double count i≤2. To cover eight further agreements between the six pairs needs at least two double-count-two pairs. Each such pair can occur in at most two slots, proving T4≤N2.

For a clean triple (all three source pairs have no doubles) the three pairwise intersections consist exactly of the two roots. All 12 private neighbors of each root are then exhausted and canceled in w, making that root blind to the w support, as in the [physical blind matching](https://github.com/mxym/math/commit/69c4c45479ba77bdc345a4d8084ca069fd86e749). The displayed height formula at m=9 bounds the blind stations by 9 or 4 according to e=0 or 1. The matching price for clean triples is therefore four or two per w. Each remaining triple contains at least one defective pair. A defective pair occurs in at most one or two slots just proved, and is extended to a triple in at most two ways per slot as d≤4. This proves the stated combined inequality without treating the same 028 as a fresh copy at every slot.

**Concrete 123/Fano inventory.** Distinct source pairs have distinct unoriented native 028 differences by the [same-bin Sidon theorem](https://github.com/mxym/math/commit/01072bff454ca417f0ba19af18a956e1abe4f503). For one positive double x, b=d_x−z is a true native 123 with x an isolated positive: neighbors of x have z≤0 by the two source shores, and z has no other double. Marking (b,x) recovers z. For two adjacent opposite doubles x+,y− the same b is still true signed-unit; x has just one positive neighbor in b, namely y. Negating z yields the symmetric degree-one receipt at y. Each receipt specifies its difference line, so twice this number of two-double pairs is at most the true native 123 degree-one incidence. For two nonadjacent opposite doubles the native field l=z−d_x+d_y has norm 14, hence is a genuine native Fano. Here l(x)=−1,l(y)=+1 and x,y are nonadjacent; l with these marks recovers z. A seven-by-seven Fano has 28 cross edges (its same-sign shores are independent), so each physical Fano offers at most 21 such nonneighbor slots, independent of orientation after negation. Thus N1 is bounded by the number of isolated positive incidences of native 123s, and N2 by half their degree-one positive incidences plus 21 times the actual native Fano stock. In the original rank-38 station code [native norm 14 is absent](https://github.com/mxym/math/commit/93d069229816466d4c78f69d180371faecbb9bad); there that last summand is zero. Nothing assumes all genuine 123s of an arbitrary extension are native.

Run `python3 -B verify.py` (standard library only) for the fixed labelled contact domain and the norm checks. These prices apply to marked subsets; they do not say the Conway graph or any entire rank entry has been excluded.
