# An ordinary difference cannot join genuine 026s on eleven positive sites

Zhang, Yongxian

No rank or palette assumption is made in the ordinary-difference theorem. Write P_i,N_i for the positive and negative 13-shores of the two oriented neutral fields y_i. Suppose their difference f is an ordinary signed 016. There can be **at most ten common positive sites, and at most ten common negative sites**. The two overlap sizes are thus (8,10), (9,9), or (10,8): no signs oppose at a coordinate, and the overlap is y_0·y_1=18.

Suppose instead eleven common positives Q exist. [Twelve common positives already determine one field](https://github.com/mxym/math/commit/f3bacc48288c6fbb08b2a8b91aed0e7ee76417a3), so the private pairs E_i=P_i minus Q are disjoint. Each sits in one of f's independent shores. All four private positives have midpoint +1/2, and all twelve other f-support sites have midpoint minus 1/2. Outside the support K the midpoint (y_0+y_1)/2 is positive on Q, negative on the seven common negatives W, zero otherwise. Let a_i count edges E_i–Q, b count edges E_0–E_1 and e(S) count internal edges. At a zero site of the ordinary field let h be its number of neighbors per shore. There are eight high (h=2) sites and no h>2. Each support site sees two of these high sites. Each same-shore pair has either one or two common neighbors in the opposite ordinary shore, facts of the [signed 016 nucleus](../2026-12-24-016-eight-high-one-edge-physical.md). Let k count the high sites of Q.

For x in K, the midpoint equation gives
```
d_Q(x)−d_W(x)=4−d_(E_0∪E_1)(x)−4[x∈E_0∪E_1].
```
Sum on K and divide by two: Σ_Q h−Σ_W h=16. Sum on E_j: the number of its incidences to W is a_j+b. The other six sites on its ordinary shore are N_i minus W, for i≠j. They form an independent set. Counting internal edges of N_i therefore gives
```
e(Q)+a_i = e(P_i)=e(N_i)=e(W)+Σ_W h−(a_j+b).
```
This uses no independence of Q. As e(W)≤min(e(Q)+a_i), we obtain Σ_W h ≥ max(a_0,a_1)+b. Since Σ_Q h≤11+k,
```
k≥5+max(a_0,a_1)+b.                                    (1)
```

Each private pair collectively sees **at least three distinct high sites**: its two vertices see two each, and they cannot share two highs as they already have a common neighbor inside K and their total codegree is two. At most 8−k of those distinct highs lie outside Q. Thus each a_i≥k−5, and (1) forces b=0.

The two private positives on the opposite ordinary shore now both avoid the union of the four neighbors of each site of E_0 inside that shore. The union has size at most six, so the two sites of E_0 already have two common neighbors inside K. They cannot share a high neighbor at all. Consequently E_0 sees **four** different highs, giving a_0≥k−4, contrary to (1). Negation gives the negative-shore conclusion.

**Eleven-pin consequences.** For two fields on an eleven-set the half squared distance r=26−y_i·y_j is at least eight by the [eleven-pin moments](https://github.com/mxym/math/commit/0a3471175f49747a46943fdaf467eabe4cae6115). Cost 16 is the ordinary difference excluded here, and cost 18 necessarily gives a true 018. A triple of fields on the same Q has sum of its three distances at most 29, with all distances at least nine now. Three nines are [already impossible](https://github.com/mxym/math/commit/17c1372ed784791ae2007c3000cd93e55678d15c). Thus every possible triple in any rank uses a true 018, and the only remaining unordered distance arrays are 9,9,10; 9,9,11; 9,10,10. In particular **without 018, at most two fields cover any eleven-set**.

Without 018 one can sharpen this to **one field for every eleven-set spanning at least two edges**. Three or more was previously known. For two edges use the same eleven-pin identity with t(x)=d_Q(x), v=y_0+y_1 and w the number of Q-wedges:
```
Σ_(x outside Q)(2v(x)+t(x)−1)(2v(x)+t(x)−2) = 108−8r−28−2w.
```
With r≥10, nonnegativity forces r=10,w=0 and each exterior 2v+t equals 1 or 2. The cost-20 difference is signed-unit: a doubled coordinate would station-shift to absolute charge one at cost 23+20−28=15, impossible. The four private positives have t=0, the five common negatives have t≥5, and each of a source's eight other negatives has t≥3. If its private pair spans l edges, the common edge count on its two shores is 2+l. Its two private positives must send 8+2l incidences to the negatives. But summing from the negative side, the available incidences are 52+2(2+l)−Σ_N t≤56+2l−(5·5+8·3)=7+2l, a contradiction.

The full no-018 multiplicity table for e(Q)=0,1,2,3,4 is therefore at most 2,2,1,1,1. Over the eight feasible 13-shore types (e,number of P3s) in lexicographic order, the sums of reciprocal caps over all 78 pair-deletions are 39,39,57,123/2,72,139/2,78,76. Every shore costs at least 39 different eleven-set slots after multiplicity; for T unoriented true 026 axes there are at least 78T distinct physical eleven-sets. In the [second rank-38 entrance with B337≤5000](https://github.com/mxym/math/commit/68ad2ab2fdbce3918e92b4db62d50534132aef26), T≥84,912, requiring **at least 6,623,136** distinct eleven-sets (previously 5,028,040). These necessary conditions neither rule out the entire entrance nor construct a graph.

Run `python3 -IBu verify.py`. The replay checks every same-shore pair in a labelled ordinary nucleus, the poor and full high-union bounds, the only remaining distance triples, the two-edge contradiction, and all eight deletion ledgers. No optimizer, numerical arithmetic, or search for whole graphs is involved.
