# At most five fivefold squares through any physical edge

Zhang, Yongxian

On both remaining rank-38 fourth-entry palettes of the Conway 99 problem, **at most five** of the twelve physical squares through an actual edge can each have five ordinary 016 sources. The proof applies to every through-edge degree, with or without genuine 228. It does not rule out edges with five fivefolds or the fourth entry itself.

## Six marked labels force a triple packing

Orient the through fields positive at p and negative at t. On each side of the edge there are twelve actual wing tips. The cross-wing matching numbers both wings by the same twelve strip labels; on each individual wing adjacency is a perfect matching. Each source uses three tips on each wing; either three full labels, or two full labels and one private tip on each wing at two **different** labels. A private tip's label is never full in any source: its owner would otherwise have a fourth agreement with that source only on one tip of a candidate square, contradicting the result that each third through-agreement forces a whole shared square. Distinct full blocks share at most one label and never contain both labels of an in-wing matched pair. The blind part of each source has four positive stations; the 72 blind stations are positive in at most one source each by the same third-agreement rule. Thus the number r of through sources is at most 18. The [whole-wing proof](https://github.com/mxym/math/commit/f1d4fd142e7294ca152f80613bf9e1156b5018d7) and [angular table](https://github.com/mxym/math/commit/4af7b76abc6db41bbaf4d2fc16a99beed123d2f3) justify these physical facts.

Suppose six full labels each carry five sources. Call them hard. The incidence count 30 on these six labels and at most fifteen common label pairs imply r≥15: if the hard degrees of the sources are k, then sum k=30 and sum binomial(k,2)≤15, whereas binomial(k,2)≥k−1. Write x for the number of two-full-label sources and x_S for those of them through a selected fivefold S. Its five sources use exactly eleven **actual left tips**: the common S tip plus two distinct private-to-that-group tips on each of five sources. Overlap elsewhere would force a second shared full label. The x−x_S two-label sources outside the group must have distinct left private tips not in these eleven, so x−x_S≤1. Summing over the six hard labels gives 6(x−1)≤sum x_S≤2x, hence x≤1. If x=1, its two necessarily different private labels are globally unused as full labels, leaving m≤10 full labels. The r blocks cover 3r−2 different label pairs. In the left-wing matching at least max(0,m−6) pairs lie among these m labels, and none is covered. Thus 3r−2≤binomial(m,2)−max(0,m−6)≤41, contrary to r≥15. So x=0 and every block is a triple. In particular a hard label's five triples cover all ten label pairs incident to it **except its single left-wing mate**.

A quick physical consequence is that fifteen different sources cannot represent all hard pairs separately, even with further sources (this complements the [signed K6 argument](https://github.com/mxym/math/commit/dfe1204a28eb57363d64fd5a4c3a08edf2d14aee)). If they did, each hard label would miss a soft mate and the six mates would be all different. Each soft label would therefore occur with exactly five hard labels. But the hard-touching sources are then precisely the fifteen hard pairs with one soft label attached: for each individual soft label the number of hard labels covered is **even**.

## Exhaustive hard-touching charts

Fix only the actual left-wing matching, not the right-wing matching. Normalize its h hard-hard pairs, its 6−2h hard-soft pairs and its h soft-soft pairs, where h=0,1,2,3. Ignore every soft-only source; no later constraint supposes absence of such sources. The chart to generate is the set of triples touching at least one hard label, avoiding all left-matched pairs, no two triples covering the same pair. It must cover every nonmate pair touching a hard label exactly once. If u_j counts triples with j hard labels, then u1+2u2+3u3=30 and u2+3u3=15−h. Consequently the chart has 15+h+u3 triples; the ceiling 18 permits pruning exactly when h+u3>3.

The generator starts with the unused pair set equal to all nonmate pairs on twelve labels. For the first still uncovered pair touching a hard label, branch over every hard-touching triple containing it whose three pairs are unused. Remove those pairs and repeat; terminate only after every required pair is covered. Chart orbits are under **all** permutations of the six hard names and six soft names that preserve the actual left matching. The counts (raw, then orbit representatives) are:

| h | labelled charts | orbits |
|---:|---:|---:|
|0|156,960|224|
|1|143,280|1,505|
|2|97,024|775|
|3|40,704|26|

Of the 2,530 orbits, 7 have 16 hard-touching sources, 307 have 17 and 2,216 have 18. The verifier also checks every output chart literally against the set of required, forbidden and single-use label pairs.

## Necessary rank-six compatibility on the entire marked chart

Every physically fivefold label is pure: see the [completed mixed-fivefold exclusion](https://github.com/mxym/math/commit/6353a6997f32f4eb4827deb5349dde3508a6f87d). Any two chart sources on a label of observed multiplicity five must have product +4. A shared label observed fewer times permits both +2 and +4 even when the unmarked sources could raise its occupancy. Sources sharing no label permit all of −2,0,1,+2. These are precisely the safe through tableaux from the angular reference; in particular no absence of a rare charge or finite payment is used here.

The saturated integer −4 lattice has dimension 44; modulo 7 its radical contains the rank-38 image of 27I+J−9A. Hence the through-field Gram has rank at most six in F7. Choose a label incident to five observed sources, whose Gram A=5I+4J has inverse 3(I−J) in F7. Let b denote a remaining source's vector of five products to this anchor. The Schur complement must be c t t^T for c=1 or 3, allowing also the zero residual. For every anchor product tuple respecting the observed angular sets, iterate all t in F7 with 3(b·b−sum(b)^2)+c t²=2. For each pair of columns (b,t),(b',t') the predicted residue 3(b·b'−sum(b)sum(b'))+c tt' must belong to its allowed angular set. Integer bitsets retain exactly those states consistent with all selected columns. Variable ordering chooses the smallest remaining domain; no cutoffs, analytic continuation, field isometry assumptions, or numerical approximations are made.

Run `python3 -IBu verify.py` with Python 3.10+ and GNU C++17. All four matching cases are generated anew. Both square classes yield **zero** compatible Gram matrices on all charts. Thus six fivefolds cannot coexist at an edge; the simultaneous absence of all such systems does not imply graph nonexistence.
