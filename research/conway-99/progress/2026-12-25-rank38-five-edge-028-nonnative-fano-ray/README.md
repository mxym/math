# Five records on a nonnative matching 028 force the unique physical Fano ray and one distance table

Zhang, Yongxian

On the rank-38 seven-family face, an actual nonnative signed 028 with two five-edge matching shores has **at most four** unordered co-positive radius-fourteen 337 exchanges unless its original seven-residue has the **same projective direction as the unique physical Fano**. Even on that ray, a five-record family requires the following half squared distance matrix up to relabeling, with only height-one, -two and -three stations in the exterior. The physical Fano and 028 supports are disjoint. This is not the exclusion of the last five-record pattern and not a claim of its realizability.

    0  8  8 10 10
    8  0 10 10 10
    8 10  0 10 10
   10 10 10  0  7
   10 10 10  7  0

In particular if the seven-family graph has no actual Fano, this nonnative subfamily costs at most four everywhere. If there is a Fano, there is still only one exceptional original ray over the entire graph, not one ray per positive pair.

## Angular and original quotient screening

Write r(i,j) for half squared distances between record representatives x (equivalently differences of their true 337 or associated 121 fields). The [matching-terminal proof](https://github.com/mxym/math/commit/3276bc0e966e7121335d3bd0ea8174d1974978bc) gives squared common projected radius V≤4402/587, allowed r=7,8,10,11,13,14, at most one red (=7) edge, ordinary blue (=8) degree ≤4 or ≤3 at a red endpoint, no red/blue/blue triangle, and no blue diamond. With five records sum r≤25V/2<94. Starting nonshort pairs at ten gives at least two blue pairs even allowing a red one. Enumerate complete blue graphs on five named vertices modulo the full symmetric group, then each eligible red edge modulo that blue stabilizer, then add 0,1,3,4 to free distances under both the remaining budget and the two-color stabilizer. This gives 854 boards. Removing a 7,8,10 triangle and a blue square with both diagonals 10 as in the cited proof leaves 252.

The real Gram 4402·J−587R must be positive semidefinite: its diagonal is 4402 and its off-diagonals are 4402−587r. It is the physical common-projection Gram scaled by 587, possibly increased by a nonnegative multiple of J. Checking every principal minor with integer determinants leaves 137. In the [original six-space for 337s](../2026-12-20-rank38-337-seven-common-pair.md) the ordinary centered representatives have squared norm 26, hence finite Gram 5·J−R mod seven. For a nonnative f the representatives are perpendicular to its nonzero isotropic residue because each corresponding 337 has scalar product −14 with f. The quotient of this perpendicular by the line of f is a regular four-space of **nonsquare** discriminant, since the full space has square discriminant and one removes a hyperbolic plane. Thus the five-by-five determinant vanishes, and any nonsingular four-site Gram has nonsquare determinant. Eight of the 137 survive this necessary test.

For each pairing of four distinct sites the alternating sum v_i+v_j−v_k−v_l is integral neutral. Its squared length is twice the total of four cross distances minus twice the two same-sign distances. Five of the eight boards produce 18 or 24, necessarily forbidden signed-unit fields. A sixth has two points at distance 14 with three common blue neighbors. For that distance-28 difference, each blue neighbor gives a splitting into two 016s. In absence of true018 there is [at most one unordered splitting at square 28](../2026-12-21-norm16-long-sum-and-unit028-marks.md), and the two orders give at most two neighbors. This exhausts six of eight without any outer inventory.

## Actual exterior stations in the last two candidates

Both remaining matrices have all radii ≤11, so the individual 121s have no oppositely signed entries at any station. Use their signed orientation c with sixteen positives and five negatives, and x with two positives and 21 negatives on the 71-site exterior V. On V we have c=x+2−t, t the common height to either 028 shore. The two matching shores have four isolates apiece X,Y, all positive in every c, the other 20 stations zero. Thus each c has eight positive and five negative exterior sites.

Put s=d_X,u=d_Y outside. The two matching cases in the [terminal 121 transfer](https://github.com/mxym/math/commit/02c9e40ec53d3ed7f9cfe0b67d65585c81a15ca5) give sum (t−1)(t−2)/2=4 and sum t=120. The magnitudes of x and c give t≤4. Write n_i for height i. Hence n0+n3+3n4=4, n1=22−2n0+n3+2n4, n2 fills the remaining population, and (n0,n4) has seven options. At a station choose the subset of the five named c fields that are nonzero and their common sign. Compute x=c+t−2 and enforce magnitudes at most one. If some c is positive require s=u=0. The column data are these populations and:

- Sum s=sum u=40, sum su=32, sum ts=sum tu=80. This follows from the A² identity: the four isolates have ten outside and four opposite-side leaf neighbors each, and their opposite leaf sites have d_S=5 (or d_T=5 on reversal).
- Sum s² and sum u² are each at most 52. The full sum is 12·4+2·4²=80, whereas the opposite ten leaf sites carry sixteen incidences, requiring sum of squares ≥28.
- For every individual c count eight positives and five negatives on V and two positives and 21 negatives for x. Its exterior negatives have s-sum and u-sum both eight: each of the four actual positive isolates needs two negative neighbors and no c-negative occurs on a shore.
- For each pair the exterior dot products of c and x are respectively 13−r and 23−r. The first two listed records in each of the two candidate charts have radius eight. They share at most one positive station of x: identical positive pair for the two associated 337s would yield a genuine 230 by the [co-positive midpoint at eight](../2026-12-20-conway-337-common-pair-midpoint/README.md), absent on this face. The actual 016 at eight has independent shores, so the midpoint there has charge two and square 30.

For the second candidate all seven height choices are infeasible. For the first, six of seven are infeasible. For each exclusion a separate integer multiplier is nonnegative on all regenerated actual-profile columns, has nonnegative coefficients on the three upper-bound rows, and evaluates strictly negatively on the right hand side. Thus the first matrix displayed above requires n0=n4=0, n3=4, n1=26 and n2=41; no sufficiency is claimed.

## Identification of the exceptional ray

For the displayed chart F is the difference of its last two records, with true norm fourteen. Their oriented 337 representatives are both −1 on the entire positive 028 shore and zero on its negative shore, so F is supported disjointly from f. In the original Gram the last two columns agree modulo seven. The principal minor of the first four points is 5 modulo seven. Their classes therefore span the full nonsingular four-dimensional quotient f-perp / <f>. The image of F there, orthogonal to all of them, must vanish. Its original residue is nonzero (no nonzero native neutral has square below 28). It is therefore a nonzero scalar multiple of f in the original six-space. This identifies just the residue direction, not equality of physical signed fields.

Run `python3 -B verify.py`. The checker needs only the Python standard library; all row prices and all determinant tests use integers.
