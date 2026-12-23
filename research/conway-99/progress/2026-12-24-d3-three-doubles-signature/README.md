# An unrooted signature theorem for three-double D3 systems

Throughout this note assume an actual triple of mutually orthogonal neutral axes
of square 36 such that their six half-sums/differences are all true 018, and no
true 022 anywhere. This is independent of rank and does not assume that even
one of the four A2 faces pays a common root. Suppose each axis has d=3 double
stations: orient each so that two are positive and one is negative. The three
three-vertex double sets are pairwise anticomplete, each inducing P3 by
ec94f9e6. The other 90 stations are 24 common odd sign triples and 66 zeros.

Write t for the number of odd stations whose three signs are all positive.
We prove **t=2**; equivalently, the population of each individual sign signature
with 0,1,2,3 positive coordinates is 4,3,3,2, respectively. Indeed each axis
has odd-sign sum −2 and is orthogonal to the other two with disjoint doubled
support. Inclusion-exclusion from the degree-two sign moments gives counts
6−t,1+t,5−t,t per signature of each level respectively. Thus t=0,...,5.

Compared with the published d=4 verifier (7ae5a5ac/50b0afd6), the 15 groups and
their exact edge and common-neighbor budgets are unchanged in definition.
Alter the group sizes as above. Double group i contains one negative and two
positive stations. Each individual double's double neighbors are exactly those
of the opposite sign on its axis. Its odd neighbors have sign opposite to
the double, since all the half-sum 018s have independent shores. Their number
is precisely 8−2b, with b the number of opposite-sign double neighbors. Every
other vertex may meet 0,1 or 2 positive doubles on an axis, not just one;
the negative group has only one vertex. Preserve this distinction when
transferring the d=4 code. From ec94f9e6, w_i=D_{P_i}−v_i is true 230,
so at *every* tested station of type j, with positive-double neighbor count c,
abs(3[j=positive double on i]−c−v_i(j))<=1. The script checks this rowwise.
All six true018s have their usual independent shores, low exterior height
and at most one height-three. The universal theorem that each face has at
most one paying station remains valid regardless of whether any actually pays.

The integer checker considers t=0,1,3,4,5 and generates 573,1424,1662,1113,
214 rows. The five integral prices have nonnegative cost on every possible
individual row and negative combined RHS −9999051,−9999332,−9999264,
−9999044,−9999526. Importantly the checker asserts that the two optional
root-existence equations have **zero price**. The only active additional
facet for t=3 is the universal at-most-one bound, not joint payment; at 0,1,4,5
the prices use just the group sizes and first and second neighbor moments.
Thus the conclusion is unrooted. I do not exclude t=2; the 15-group
system even has integer populations in both relative root-line orientations.

A further local fact useful at the surviving population: the second common
neighbor y_i of the two positive doubles (besides the negative double z_i)
must be one of the odd stations with negative sign on i. A common zero would
give w_i=−2, and other double types are anticomplete. The sites y_i and z_i
are not adjacent (same sign in a suitable 018 half-sum), so P_i,y_i,z_i
give a true induced square. The remaining two positive stations of w_i
are exactly the two odd sites of negative sign missing P_i entirely: each
positive double sees six negative-sign odd sites, the pair share precisely
one, and there are thirteen in that class.

A fresh independent Python standard-library replay reproduced all five counts and strict integer prices, including zero multipliers on any root-existence row.

