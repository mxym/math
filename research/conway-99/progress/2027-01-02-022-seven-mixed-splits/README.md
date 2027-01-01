# Every genuine 022 has at most seven mixed ordinary-016/018 splits

Zhang, Yongxian

In any station-7-rank-38 palette of a hypothetical SRG(99,14,1,2), fix a sign of a genuine neutral 022 line h. Its *mixed parents* are all ordinary signed 016 fields a such that n=h−a is a genuine 018, equivalently h·a=10. There are at most **seven**. No prescribed inverse witness, absence of a shell, prescribed graph on the 022 shores, or ordinary-light exclusion is imposed. The count is per unoriented owner: reversing the owner reverses all parents.

Each of the parents agrees with h on ten sites in its support; call this set A. Indeed h−a is unit, hence the signs cannot oppose there. At two distinct parents a,b put t=a·b. The neutral field w=h−a−b has squared norm 14+2t and cannot be zero (all ordinary products have absolute value at most four). Negative t violates the neutral minimum 14. At t=0 this would yield a Fano with w·a=−6, forbidden by [the mixed-class theorem](../2026-12-24-fano-mixed-class-excluded/); at t=1 it would be an ordinary 016 of product −7 with a, forbidden by the ordinary spectrum. The only remaining ordinary products are +2 and +4. The field w, now of norm 18 or 22, is signed-unit. No same-sign agreement between a,b is possible off h: it would give a double in w. Thus all their agreements are in A∩B. By the [ordinary square theorem](../2026-12-31-ordinary-square-palette/), either they have a thin intersection of two sites (one of each sign, t=2), or they share a whole alternating four-site square (t=2 or 4). This does not identify a two-site intersection with an edge. Write s for the number of thin pairs among any m chosen parents.

Put r(x)=number of A containing x, on the 22 sites of h. Then
~~~
sum r=10m,     sum binom(r,2)=4 binom(m,2)−2s.
~~~
The minimum of the left-hand side at fixed sum is obtained by the most even distribution. In particular, for m=8 one has s≤2. Choose a parent a with no thin partner among these eight: at most four of them meet a thin pair.

All seven other parents use actual squares in the ten-site set A on the ordinary 8+8 core of a. If two of them use the same square S their own marks away from A have size six each and are disjoint, because they already share S and cannot share more than four marked sites. These two six-sets partition the twelve marks of h outside A. This proves at once that no square can be used three times by partners of a. For a different partner with marked set T and full square V=T∩A, its intersections with the two users of S together count 6+2|S∩V| and cannot exceed eight. Hence a doubled square meets every other chosen square in at most one site.

For m=8 the integer nonnegative deficit f(r)=(r−3)(r−4)/2 satisfies
~~~
sum over h of f(r) = 4−2s.
~~~
The short checker selects all 8,008 ten-subsets of the [ordinary core](../2027-01-01-ordinary-light-degree-four/), and tries every multiset of seven squares with just the preceding multiplicity and intersection conditions. For each point of A its exact multiplicity r is one plus its number of occurrences in these seven squares. Requiring the sum of f(r) on A to be at most four leaves sixteen choices only; all have seven distinct squares and frequencies 2,2,4,4,4,4,4,4,5,5. Thus even one such parent costs four units, forcing s=0. Now every one of the eight parents has this form, and each uses the *entire* four-unit deficit on h. A mark of multiplicity two in one of these sets has positive deficit, so must belong to all eight, impossible. This excludes any subcollection of eight, without assuming that a putative owner's full list has size exactly eight.

**Angle-ten application.** The number of thin pairs per owner of multiplicity 1,2,3,4,5,6,7 is at most 0,1,2,3,3,3,3 respectively by the same even-distribution calculation. For each thin pair, w=h−a−b is a genuine 018 and h−a, h−b are distinct ten-neighbors of w (w·(h−a)=w·(h−b)=10); the two ordinary differences from w are −b,−a. Conversely, for any ten-wedge with center w, align the tips y,z to +10 and let q=w−y,r=w−z. A product q·r=2 gives a genuine 022 h=w−q−r and two mixed splits of it. Their old marks intersect on the entire physical square precisely in the full, rather than the thin, case: all ordinary agreements are in w because h is unit, and they are in h with reversed sign. Thus the total number of +2 wedges not carrying an old square is at most three times the number of genuine 022 lines. This is a bound on actual orientations modulo simultaneous reversal, not on multiplicities of raw vectors.

Similarly at product +4, y·r=4 and the [mixed angle-four theorem](../2026-12-31-026-mixed-owner-multiplicity/) makes y−r=w−q−r a genuine 026. Thus all their agreements are in w and the previously proved [genuine 026 old-square bijection](../2027-01-02-018-square-wedge-ownership/) counts **all** +4 wedges. If no genuine 024 and no ordinary light pair exists, every pair on a genuine 022 is thin (product four would give a unit 024 difference). Three ten-subsets with all pairwise intersections of size two would have union at least 24, greater than 22. Such an owner therefore has at most two parents and contributes at most one wedge.

Run `python3 -IB verify.py`. The integer computation uses just the sixteen-site ordinary graph; no matrix solver, cached lists, floating-point arithmetic, or implicit isomorphism quotient is used.
