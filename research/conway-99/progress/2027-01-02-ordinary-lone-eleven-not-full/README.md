# Eleven uses of the lone tip do not cover all twelve full partners

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38 without ordinary light pairs, fix a station x carrying 23 ordinary 016 axes on thirteen active tips. Denote by q the unique active tip whose mate is inactive. If xq has load eleven, it cannot have twelve full labels. Thus if it is central on all eleven axes it has **exactly eleven** full labels, by the [eleven-axis deficit theorem](../2027-01-02-ordinary-eleven-deficit-nineteen/). We do not rule out the star, or assume that q must be central on every axis.

## A ledger with q as a marked tip

Assume all twelve q-pairs are full. Then q cannot be peripheral in any block, since that would require a private partner. Use the [thirteen-tip saturation theorem](../2027-01-02-ordinary-thirteen-saturation/): there are 38 full pairs in the star, and the twelve paired tips must each send one private positive to q's inactive mate. In particular each of them is peripheral in at least one block. All full pairs have load at most four: the ones through q by its load eleven and the [pentad bound](../2027-01-02-fivefold-ordinary-ten-occupants/); elsewhere each block using the pair requires two different further tips, all distinct across the blocks, among only nine positions after excluding the endpoints and their two active mates.

On the twelve paired tips there are 26 full edges. Call such an edge marked if it occurs with q. At each of the eleven q-blocks, among the other three tips two are peripheral and one is central. Exactly two of their three pairs are full, directed here **from** the peripheral endpoint **to** the central endpoint. These 22 marked edges are all different by triple uniqueness. Only four full edges are unmarked.

For a paired tip i let t count its blocks, y its peripheral uses, d its full degree including q, and cⱼ the multiplicities of its full partners at load j. Use all the scalar and endpoint restrictions in the [saturation proof](../2027-01-02-ordinary-thirteen-saturation/), now with d+y≤11, no fivefold square, and y≥1. A label of load j has 2j different further corners: when i is peripheral at most one of the two corners fails to be a full partner of i; otherwise both are full. At least

    max(0, 2j+1−d, j−t+y)

of its j occurrences therefore have i peripheral. Individual counts cannot exceed min(j,y); summed over all full partners the actual number is exactly 2y. For the label q let n denote its load at i and a its number of uses with i peripheral. Impose these same bounds, n−a≤t−y and y−a≤t−n. Exactly 2n−a marked full edges occur at i, so 0≤d−1−2n+a≤4. The totals over the twelve paired tips are

    Σ(t,y,d,n,a) = (81,46,64,33,22).

Indeed total star loads are 92 and 46, q uses eleven and zero, and its full degree is twelve out of total degree 76. Each q-block uses three other tips including two peripheral ones.

## Match the two ends of every internal full edge

Group the paired tips by (d, t=y). Each tip contributes the following demands to its group:

* cⱼ−[j=n] internal full edges at load j;
* 2y−a peripheral uses of the tip on these edges;
* t−y−(n−a) uses where both endpoints are central (a central tip has just one other central tip in its block);
* a marked outgoing edges and 2(n−a) marked incoming edges.

For an internal full edge of load j with endpoint types T and U, let u,v count the uses peripheral at the respective ends. They are disjoint since a pair with both tips peripheral would be private. The edge supplies one degree in each endpoint group at j, the peripheral counts u,v, and j−u−v central-central uses at both ends. If marked it supplies one outgoing and one incoming in the chosen orientation, requiring a positive peripheral count at its tail. At an endpoint of degree d we require at least 2j+1−d peripheral uses, increased by one on an unmarked edge because q cannot be one of its 2j corners, though it is a full partner. A tip peripheral on every block has that count exactly j. Allow identical endpoint types and every indicated split, even if not simultaneously realizable.

The column for a tip records its totals and group demands; that for a full edge counts one internal edge and subtracts its supplies. All constraints are equalities. The target has twelve tips, the five displayed totals, 26 edges and zero group balances. On all 2,247 tip columns and 1,029 edge columns, the signed integer combination in price.json is nonnegative, whereas its value at the target is −6. This is the contradiction. The certificate has 39 nonzero multipliers and does not rely on a floating-point feasibility decision or a choice of full-pair histogram.

Run `python3 -IB verify.py` with the [nonuniform-edge generator](../2027-01-02-ordinary-no-uniform-four-edge/) in its sibling location or pass its directory as the first argument. The Python standard library suffices.
