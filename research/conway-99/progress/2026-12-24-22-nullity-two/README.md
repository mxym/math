# Two possible ternary-nullity-two column types at a 22-coclique

Zhang, Yongxian

Let C be a Hoffman coclique of size 22 in a putative strongly regular (99,14,1,2) graph without a true norm-14 Fano field. The 22-by-77 cut B has at most two ternary null directions by [the prior theorem](https://github.com/mxym/math/commit/97cc348673709c0ddc573b88ad628a1032f9c118). If its ternary nullity is two, the four projective null words have **either exactly one or all four of weight 12**. More precisely, up to a change of the two code generators and a permutation of the 22 physical points, there are just two possible multiplicity vectors of generator columns, in lexicographic order on the nine vectors of F3^2:

* (3,2,2,2,2,2,2,2,5): one weight-12 line and three weight-15 lines; 25 possible block-type count vectors.
* (6,2,2,2,2,2,2,2,2): four weight-12 lines; 15 possible block-type count vectors.

These are necessary possibilities, not constructions and not a rank-42-only conclusion.

**All generator multisets.** Choose one of the two signs on each of the four projective dual lines of F3^2. On that line, the known two-weight theorem gives a word with six + and six − entries, or nine + and six − entries, up to negating. Thus each line offers three character values, with their conjugates on the reverse: 4 or −1/2 ± 3 sqrt(3) i/2. The trivial character is 22. For each of the 81 assignments, Fourier inversion yields all multiplicities on the nine vectors. In ordinary integers, the contribution of a conjugate pair to nine times the multiplicity at v is respectively (8,−4,−4), (−1,5,−4), or (−1,−4,5) on dot products 0,1,2. Test divisibility, nonnegativity, and quotient by all 48 invertible generator changes. The six orbit sizes, in the lexicographic representative order below, sum to 81.

**Physical block integrality.** Every exterior vertex gives a four-subset of C whose four generator columns sum to zero. The four-subsets are distinct; each site pair occurs twice and no site triple occurs twice. For a multiset t of column labels let u(t) be the product over labels v of binomial(m_v,t_v). This is the number of labeled site subsets having type t. List every allowable four-multiset b and let x_b count selected four-subsets of that type; there is no assumption of invariant choices within a type. If a_t(b) is the number of submultisets of type t obtained by choosing positions in b, the pair rows read sum_b a_t(b)x_b=2u(t), while the triple rows read sum_b a_t(b)x_b≤u(t). Also 0≤x_b≤u(b). Tighten each individual upper bound from every row containing it. To reproduce the complete integer test, sort columns by decreasing tightened bound (preserving lexicographic ties), pivot the pair equations with exact rational arithmetic, and loop every bounded integer value of the unpivoted columns. Reject nonintegral or out-of-box pivots or violated triple rows. The individual loop sizes and numbers passing are:

| generator multiplicities | orbit size | explicit assignments | passing |
|---|---:|---:|---:|
| 2,1,4,2,2,2,3,3,3 |16|64|0|
| 3,1,3,1,3,2,3,2,4 |24|16|0|
| 3,2,2,2,2,2,2,2,5 |8|216|25|
| 4,1,2,1,2,3,2,3,4 |24|8|0|
| 5,1,1,2,2,2,3,3,3 |8|16|0|
| 6,2,2,2,2,2,2,2,2 |1|144|15|

These counts are inventories, not physical graphs. The number of projective weight-12 lines can also be read directly by taking dot products with the four projective directions.

**One application.** For the [selected rank-42 412-set endpoint](../2026-12-24-rank42-sole-hoffman-412/README.md) double fibers of the high projected 333 hosts can use only projective words of weight 12. Any one such word costs at most twelve switches by the physical 028 exchange bound. On the asymmetric nullity-two type above there is only one usable projective direction, so at least 400 of the 412 projections are distinct, just as when the local code has dimension one. The symmetric type still allows the prior bound 364. No exclusion of either surviving column type is asserted.

Replay: `python3 -I ternary-nullity-two.py` (standard library only).

Independent cold replay: all six GL(2,3) column types, 4 strict impossibilities, remaining inventory counts 25 and 15, PASS.
