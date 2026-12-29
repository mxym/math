# Four-key high neighbors separate actual 018 angle-seven edges into four inventories

Zhang, Yongxian

Let N count unoriented genuine 018 axes. All bounds below hold **at every rank, without genuine 016**. For an acutely oriented pair let P count product six with agreements 4:2, I product seven with agreements 5:2, and A_e product seven with agreements 4:3 and exactly e graph edges between those two agreement sets. Let X44,X53 count product-eight pairs of the two indicated shore splits and put X=2X44+5X53. If 020 is absent, X=0. New examples:
~~~
A9                         ≤ 12N + 4X44 + 2X53
P + 5I + A6 + A7            ≤ 122N + 2X
2P + 10I + A6+A7+A8+A9     ≤ 207N + 3X
3P + 15I + A6+A7+A8+A9     ≤ 242N + 3X.
~~~
The code gives nine simultaneous inequalities; these are necessary physical inventories, not exclusions of an entire support. Pairs outside the indicated e bins need not be assumed absent. In both remaining four-family mixed supports the [five-edge exclusion](https://github.com/mxym/math/commit/b1d09bdb9dfec8f697d50e0ae84e87be5bed9253) also applies.

## Exact physical classification on one key

Fix a four-subset D of one shore and orient every mother using it positive on D. All four sites are independent. By the [four-key bound](https://github.com/mxym/math/commit/51555b4e810e86edc48ffe3b3d7f0cc2524ca755) every pair through D has product 6, 7 or 8, with no opposing coordinates. A product-six pair shares precisely D and two negatives. A product-seven pair can share a fifth positive (five choices of D) or just D. The joined graph on these mothers joins products six and seven; every clique has size at most four. In a clique of at least three all products equal seven, each positive intersection is exactly D, and for **every** triple the field d_D minus its three members takes only 0 or −1. Here d_D=(3I−A)1_D. For convenience its charge is four, its norm is 2+2 times the sum of the three products; physical mass gives norm≥44. Equality gives the asserted 0/−1 values. A fifth common positive of a pair would give −2 or −3 at that station in the triple field, because it cannot be negative on the third mother. These arguments are only invoked **inside** a joined clique.

At a site x off D write d=|N(x)∩D|. Each of the six pairs of roots has two common neighbors, so Σ binom(d,2)=12. A degree-four site is unique and excludes all degree-three sites (three common neighbors). Each degree-three site realizes a different triple of roots. Thus the counts of degree-four/three sites are (0,0..4) or (1,0), and the number of degree-two sites is 12−6n4−3n3. Call these sites of degrees 2,3,4 high. No mother at a high site can be positive. Every mother contains the degree-four site, if present: at an exterior zero of a true 018 the height on either shore is at most three. At most one degree-three site can be exterior to any given mother by the [height-three theorem](https://github.com/mxym/math/commit/459eba379d8986fe7e0fccf90afba0e0f6a32641).

Let U_i be the set of high sites used negatively by mother i. If b_i counts its blind negative sites (d=0), the 16 incidences of D and nine negatives give
~~~
sum_(x in U_i) (d(x)−1) = 7 + b_i .
~~~
Here b_i≤1: two negative sites see at least six distinct members among the nine positives, leaving at most three positions for D.

For pairs write Q=d_D−f−g. Its four +1 values on D consume 8 units of sum Q(Q+1); the entire remaining budget is 2(t−6). Thus at every high site with u users one must have d−u≤2 and at most one of the two parents has a blind negative. If r=|U_i∩U_j| then
~~~
sum_high binom(d−u,2) = 12−(7+b_i)−(7+b_j)+r = r−2−b_i−b_j.
~~~
Consequently r≥2, while r≤3 since t≤7 on a joined edge. For r=3 the pair is necessarily 4:3, and its edge count is the sum of the three shared high degrees. For r=2 at product six the edge is P; at product seven the possible remaining agreement is either a fifth positive (edge I) or a negative of degree one. A common blind negative would cost 6 units on its own. Thus in the last case e=1 plus the sum of the two shared high degrees. Any positive-fifth-point case is counted at all five four-subsets of its five-shore. If an untracked e<6 occurs on a size-two clique, its weight in every inequality is zero; omitting it cannot make a negative price valid.

For m≥3 the triple field forces every mother good (b_i=0): one of its blind negatives could not be canceled by a positive of another mother. Likewise no pair can share a degree-one negative: its two negative users would already make the triple field positive there. Hence all three agreements opposite D are high. For every high site and every triple T of mothers:
~~~
d−1 ≤ number of users of x in T ≤ d.
~~~
The verifier enumerates the multisets of membership masks of each degree, with precisely the multiplicities above, testing these constraints, the sum 7+b_i, and the common-high-site agreements. Forgetting which specific root pair was paid can only relax the checks. It yields 27 two-, 14 three- and 5 four-mother labeled-incidence histograms/edge choices (integer necessary profiles, not 46 actual graph realizations).

In a four-clique the above has a simple consequence independent of computation. A site with between one and three users has exactly d users. A four-user high site has degree three or four. Compare sum_(high x)(d−1)u=28 with sum d(d−1)=24. Only a degree-three site with all four users gives a positive excess, namely 2. (At degree ≥2 zero users cannot satisfy the triple condition.) Exactly two such degree-three sites occur, and no four-site can occur. Every pair shares at most one further high site. Further triple-degree sites must have three users and two such user triples in four mothers would reuse a pair, so at most one occurs. Either there are six further two-sites, one per pair, or one further three-site and three two-sites. The six pair edge counts are thus all eight, or three eight and three nine. In particular no six- or seven-edge A pair belongs to such a four-clique.

## Global tariffs and refund for actual product eight

The six edge weights in verify.py are ordered P, five-positive-when-seen-from-its-five-shore, A6,A7,A8,A9. Per vertex choose the price c_i listed there from (b_i, number of occupied triple sites, number of occupied four-sites). For every retained clique the integer check verifies the sum of its edge weights does not exceed its vertex prices. These depend only on the original physical mother and D, not on a chosen clique. Over both sign shores of a fixed mother, its 252 four-subsets give exactly the nine price-bucket counts tested on each of the [complete 26 bipartite supports](../2026-12-30-018-five-two-four-shore/README.md). The code uses their pinned catalogue. Their maximum total vertex price for each row is the displayed coefficient of N.

To allow product eight, put nonedge cost K equal to the maximum, over all priced cliques and vertices therein, of d_i and 2(d_i−c_i), where d_i is the weighted degree **within that clique**. Take nonnegative integer masses z_i summing to m. The quantity sum_joined(w_ij+K)z_i z_j−sum c_i z_i is linear under transferring weight between nonneighbors. Move all their mass to the better endpoint, until only a clique remains. On its positive support write z_i=1+v_i. The verified unit-mass price, K/2 sum v_i²≥sum w_ij v_i v_j (by 2ab≤a²+b² and K≥d_i), and K/2+c_i≥d_i imply
~~~
sum_edges w_ij z_i z_j ≤ sum_i (K binom(z_i,2)+c_i z_i).
~~~
This gives the transferred quantity ≤K binom(m,2); a singleton causes no problem. Undoing the transfers and taking the original unit masses bounds the joined weights by the physical vertex prices plus K per actual nonedge. A product-eight pair registers exactly twice on four-keys for 4:4 and five times for 5:3. This proves every generic refund KX. The extra five-fold registration of I on D explains the coefficient 5 in its global count, not a directed-axis convention.

## Sharper nine-edge refund

On a 4:3 nine-edge key the three degrees on the three-shore are all three: a four with a triple is impossible, and two fours are impossible. Their three different triples consume nine of the twelve common-neighbor slots of D. Each parent needs seven more D incidences on six private negatives; even without a blind site at least one further pair slot is used. The two private sets are disjoint. Another physical degree-three site would consume all three remaining slots, but neither parent could then pay its required private incidence excess unless it used that site, leaving the other unable to pay. Equivalently a private triple spends three slots by itself and cannot lie in both private sets. Thus H is the unique set of three triple sites for this active D, and the remaining high sites are exactly three doubles. Every mother active on this signed seven-key occupies 1+b_i of those three slots by the incidence equation. Two parents sharing a double slot are product eight, and cannot share a second. Nonactive mothers can be discarded.

If there are m active mothers, b bad, and ξ product-eight pairs, the column loads s_i of the three doubles sum to m+b and ξ≥Σ binom(s_i,2). For m≥3,
~~~
2(m−b)+6ξ ≥ 2(m−b)+(m+b)²−3(m+b)
             = m(m−1)+b(2m+b−5) ≥ m(m−1).
~~~
For m=2 a joined edge has a good endpoint. Hence A9 on this key is at most the number of its good mothers plus 2ξ. A good member must have exactly three occupied triple sites; the 26-core count below gives at most twelve such good four-subsets over both shores of a mother. A 4:4 product-eight pair can appear in at most two active keys. A 5:3 pair can appear in at most **one**: its fixed three negatives all see three of the chosen four positive roots. At most one sees four among the five positives (two such sites would share at least three). If two distinct deletions of a positive both worked, at least two of the negatives would have degree exactly three among the five and see neither deleted point. They would share the other three. This proves the first displayed sharpened bound.

Run `python3 -IB verify.py` (standard library only). No graph-construction claim or floating-point LP is used.
