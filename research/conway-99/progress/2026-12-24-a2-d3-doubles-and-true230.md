# D3 intersections: bounded doubled support and true 230 witnesses

Use the physical D3 from 22dd3b56: the three pairwise orthogonal neutral integer
axes v_i have square 36. All six sign-lines (v_i±v_j)/2 are true 018. There is
a common odd set U, with coordinates ±1 on U; off U, each axis has precisely
d entries of absolute value 2, and the three sets of such entries are disjoint
and pairwise anticomplete. In a system paying even one rooted face, d>=1.

At most two doubles on one axis can have any given sign. Orient that sign +.
Two such stations x,y cannot be adjacent: D_x+D_y-v has charge 2, square
30−14[x~y], where a charge-two integer field has square at least 22. Three
such stations must therefore be pairwise nonadjacent, whence D_x+D_y+D_z−v
has charge 3 and square 81+36−84=33. Its coordinate at x is +1, impossible:
a charge-three field sums to −33, and equality of square and absolute sum
allows only −1 and 0. Thus d<=4, with no absence or rank assumption.

Now suppose there is no actual 022. If x,y on the same axis have respective
values +2,−2 and are not adjacent, v−D_x+D_y has square 36+42−56=22.
This neutral field is unit: any coordinate of magnitude at least two, after
sign and one station shift, gives a charge-one field of square at most 17,
below the absolute charge-one minimum 21. Thus every opposite-sign pair on
each double set is adjacent.

For d>=3 each axis has a same-sign pair P_i. Orient t_i=±v_i positively on
it and form w_i=D_{P_i}−t_i. It has charge 2 and norm-square 30 and takes
+1 on the two stations of P_i. Elsewhere it is −t_i minus the number of
neighbors in P_i. It cannot attain +2: all −2 stations see both members of
P_i. A coordinate −2 would give w_i+D_z charge 3 square 33 with value +1;
a value <=−3 would give square <=19. Thus w_i is a genuine (unit) 230, with
four positive and 26 negative stations. Different axes give w_i=0 on P_j,
and w_i·w_j=8 (four nonadjacent station pairs and zero cross evaluations).
The marked pair (w_i,P_i) recovers the signed axis D_{P_i}−w_i; in particular
a triple of such marks recovers the D3 system; each D3 pays at most four
jointly rooted intersections by the cited preceding result. At d=3 there is
exactly one choice of majority pair on each axis. At d=4 there are exactly
two choices on each, giving eight distinct triples per D3; in either sign
choice a marked triple determines the D3, so there is no sign overcount.

For d=4 each double set is an induced C4 (two points of each sign). The two
230s from one axis have sum D_{C4}, square 21·4+2·4²−14·4=60, hence are
orthogonal and distinct. Different axes give inner product 8 for every cross
choice. There are six genuine 230s in three orthogonal pairs with twelve
marked corners of three mutually anticomplete C4s. This is a necessary
physical configuration, not an exclusion and not six independent uses of
the same inventory.
