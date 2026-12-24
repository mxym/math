# The eight height-two sites of one genuine 016 span at most one edge

Zhang, Yongxian

This is an exact geometric constraint for **each physical signed 016 field** in a hypothetical SRG(99,14,1,2). It needs neither a rank nor a missing-shell assumption. Write S for its 16 nonzero sites, H for its eight outside sites adjacent to two positives and two negatives, Y for the 64 adjacent to one of each sign, and Z for the 11 adjacent to none. Use the actual signed C8 deck and height classes in [the 016 mother-board](https://github.com/mxym/math/commit/6a1f1767): equivalently, each signed shore has eight deficient pairs (one common opposite-shore neighbor rather than two), forming a cycle. Each such pair has exactly one exterior common neighbor, in H. Each of the 16 signed sites therefore has precisely two neighbors in H.

Write d_A(v) for the number of neighbors in A, and e_A for its number of internal edges. At an outside site v of height h=0,1,2 the number of two-step walks to the eight positive sites is 16−h, since each adjacent positive supplies one common neighbor and each nonadjacent positive two. Of its immediate neighbors, the h old negatives contribute 4h to this number and the h old positives zero; the others contribute d_Y(v)+2d_H(v). Its total number of outside neighbors is 14−2h. Subtraction gives the pointwise identities
```
d_Y(v)+2d_H(v) = 16−5h,
d_Z(v)−d_H(v) = 3h−2.
```
In particular every H site sees 4+d_H sites of Z; every Z site sees 2+d_Z sites of H; and every Y site sees 1+d_H sites of Z. Count the H-Z edges in both directions: 32+2e_H=22+2e_Z, hence **e_Z=5+e_H**.

Count common neighbors of all 28 unordered pairs in H. Their total is 56−e_H. The 16 old sites each contribute exactly one. At a Z site the contribution is C(2+d_Z,2)=1+2d_Z+C(d_Z,2). Consequently the following is an equality of nonnegative integer counts:
```
sum_Z C(d_Z,2) + sum_Y C(d_H,2) + sum_H C(d_H,2) = 9−5e_H.
```
Thus **e_H≤1**. In particular the last sum on the left vanishes. When e_H=1 the right side is 4, and the 12 ends of the six Z edges among eleven sites force its first sum to be at least 1; then sum_Y C(d_H,2)≤3. When e_H=0 the corresponding shared budget is 9. For distinct H sites i,j one also has the exact *individual* budget
```
|N(i)∩N(j)∩Y|+|N(i)∩N(j)∩Z|
  = 2 − [i~j] − |N(i)∩N(j)∩S|.
```
The last overlap is read directly from the actual paired positive/negative deficiency edges, and there is no third H neighbor in common.

Finally each edge inside Z is matched at the neighborhood of at most one H root (an adjacent pair has a unique common neighbor). Thus the sum over the eight rooted H boards of the number of Z-Z matching edges is at most 5+e_H. In particular one may not put more than two H roots with an H neighbor into a joint 016 calculation, nor spend each root's Z-Z or repeated-Y budget independently. None of these statements on its own excludes any rank.