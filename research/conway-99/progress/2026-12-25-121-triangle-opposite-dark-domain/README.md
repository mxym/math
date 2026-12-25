# Only products zero and one can give nonunit short outputs from two incident triangle-edge 121 directions

Zhang, Yongxian

This is a rank-free, all-shell result for two physical centered 121 **lines on distinct edges of the same actual triangle**. With the normalization of [the earlier charge-two pivot theorem](../2026-12-25-121-triangle-unit-pivot-inverse/README.md), the entire nonunit class at r=2 disappears. In particular

    b27=b29=0,    2Q3≤I27,   2Q2≤I29.
    b31≤min(C22,U230[1]),   b33≤min(C24,2G232).

Here I_s counts actual isolated positive edges on directed *unit charge-one* fields of cost s. C_t counts isolated positive edges whose triangle cap is negative on directed unit *neutral* fields of cost t. U230[1] counts directed charge-two unit 230 fields with exactly one positive edge; G232 is the full raw charge-two shell. As before K29=Q2,K31=Q1,K33=2Q0; b_s counts reflection pairs, not endpoints. The preceding b29≤min(N020[1],U228[1]) is replaced by zero; 2G230 and 4G232 improve to U230[1] and 2G232, respectively. We do **not** claim r=2 itself is impossible.

**Physical graph tested.** On the common i-wing there are six matched pairs of tips. Each of the two directions picks opposite signs in every mate pair. For one direction each of its positive (respectively negative) dark points is uniquely represented by its pair of opposite-signed parents in this wing: distinct same-signed tips are not mates and already share i, leaving a unique other common neighbor. The three darks of each sign give a perfect matching on the six tips of the requisite sign. A given parent pair across any of the four lists is therefore the *same physical vertex*, and a vertex on two lists has exactly the same parent pair there. On each direction's darks the graph is an induced six-cycle, equivalently all edges from one triple to the other except a perfect matching. Respect the full induced adjacency on their intersection. Keep all forced parent edges and all six tip-mate edges. We need not guess whether extra edges join two darks private to different directions: adding neighbors cannot cure two adjacent stations with two common neighbors or two distinct stations with three. No quotas from the other two wings or the rest of the graph are required to prove the exclusions below.

Write d for disagreement on mate axes, I,J for respectively same- and opposite-sign shared darks, after orienting the short output with nonnegative r=3−d+I−J. The earlier short-pivot proof shows J≤2 and at most one of the opposite darks can have each sign in the first direction. If there are two they must be adjacent. When both I,J are nonzero, at most one common dark in each sign-comparison cell is possible (two common darks agreeing with the same sign and an opposite-change site would require that site to miss two points on one opposite triple of its own induced six-cycle). No true graph or field is quotiented by an assumed automorphism.

**Independent complete replays.** In verify.py name the tips so the first ray has word zero, its first matching is fixed, and its second is in one of three relative types. Two matchings of six sites have alternating union of type 2+2+2, 2+4 or 6 (a common matching edge is a doubled length-two cycle), giving the three representatives and justifying the naming. Every second word and every pair of second-ray matchings are then tested. In verify.cjs fix only the disagreement axes to the first d by *renaming the six tip pairs* and independently enumerate all 15⁴ ordered matching choices there, including the first two. Both enumerate both 3! choices of omitted matching (i.e. all 6×6 pairs of cycle choices). Reject an index only by inconsistent induced graphs, a required absent edge between two opposite-change sites, or an actual common-neighbor violation on forced edges. Closed dark/wing cases have no continuation even after arbitrary later edges.

Independent JavaScript C6-compatible / surviving representative counts:
```
 (r,d,I,J)       before -> after
 (2,2,2,1)       1152 -> 0
 (1,3,2,1)       1296 -> 0
 (1,2,1,1)      17280 -> 192
 (0,2,0,1)      62208 -> 16128
 (0,3,1,1)      38880 -> 288
 (0,3,2,2)         81 -> 9
```
These cover *all* nonunit short outputs (J>0); normalizations count different labeled boards in the two programs. None of the survivors is claimed to be realizable. In particular r=1 still has one local type, r=0 three.

**No second pivot for one marked inverse.** Let P={j,k} be the marked edge, a the dark with h(a)=2, v=h*+d_a, c=h−d_a. Whether we fix (v,P) or (c,P), a fixed pivot recovers the marked output, hence at most one ray pair by the established marked-inverse theorem. If two distinct pivots a,b supported the same (v,P), then the two outputs are v−d_a and v−d_b. At a they have values −2 and either +1 (b nonadjacent) or +2 (b adjacent); v(a)=v(b)=1. The analogous (c,P) outputs c+d_a,c+d_b give the sign reversals there. At a dark, an output value of magnitude two uses both directions with agreeing contributions; magnitude one uses exactly one. The two possible lines on any one edge have disjoint dark cycles, so a nonadjacent b would force exactly one common projective line between these sources. If this common component has the same sign in both expressions, their difference has cost 24 from two orthogonal lines on the other edge. If it flips, their difference is twice one norm-12 component plus signed summands from two distinct orthogonal norm-12 lines on the other edge. Its squared norm is 72+4t, with t integral because all distinct-edge products on this triangle are integral. Neither can equal (d_a−d_b)²=42 for nonadjacent a,b. If b is adjacent instead, both old lines must be the same and both signs flipped, since at a the values are opposite extremes. The squared difference then is 4(24−2r), not the adjacent-station difference 56 for r=0 or 1. This proves uniqueness per fixed field and marked edge, including different pivots and the two possible output pairs at angle zero.

The edge jk is always isolated on the +1 sites of v. It is also isolated on c: h is nonpositive at every other neighbor of j or k; among them only neighbors of a could become positive after subtracting d_a. Such sites are precisely a's two active parents in that wing, with h=−1 because h(a)=+2 and the tip sign is opposite to its parent dark, giving c=0 there. The cap i stays −1. Therefore each cost s bad pair pays one (c,P) counted by C_{s−9}. At r=1 only J=1 survives, so a is an isolated positive in v (h* has no +2 and at neighbors of a we subtract one); j,k give its isolated edge. Every charge-two cost-30 field is signed-unit: shifting at a positive double would give charge one below 21, and at a negative double charge three of cost at most 33 but with a positive entry for −2 (or below 33 for a stronger negative). Thus v has exactly four positives, and its only positive edge is jk. At r=0 every v has at most five +1 sites by its triangular sum, so at most two isolated positive edges. The two displayed bounds follow.

**Uniform collision pressure.** Define the observable supply
```
X=(I27+I29+I31)/2+I33/4+min(C22,U230[1])+min(C24,2G232)/2.
```
The rank-free physical low-angle demand D=max(0,g/2−462,g−1386), g=G121, satisfies D≤X: sum Q0,…,Q3 using each unit edge mark at most once at its cost and the new bad-pair prices. Thus 2772−g≥max(0,1848−2X,1386−X). In the [unrestricted 138-coordinate rank38 joint price](../2026-12-24-rank38-joint-shell-surplus.md) the separate term 21(2772−g) consequently pays at least 21 max(0,1848−2X,1386−X), alongside all the other shell terms already in that inequality. Use R′−B≥S−55440 as there and do not add the old and new versions. For instance, if X≤1000 the unrestricted rank38 lower bound for R′−B is at least ceil(2985.75+21·386/16)=3493. At the no016/no-true026/no337 face g≥1266, thus X≥171 regardless of 018. Nothing here proves X≤1000 or an upper bound for R′−B, nor excludes an entire rank.

Run `python3 -I verify.py` and `node verify.cjs` for the two finite replays.

