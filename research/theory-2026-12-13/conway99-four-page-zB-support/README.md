# The z-B support in the fixed four-page chart

In the [previous explicit registration](https://github.com/mxym/math/commit/15fdef17488f9c5386a23e15ae0fc6fc0a60257a), the **z-B support on page 0 alone suffices**: no z-A support need be assumed. This is a conditional obstruction to that particular four-page configuration in an SRG(99,14,1,2). It does not exclude support only at z-A, no designated z support, the entire chart, all B points, or the graph.

## 1. Coordinates and packets

A line is a triangle. Let K=xyz have exactly four induced 3 by 3 rook grids through it, called pages 0 through 3. Use the four-page matching and satellite packet lemma in the cited proof, with the following explicit data. The twelve sites in each V_t=N(t) outside K form six disjoint pairs; four visible pairs are the page perpendiculars at t, and the hidden pairs A,B have labels 01 and 23 respectively. The three hidden matchings in image order are x to y = 0213, y to z = 0123, x to z = 0231. The named supports are:

| Root | A | B |
|---|---|---|
| x | 012 | 3 |
| y | 13 | 2 |
| z | none required | 0 |

Each support specifies the satellite grid through that hidden axis and the page perpendicular at the root. Additional grids are allowed. Let D be the 60 points outside the three groups and K. Every point of D has two neighbours in each V_t, one visible contact per page in total and precisely two hidden contacts. Its type consists of its visible root word f(0)f(1)f(2)f(3), with x,y,z coded 0,1,2, and its two actual hidden labels with their groups. The four children of a satellite, off its axes, are exactly the points of D seeing one hidden parent of that pair and one visible parent of that page in its group.

The files four.py and packets.py are unchanged from the cited proof. Generate the same six families of equations for the named supports (352 rows), and the same packet normalizations and child consistency rows (151 more rows). The proof of those rows uses only the supports named, not a pair of supports at z. There are 380 remote types and 212 packet columns. The packet counts in order x-A-0, x-A-1, x-A-2, x-B-3, y-A-1, y-A-3, y-B-2, z-B-0 are 42,42,38,42,12,8,26,2.

### Why the final two choices suffice

For T the z-B-0 satellite, its four children have exactly one additional hidden label each. These are x0, x3, y0, y1 once each, since the two other labels in each group already match into z-B. The remaining root of the additional hidden contact receives one of pages 1,2,3 as a minority page; the third group receives the other two. The multiset of two minority pages is the same on the x and y sides by the packet lemma.

For a child with y0 or y1 the minority page cannot be 1 or 3. This would also be a y-A satellite child, but the opposite hidden signs would have to match; y-A matches z-A, not z-B. Both minority pages are therefore 2 on each side. With label x0 the child is also an x-A-2 satellite child. The opposite x1 matches z2, so this child's hidden parent is z3. Its opposite child in T must also project to group x on page 2 by the opposite-child lemma. Thus the two x-labelled children are the diagonal pair, and the x3 child has hidden parent z2. The y-labelled children are the other diagonal pair, with one parent of each hidden sign. This leaves the following two cases, in which a dash separates contacts and does not denote adjacency:

|Packet column, zero-based| Word 2101 | Word 2010 |
|---|---|---|
|590| x0–z3, x3–z2 | y0–z2, y1–z3 |
|591| x0–z3, x3–z2 | y0–z3, y1–z2 |

In either case the two internal D neighbours of a child are the two children in the **other** column of this table. The argument does not choose the actual visible signs. The cited packet enumeration independently gives exactly these two choices. An embedding selects one actual packet, even though the linear relaxation could have a fractional mixture. For 590, omit column 591 and use normalization to fix 590. These 503 equations already give a contradiction below.

## 2. Projecting the other points onto T in case 591

Keep both columns, adding the equation fixing 591 to one. A point of D is free for T if it sees neither axis off the root in T, equivalently f(0) differs from 2 and neither z2 nor z3 is seen. Exactly 24 physical points are free. Indeed 20 see the visible pair on page 0 at z and 20 see one of the hidden pair z2,z3 (each parent has 10 neighbours in D, and the two signs cannot have a remote common neighbour). The intersection is precisely the four children of T. Each free point projects to exactly one child by unique projection on T.

Every child c has 14 neighbours of which six are in the root groups and eight in D. The latter include two children of T; the remaining six must be free by uniqueness of projection. Thus the four lists of six are disjoint, even if the same type occurs several times. For each of the 161 free **types** distribute its original multiplicity over the four lists, with one equation per type. The following list quotas specify the 142 further equations.

For a remote type d put X_h(d)=1 when hidden site h is seen, and P_ti(d)=1 when f(i)=t, with 0 otherwise. For any named satellite S use its child indicator C_S and the two child indicators split by its hidden parent sign. For each c first count the following features among **all eight** of its D neighbours, then subtract the feature counts of its two internal neighbours given by the table. The remaining number is the required sum over the list of six.

* Constant 1 has total 8.
* For hidden site h the total of X_h is 2−X_h(c)−sum X_k(c), with the sum over hidden neighbours k of h. Indeed c and h have 2−X_h(c) common neighbours in the whole graph. None is in K. Among the three root groups the only possible common neighbours are the hidden mate of h or either of its two cross-group matches, and the sum counts just these.
* For visible group t on page i the total of P_ti is 3−P_ti(c). Sum common-neighbour counts between c and the two visible sites there, getting 4−P_ti(c). Exactly one common site in the root groups is counted: the unique visible neighbour of c in that page is adjacent to exactly one of this pair, whether by the mate edge or the cross-group matching. In D no point sees both signs.
* For satellite S with hidden parent labels l,r in group t and page i the child total is
  1−X_l(c)−X_r(c)−P_ti(c)+3 C_S(c).
  If c lies outside S, remove any projected parent from the unique projection count. If c belongs, it is a child, sees two parents and has two child neighbours. In this latter case alone add two further equations: the two neighbouring children have one of each hidden parent, since one changes the hidden sign and one changes the visible sign. No other sign-specific equation is imposed for S.

There are 1+12+12+8 basic features per child. All four children need the two split equations on T; only the x0 child also has them on x-A-2. This gives 4 times 33 plus 10 equations. In forming nonnegative distribution columns one can omit a choice exceeding a residual quota, a neighbour sharing both hidden labels with c (adjacent points have only one common neighbour), or a neighbour sharing two satellites as a child with c. The last case is in fact redundant here: the free point cannot meet T as a child and c belongs to at most one other named satellite. Equations for types with no choices remain in place.

## 3. Verification

All rows are equalities. In each branch take the signed integer vector y supplied for the system M w=b, w nonnegative. The check uses integer addition and multiplication on every column.

|Branch|Rows|Columns|min of transpose(M)y|b dot y|
|---|---:|---:|---:|---:|
|590|503|591|0|−81|
|591|807|1,083|0|−54|

Consequently in neither branch can there be an embedding, since it would give a nonnegative vector w with 0 ≤ w dot transpose(M)y = b dot y < 0. Replay with standard Python, assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -B -S check.py > actual.out
    cmp actual.out check.out

The optional freeze.py uses NumPy and SciPy to discover multipliers and can overwrite the JSON files. Its numerical optimization status is irrelevant to the exact checks.

Reproduction archive: `conway99-24-Bsupport.tar.gz`, SHA-256 `501d29cd2918c545601d19e73d10fad26c167dc9b3d9a89c821741eadcbd7830`.
