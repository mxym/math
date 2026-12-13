# The two z1 contacts across the split matching forms

Use the [five-satellite split hypotheses](https://github.com/mxym/math/commit/db6b7290b32d91877867acbf6a98992bbf035441) for an SRG(99,14,1,2). Thus a line K=xyz has exactly four grid pages 0 to 3. At root x the hidden pair U=x0,x1 supports pages 0,1,2 by satellites S_0,S_1,S_2, and V=x2,x3 supports page 3 by W. At y the hidden pair Y=y0,y1 supports page 3 by T. The hidden matchings in image order are x to y = 0213, y to z = 0123. Hidden digits are not page labels. There are six previously unresolved forms listed at the end. In each, x to z carries U to {z0,z2} and V to {z1,z3}; the mate of z1 is z_m with m=0 or 2. Call U straight for x0 to z0, swapped otherwise; V straight for x3 to z3, swapped otherwise.

**Claim.** Let a,b be the T children with contacts x1,x3 respectively, and c the child *diagonally opposite a* in T. Suppose c sees z3. This holds automatically when b sees y0, in particular whenever V is swapped, by the [two-parent proof](https://github.com/mxym/math/commit/4ea6f7940739cb5e16cf3e7c4cb9f08db0b580cf). It is **not** assumed automatically when b sees y1.

The two visible x parents of c require two different exterior witnesses. Both see z1. Their hidden pairs are y3 z1 and either y2 z1 or x3 z1. In the latter alternative **both U and V must be swapped**. If U is straight, the common neighbour of c,z3 uses x1. If V is straight, the W child seen by c uses x2. There are further constraints in the table below. These are necessary conditions, not an exclusion of an entire form or a new global bound.

## 1. The same child c for both hidden parents of b

Recall that every exterior point of a grid projects to a unique site of it, since internal pairs have all their common neighbours there and the 90 outgoing edges cover the exterior. The 60 sites D off K and its three groups V_x,V_y,V_z of non-K neighbours see two sites in each group, from distinct pairs. One contact is visible in each page; write f for the sequence of their groups. This leaves two hidden contacts. A satellite child is a site in D seeing one hidden and one visible parent of that satellite.

The four T children have external labels x1,x3,z2,z3 once each, by projection of these unmatched signs. The minority pages i,j of a,b (where they see x) differ by the [split minority lemma](https://github.com/mxym/math/commit/2724f6edda586cf031c590cf0098224dba9cf852); write k for the third page among 0,1,2. Since a is a child of S_i, the [opposite-child rule](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a) gives a on y1 and the opposite c on y0, with c seeing x on i. In particular c is not b. Denote the remaining child by d. The child cycle is a,b,c,d,a. In our assumed branch c sees z3 and d sees z2. The z minority pages are j for c and i for d since their multiset is {i,j} and c has x on i.

Here are the literal assignments. The word order is i,j,k,3. The last column gives the two pairs sharing visible T parents; no sign on those parents is prescribed.

|Hidden parent of b|a : xzzy|b : zxzy|c : xzxy|d : zxxy|Visible pairs in T|
|---|---|---|---|---|---|
|y0|x1 y1|x3 y0|y0 z3|y1 z2|ab, cd|
|y1|x1 y1|x3 y1|y0 z3|y0 z2|ad, bc|

Thus c always has visible x parents on i,k. Its two T-child neighbours always have external labels x3,z2; which one shares its hidden parent changes. If x3 matches z1, then x3 and y1 already have common neighbours x2,z1 and the second row cannot occur.

## 2. Six places on one list

Let L_c be the six D neighbours of c other than b,d (degree 14 less six group contacts and the two cycle neighbours). Each projects to c in T, so cannot see y0,y1 or have f(3)=y. For a hidden site r the number of members seeing r equals 2 minus its contact bit at c, minus the contacts of c with its mate or crossing matches, minus the contacts of b,d with r. These are exactly the common-neighbour deductions. In both rows of Section 1 this gives

|Condition|x0|x1|x2|x3|y2|y3|z0|z1|z2|z3|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|V straight|1|2|2|0|2|1|[m=0]|2|[m=2]|1|
|V swapped|1|2|1|1|2|1|[m=0]|2|[m=2]|1|

Indeed x0 has already used y0; x3 has used b, and the V sign matching z3 has used z3. At z0 the deductions include y0, at z2 they include d, and the mate of z3 has a further deduction from z3. Neither y2 nor y3 is either child's hidden y parent.

For clarity we repeat the capacity argument without assuming the first row of Section 1. Each of c's visible x parents on i,k has a unique common neighbour with c in L_c. No root is seen by c, nor is the paired sign of the parent or its crossing matches in the same page. Neither b nor d can supply it since each already shares a T parent with c. The two witnesses differ since any one neighbour of c can share only one site with it.

Three distinct members of L_c see U, since x0,x1 already share x. None can be a witness: it would be a child of S_i or S_k, whereas c already projects there at a parent. A fourth member w is the W child to which c projects (c sees neither defining axis and b,d see page 3 at y). This member sees V and the visible x site of page 3, so is neither a U member nor a witness. The two witnesses take the remaining places.

Let h denote the unique common neighbour of c,z3. This is the single z3 entry in the table. It cannot be a witness and is not w, since z3 already projects onto W at its matched V sign. Thus it sees U. In fact **every** D site seeing U with z3, or with z1, is an S_r child. For each of the two labels its three S_r projections are children and are different since a child cannot use three x contacts. They exhaust the four U common-neighbour slots less one already used by the label's mate in {z0,z2}. Likewise U with y3 forces an S_r child, with the fourth slot used by y2. Since the S_i,S_k projections are already visible parents, h must therefore be the S_j child, and neither other U member can see z1 or y3.

## 3. Allocating the contacts

The W child w cannot see z1 or y3 since both match V. It has one external hidden label, hence either y2 or z_m by the table and its projection to c. Neither h nor the two other U members can see z1 or y3 either. It follows that both witnesses see z1 and one also sees y3. The other cannot see z_m (the mate of z1), or a U sign. And x2 z1 is impossible: for V straight they are adjacent with common neighbour y1, for V swapped they already share x3 and y1. Thus the second witness sees either y2 or x3 along with z1.

Besides h the other two U members have either a V contact or an external hidden label y2 or z_m. In the latter case their other x contact is on page 3, because each of y2,z_m already matches U and cannot project to an S_r child. Call such a U member inactive. If the second witness sees y2, there is one U V member and one inactive member since L_c has two V contacts, one in w. The inactive member and w supply y2,z_m once each. If the second witness sees x3, there are two inactive members and no U V point. This requires V swapped by the table.

Whenever U is straight in the remaining forms, m=2. The inactive pairs with y2 or z2 must both use x0: x1,y2,z2 are a triangle so no two of them have a common neighbour in D. But L_c has only one x0. Thus U straight forces a single inactive member, the second witness y2 z1, and x1 at h and at the U V member.

## 4. Scope table

The two-parent proof supplies the first restriction in each row. Here “either” means the present restrictions do not decide that choice. All later columns apply **only when c sees z3**. An entry such as “x2 at both” means the V sign x2 at w and at the unique U V member. For straight U, “x1 at both” refers to h and the U V member.

|z pairs|x to z|b uses y0 forced?|Second witness|Other sign restrictions|
|---|---|---|---|---|
|01,23|2013|no|y2 z1|x2 at both|
|01,23|2031|yes|either|not decided|
|03,12|0213|no|y2 z1|x1 at both; x2 at both|
|03,12|0231|yes|y2 z1|x1 at both|
|03,12|2013|no|y2 z1|x2 at both|
|03,12|2031|yes|either|not decided|

For the three rows where b is not forced by the first restriction, b on y1 with c seeing z2 is left untreated. No branch is declared realizable.
