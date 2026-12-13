# The remaining orientation of the four-page chart

Assume the fixed chart of the [minority-page proof](https://github.com/mxym/math/commit/2724f6edda586cf031c590cf0098224dba9cf852) in a strongly regular graph with parameters (99,14,1,2). A line K=xyz (triangle) has degree four: its four induced 3 by 3 rook grids are pages 0,1,2,3. At each root t in K the twelve neighbours off K, called V_t, form six adjacent pairs: four visible page pairs and two hidden pairs A=01 and B=23. The actual hidden matchings, in image order, are x to y = 0213, y to z = 0123, x to z = 0231. A hidden axis supports a page if its axis and that page's perpendicular at the same root make a grid, called a satellite. Assume x-A=U supports 0,1,2, x-B=V supports 3, y-A supports 1,3 and y-B supports 2. **No support at z is required.**

Let T be the y-A satellite on page 3. A child of T is a point off its two defining axes. Of the four children, exactly one has external hidden label z3. **This child must have hidden parent y0, not y1.** Thus six of the twelve different-minority packets in that proof are excluded. The other six are not excluded here. No other matching chart or global graph bound is asserted.

## 1. Coordinates with no change of labels

As in the cited proof, any point off a grid sees exactly one of its vertices, its projection. Each point of the 60-element set D outside K and the three groups V_x,V_y,V_z sees exactly two sites in each group, from distinct pairs. It sees one visible site per page; write f for the word of the four corresponding groups in page order. The remaining two contacts are hidden. A satellite's four children lie in D and are characterized by seeing one defining visible parent and one defining hidden parent.

The four children of T have external labels x1,x3,z2,z3, each once by projection into T. In the table below let a denote the x1 child and b the x3 child. Their minority pages, the positions with visible projection to x, are i and j. By the preceding theorem they are different; write k for the remaining page among 0,1,2. The x1 child also belongs to the U satellite on i, so the opposite hidden signs must match. It uses y1 since x0 matches y0. The x3 child uses y0: x3 and y1 are nonadjacent with the two common neighbours x2 and z1, leaving none in D.

For a contradiction assume the z3 child d has hidden parent y1. The z2 child c then uses y0. The diagonal opposite a in T is the other child projecting to x on page i, by the opposite-child rule in the [satellite packet proof](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a). It cannot be b since j differs from i, nor d since d shares the hidden parent y1 with a. Thus the diagonals are a,c and b,d. By equality of minority multisets the z minority pages of c,d are j,i respectively.

These are the six relevant rows in the published packet order. Words use 0,1,2 for groups x,y,z, respectively. The heading of each word column gives the actual contacts.

| Packet | i,j,k | a : x1 y1 | b : x3 y0 | c : y0 z2 | d : y1 z3 |
|---|---|---|---|---|---|
|629|0,1,2|0221|2021|0201|2001|
|630|0,2,1|0221|2201|0021|2001|
|631|1,0,2|2021|0221|2001|0201|
|633|1,2,0|2021|2201|0021|0201|
|634|2,0,1|2201|0221|2001|0021|
|635|2,1,0|2201|2021|0201|0021|

The proof below works for every ordering of i,j,k in these rows; it never uses relabelling as a graph automorphism.

## 2. Three page-3 positions already used

The neighbours of d in D number eight, after its six contacts in the root groups. Of these the neighbours in T are a,c. Denote the other six by L. Every point of L projects to d in T and so sees no defining parent there.

**Page-3 quota.** Exactly three members of L have f(3)=x. Indeed d projects in page 3 to a visible site at y, and is nonadjacent to both page-3 visible sites at x. Of the four common-neighbour places the only one in the root groups or K is this y-visible site, matched to one of the two signs at x. The remaining three lie in D and are distinct since the paired visible sites already share x. Neither a nor c contributes, since both project in page 3 to y.

**Hidden quotas.** The contacts of L with x0,x1,x2,x3 have multiplicities 2,1,0,2 respectively. Each of these hidden sites is nonadjacent to d. Only x2 sees either of d's hidden labels, and it sees both y1,z3. No hidden site at x can see any of d's visible labels, and there is no common root. Thus before removing a,c the D multiplicities are 2,2,0,2. Removing a uses one x1 contact; c has no hidden x contact.

At x the point d sees the visible sites on pages j,k. This accounts for its projections onto the two U satellites there. On page i it projects onto the child a of that U satellite. Hence L contains no child of **any** of the three U satellites. On the other hand d sees neither a parent nor the root of the V satellite on 3. Its projection to that satellite must be a child; neither a nor c has a V label, so this child lies in L.

The three U contacts in L therefore come from three different points (U is an adjacent pair). Each such point must also see either a V sign or a visible site of group x in page 3. These are the only other x possibilities, since any other page would give a U child. The two V contacts are on distinct points, and one is the V satellite child just identified. That child sees V and page 3 at x, so cannot see U. Thus at most one U contact can accompany a V contact. At least two U points and the V child, all distinct, already use the three places with f(3)=x.

## 3. A forced fourth position

The adjacent pair d,z3 has a unique common neighbour h. It lies in D: d sees none of z3's group neighbours z2,x2,y3 and sees no root. Neither a nor c sees z3, so h belongs to L. One hidden contact of h is z3. We check every possibility for the other one.

* **x0 or x1.** The site z3 matches x2, not U. Its projections onto the three U satellites are children: z3 sees no x root, U sign or visible site there. They are three different children since a common child of two satellites would use three contacts at x. They exhaust the possible common neighbours in D of z3 with the two U signs. Indeed x0,z3 have at most two common neighbours, and x1,z3 already have the common neighbour z2 outside D, leaving at most one in D. A point with both U and z3 contacts must therefore be one of the three children; none lies in L.
* **x2 or x3.** There is no x2 contact in L. The nonadjacent pair x3,z3 already has common neighbours x2 and y3, leaving no place in D.
* **y0 or y1.** These are T parents, and h already projects to d.
* **y2 or y3.** The nonadjacent pair y2,z3 already has common neighbours y3 and z2. If h saw y3, the adjacent pair h,z3 would have two common neighbours, d and y3.
* **z2** is paired with z3 and already has z as their unique common neighbour.

Only z0 or z1 remains. Thus h sees two hidden z sites and no visible site at z. Its visible page-3 projection cannot be at y, since that would be a defining T parent. Consequently f(3)=x at h. Both its hidden labels are at z, so it is different from the U and V points already using all three such places in Section 2. This is impossible.

The entire exclusion is by this counting argument. In particular an older six-site local control need not satisfy it. For example in the earlier packet 631 test, type 82 had a local witness including type 245 (x0,z1 with word 1210) and type 38 (y3,z3 with word 0102). Type 38 violates the adjacent-pair argument above. The earlier control was for the stated local quotas only, not an embedding.
