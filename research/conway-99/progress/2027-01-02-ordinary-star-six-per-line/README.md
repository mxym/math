# At most six heavy contacts per unit of ordinary point load

Zhang, Yongxian

Assume station 7-rank 38 and **no ordinary light pair**, as in the [star occupancy cut](../2027-01-02-ordinary-star-occupancy-cut/README.md). At any site x, with m ordinary axes through it and P pairs sharing a full square there,

    P ≤ 6m.

This strengthens 23P≤140m. Summing over x gives **b₄≤24D**: each ordinary axis contributes 16 incidences and each unordered heavy pair contributes exactly four. This is not an upper bound of six on the degree of an individual axis, nor is it an exclusion of rank 38.

We reuse the complete necessary conditions, not the price multipliers, of the linked cut proof. In particular the seven colors on pairs of active tips are private, full at occupancies 1 through 5, and unused. At each tip the row records its mate flag v, load t, peripheral use count y, number d of full labels and full occupancy histogram c. Write δ for the sum of i(4−i)cᵢ. If P>6m, the identity Σδ=30m−4P forces **Σδ≤6m−4**. Here and throughout, sums of tip quantities are taken over the k active tips at the fixed site.

Apply three further restrictions from the [thirteen-occupant theorem](../2027-01-02-ordinary-coedge-cap-thirteen/README.md):

* Delete t>13.
* At t≥12 require y=0.
* Among all k tips, at most two have t≥12. Use the additional inequality Σ [t≥12] ≤ 2. We need no other restriction on the high-edge subgraph.

The [deficit-nine point bound](../2027-01-02-ordinary-coedge-deficit-nine/README.md) gives 13P+18k≤93m. The same active-star caps in k and the same mate range as in the occupancy cut thus leave exactly 48 triples (k,j,m) to check for P>6m. Every price below tests all generated rows and permits arbitrary multiplicities. No equality of LP and physical populations is needed.

For 39 triples a single price suffices. In eight cases divide the tips by t≥4 as in the earlier proof. In the remaining case divide instead by c₃+c₄+c₅≥3. For each such division, condition on every possible size h of the marked set and again use the original directed cuts for every union of colors. For clarity, if w is the degree in a color union and ε flags the marked tips, then Σ εw ≤ Σ min(w,h−ε): count incidences ending in the marked set, classifying by their other endpoint on the right. This works for either division, since the inequality holds for **any** subset of tips.

The certificate format is that of the occupancy cut with target coefficient 138 (i.e. 23·6) rather than 140. Insert the additional high-tip inequality immediately after the upper bound on Σd and before any color cuts. The 168 integer prices have 1,024 nonzero terms. Each takes a signed combination of equality rows and a nonnegative combination of upper-bound rows; it is nonnegative on every column and strictly negative at the target. The verifier recomputes every coefficient and the full set of parameter triples, without trusting candidate lists.

Run `python3 -IBu verify.py` with Python 3.10+ and the standard library. It pins the underlying scalar generator in the sibling [nonuniform edge proof](../2027-01-02-ordinary-no-uniform-four-edge/) by its file hash. Alternatively pass the path to that directory as the only argument. Numerical optimization is used in discovery only.

