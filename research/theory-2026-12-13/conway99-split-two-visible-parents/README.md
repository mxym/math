# Two visible parents in a split four-page matching

Adopt the [five-satellite hypotheses and labels](https://github.com/mxym/math/commit/db6b7290b32d91877867acbf6a98992bbf035441) in an SRG(99,14,1,2). We use those hypotheses only through the normal-form paragraph, not its obstruction. Thus the line K=xyz has four pages. U=x0,x1 supports 0,1,2 by satellites S_0,S_1,S_2, V=x2,x3 supports 3 by W, and Y=y0,y1 supports 3 by T. The hidden matching x to y is 0213, y to z is 0123. In either remaining z pairing (01,23 or 03,12), x to z carries U to {z0,z2} and V to {z1,z3}. A hidden digit is a site label and never a visible page sign. Write D for the 60 points off K and its neighbourhood.

**Claim.** Of the two children of T with external x labels, call the x1 child a and the x3 child b. If b uses y0, the child with external label z3 has hidden parent y0 and is diagonally opposite a. Moreover the unique common neighbour of that child and z3 is a child of the U satellite on b's minority page. In particular the hypothesis on b holds whenever the matching sends x3 to z1, irrespective of the z pairing or the order of the two U images. These are necessary conditions, not a further exclusion of a whole matching form.

## Children

The unmatched labels x1,x3,z2,z3 project to the four children, one per child. The x minority pages i,j of a,b differ by the [split minority lemma](https://github.com/mxym/math/commit/2724f6edda586cf031c590cf0098224dba9cf852). The opposite-child rule at a in T and S_i gives its hidden contact y1, since the opposite x0 matches y0. Its diagonal opposite c in T projects to x on i, so c cannot be b. Write d for the remaining child. The positions c,d have external z labels. Their y parents are y0 for c and, under the hypothesis b has y0, y1 for d. The child cycle is a,b,c,d,a. As the minority multisets agree, in order i,j,k,3 (k the unused third page) the four visible projection words are

    a: xzzy    b: zxzy    c: xzxy    d: zxxy.

To verify the sufficient hypothesis on b, if x3 matches z1 the nonadjacent pair x3,y1 already has common neighbours x2,z1. A child b seeing both is impossible. Thus b uses y0. We do not assume this argument applies if x3 matches z3.

## The capacity test

For p equal to c or d its six neighbours in the root groups and its two cycle neighbours leave six other neighbours L_p in D. Each member projects to p in T. Suppose p is the child seeing z3.

1. The two visible x parents seen by p in distinct pages each require a common neighbour with p in L_p. Indeed p has no root neighbour and sees neither the other sign at x nor either matched sign of the other groups in that page. A cycle neighbour already has with p a common parent in T, not one of the x sites. Thus the unique common neighbour for each edge is on the list. The two are different or one adjacent pair would have two common neighbours.
2. Likewise p and z3 require a common neighbour h in L_p. No root is seen by p; among the groups z3 is adjacent only to its hidden mate and its x and y matches, none seen by p. Neither cycle neighbour sees z3. This h cannot be one of the two witnesses in step 1 since p,h already share z3.
3. Count u, the number of members of L_p with a U contact. These are different members since the two U sites have unique common neighbour x. Each U sign is nonadjacent to p and gives two slots. The z3 contact is matched to V, not U. If p=c, one slot goes to y0 and no cycle neighbour uses U. If p=d, the y1 contact is matched to V, but a uses one slot and c none. Visible contacts cannot use these slots in the groups. In either case **u=3**.
4. A U member cannot serve the two visible parents of step 1, even separately. It would be a child of S_r on that parent's page r, but p already projects into S_r at its visible parent. Also p must project onto W at a child since neither defining axis is seen. Neither cycle neighbour is such a child (all project to y on 3), so that child is in L_p. It already sees V and a page-3 x parent, hence sees neither U nor the parents in step 1. Thus these four distinct members together with the two witnesses exhaust the list.
5. Consequently h is either the W child or a U member. The W child cannot see z3 since z3 already projects onto W at its matched V sign. Every member of D seeing U and z3 is an S_r child for some r. Indeed z3 projects to a child in each S_r, and they are different as a common child would need three x contacts. Together they exhaust the common-neighbour places in D with U: among the four potential slots the mate of z3 already occupies one, as that mate is z2 or z0 and matches a U sign. Thus h is such a child.

But d already projects to a on S_i and to visible parents on S_j,S_k, so h cannot occur for p=d. Hence p=c. That child uses visible parents on i,k and has only S_j left, proving the assertion.
