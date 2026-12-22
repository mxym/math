# M52 forces binary rank at most 42 for the Hoffman overlap-one graph

Zhang, Yongxian

Assume rank42, selected support contained in {026,125,230}, no eligible
Fano line and exactly 52 eligible Hoffman 22-cocliques. Let A1 join two of
these cocliques if they intersect in one. Then the adjacency matrix of
A1 over F2 has rank **at most 42**. This is a binary rank bound, not
a bound on the real rank of the centered Hoffman indicators and not an
exclusion of M52.

## The nonsingular 44-dimensional binary space

Write A for the Conway graph's adjacency matrix. Its strongly regular
equation gives A²=A modulo two. Its real eigenvalues are −4, 3, 14 with
multiplicities 44, 54, 1, respectively. Reducing the characteristic
polynomial modulo two and using the idempotence shows that ker A modulo
two has dimension 45. Since A is symmetric and idempotent it has
orthogonal kernel and image, so the kernel is nonsingular for the
ordinary binary coordinate dot product. The all-ones vector is in this
kernel and has odd self-product. Its orthogonal complement within the
kernel, denoted V, is therefore nonsingular alternating of dimension
44.

Each 22-coclique indicator is in V: its weight is even and A times
that indicator is 4 times the indicator of its complement. Differences
of equal-charge integer minus-four fields are likewise in V modulo
two. Because distinct eligible cocliques meet in one or eight, their
binary Gram is exactly A1. Its rank is even and at most 44. If its
rank were 44, the physical 22-coclique indicators would span V, and
any neutral integer minus-four field pairing evenly with every
coclique indicator would itself be even coordinatewise.

## Four pairwise differences

The eight actual 232 fields have the eight signed residues of norm 6
in the anisotropic plane with quadratic form 6(x²+y²). Write their
axial and diagonal quartets as b_i,c_i. Their real sums are equal by
b2f54f29. For each coclique let its respective angle-eight subsets of
the four fields be rows X,Y. The ordinary products are 1 and 8; the
row weights are equal and XX^T=YY^T modulo two by ccd947e6.

There is a single pairing (permutation of the diagonal columns) for
which each row matches or is complementary. If an odd row occurs,
the column pinning proof of ccd947e6 gives ordinary equality of both
binary matrices after permutation. Otherwise each row is empty, full,
or a two-element subset. On two-element subsets a binary product of
zero is equivalent to belonging to the same one of the three
complementary subset pairs. Thus both matrices induce the same
partition of their weight-two rows into at most three classes.
Permuting four columns induces all permutations of those three
complementary pairs, proving the claim also when every row is even.

Let d_i=b_i−c_i with this pairing. At any coclique the products of the
four differences modulo two are all zero (matched row) or all one
(complementary row), since the two possible ordinary angles differ
by seven. Consequently all d_0+d_i pair evenly with all cocliques.
Under the assumed binary rank 44 they are coordinatewise even, and
u_i=(d_0+d_i)/2, i=1,2,3, is a neutral integer minus-four field.
Each u_i with a nonzero residue is nonzero. A residue-zero half
may or may not itself be zero, and is handled below.

The real sum of the four d_i is zero, so direct expansion gives
    sum_i ||u_i||² = (sum_j ||d_j||²)/4.
The charge-four field b_i+c_i has coordinate sum −44, so its squared
norm is at least 44. Hence ||d_i||²=128−||b_i+c_i||²≤84. The
residue then makes the individual cap either 74 or 78.

## Nonzero halves and the four compatible lifts

For a nonzero neutral u with plain residue norm q (the sum of the
two coordinate squares) the squared norm is even, at least 14, and
satisfies 9||u||²=6q modulo seven. The norms 14,16,18,20,24 are empty
in the palette. The lower values for a nonzero u with q=0,...,6 are
therefore 28,38,34,30,26,22,32. For d_i the same residue congruence
and the cap 84 give 74 or 78. Multiplication by 4 in F7 divides by
two.

The 24-pairing table in verify.py shows that if all three halves
are nonzero, their total lower bound exceeds the upper bound from
the four d_i, in all five types. Thus a rank-44 case needs a zero
half. For a pair of distinct axial residues, a nonopposite sum has
both coordinates ±1; for a pair of distinct diagonal residues, a
nonopposite sum lies on one coordinate axis. Hence zero residue
of a half requires both involved pairs to be antipodal, and
there is at most one such half for the indexing based at d_0.
Its actual vanishing says that the sum of an antipodal axial pair
equals the sum of its matched antipodal diagonal pair.

If there were an odd angle row, the full ordinary matching would
make every d_i coordinatewise even under binary rank 44. Since
each d_i is nonzero, two true 232 fields differing by d_i would
then have the same support, and would differ by sign flips on at
most ten sites (each has only five positive sites). The nonzero
neutral integer field d_i/2 would have squared norm at most ten,
impossible.

All rows must therefore be even. Acting on the four already paired
diagonal columns by the Klein four group preserves every
complementary subset class. Each of its four actions still gives
the match-or-complement property, so each lift must have a zero
half. The antipodal partition on the axial side is fixed. For a
given compatible lift it must map to the antipodal partition on
the diagonal side. In the Klein four group there is a permutation
interchanging the two halves of that particular partition. The
same literal axial pair sum thus equals both diagonal antipodal
pair sums. Since the whole axial and diagonal quartet sums agree,
the other axial pair has the same sum as well. Call this shared
charge-four field h. Its residue is zero.

## Final Hadamard contradiction

Take the two axial representatives in any nonantipodal pair and
their two paired diagonal representatives in one compatible lift.
Since the matching maps the antipodal partition to the antipodal
partition, the diagonal representatives are also nonantipodal.
Write their four fields as h/2+a_i (first the axes), so the four
opposites with respect to h have the form h/2−a_i. Consequently
||a_i||²=32−||h||²/4 (equal norms of both opposed fields give
a_i·h=0). The four a_i are all half-integral with the same
coordinatewise fractional part. Starting with the signs
(+,+,−,−), the half-sum of the a_i is the integer neutral half
of the sum of the two paired differences. The four rows of a
Hadamard matrix with this as first row differ from that row in
exactly two positions or zero positions. Thus their four
half-sums are all integer neutral fields, since changing the
signs in two positions adds or subtracts a sum of two a_i.
Orthogonality of the Hadamard matrix gives a total squared norm
of 128−||h||², at most 84 by the charge-four norm floor.

The relative residues of the a_i are those of their original
232 fields, since h is native and division by two is valid
modulo seven. Up to order the representatives have residues
±(1,0), ±(0,1), ±(2,2), ±(2,5), each with an independently
chosen sign. The 16-sign check in verify.py shows that the
four Hadamard half-sums have squared norms modulo seven
2, 2, 4, 4. The actual lower bounds after the palette exclusions
are 30,30,32,32, totaling at least 124. This contradicts 84.

Thus rank 44 is impossible; because A1 is alternating over F2,
its rank is at most 42. The binary span of the physical Hoffman
indicators has dimension at most 43 as well, because spanning
all of V would force their Gram rank to be 44.

Run python verify.py for the standard-library replay of the two
small finite tables.
