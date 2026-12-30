# A crossing at a negative tip: a two-way whole-graph bill for retained one-cap 226s

Zhang, Yongxian

In an actual SRG(99,14,1,2) retain at most one genuine one-negative-cap 226 per positive pair and choice of zero cap. Let g be the retained population and H=8316-g (4158 nonedges, two possible cap choices each). This hypothesis concerns retained fields, not the unrestricted genuine 226 shell. All geometric statements except explicit shell exclusions are rank-free. For a charged field x of charge Q, its sum is -11Q and (A+4I)x=-2Q·1; d_v=(3I-A)e_v, d_v²=23, x·d_v=7x(v)+2Q. Here an isolate is negative with no negative neighbors, hence for a genuine 226 no positive neighbors either. A charged unit field takes only 0 and ±1.

## The crossed pair is not the previously counted same-negative-edge pair

Fix an ordered adjacent negative/positive flag (z,a), let alpha be their triangle partner, and write y_i (twelve labels) for the rest of N(z). Every site outside N[z] has exactly two nonmate parent neighbors of z, and each nonmate pair has one such site (the other common neighbor). Let q_i have parents alpha,y_i, and let u_i have parents a,y_i. The twelve q_i are exactly the neighbors of alpha outside N[z]. Let s_i be the triangle mate of u_i,y_i.

The [complete 33-site deck](../2026-12-29-226-second-mate-33-deck/README.md) gives two opposite roles at the fixed flag.

* I at j: other positive q_j, zero cap alpha, negative edge z y_j. The leaf at a,alpha is z, its partner sees the other root q_j.
* II at i: other positive s_i, zero cap u_i, negative edge z y_i. Now y_i is the leaf at s_i,u_i, and z its partner. Here s_i is outside N[z] (z has only a as a positive neighbor); it is nonadjacent to a,alpha. Indeed alpha already sees a and is zero in this mother: it is not y_i and the only negatives of N(z) are y_i, with z itself outside that open set. If alpha saw s_i it would be a second zero cap, impossible.

Thus in each role the roots and the cap specify at most one retained field at each i; a geometrically impossible label is just a hole. Each retained field gives exactly two I flags and two II flags (one of each role for each positive, using its own zero-cap leaf or the partner of the opposite zero-cap leaf). For either role the potential stock across 1386 ordered flags is 16632, of which exactly 2H are holes. In either field z is negative, its open link has a positive, its indicated y negative, all others zero. The linked negative pair sees just one positive each and hence each has just one negative neighbor.

Let b be a retained II at i. At alpha, b sees the positive a and hence five negatives, one of which is z. Exactly four q_j are negative. None is q_i: the negative y_i already has its negative neighbor z. Since no q_j sees a and s_i is a nonneighbor of alpha, at most two of the four can see s_i. At least two are therefore isolated negatives of b. Obtain an **ordered crossing** whenever the I mother c at such a j is retained, first using all four or alternatively just the isolates. A missing I slot spoils at most eleven crossings (not twelve, since i=j is impossible). Hence actual ordered population D and its isolate subpopulation D_iso satisfy
~~~
D >= 8g-22H,       D_iso >= 4g-22H.
~~~
They are nested, not additive. At g>=7944 these bounds are 55368 and 23592 respectively. Counting fields in the ordered roles does not further multiply by physical flags: a is the only common positive (q_j is negative in b), c's zero cap gives alpha, their unique triangle mate is z, then the two y markers are determined. A reverse ordered comparison, if present, is not silently identified as an unordered one.

## A single raw charge-three field, with its *unmarked* population bounded

Write q=q_j, s=s_i, r=||b-c||²/2, m=[c(s)=-1], and
~~~
S=b+c-d_a,           ||S||²=83-2r,     charge 3 .
~~~
At z,a the values are both -1. On N(z) the only positive is alpha; there are precisely three negatives a,y_i,y_j and no doubles. Indeed a’s only adjacent sites in N(z) other than its own diagonal contribution are alpha. Given the actual (S,z), alpha and then a are forced; its two remaining negative neighbors have only two assignments to I,II. The physical roles reconstruct each input as above. No large shell is assumed unit.

If two assignments give the same marked S, their two unordered pairs have common midpoint and the same radii (all inputs norm 26). Each of the two cross differences from a mother in the first splitting to the second splitting shares the positive a, and their half-squared distances sum to r. The four mothers really are distinct: a second assigned I has a different q, the two II at distinct slots have different zero caps, and an I cap is alpha whereas an II cap is not. On L+226 each nonzero such half-distance is at least nine. A nonunit at norm <=16 would translate a double towards charge one to norm <=11, below 21 (larger coordinates are even more strongly excluded). The unit Fano case at 14 is excluded by [absence of true 230](../2026-12-30-226-no230-fano-contacts/README.md), and 016 is absent. Thus at r<18 the multiplicity at (S,z) is at most one on L. At arbitrary rank the same argument gives one at r<14 by the neutral minimum 14.

