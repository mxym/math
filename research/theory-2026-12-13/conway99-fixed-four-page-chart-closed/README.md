# Closing the fixed four-page chart by two visible parents

In an SRG(99,14,1,2), take a line (triangle) K=xyz contained in exactly four induced 3 by 3 rook grids, called pages 0,1,2,3. At each root t of K the twelve sites in V_t = N(t) outside K form six adjacent pairs. Four pairs are visible, one per page; the other two are hidden, called A=01 and B=23. We write x1, for instance, for hidden site 1 at x, **not** a visible site of page 1. Between root groups the edges give perfect matchings preserving each visible page pair.

**Claim.** The following simultaneous data are impossible. Hidden matchings in image order are x to y = 0213, y to z = 0123, x to z = 0231. At x the axis on U=x-A supports 0,1,2 and V=x-B supports 3; at y the axis on y-A supports 1,3 and y-B supports 2. Support means that the hidden axis and the perpendicular in the specified page are in a grid, called a satellite. No z support is required, and additional supports are allowed.

This completes the fixed chart previously called registration 24, not other registrations, an exclusion of every B point, or a solution of the graph problem. The argument is by counting, without any computation.

## 1. Remaining cases

Use the [minority-page lemma](https://github.com/mxym/math/commit/2724f6edda586cf031c590cf0098224dba9cf852) and the [orientation lemma](https://github.com/mxym/math/commit/caf5483a60bb780347263060c83eb58f3c0a1a81) with the above data. Recall that every exterior point projects to a unique vertex of a grid: all common neighbours of internal pairs are already accounted for, and the 90 outgoing edges cover the exterior. Each site of D, the 60 points outside K and all three V_t, sees two sites of each group in distinct pairs. It sees one visible site per page; write f for the four groups of those contacts. Its other two contacts are hidden. The four off-axis points of a satellite, its children, lie in D. Seeing a hidden and a visible parent of that satellite characterizes its children among D, by the two common neighbours of the parents.

Write S_r for the U satellite on page r in 0,1,2; W for the V satellite on 3; and T for the y-A satellite on 3. The four children of T have external hidden labels x1,x3,z2,z3, each once, by projecting the unmatched labels onto T. Call them a,b,d,c respectively. As in the two lemmas, a sees y1 and b sees y0. The orientation lemma gives c on y0 and thus d on y1. Let i,j be the respective x minority pages of a,b; they differ by the minority-page lemma. Let k be the third page among 0,1,2. Since a lies also in S_i, its diagonal opposite in T projects to x on i by the [opposite-child rule](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a). This is not b (wrong page) or d (same hidden parent), so it is c. The other diagonal is b,d. Therefore the child cycle is a,b,c,d,a.

In page order i,j,k,3 the words are respectively xzzy, zxzy, xzxy, zxxy: c has its z minority on j since it projects to x on i and the minority multisets agree. For reference the entire remaining table in actual page order 0,1,2,3 is below. Digits 0,1,2 code x,y,z; the headings specify **contacts**, not edges between hidden sites.

|Packet|i,j,k|a : x1 y1|b : x3 y0|c : y0 z3|d : y1 z2|
|---|---|---|---|---|---|
|638|0,1,2|0221|2021|0201|2001|
|639|0,2,1|0221|2201|0021|2001|
|640|1,0,2|2021|0221|2001|0201|
|642|1,2,0|2021|2201|0021|0201|
|643|2,0,1|2201|0221|2001|0021|
|644|2,1,0|2201|2021|0201|0021|

All arguments below apply simultaneously to the six orders, without treating any permutation as an automorphism.

## 2. Exterior lists

A child p of T has eight D neighbours, of which two are its cycle neighbours. Write L_p for the other six. A point of D seeing neither y0 nor y1 and having f(3) different from y projects to a child of T, hence belongs to exactly one such list. Conversely each list member has these properties.

Here are the numbers of occurrences of each hidden contact among the members of each list. Append the number of members with f(3)=x, and the forced W child by external label, proved below.

|List|x0|x1|x2|x3|y2|y3|z0|z1|z2|z3|f(3)=x|W child|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
|a|1|1|1|1|1|2|2|1|0|2|3|z0|
|b|1|1|1|1|2|1|1|1|2|1|3|none|
|c|1|2|1|1|2|1|1|2|0|1|3|y2|
|d|2|0|1|2|1|2|2|1|1|0|3|z2|

For a hidden h, take 2 minus its contact bit at p, then subtract each hidden neighbour of h seen by p (mate or crossing match), then the contacts with h by the two cycle neighbours of p. These subtractions account for all common neighbours outside the list since no root is seen by p and visible sites do not match hidden sites. For instance the z2 counts start at 2,2,2,1. The group deductions are 1,0,1,0 (x1 at a and z3 at c), the cycle deductions 1,0,1,0 (d at both). For f(3)=x the two visible signs give four common-neighbour slots with p; exactly one goes to the visible y sign of p in that page, and no internal child contributes. No point of D can see both signs.

A useful observation: every point of D with a U contact and one of y3,z1,z3 is an S_r child for some r. For each such hidden label, the projections into the three S_r are children, since the label does not match U. They are distinct: a common child would use U and two visible contacts at x. The combined capacity in D of the two U signs with each of these labels is at most three: for y3 the pair x1,y3 already has common neighbour y2; for z1 the pair x0,z1 has z0; for z3 the pair x1,z3 has z2. This proves the observation.

The S_r children on the lists can also be counted directly. In L_a there are two children of S_i, using both available U contacts: a belongs to S_i and neither b nor d has a U contact. In L_b there is a child of S_k since b sees no parent or root there and neither a nor c is such a child. Similarly L_c contains a child of S_j. In L_d there are none: on j,k the visible contacts already give projections, and on i the projection is a. In fact S_j is the only U satellite contributing to L_c because c sees the visible parents on i,k. Similarly b projects via a on i and a visible parent on j.

By the crossing matchings, W has exactly one child with each of the external labels y0,y2,z0,z2; write W(h) for that child. This follows by projecting each unmatched label; no matched label can project to a child. W(y0) projects in T to y0. The others belong to the lists. The children a,c,d see neither root nor parent of W so each needs exactly one of those three, whereas b sees x3 in W. In particular W(z2) must be in L_d, since L_a and L_c have zero z2 capacity. This uses the only z2 in L_d.

The hidden pairs x0 z2, x1 z0 and x0 y2 each occur on exactly one point of D. Indeed all are nonedges; their only common neighbours outside D are x1, x0 and x1 respectively, by the matchings and mate edges. Each such point must have f(3)=x. Its second hidden label already matches a U sign, so cannot project to a child on any S_r. The other x contact therefore cannot be visible on 0,1,2. It follows that all three points are on the lists.

The x0 z2 point is in L_b by the z2 capacities and W(z2) above. Thus the S_k child in L_b uses x1. The x1 z0 point is in L_c: it cannot be in L_a or L_b since the x1 contacts there are already U satellite children, or L_d since the capacity is zero. This exhausts z0 in L_c, so W(z0) is in L_a and W(y2) in L_c. This proves the last column.

## 3. Coupling L_d and L_c

We use juxtaposed labels to indicate the two hidden contacts of a list member. Two distinct members of a single list cannot have the same pair, because they would have both labels and their list centre as common neighbours.

In L_d, besides W(z2) there are two different points seeing x0. Neither is a U satellite child. Each must pair x0 either with a V sign or with y2: y0,y1 are forbidden, y3,z1,z3 are excluded by the observation in Section 2, z2 is exhausted, and x0,z0 are adjacent with common neighbour y0 already. The U signs themselves are paired with unique common neighbour x. Thus three remaining positions must take z0,z0,z1, one each since these signs are a pair. They must also take both y3 contacts. These therefore give y3 z0 and y3 z1, one each. The latter **cannot recur anywhere in D**, since y3,z1 already have x3 as a common neighbour outside D.

Now consider the unique member h of L_c seeing z3. It cannot see x2 or y3: either would give the adjacent pair h,z3 two common neighbours, c and the named site. The pair x3,z3 has x2 and y3 as common neighbours already; y2,z3 has y3 and z2. The T parents y0,y1 are forbidden; z0 and z2 have no remaining capacity. Thus h is either the S_j child (when it sees U) or z1 z3.

Suppose h is the S_j child. After removing x1 z0, W(y2), and h, the three remaining positions of L_c must carry one U, one V, y2, y3, z1, z1. The U contact cannot go with y3 or z1 by Section 2 since the only possible S_j child is already used. Hence U goes with V or y2. Either way the last two positions each need one z1, and one also needs y3. This repeats the forbidden y3 z1. Consequently **h sees z1 and z3**.

As h has two hidden contacts at z and cannot project on page 3 at y, it has f(3)=x. Together with x1 z0 and W(y2) it fills the three such places in L_c. Thus among the two other U contacts one is the S_j child and the other must pair U with V: it sees no visible x site on page 3 or on any supported U page. The residual labels for the S_j child and the last position are U, y2, y3, z1. Since y2,y3 cannot occur together, and y2 already matches U, the S_j child has y3 and the last position t has y2 z1.

For clarity the resulting multisets are below. Each U or V in a pair denotes an **undetermined sign** of that axis, respecting the preceding counts; the table does not assert independent sign choices. W(h) includes a V sign. The x0 y2 point must be in L_d since it is in none of the other lists. This also gives the final V z0 in L_d by subtraction.

|List|Six members by hidden contacts|
|---|---|
|L_c|x1 z0, W(y2), U V, z1 z3, S_j child with U y3, y2 z1|
|L_d|W(z2), x0 y2, x0 V, y3 z0, y3 z1, V z0|

## 4. Two distinct visible parents cannot both be served

In pages i and k the child c sees two different visible x sites, say u and v. The edge c,u must have a common neighbour. None is in K since c sees no root. In V_x the only candidate is the paired sign of u, unseen by c. In either other group the only candidate is the visible site matched to u in its own page, also unseen by c since that page has a unique projection. Thus the common neighbour lies in D. It cannot be either cycle neighbour of c in T: each of b,d already has with c a common parent in T, distinct from u. The common neighbour must be in L_c. The same argument applies to v. The two required members of L_c are **different**, or else an adjacent pair consisting of c and that member would have both u and v as common neighbours.

Yet the members with x1 z0 and W(y2) see a hidden x sign and the visible page-3 site at x, so have no other x contact. The U V member sees no visible site at x. The S_j child sees only page j at x among visible sites. Finally h with z1 z3 already shares z3 with c, so the adjacent pair c,h cannot share u or v as well. Only t remains for two different members, a contradiction.
