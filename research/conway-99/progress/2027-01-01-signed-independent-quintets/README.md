# Signed independent quintets: one mixed completion, at most two monochromatic

Zhang, Yongxian

Fix **any five independent vertices** of an SRG(99,14,1,2), and specify a sign at each of them. Count actual signed-unit neutral 018 fields agreeing there, with no restrictions elsewhere. The maximum is **one if both signs occur, two if all signs agree**. These are upper bounds, not assertions of existence. No station rank, missing type, or marking assumption is used.

In particular, for N unoriented 018 lines, there must be **at least 144N exclusively owned signed quintets** and **at least 261N distinct signed quintets** in use. Here a signed quintet and its simultaneous sign reversal count only once. Different sign patterns on the same five physical vertices need not have different owners.

## A common charge identity

Write D=3I−A for adjacency A. Then D²=21I−7A+2J and D1=−11·1. For a signed independent set s with k entries of modulus one and signed sum d, and m fields f_i agreeing with s at all k sites, set z=Ds−Σ f_i. A genuine 018 has square 18, sum zero and Df_i=7f_i. Thus
~~~
Σ z_v(z_v+1) = 21k + 2d² + 18m − 14mk − 11d + 2 Σ_{i<j} f_i·f_j.
~~~
On the specified sites z equals (3−m)s. All charges on the left are nonnegative even integers. We use the [all-rank support and product theorem](../2026-12-25-all-rank-018-slot-and-support/): distinct 018 lines have absolute product at most ten, never nine. At positive products 7, 8, 10 there are no opposite-sign overlaps and the total number of common sites is the product. At 8 and 10 neither sign contributes more than five; at 7 we will already have five positive and two negative agreements. Each support consists of two independent nine-sets with degree four across.

## Five of one sign

Reverse signs if necessary. Three distinct fields positive on the five sites would give
~~~
0 ≤ Σ z_v(z_v+1) = 2(j12+j13+j23)−56
~~~
where jij denotes the ordinary inner product of fields i,j. Since nine is impossible, two products must be ten and the other at least eight. Say j12=j13=10. By the support theorem f1−f2 and f1−f3 are signed-unit ordinary 016 fields. Their product is 18−10−10+j23, either six or eight. This also shows they are distinct even up to sign. Both values contradict the [ordinary product bound](../2026-12-28-all-rank-016-product-three-excluded/).

## Four of one sign and one of the other

Orient the four positive. Two fields with product j would give 2j−14 on the right. The four positive sites alone cost eight. Hence j≥11, impossible.

## Three positive and two negative

Let B consist of the two negatives. In each support they have four positive neighbours each, all taken from the six positives other than the three prescribed ones. They share at least two and cannot share more than two. These are precisely the two common neighbours of B in the ambient graph, so are forced in every completion. Thus there is a common positive set P of size five. Both members of B see exactly the same two points of P.

Suppose two different fields f,g complete the pattern. Apply the charge identity to the all-positive P with m=2. The total is 2j−4, of which P spends ten. Hence j≥7. There are exactly five common positives and a common negative set H of size r=j−5 in {2,3,5}, containing B. Put q(v)=|N(v)∩P|. On each negative shore the sum of q is 20. On a common negative z=2−q, and on a private negative z=1−q. A private negative with q≥3 or a common negative with q=4 spends at least two more units. The total still available is 2(j−7).

* **j=7.** The two members of B contribute four in total. All seven private negatives have q≤2. This gives at most 18, not 20.
* **j=8.** There can be at most one private negative with q≥3 across both fields. In a field with no such point, the six private negatives supply at most twelve, and B supplies four. So the third common negative t must see four of P. This uses the entire remaining charge; every private negative on either side has q=2.

  Write T=N(t)∩P. The two points of P seen by B cannot both belong to T: they would share both vertices of B and also t. Exactly one belongs to T since |T|=4. In each field the sixteen incidences out of T use four at t and two at B. The remaining ten on six private negatives require at least four pairs in T to have a private common neighbour. Across the two disjoint private groups this costs at least eight pair incidences. But each of the six pairs in T already shares t and has only one more common neighbour available. Contradiction.
* **j=10.** The four private positives and four private negatives of f have e edges between them. The [unrooted angle-ten theorem](../2026-12-24-018-angle10-low-crossing-excluded/) for f+(−g) gives e∈{11,12}. The four private negatives therefore receive 16−e edges from P, leaving 4+e≥15 from P to H. The two members of B receive four in total. At most one of the other three can receive four, since two four-subsets of P meet in at least three points. Thus the total is at most 4+4+3+3=14.

## Counting distinct labels

Each line contributes 2·C(9,5)=252 monochromatic flags. For every choice of a negative site there are five positives not adjacent to it. Taking any four, and then allowing either orientation, gives 2·9·5=90 mixed flags of type 4+1. For type 3+2, choose two negatives with two common neighbours on the positive shore. Their union of positive neighbourhoods then has size six, leaving precisely three positive non-neighbours. The 36 negative pairs have 9·C(4,2)=54 common-neighbour incidences within the positive shore. At least 18 pairs must have two. Both orientations therefore give at least 36 mixed flags of type 3+2. These 126 or more mixed flags are all exclusive.

By [the missed-opposite-site theorem](../2027-01-01-five-independent-witness/), at least 18 of the monochromatic flags per line are also exclusive. Every other monochromatic label has at most two owners. Thus there are at least (126+18)N exclusive labels and at least (126+18+(252−18)/2)N distinct labels. Counting signed labels up to simultaneous reversal incurs no further divisor: for mixed flags the majority sign specifies the shore and for monochromatic flags the underlying five-set specifies the shore on any given line.

Run `python3 -IB verify.py` to check the arithmetic, including an independent degree-profile test for the two-negative case. The graph-theoretic inputs are linked above; the script does not assume existence of any surviving graph.
