# A projected-support bound of 72 norm-14 lines at rank 40

Zhang, Yongxian · 2026-12-20

This strengthens the [73-line seven-residue bound](../2026-12-20-rank40-shell-73/) using an additional geometric restriction, not a new relabelling assumption. Keep its colors, radical count c, number of occupied colors k, number of within-color differences S, and mean Gram G. Here a line is one antipodal pair, and the conclusion is limited to mod-seven rank 40.

For any root f let p_f be the negative-space projection of its unsigned support indicator. The [doubling calculation](../2026-12-20-norm14-orthogonal-doubling-22/) gives ‖p_f‖²=70/63=10/9, and the signed excess of any g on the support of f has magnitude at most one. Its parity is the parity of (f,g). Thus |(p_f,g)| equals 1 if (f,g) is odd and 0 otherwise.

**A large color.** Suppose another occupied color pairs with the current color by ±1. For a root in that other color, Bessel's inequality against the mutually orthogonal m norm-14 roots of the current color gives m/14≤10/9, hence m≤15. If a color has m≥16, a color on a different projective point therefore pairs with it only by ±2 or ±4. The latter would give mn≤196/16<16 by Cauchy–Schwarz on their means, impossible; the former gives mn≤49. Colors on the same projective point still satisfy m+n≤22−c. Also all m projected supports of the large color are perpendicular to all roots (all pairings are even). They and the projected supports of the c radical roots are independent by the doubling argument for an orthogonal family. Thus if m≥16, replace the old bound S+rank G≤44−2c with 44−2c−m.

**A triangle of colors.** Given three multiplicities x≥y≥z, suppose x+z>22−c and yz>49. The largest color is on a different projective point from both others, and its respective mean pairings have absolute value 1 by the product constraint. The two other colors cannot be on the same projective point, since their absolute pairings with an external color would be different among 1,2,4. Their mutual absolute pairing is also 1. The sign product of the three mean pairings is either sign. After multiplication by xyz, the determinant of their Gram equals
```
2744−14(xy+xz+yz) ± 2xyz.
```
If even the positive sign fails then the profile is impossible. Suppose the negative sign fails, leaving positive sign product; orient the three colors so that all cross pairings are +1. Orthogonally project every root of the y and z colors off the mean of the x color. The frame Gram on their coefficient differences is 14I. On the two normalized constant coefficient directions it is 14I minus the matrix
```
[[xy/14,              −(1−x/14)√(yz)],
 [−(1−x/14)√(yz),               xz/14]].
```
Its subtracted matrix is positive semidefinite for x≥7, as its determinant is yz(x/7−1). Thus the frame operator on the projected roots is at most 14I. For an original root f in the x color, p_f was already perpendicular to the x-color mean. It pairs with every projected root of the other two colors by +1 or −1. Therefore y+z≤14·10/9, i.e. y+z≤15. This prunes the remaining candidate heavy triangles at the 73 threshold.

**Exact replay.** Run `python3 rank40_shell_check.py` (standard-library rational arithmetic). As in the earlier bound, enumerate partitions of S into non-single multiplicities minus one. Extra singleton colors only make the exact trace and conservative rational Schur caps harder. Use the smallest k able to reach 73 and apply the new constraints to the non-single colors; omitting additional singleton pair tests only weakens the sieve. No profile passes. Thus at mod-seven rank 40 there are at most **72 pairs (144 signed vectors)**. Neither rank 40 itself nor the entire graph is excluded.
