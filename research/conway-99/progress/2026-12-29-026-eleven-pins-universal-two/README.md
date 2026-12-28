# Eleven positive pins support at most two true 026 fields, including when 018 exists

Zhang, Yongxian

In a putative strongly regular graph (99,14,1,2), **any physical eleven-set belongs to the positive shores of at most two oriented true 026s**. The same holds on negative shores, without a rank or palette assumption. The earlier [ordinary-difference exclusion](https://github.com/mxym/math/commit/60dc61d29da74ad9aa863c894b2a773d41255077) already proved this in the absence of 018. Here all three remaining actual 018-containing triple contact types are excluded. Consequently for T unoriented genuine 026 axes at least 78T physically distinct eleven-sets are required in every palette: the 2T separate oriented positive 13-shores each give 78 marked eleven-sets, each covered at most twice. In the absence of 018 and with two edges in the eleven-set the earlier stronger uniqueness still applies. No general existence or nonexistence conclusion follows.

## Finite covers and their charge constraints

Suppose three distinct sources y0,y1,y2 agree positively on the eleven sites Q. The cited theorem and its [eleven-pin predecessor](https://github.com/mxym/math/commit/17c1372ed784791ae2007c3000cd93e55678d15c) imply Q independent, the positive shores intersect exactly in Q, and the unordered triples of half squared distances are precisely the **necessary** list (9,9,10), (9,9,11), (9,10,10). Freely label the three sources so the tuple lists r01,r02,r12 in that order. All these distances are at most 11: a coordinate of absolute size two in a difference would station-shift to charge one of cost 23+2r−28≤17, impossible. Thus at any vertex no two sources have opposite nonzero signs.

Partition the 99 vertices into twelve actual classes. Class 0 is Q; classes 1,2,3 are the respective private positive pairs. For each mask m=0,...,7, class 4+m has the sources indexed by its set bits negative, the others zero. Let w be the number of all-three negatives. The common negative count for pair i,j equals 15−r_ij because the two fields have scalar product 26−r_ij and eleven common positives. Hence the three pair-only counts are 15−r_ij−w; subtracting these and w from 13 gives the three singleton-negative counts. The unmarked exterior class is determined by total 99. Nonnegative populations give exactly 6,5,6 cases respectively.

For a given central class let y=(y0(x),y1(x),y2(x)) be its actual signs. Write b_j for counts of its neighbors of class j, and t=b_0. Use only necessary local conditions:
* Sum b_j=14; each count is between zero and the population, subtracting the center itself when appropriate. A point of Q has t=0.
* Put p_k=b_(k+1). The neighbor counts of each positive shore and negative shore are respectively t+p_k and t+p_k+4y_k(x), by the minus-four eigen-equation. When y_k(x) is nonzero its own-shore count is at most two by the [026 shore classification](../2026-12-20-unit-26-37-transport.md).
* If r_ij=9 the difference is a genuine unit 018. Its two shores are independent (see the [short-support packing theorem](../../short-support-packing/README.md)). If y_i(x)−y_j(x) equals +1 or −1, no neighbor may have the same nonzero difference. **No analogous restriction** is imposed on zero sites, or on cost-20 or cost-22 differences.
* Put u=1+(3I−A)1_Q−Σy_i. Its coordinate sum is −22, and it equals 1 at each point of Q, since Q is independent. The squared norm of 1+(3I−A)1_Q is 330, using A²=12I−A+2J; its scalar product with each field is 77. The square of the sum of the three sources is 234−2Σr. Thus ||u||²=102−2Σr. At exterior sites put h=−u=t−1+Σy_i(x). Summing yields Σoutside h(h−1)/2=29−Σr. All summands are nonnegative integers, so each individual summand is at most this available budget.

The verifier enumerates every possible neighbor vector with these constraints. For transparency it loops over t, the three private-positive counts and the four size-two/three negative membership cells; the three singleton-negative cells are then forced by the field equations, and the unmarked exterior cell fills out degree fourteen. A cap of zero does not suppress a class as a *neighbor* unless its real population is zero; empty center classes are never required. No graph is assumed realized by an allowed vector.

## Three integer identity families suffice

Write n_i for population, indicator [x in i] for class membership, b_i=b_i(x). The frozen integer rows n,s,mu have weight at each star, and right side after summing all 99 stars, as follows:

| row | star entry | sum over all sites |
|---|---|---|
| n,i | [x in i] | n_i |
| s,i,j (j<i) | [x in j] b_i − [x in i] b_j | 0 |
| mu,i,j (j<i) | b_i b_j + [x in i] b_j | 2 n_i n_j |
| mu,i,i | b_i(b_i−1)+[x in i] b_i | 2 n_i(n_i−1) |

These are respectively population, edge symmetry, and the common-neighbor relation A²=12I−A+2J (diagonal row removes Σ b_i=14n_i). For each of the 17 population cases, prices.json specifies integers multiplying precisely these rows. The combined entry is nonnegative on *every* possible star, whereas its required sum on the 99 physical vertices is strictly negative. All patterns are therefore impossible.

Run `python3 -IBu verify.py`. The standard-library-only checker regenerates all 17 populations, all 44,192 necessary integer star vectors, and all signed prices with unbounded integers. The smallest strict total deficit is 3. There is no floating-point solver, cutoff, native-space requirement, or global graph enumeration.
