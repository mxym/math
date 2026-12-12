# Excluding the centered rank-two elliptic low-peak size-76 case

Author: Zhang, Yongxian.

Assume a 76-point binary Sidon set in dimension twelve, maximum eleven-width 46, total XOR zero, and rank-two ambient polarization with q identically zero on its radical. Suppose a **true** 31-point ten-section in one actual anisotropic pencil has its own maximum nine-width at most 20. Then this entire case is impossible, independent of how many of its three **actual** exterior 15-banks contain their affine XOR center. This is a conditional exclusion only, not a full rank-two exclusion and not a better global bound.

## Physical chart, centers, and signed rows

The published [every H46 has A31 and anisotropic pencil result](https://github.com/mxym/math/commit/16bfa5b5227378c245c4f53eb7ff0e65e8dd6645) applies. The plane of this particular A31 complements the ambient radical, which gives ten common base coordinates plus two physical labels. The mixed Gram blocks vanish along the radical, so the three exterior banks have the same XOR in base coordinates, and total XOR zero gives the same for the 31-bank. Translate that common base XOR to zero; all four odd bank cardinalities ensure their base XOR then is zero. This does not align independent hypothetical choices of centers.

Literal evaluation on the 31-bank, whose maximum nine-width is at most 20, gives a binary length31 dimension11 code of distance ≥11; its parity extension appends evaluation at the actual XOR 0. The extended code contains all-ones, has length32 and min distance≥12. For multiplicities a,b at weight12 and14 and their complements, a dual weight-2 count \(\delta\) and dual weight-4 count \(\tau\), the ordinary MacWilliams moments yield \(4a+b=1984+128\delta\) and \(\tau=(a-496-112\delta)/8\). Here \(\delta,\tau\ge0\) count literal repeated evaluation coordinates and triples summing to the append point. Substituting yields \(b=-320\delta-32\tau\), so all three vanish. Thus the append point 0 is absent from A31, adjoining it really forms a Sidon 32-bank, and its nonprincipal Walsh is \(0,\pm 8\). There are \(496\) actual nonprincipal values of magnitude8 by the second moment on 1024 base frequencies. The original 31-bank thus has \(c_0\in\{-9,-1,7\}\) away from the principal frequency, with exactly \(1023-496=527\) occurrences of \(c_0=-1\).

Each genuine nonprincipal base frequency has four ambient lifts. Their phase types are one q0 and three q1, because the base frequency lies in the radical and the true quotient plane is elliptic. The corresponding signed palettes are \(\{-12,-4,4,12\}\) and \(\{-16,-8,0,8,16\}\). Apply the four-point inverse Walsh transform to obtain the physical bank coefficients \((c_0,c_1,c_2,c_3)\). They are integers congruent to their bank cardinalities mod4 (zero XOR), bounded in absolute value by their cardinalities. Further, \(|c_0|+|c_i|\le16\) because the true bank pair forms a 46-point eleven-section and has ten-cap31. Thus the standard-library verifier enumerates exactly all 124 admissible coefficient rows in this *necessary* signed relaxation.

## Exact linear moments

For each bank \(C_i\) of size \(n_i\) with \(0\)-indicator \(f_i\), all sums below omit the distinguished base-frequency zero of Walsh coefficient \(n_i\). The nonprincipal first, second and fourth moments are \(1024 f_i-n_i\), \(1024n_i-n_i^2\), \(1024(3n_i^2-2n_i)-n_i^4\). If it contains zero the third moment is exactly \(1024(3n_i-2)-n_i^3\); there is no three-point zero sum then. For a 15-bank missing zero this third moment is at most \(6\cdot1024\cdot5-15^3\), because the true triples summing zero are disjoint. These are independent of any presumed symmetry of the four banks.

For each pair \(i,j\), the cross second-squares sum is \(1024n_i n_j-n_i^2 n_j^2\), since their two actual within-bank pair-direction sets are disjoint. The sum of \(c_0c_1c_2c_3\) is \(-31\cdot15^3\): a zero of the four projected positions would be a forbidden physical 4-tuple with all four quotient labels. The linear mixed sum for \(c_i c_j\) is \(1024 |C_i\cap C_j|-n_i n_j\), where the intersection is between actual **base-coordinate** sets. For a fixed nonzero label s, the two possible unordered bank-label pairs \(\{0,s\}\), \(\{i,j\}=\{1,2,3\}\setminus\{s\}\) together have at most one actual shared-coordinate pair (all represent the same pure label difference); this gives the upper row for \(c_0 c_s+c_i c_j\). No independent translation of a neighboring bank occurs here; numerical moments cannot assume unattained simultaneous chart assignments.

## Global cubic inequality at the actual absent point

The physical point \(O=(0,00)\) is absent from S: it is the true augmenting point for the local A31, not an arbitrary center chosen in an exterior bank. Three-element subsets of S summing to O are disjoint by Sidon, so there are at most 25. In fact 25 would leave a unique unused point, which would have to be O by the total XOR, giving the stronger bound 24. We only use 25.

Every such triple has quotient label sum zero. Either all three come from the 31-bank (none, by its genuine local extension), one is in the 31-bank and two are in the same particular exterior bank, or one comes from each of the three exterior banks (the three nonzero labels sum to zero). There are no other multiplicity patterns. For a fixed exterior bank i, summing \(c_0c_i^2\) over **all** 1024 common-coordinate frequencies counts the ordered pair in that bank twice, with a factor 1024. Its repeated pair term is zero: a repeated point contributes a zero pair direction, and 0 is absent from the 31-bank. Likewise summing \(c_1c_2c_3\) counts a triple with one from each distinct labeled exterior bank exactly once, with factor 1024. Thus over the nonprincipal profiles
\[
\sum\bigl(c_0(c_1^2+c_2^2+c_3^2)+2c_1c_2c_3\bigr)
\ \le\ 2\cdot1024\cdot25-(3\cdot31\cdot15^2+2\cdot15^3)
=23525 .
\]
In particular, multiplicity is *not* bounded by 25 independently in the four sources and then added; disjointness applies to all actual triples at the same physical O.

## Fixed integer proof

All 0/1/2/3 possibilities for exterior 0-membership are included; the exterior labels may be permuted arbitrarily (a linear change in their two coordinates), so assume the first k exterior banks contain zero. In each k case the fixed verifier uses a weighted sum of equality rows and upper-bound rows; the latter coefficients are nonnegative, and the weighted row polynomial is nonnegative at each of the 124 actual allowed coefficient rows. Its true bound from the right-hand side is respectively \(-12060672\), \(-120407040\), \(-56309760\), and \(-101038080\). Any actual nonnegative row multiplicities therefore contradict the bound. The check uses integers only; it does not use an optimization solver or timeout.

Verifier [`verify.py`](verify.py), SHA-256 `dd70c949b065402e36169cfa901a02a967526c8a05a409ccb373149c805eeb2f`. Run `python3 -B -S verify.py` with assertions enabled. Genuine result:
`0 124 23 0 -12060672`,
`1 124 26 0 -120407040`,
`2 124 26 0 -56309760`,
`3 124 26 0 -101038080`, exit 0. The unrestricted eleven-width-46 case, nine-width above 20 in every A31, nonzero radical restriction, nonzero ambient XOR, and higher ranks remain outside this statement.