Here is a restriction on the *whole* S, not merely on its distinguished star. Let P be the S-positives and p their number. If the two eight-element negative neighborhoods at a have l+1 common sites (one is z), then 2<=l<=7. They are subsets of fourteen with the common zero alpha. In fact their union has at most thirteen, proving the lower bound. The positives of S in N(a) are precisely the common zeros there, numbering l-1. Outside N[a] the only possible positive is s, present just when m=0. All other entries are 0,-1,-2, with all negative doubles outside N[a]. Thus
~~~
p=l-m,   1<=p<=7,   d=#negative doubles=25-r-p.
~~~
The last identity follows from norm minus absolute negative mass, namely ||S||²=33+2p+2d. In N(a) the common zeros span at most one edge: the single-mother [33-deck](../2026-12-29-226-second-mate-33-deck/README.md) gives one negative mate pair at the negative cap and at most one further within-root pair. In the seven mate cells, with eight negatives and six zeros, the number of zero-zero pairs is one less than the number of negative-negative pairs. If s is positive in S, only b's **zero** cap u_i among a,s's two common neighbors can be S-positive (the other cap is b-negative). Thus the entire S-positive graph has at most two edges, at most one after omitting s, and maximum degree two. Alpha itself is isolated in this graph: its two link neighbors a,z are S-negative, its remaining neighbors are the q_k, where the sole input positive (q_j in c) cancels. The center a has h=p or p-1 S-positive neighbors; h>=1 in either case.

Every S-double v has signed neighbor sum +2, while it can see at most three S-positives (two common neighbors with a, plus possible s). Therefore the doubles are independent. If m=1 both neighbors of v common with a must be positive, v sees no S-negative at all, and distinct v use different positive-parent pairs: d<=binom(p,2). If m=0 the doubles missing s similarly use pairs among p-1 positives. Among those seeing s, each sees at least one positive parent in N(a); a fixed parent has at most two common neighbors with s. There are also at most six such doubles: s has eight b-negative neighbors, including the b-negative cap in N(a) and y_i (whose c value is zero). These two are distinct because a is not adjacent y_i. Hence
~~~
m=0: d <= binom(p-1,2) + min(6,2(p-1)).
~~~
In particular all r<=24, and one-sided m=0 has r<=23.

For a fixed actual S, count ordered licenses (a,alpha). Alpha must be a positive neighbor of the negative single a; the edge a,alpha recovers z uniquely. A center sees h=p or p-1 positives, h>=1.
* p=1: its only positive is isolated and has just ten negative weight in its link, giving at most ten licenses.
* p=2: alpha isolated forces the two positives nonadjacent. Together their links have negative weight twenty. Each negative double sees both positives, consuming four such weights. There are at most 20-4d licenses.
* p=3: each qualifying center has at least two positive neighbors. Its h licenses cost binom(h,2) real common-neighbor tickets, whose total over all centers is at most 6. Thus at most 12 licenses.
* p=4: a center seeing all four precludes all others (a pair of centers cannot have three common neighbors). Otherwise each of the four three-subsets admits at most one center. At most 12 licenses.
* p>=5: any two centers would share at least p-2>=3 neighbors; at most one center, thus at most p licenses.

Multiply these license caps by at most 2 (or by 1 for r<18 on L). One may reduce them further by demanding the literal marked star, zero/negative occupancy, the stated parent restrictions, and the isolated alpha. In particular D>=55368 at the conditional dense endpoint needs at least 1385 different actual charge-three fields *even without* any short-axis counts. These are across several shells, not necessarily 1385 distinct 337s.

## The isolate subclass has a second, one-field or short neutral payment

For an isolate crossing, q is nonadjacent to s and a. Put W=b-c+d_q, of charge one, squared norm 2r-5. At q its value is +1. Its whole link is zero or negative single: b vanishes there (q was isolated), c is zero or negative, and d_q contributes -1. Away from q and that link only s can be a double, of sign +, exactly when m=1. W(z)=0; its whole link is zero except the two negatives alpha,y_i, which are nonmates. Indeed d_q subtracts at alpha,y_j, cancelling the original positive difference at y_j. Given (W,z), the two choices of alpha recover a and y_i, hence the II field b; the single negative double of b-W=c-d_q recovers q (at all other sites this field is unit). Thus **at most two** ordered sources for each actual (W,z), including nonunit W. The positive counts above refer to S, not to W.

For m=0 this is a genuine unit W with a positive q having no positive neighbors. Its six negative neighbors are precisely c's zeros at q, so at most one of their mate pairs is an edge, by the same 33-deck. At m=1, s is also an isolated negative in c (neither a nor q is its neighbor). Then
~~~
f=W-d_s,  ||f||²=2r-14,   charge zero
~~~
is genuinely signed unit: at s it is -1, q stays +1, and each neighbor of s has c=0 and b nonpositive, with W=-1 or 0 there. On a common neighbor of s and q both input values are zero and the station corrections cancel. The other parent pi of s in N(z) differs from a,alpha,y_i and the mate of y_i: s has parents y_i,pi, and sees neither a nor alpha. The f-star of z has just one negative alpha, one positive pi, and they are nonmates (alpha's mate is a). The sites q and s have no same-sign neighbors for f: in the corrected q-link a common q,s neighbor is zero and others nonpositive; the s-link is analogous. For a fixed oriented (f,z) one recovers alpha,pi and a; selecting q among the positive neighbors of alpha recovers y_j as its other parent at z, and the I mother c. Then f+c-d_q=b-d_s has unique negative double s, reconstructing the rest. Alternatively a choice of s among the negative neighbors of pi recovers y_i, b and then q. Thus per ordered axis/root license there are at most the smaller of these two actual cross-shore degrees. Do not identify the two orientations of f without counting their eligible marks.

At m=1 the nonzero f costs at least 14, so r>=14 at all ranks. On L+226, r=15,19,20 are impossible for this mutual-isolate subclass (they would be genuine 016/024/026). On the one-sided subclass r>=13 by the charge-one minimum and r=13 would be an absent genuine 121 on L. This gives simultaneous bills for the same physical crossings, **not the sum** of separate supplies. Neither g>=7944 nor the extinction of this six-marker palette is proved here.

Reproduce the physical link masks, profile costs, license arithmetic and counts with `python3 -IB verify.py`. No inference draws on a zero raw shell not specified by the palette.
