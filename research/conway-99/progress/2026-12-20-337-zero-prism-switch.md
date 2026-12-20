# Zero prisms on a 337: an exact signed model and a shared-pair exclusion

Zhang, Yongxian · 20 December 2026

Let D=3I−A for SRG(99,14,1,2). Suppose a prism W consists of triangles T,S joined by a perfect matching of three edges. A 337 marks W **cleanly** here if b is zero on W and both of its positive sites are anticomplete to W. This is stronger than a field having just one far zero triangle. The [one-flag correspondence](2026-12-20-337-raw40-two-flags.md) explains the opposite-sign triangle incidence that produces these prisms when unit 026 is absent.

An exterior point meets at most one vertex of each face. If it meets two, they must be a matched pair, since an unmatched pair already has two common neighbors within W. Thus there are three distinct two-contact sites, the caps on the matching edges. There are sixty one-contact sites, ten private to each of the six old vertices, and thirty zero-contact sites. Write D_W=D1_W: it vanishes on W, equals −2 at the caps, −1 at the sixty sites and zero at the thirty sites.

**Exact switch.** The field b'=D_W−b is another genuine 337, and the same W is clean for b'. Its charge is three. Indeed ||D_W||²=72, with D_W·b=36, so ||b'||²=37 and the norm-37 unit lemma applies. It follows in particular that all three caps are negative in both fields. Their two positive pairs are disjoint, in the thirty zero-contact sites, each pair negative in the other field. Equivalently clean 337s on this fixed W correspond exactly to neutral integer −4 fields d of the following form:
* d vanishes on W and its three caps;
* in each of the six private ten-site groups, five entries are +1 and five −1;
* among the thirty remaining sites, two entries are +2, two −2 and the other 26 are zero.

The forward map is d=2b−D_W=b−b', of squared norm 76. The equal split at each of the six vertices follows from the eigen-equation there (the cap already contributes one of its six negative neighbors). Conversely (D_W+d)/2 and (D_W−d)/2 are integer 337s, each with two positives, 35 negatives, and the required affine eigen-equation. No choice of orientation or eigen-lattice extension is lost: exchanging the fields changes the sign of d and site translations plus sign preserve eligibility. In the branch in which both negative shores are triangle-free, neither color on the sixty private sites may contain a monochromatic triangle; the three caps may not themselves be a triangle. These conditions alone do not exclude all clean prisms.

For a degree check, from the affine equation AD_W=−4D_W−12·1 one obtains: a zero-contact site adjacent to l caps has 2+l neighbors among the thirty zero-contact sites. A cap adjacent to s other caps has 8+s neighbors among these thirty. These relations need no additional symmetry on W.

**Two original fields with one positive pair.** Let b,c be distinct 337 fields clean on the *same* W and with the *same* positive pair P. Put r=35−|N_b∩N_c| for their negative supports. The neutral field g=b+c−D_W has g(x)=2 at both sites of P and
```
                   ||g||² = 76−2r.
```
This uses b·c=37−r, D_W·b=D_W·c=36 and ||D_W||²=72.

For any neutral integer −4 field having two entries equal to +2, its squared norm is at least 32. Let m be the total positive mass, also the total negative mass. On either sign let e_± be the mass in excess of one per nonzero site, so e_+≥2. Each heavy site needs at least eight units of negative-neighbor mass. Their common negative neighbors have mass at most 2+e_−, since two distinct sites have at most two common neighbors. Hence m≥14−e_−. Term by term |a|(|a|−1)≥2(|a|−1) on nonzero integer entries, giving
```
          ||g||² ≥ 2m+2(e_++e_−) ≥ 32.
```
Therefore **r≤22** for any two fields sharing such a clean W and P. At equality neither heavy positive sees any positive site, and their two common neighbors are negative and carry all excess negative mass. This is an actual exclusion of the angles r≥23 under the stated shared-prism hypothesis, not an exclusion for two fields sharing only one distant zero triangle. No modular-rank or absence hypothesis is used.
