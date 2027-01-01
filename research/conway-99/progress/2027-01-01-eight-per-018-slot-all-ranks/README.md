# A four-neighbour slot holds at most eight true 018 lines at every rank

Zhang, Yongxian

In any SRG(99,14,1,2) let U consist of four independent neighbours of h. At most **eight** different genuine 018 lines can be oriented positive on U. On all of them h must be negative, and U is its entire positive neighbourhood. This gives the numerical [rank-38 slot cap](../2026-12-26-rank38-018-eight-per-slot/) without any station-rank hypothesis. It does not extend that paper's classification at equality. For arbitrary U not required to have h, see the [nine-line bound](../2027-01-01-four-positive-nine/).

## Six double sites used six times each

Suppose nine lines f₁,…,f₉ work. Each is a signed-unit neutral −4 field on two independent shores of nine, with four neighbours across at each occupied site. An exterior site has at most three neighbours on either shore, so h is negative. Write q for degree into U. Each pair in U has precisely one further common neighbour besides h. These are six distinct doubles X, indexed by the six edges of the complete graph on the four pins. A third pin at any such point would make it share three neighbours with h. Thus there are no further sites of q≥2. Let E be the sites outside U of q=0.

For x in X write r_x for its negative frequency, d_x for its degree within X. By the [four-pin incidences](../2027-01-01-four-positive-pins/), d_x≤3, x has 6+d_x neighbours in E, and r_x≤6+d_x. Indeed h and x are nonadjacent since they share two pins. Each use of x as a negative requires two positive neighbours in E, and a point in E can be used positively at most twice by the [five-pin theorem](../2027-01-01-signed-independent-quintets/). Counting pin incidences into each negative shore gives Σ r_x=36+W, with W the total negative occurrences in E.

An x with r_x>6 could charge r_x−6 different neighbours in X one unit each. Each recipient has frequency at most two, by disjointness of negative users on an edge; its deficit below six is at least four and outweighs its at most three incoming charges. This would give Σ r_x<36. Hence every frequency is six and W=0. In particular X is independent. Every line uses exactly four doubles and omits a pair. Every x uses **all six** E neighbours twice: each of those neighbours has two positive owners, both negative at x.

## The matched angle-ten pairs are forced

Write a for the number of pairs of product ten. They form a matching by the [matching lemma](../2027-01-01-four-positive-pins/); other products are at most eight. Let M be the sum of the nine oriented fields, D=3I−A where A is adjacency, c=2·1_U−1_X, and Z=Dc−M. Then
~~~
M² ≤ 9·18 + 2(8·36+2a) = 738+4a.
c²=22,  Σc=2,  cᵀAc=−48,  (Dc)²=806,  c·M=108,
ΣZ=−22,  Z²=(Dc)²+M²−14c·M ≤32+4a.
~~~
Here D²=21I−7A+2J. The four mates of U in the matching on N(h) form an independent set B. Each sees just its own pin and no double: h and a double share only their two pins. Every line vanishes at the four mates by independence of both shores. Thus Z(h)=1 and Z=−2 on B. For R=Z+D1_B the sum is −66. Since DZ=7Z+4·1, we get
~~~
R²=Z²+116+2·4(−14+4) ≤68+4a.
~~~
But R(h)=−3 and R=1 on B, so ΣR_i(R_i+1)≥6+8=14 and R²≥80. Therefore a≥3.

## An angle ten means equal omitted pairs

By the [support table](../2026-12-25-all-rank-018-slot-and-support/), at product ten two lines have five common positives P=U∪{v} and five common negatives Q containing h. The edge count between P and Q is e+4, where e is the edge count between the private fours of either source (subtract the same mixed rectangle from the two shore totals). The [angle-ten theorem](../2026-12-24-018-angle10-low-crossing-excluded/) gives e=11 or 12.

At e=12 all four negatives other than h must receive three edges apiece from P, so they are doubles adjacent to v. At e=11 use the [dual-blind exclusion](../2026-12-24-angle10-dualblind/) for the ordinary difference: h has no neighbours in the support of that difference, since U supplies all four of its positive neighbours in each line. Consequently no common positive can be blind to the difference. Its degree into Q is therefore at most three, and all five degrees must be three since they sum to fifteen. In particular v sees three of Q. The four pins now send twelve edges to Q; eight go to Q other than h, requiring all four of those sites to be doubles. Moreover the two omitted doubles index disjoint pin pairs: of the three doubles indexed by pairs through a given pin exactly two occur in Q.

Thus in both cases the two lines use the same four doubles. Conversely equal omitted pairs give nine agreements (U, h and four doubles), forcing product ten by the support table. Each x is omitted by just three lines, so the omitted pairs giving the a matching edges are disjoint as pairs of doubles: otherwise x would be omitted at least four times. Thus a=3, and the three pairs partition X. Equality holds throughout the bound on M², so every other product equals eight.

## Counting repeated positives on E

Let P* be the set of twice-used positive sites in E, of size p≤22 since there are 45 occurrences. Each repeated site corresponds to a distinct pair of owners: both lines share U, h and at least two doubles; six common positives would force at least nine common sites but the only allowed overlap that large is five of each sign. Write k_v=|N(v)∩X| for v in P*. By saturation all 36 edges between X and E end in P*, and both owners use all doubles adjacent to v. The six doubles have 30 common-neighbour incidences, of which the four pins use 4·C(3,2)=12. Thus
~~~
Σ k_v=36,    Σ C(k_v,2)≤18,
p ≥ 18 + Σ (k_v−1)(k_v−2)/2.
~~~
Each ten supplies a v with k_v at least three, and with four at e=12. Therefore p≥21; a single twelve-edge crossing would give p≥23. All three tens have e=11. The three repeated omitted pairs are consequently the three opposite-edge pairs of the complete graph on U.

Each of these pairs occurs on exactly two lines, called twins here. The remaining three singleton lines omit a second perfect matching on X: each double has just one omission left. No edge in this matching can equal a repeated pair. If two different omitted pairs intersect in one double, the lines agree on U, h and three doubles, already eight sites. As their product is eight they cannot repeat a positive point in E.

Fix a singleton line s. Its omitted pair takes one double from each of two opposite-edge pairs. It can share an extra positive only with the two other singletons and the twins belonging to the untouched third pair. Hence each singleton can repeat at most four extra positives, each twin at most five. Thus 2p≤3·4+6·5=42. Equality is forced; in particular s repeats with both specified twins.

The one nonrepeated extra positive of s has no neighbour in X by saturation. The four repeated ones must carry eight edges to the four selected doubles. Each has at most two such neighbours: its owners' omitted pairs are disjoint, leaving exactly two common doubles. Hence each sees both common doubles. For the two distinct repeats with the two twins these common doubles are the same: one remaining member of each of the two opposite-edge pairs touched by the omissions of s. Their pin pairs intersect. Thus these two doubles share a pin and both repeated sites, contradicting μ=2.

Run `python3 -IB verify.py` for the integer and finite matching audit. No finite-rank input to the proof is needed.
