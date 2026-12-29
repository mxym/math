# Closed three-root configurations among one-cap 226 fields

Zhang, Yongxian

Fix an actual SRG(99,14,1,2). A genuine one-cap 226 field b has two positive vertices j,k, 24 negative vertices, with exactly one zero common neighbor z of its positives. At most one such actual field is retained at each (z,{j,k}). Let g be the number of retained fields, H=8316-g the missing directions. No other fields are introduced by the retention. The incidence theorem below is independent of rank and palette.

### Count *fully occupied* three-root sets

The [rooted sign deck and transition cycles](https://github.com/mxym/math/commit/6ee3c673d32806768deaeb8af6a636066824087b) identify each z-neighborhood as seven matching edges (cells); the 84 remaining vertices h_jk are the second common neighbors of nonmate pairs j,k in that neighborhood. For each z take all 280 triples of roots, one each in three cells. A triple has up to three retained fields, one per pair. A field is bad at the third root if it is negative there; such a negative is isolated and its entire neighborhood is zero in that field. Each retained field has exactly four bad marks among its ten opportunities, at most one per cell. Write k for the number of bad marks and define
~~~
F = sum of max(k-1,0) over triples with all three fields retained.
~~~
This counts a fully occupied two-bad triple once and a fully occupied three-bad triple twice. It is not the count of all pairs of two bad marks; open triples do not contribute.

If Pi is the number of actual induced triangular prisms (unoriented, not a theta coordinate), put P=6 Pi. Then
~~~
F >= 4g-27720-10H + max(2H-2P, (4H+16P)/3).
F >= 4g-27720-90H/11.
~~~
For g>=7944 the second bound alone gives at least 1013. With P a multiple of six the first gives at least **1020**, without needing to know Pi. Indeed both terms in the maximum of the first bound are increasing functions of g at fixed P after including its baseline. At g=7944 the baseline is 336, H=372; the two linear terms cross at P=372/11 and their maximum over the two nearest multiples 30 and 36 takes values 684 and 688, respectively (choose the lesser). If there are no closed triples with two or three bad marks then g<=7860. These are conditional demands, not the exclusion of such triples or of an entire 226 support.

### Physical transition tickets

At each root j near z the twelve hats h_jk have a real perfect matching, from the unique triangle of each j--hat edge. Every outer hat has exactly two transition neighbors, one per root. In the graph of transitions on the 84 outer hats there is no triangle: three hats on a cycle would have three different shared near roots (a matching cannot use two links at one root), and two adjacent hats would have both their actual root and the third hat as common neighbors. For an occupied direction jk, its hat h_jk is negative; the two transition neighbors are the two negative leaves, one on each of its positive-root sides. Thus if h_jk and h_ji are matched at j with i and k nonmates, an occupied ji **cannot** be bad at k: its leaf h_jk is adjacent to k.

Some matches at j connect h_jk to h_jk* for a pair k,k* of mates near z. Both jk and jk* are missing. Indeed for a hypothetical jk mother its forced negative leaf h_jk* already sees its positive j and its negative near parent k*. A negative with one positive neighbor has only one negative neighbor; it cannot also see the negative h_jk. The argument with k,k* interchanged is identical. The two triangles z,k,k* and j,h_jk,h_jk* induce a prism with matching edges z--j and k--h_jk, k*--h_jk*: the remote sites have precisely their two named near parents, and z has neither remote neighbor. Conversely each of the three cross edges of an induced prism, with either endpoint as z, gives exactly this matching at the other endpoint j, unambiguously; the unique cap of each j--hat edge fixes the partner. Hence there are P=6 Pi such unordered matches across all centers. The other transitions have a third label in a different cell. Summed over all missing hats, the endpoints of their two transition edges comprise 2H-2P ordinary directed incidences (the interior prism match uses two) and 2P nonordinary ones.

For one three-root slot let m be its number of missing mothers. Its marks are either missing, retained-good or retained-bad. The exact identity is
~~~
F = 4g-27720-10H + sum S,
S = m + [k=0] - [m=1 and k=2].
~~~
This follows from max(k-1,0)=k-1+[k=0] and the fact that an open triple has two bad marks only for m=1 and k=2. The formula for S also applies to full triples.

Among the three hats of this slot their ordinary transitions form a graph of at most two edges; no incident occupied slot may be bad. Let d be the total degree of its missing hats in this internal transition graph. Let a be the number of ordered probes from a missing hat to a *different* hat of this triple that is missing or good. Thus d<=a. The following elementary inequalities are for each slot individually:
~~~
S >= d,          3S >= 2a.
~~~
For the latter, when m=1, a=2-k=S; for m=2, a=4-2k <=3S/2; for m=3, a=6 and S=4. For the former, when m=1,k=2 there are no edges; when m=1,k=1 there is at most one incident edge, and k=0 gives at most two. With m=2 and a remaining bad hat, at most the missing--missing edge contributes (degree sum two); with a remaining good hat at most three missing incidences occur in the at-most-two-edge graph. With m=3, d<=4. The m=0 cases hold trivially.

The sum of d counts all 2H-2P ordinary missing incidences once. For a, each such ordinary incidence is a valid probe (its target cannot be bad), in its unique three-root slot. In addition, for each of the P special matches rooted at j and each of the ten possible third roots t, the pairs jk,jk* are both missing. At least one of their two probes to jt has a missing or good target: if jt is present it cannot be bad at both ends k,k* of a cell. These are at least ten distinct probes per special match. No such probe was paid as ordinary, since the unique link at j of its starting hat is special. A directed probe knows the shared root j and starting hat, so no two special matches use the same probe. Hence sum a >= 2H+8P. Together the inequalities give the first bound; the maximum of the two affine terms is at least 20H/11, their common value at P=H/11, proving the second.

### The sum transfer at a fully occupied bad triple

Write the three roots as i=1,2,3 and h_i for the hat of the pair opposite i. Let b_i have those two positives and let k>=2 be the number of bad b_i. Write s_ij=||b_i-b_j||^2/2 and S0=sum s_ij. Define d_v=(3I-Adj)e_v, E={z,1,2,3}. Then
~~~
Y = b_1+b_2+b_3 - sum_(v in E) d_v ,
charge(Y)=2,     ||Y||^2=128-2S0+14k.
~~~
Indeed the three b sum to a field of squared norm 234-2S0, the claw station sum has squared norm 74, and its product with the field sum is 7(6-k)+48 (for charge two, b dot d_v=7b(v)+4). At z the sum transfer is zero and at root i it is -[i is bad]. Each h_i sees precisely its two near parents. When two mothers are bad, the hat at the good mother's own pair is +1 in Y: both other mothers vanish there by their isolated root. If all three are bad all three hats are +1. Moreover all three hats are mutually nonadjacent at k>=2: in each pair of hats at least one of their mothers has the omitted third root bad, and a mate link between the hats would make the other hat a negative leaf touching that isolated vertex.

On L+226 (no 016,024,026,121,228,230), if k=2 then S0<=65: the positive hat precludes cost 22 or less, and the (2,24) shell is empty, as in the [mate transfer](https://github.com/mxym/math/commit/ae42090ee1634b59706b399e88652fbca8b5ae28). If k=3 then S0<=69. The three positive hats alone cost six extra units over charge mass 22. At cost <=30 a negative double would translate by +d_x to charge three, with square <=33 and a positive at x (a coordinate -3 is already too expensive in Y together with the hats). This is impossible since a charge-three field with a positive has square >=35. A positive double is likewise excluded by surplus and the three other positive hats. Thus any costs 28 or 30 would be genuinely unit, excluded here.

At k=3,S0=69, Y is genuinely unit of type 232 with five positives, not merely a raw field. First every positive coordinate is at most one: on a far site with two near-root parents it is one of the three positive hats, on a far site with one or no root parent it is <=1, and a residual near site has value 1 minus its negative multiplicity among the three mothers. Each of the three root mates has Y=0 (it sees z and its one root, is negative in both mothers with that positive, and is zero in the mother in which its mate is isolated). All other named sites were checked above. A negative triple would cost six surplus units and is impossible together with the hats (only ten are available). If a -2 occurs at x, Y+d_x has charge three and cost 35, with x its unique positive. Thus x must be adjacent to all three hats. No root or root mate or z can have Y=-2. If x sees a root, it and the two hats through that root lie in the root's matched neighborhood, so it cannot see both of them. If x sees no root then Y(x)=-2 means it is a negative of at least two of the original mothers (a possible adjacency to z only increases Y by one). Such an x is an isolated negative in those mothers, and is anticomplete to each one's negative hat. This final contradiction forbids the double. In particular no two original mothers can share a negative remote nonneighbor of the three roots in this equality layer.

More explicitly for k=3 let X_i be the three chosen negative near tips in the four remaining cells, and use for each pair i,j the earlier physical intersection counts x_ij=|X_i intersect X_j|, j_ij (common negative B-arm tips at the shared positive), r_ij (common remote isolates), with x_ij<=j_ij-2, r_ij<=binom(j_ij-2,2) and s_ij=26-x_ij-j_ij-r_ij as in the [reciprocal-bad tariff](https://github.com/mxym/math/commit/aefc93088a629583df1c17bab0af6e0f1ce1a596). The nine selections in eight near labels imply sum x_ij>=1. Writing x=sum x_ij, a=sum(j_ij-2-x_ij), r=sum r_ij, one obtains S0=72-2x-a-r. At S0=69, x=1 and a+r=1. If a=0 the three j_ij-2 are 1,0,0, so r=0; therefore a=1,r=0. Only the unordered radius triples (21,24,24) and (22,23,24) remain. In particular (23,23,23) is impossible. For a fixed actual Y in this layer there are at most 80 retained unordered triples: choose three of its five positives as the hats; for each of their three unordered pairs choose one of at most two common neighbors as a root. At most one vertex z can see the three distinct roots, by codegree <=2 for two distinct candidate centers. The three fields are then determined by retention. No claim of a small full 232 inventory or an exclusion of either remaining profile is made.

Run python3 -IB verify.py for the complete three-slot transition table, integer demands, and equality-profile arithmetic.
