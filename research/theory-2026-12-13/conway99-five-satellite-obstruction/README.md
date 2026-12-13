# A five-satellite obstruction and seven split matching forms

Work in an SRG(99,14,1,2). As in the [four-page proof](https://github.com/mxym/math/commit/6994483e7935b6d02c9c8a2bcec2c08aa0c71f42), let K=xyz be a line (triangle) in exactly four induced 3 by 3 rook grids, called pages 0,1,2,3. At t in K the sites of V_t=N(t) outside K form six pairs, four visible (one per page) and two hidden. Different groups are matched by adjacency, respecting each visible pair and thus the hidden sites. A hidden pair supports a page if its axis and the visible axis of the page at its root give a grid called a satellite. A satellite's four points off the two defining axes are its children.

Suppose U at x supports 0,1,2 and V at x supports 3, and a hidden pair Y at y supports 3. These are **only five named satellites**. Assume Y has precisely one matching edge to U. Number the x signs so U=x0,x1 and V=x2,x3. Number y so Y=y0,y1, with the x-to-y matching 0213 in image order. This is always possible: the two sites matching Y are x0 and x2. Label the z sites by the y-to-z matching 0123, with no a priori constraint on which z labels form pairs.

**Claim.** With these conventions the case where z has pairs 01 and 23 and x-to-z matching 0231 is impossible. No further supports at y or z are required. There are at most six other split matching forms, not asserted realizable. No unsplit case or global bound is decided here.

## 1. Normal forms by common-neighbour capacity

Projecting to a grid is single-valued off it: its internal pairs already use all their common neighbours, and there are 90 outgoing edges to 90 exterior vertices. Each of the 60 sites in D outside K and the three root groups sees two sites from distinct pairs in each group. It sees one visible site per page and therefore two hidden sites. Write f(r) for its visible group in page r. Seeing both parent types of a named satellite characterizes being one of its children: the two parents have just their root and their child as common neighbours. The children are in D by projection to the corresponding page.

Each of y1 and y3 must project onto children in each of the three U satellites, since neither label matches U. For either projecting label the three children are distinct: a site with U and two visible x contacts is impossible. Each child uses a common-neighbour slot of the label with x0 or x1. There are four slots in total for each label. Already y1 shares y0 with x0 and y3 shares y2 with x1. Thus **neither z1 nor z3 can match into U**, since it would use another slot. In particular the x-to-z matching is among

    0213, 0231, 2013, 2031.

This equality of the two images of U at z uses only the three U satellites and the split at y.

The z pairing cannot be 02,13. Indeed if x0 matches z2, then x0,z0 have three common neighbours x1, y0 and z2. Thus x0 matches z0 and x1 matches z2. Now x0,y0,z0 and x1,y2,z2 are two triangles. Together with K they have exactly seventeen induced edges: nine within the triangles, six from roots to corresponding sites, and two between the nonroot triangles (x0 x1 and z0 z2). This is forbidden by the [nine-site density gap](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/conway-99-involution/grid-density-gap/README.md).

If z pairs are 01,23, the matching 0213 is likewise forbidden: use K and triangles x0,y0,z0 and x2,y1,z1, with the two intertriangle mate edges now at y and z. This leaves seven forms before the five-satellite obstruction:

|z pairs|Possible x-to-z images before the obstruction|
|---|---|
|01,23|0231, 2013, 2031|
|03,12|0213, 0231, 2013, 2031|

These are necessary alternatives by labelling, not a claim of pairwise inequivalence.

## 2. Four children without packet enumeration

For the remainder let z pairs be 01,23 and the matching 0231. Write S_r for the U satellite on page r for r=0,1,2, W for the V satellite on 3 and T for the Y satellite on 3.

Each T child sees a hidden y parent and a visible y parent, leaving exactly one other hidden contact, necessarily at x or z. The unmatched labels x1,x3,z2,z3 project onto T children, so they are those four contacts, each once. Write a,b for the x1,x3 children, with their single visible x pages i,j respectively. In the remaining two pages of 0,1,2 each sees z. The z-labelled children have the analogous pattern with x and z interchanged. Each of the two visible x sites in any one of pages 0,1,2 must project onto a T child and those children differ since the visible sites form a pair with common neighbour x. Thus the two z minority pages equal i,j as a multiset.

The child a is in S_i. By the [opposite-child rule](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a), which uses only S_i,T and the two respective pages, its opposite hidden signs match and its diagonal opposite in T also sees x on i. Thus a uses y1 (x0 matches y0). The child b uses y0 since x3,y1 have common neighbours x2,z1 already. The [split minority lemma, theorem and Sections 1 and 2](https://github.com/mxym/math/commit/2724f6edda586cf031c590cf0098224dba9cf852) has exactly the five supporting hypotheses above. It gives i different from j. Write k for the remaining page. The diagonal opposite a must now be the y0-parented z child c, not b. The remaining child d has parent y1, opposite b. Thus in order i,j,k,3 the visible words of a,b,c,d are xzzy, zxzy, xzxy, zxxy. There are **only two assignments** of z2,z3 to c,d, independently of any packet test.

## 3. Support audit of the two assignments

* If d sees z3, use [the orientation proof, Sections 2 and 3](https://github.com/mxym/math/commit/caf5483a60bb780347263060c83eb58f3c0a1a81). Its list L at d uses T, the page-3 pair count and hidden matchings. Its projections at x are to a in S_i, to visible parents on j,k and to a child in W. The three projections of z3 requiring U children use only S_0,S_1,S_2. All exclusions of the other hidden sign for the neighbour on d,z3 use the displayed matchings, T parents or the common-neighbour bounds. Thus its fourth page-3 position contradiction applies with the five named satellites.
* If d sees z2, use [the closing proof, Sections 2 through 4](https://github.com/mxym/math/commit/aa9fd747d186e1847761744fc0233d397640ab45). Its four rows count hidden contacts on T exterior lists using the matchings and the child cycle just obtained. The only other projections are to S_0,S_1,S_2 for U saturation and to W for the assignments of its four children. The nonrepetition of y3 z1 and the two required common neighbours of c with its visible x parents use only those rows, pair matchings and ordinary common-neighbour counts. They give the contradiction with the same five satellites.

In particular the old packet indices in those notes are merely illustrations for a more specified chart. Neither the number of those packets nor retention by any test under extra supports is used here.
