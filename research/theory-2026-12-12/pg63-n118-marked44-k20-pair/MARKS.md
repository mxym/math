# Simultaneous marks on a width-44 hyperplane

Author: Zhang, Yongxian.

This supplement to the centered projection test counts **physical placements**, not projective isomorphism classes. It gives a limitation of a moment relaxation and a separate small test on examples, not a nonexistence theorem.

Take the case of a 118-cap with no four-space of size ≥19 through any solid of size ≥9. We work locally in a given hyperplane H of width 44 with such a solid. Every such solid has size exactly nine, since through a solid J there are thirteen four-spaces with total intersection size 118+12|J|≤234. For the centroid tests also suppose all hyperplanes through the tested solids have width ≤44. No hypothesis of a global bound of 44 away from those solids is used.

## Source and coverage

Use the 119-point proof in mxym/math commit 78e084a9cf5afa8878540a48c31deb5bc2d5ba95. Inside pg63-cap-upper-118.tar.gz extract pg63-n119-no-nine.tar.gz, then components/force119.tar.gz. The latter SHA256 is f54d14973400abc42ecbf8b3af8455f60997c3d3a040b9c1ef0c1165496ab71e. Its legacy component proves the local single-bank generation and validates every removal by an explicit smaller flag. None of the old size-dependent **join** tests is used here.

Within H choose a least intrinsic marked type p among **all** K18/J9 flags in H. Every J9 has three K18 and one K17 in H by the width sum 71. The physical construction based at this flag models each H44 as 18 fixed points plus an ordered array of 26 exterior labels, normalized as in legacy §§2–3. The intrinsic minimum allows each positional minimum filter over this J, and no flag anywhere in H can have smaller type. Thus all the successful deletions in the legacy witness list are inapplicable to this choice. This is a *local* least p only. It is not a lower bound on the type of any unrelated flag outside H, nor an ordering assumption on later companion hyperplanes.

With marks.py in this directory and the component one level above:

    python3 -B -S -u marks.py ../force119.tar.gz

It checks the pinned file, regenerates the 120 representatives using the fixed pure-Python geometry prefix, checks the 118,436 ordered physical records (legacy/physical.bin SHA256 51f10862b180c1529c8f9a7cbc86afcc83465ad2fa77d02876fb3fece3b06103), applies and cross-checks the indices of 86,970 distinct witness rows against every original per-type digest, and verifies all 120 resulting retained-array digests. For a fresh check of the actual removal matrices use the separate legacy/verify.py as in that packet. The present census uses **all 31,466 retained right rows**, not just the 12,307 representatives for left rows. A row address (p,y) means type p and zero-based position y within that type **before** removal.

## Exact geometric census and the relaxation

Take all 364 normalized linear forms on the six-dimensional space of H. A pair of 18-cut forms meets in nine cap points if and only if it belongs to a nine-solid. The other forms on that projective line have sizes 17 and 18. Retaining the pair of lowest 18-cut indices counts each solid once. Use all distinct incident 18- and 17-cut forms as the tested directions S; a shared direction is not duplicated. Each tested direction belongs to at least one of the listed solids, by construction.

There are 31,360 physical rows in which all the nine-solids pass through one common cap point. Their normals span a five-dimensional vector space, so that is the only common projective point. In the remaining 106 rows their span is six-dimensional and there is no common projective point. Their ranks on homogeneous quadratics are:

| Span | Quadratic rank | Rows |
|:--|--:|--:|
| 5 | 13 | 2,720 |
| 5 | 14 | 3,616 |
| 5 | 15 | 25,024 |
| 6 | 18 | 2 |
| 6 | 19 | 14 |
| 6 | 20 | 56 |
| 6 | 21 | 34 |

Consider even the strong scenario that **every** nine-solid in H is isolated: H is the only width-44 member through it. This is not presumed to hold for a real cap. The centroid test requires the common exterior quadratic Q to equal 2 on tested 18-cuts and 0 on tested 17-cuts. These linear conditions on its coefficients cannot by themselves disprove that scenario, since

    Q_H(a) = Σ_{x in H∩cap} (a·x)² = 44−|K_a| mod 3

is a solution. More specifically Q−Q_H must vanish on S. In rank 21 this gives Q=Q_H on all forms; in span 5 and rank 15 it gives equality on that five-space. Indeed its forms have a 15-dimensional space of homogeneous quadratics, and that is the full rank of their evaluations on S.

Even the following relaxed higher-moment tests do not refute any row. Set Q=Q_H and choose a fixed integer coefficient lift q. The odd cubic quotient from the centroid proof can be assigned identically zero. For the even correction (E−q)/3 the desired values on S are (50−q(a))/3 at 18-cuts and (48−q(a))/3 at 17-cuts modulo three, using the centered nonzero counts. They are integers before reduction. With exponents bounded by two, the 21 degree-two and 90 degree-four monomials together have evaluation rank |S| in **every** physical row. Therefore arbitrary required outputs can be interpolated if those 111 coefficients are regarded as free. Both polarities of a direction give the same even constraints. The rank routine stores the +1 and −1 columns in two disjoint masks and performs ordinary Gaussian elimination over F₃.

The unrestricted coefficients are not necessarily moments of 74 affine cap points. We have proved neither the existence of an extension nor its exclusion. In particular the test does not imply that any of the 219 arithmetic tables of the centered note is geometrically attainable.

For completeness the checker prints a digest of the ordered incidence records, including the original position, all 44 projective point indices, actual nine-solid normal lines, the cap point intersection of the solids, and both ranks. It also prints a separate digest of the full list of marked H44 and K20 incidences. Serialization uses one compact ASCII JSON array per line with LF, in increasing original row order; where applicable indices of normalized forms are zero-based lexicographic positions.
