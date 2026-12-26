# Shared negative sites force an exact native positive angle

Zhang, Yongxian

Let Y,Y' be two signed-unit 123s, both with ordinary sum +11. Write L,M for their negative six-sets, C,D for their positive seventeen-sets. Put Q=L intersect M, r=|Q|, and e_Q for the edge count in Q. For any rank, *without* assuming native classes,
~~~
Y·Y' >= -34 + 14r - r² + 5 e_Q.
~~~
For distinct original-native rank-38 fields, these consequences hold:
* Their negative six-sets never share five or six sites. Thus any five negative sites uniquely determine their native true 123 if it exists.
* If they share four negatives, the four must be independent and their actual product is exactly 9, so their difference is an original-native norm-28 axis (not necessarily signed-unit).
* If they share three negatives the product is 2 or 9; if those three contain an edge it must be 9. In particular the four far negatives of different fields on one negative edge meet in at most one vertex.

These are restrictions on actual pairs, not a count of independent degrees of freedom. No nonexistence of all such native fields or of a graph follows.

## Proof on the shared-set pair deck

For Y, vertices of C are ordinary if they see two of L, high if they see three. By the [height theorem](https://github.com/mxym/math/commit/dbd587d305ba2a3fb245cabb9432258ac5cd97d2) these high C vertices are exactly the 2+2b endpoints of the positive matching, where b is the number of negative edges, and every outside vertex sees at most two of L. The same facts hold for Y'. Every station sees at most three points of Q, and any seeing three is necessarily a high positive for both fields. Let h be their number. The universe of stations seeing at least two of Q has cardinality
~~~
2*binom(r,2) - e_Q - 2h,
~~~
by the common-neighbor formula for every pair of Q. This counts actual stations, not three copies of a high station.

Write A=L minus Q, B=M minus Q, both of size a=6-r. Define d_A as the sum of internal L degrees over A, and t_A as the number of edges from A to Q. Let n_A count ordinary C stations adjacent to two members of A, plus high C stations adjacent to three members of A. Ordinary sites need exactly two L neighbors and high ones exactly three. The number of C stations seeing at least two members of Q is exactly
~~~
19+2b - 6a - d_A - h + n_A.
~~~
Indeed there are 6a+d_A edges from A to C. An ordinary station fails to see two of Q precisely when it sees one or two of A; for the latter, its two incidence counts overcount the loss by one. For high stations with one, two, three A neighbors, the incidences minus the number of losses are respectively one, one, two. They therefore contribute the number 2+2b-h of high stations meeting A, plus one extra for each meeting A three times. This proves the formula, including for r=0 or 6. Define b',d_B,t_B,n_B analogously for Y'.

Subtracting the size of the shared universe from the sum of the two displayed positive counts lower-bounds |C intersect D|. Also
~~~
|C intersect B| <= n_A+t_B,     |D intersect A| <= n_B+t_A.
~~~
For the first, a B site in C that sees none of Q uses all two or three neighbors in A, so is counted by n_A. Otherwise charge a B-to-Q edge. The reverse direction is identical. The product is r+|C intersect D|-|C intersect B|-|D intersect A|. Use 2b-d_A-t_A=2e_Q, and the analogous identity on M, to obtain precisely r+38-12a-2*binom(r,2)+5e_Q as asserted.

In rank 38, original-native centered fields have zero finite residue, so the ordinary square of a neutral native difference is 0 modulo 7. It is even by its coordinate sum. A nonzero one cannot have square 14 by the [published native-014 absence](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). Thus the product of distinct native 123s is 2 mod 7 and at most 9, since 2(23-Y·Y') is at least 28. The shared-set floors at r=3,4,5,6 are -1,6,11,14 plus 5e_Q. This proves all stated conclusions.
