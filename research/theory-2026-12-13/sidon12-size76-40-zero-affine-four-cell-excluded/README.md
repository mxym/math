# Odd projected occupancy excludes the four-cell profile at L=0

Assume a size-76 binary Sidon set in dimension twelve, affine hyperplane width at most 45, nonzero total sum g, second weight bit of polar rank ten on g⊥ and q(a)=0 at the nonzero radical point, split 36+40, projected 40-side rank two in X=ker(a)/⟨g⟩. In the [positive-chart notation](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md) assume **λ=1/8, Z empty, L identically zero**.

**Conclusion.** Cell sizes (12,12,12,4) are impossible under these hypotheses. This is not a claim about nonzero L or all projected rank-two cases.

## 1. Select one cell with an odd number of coincidences

Suppose the profile occurs. The [dark four-cell case is excluded](https://github.com/mxym/math/blob/77121394b9510ede0d94ec2000a12f993926416a/research/theory-2026-12-13/sidon12-size76-40-dark-four-cell-excluded/README.md). We use the [three-profile result, especially §§1–2](https://github.com/mxym/math/blob/11bb44ac00ee69f11739e093daf8f3ec041ee091/research/theory-2026-12-13/sidon12-size76-40-bright-four-cell-projections/README.md). After common translation the four-cell is the plane D, with D∩W=0 for the marked projection kernel W. Write

    E=D⊕W⊕J,        F=E/D=W⊕J,          K=E/W=A⊕J,

using a fixed complement J of dimension four. Identify A with D by projection. For each twelve-cell the actual sum in E is zero, the K second moment has rank two, and every two entries agreeing in K have **opposite** ξ signs on W.

The number ρ of unordered 40-side index pairs coinciding on killing W is one or three by [projected occupancy](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md). Different labels cannot coincide, and D contributes none. Choose a twelve-cell with an odd number. Its projection to J consists of eight single positions on an affine hyperplane and four other entries, the heavy entries. In types N,P these occupy two doubletons with a common W difference in F, respectively ξ-negative and ξ-positive. In type Q they form a quadruple. Type P cannot contribute any coincidence on K because its only possible pairs have positive ξ sign product.

In N exactly one doubleton agrees in K, so the sum d of the four heavy A coordinates is the nonzero difference of the other doubleton. In Q at most two points at a time can agree on K by the opposite-sign condition, so odd occupancy requires exactly one pair and two other different A coordinates. Again d≠0. Although the [joint phase obstruction](https://github.com/mxym/math/blob/3b61d659d8e67a6dc57d9fb877a41d0adaf8f69a/research/theory-2026-12-13/sidon12-size76-40-bright-four-no-quadruple/README.md) already excludes Q, we include this single-cell argument also for Q so the joint test is not a prerequisite.

Translate the selected cell in J to put a heavy position at zero. This changes no pair differences, and the second moment is translation invariant by even cardinality and zero sum. Now the singles are at θ(z)=1. Write their entries as (f(z),b(z),z) in D⊕W⊕J. Zero sum implies

    ∑_{θ(z)=1} f(z)=d≠0.                                         (1)

## 2. A common direction of constant W difference

We claim there is a nonzero r∈ker θ such that the four heavy positions agree modulo ⟨r⟩ and

    b(z)+b(z+r) is independent of z on the singles.              (2)

Let η₁,η₂ be the independent nontrivial positive characters of W, so η₁η₂=ξ. For the projection to F of our cell write Fη(t) for the Walsh sums with W signs η, t∈J*. The three-profile result gives: the parity Fη/4 modulo two on each positive sheet is affine; their three linear parts, including that of the ordinary sheet, add to zero; and at every nonprincipal positive position the magnitudes are 0 or 4.

In N take r equal to the difference of the two heavy positions. It lies in ker θ and is nonzero. The ordinary parity has linear part r: the heavy sum is 2+2χ_t(r), and the singles contribute only multiples of eight. For the character positive on the common doubleton difference, the squared norm of the signed counts on J is 8+2·4=16. Thus all sixteen Walsh values have magnitude four by Parseval. Its heavy sum is nonzero, of magnitude four, on exactly one half t(r)=c. On that half the singles' signed transform vanishes: replacing t by t+θ preserves the heavy terms and negates the singles, and both totals must have magnitude four. Hence this graph transform is supported on the other half. For the character negative on the common difference, the heavy terms cancel and the parity's linear part is r by the sum relation. Thus its graph transform too is supported on one half cut out by r, not necessarily the same half.

In Q the heavy terms cancel under both characters. Each graph transform has eight nonzero coefficients of magnitude four by Parseval. The two parity linear parts are equal because the ordinary parity is constant one, and their common value r is nonzero. Thus both supports again have the form t(r)=constant. The change t↦t+θ negates the graph transform, so θ(r)=0, and all four heavy entries are at zero.

For each character a transform supported on t(r)=c means that translation by r multiplies the signed graph function by (−1)^c, by Walsh inversion. The two characters together give (2).

## 3. The rank-two moment forces three equal pair directions

The K moment, in the order A,J, has block form

    M = [ M_A  C ],        C = ∑_{entries (a,b,z)} a zᵗ.
        [ Cᵗ   0 ]

The J block is zero since heavy positions have even multiplicities, and on the three-dimensional affine hyperplane of singles any polynomial of degree at most two has even sum modulo two. Since M has rank two, C has rank at most one: the J-columns give rank(C) independent columns with zero J component, and the A-columns have rank(C) after projection to the J rows. Multiplying C by θ gives exactly d by (1). Thus im C=⟨d⟩.

For the four pairs of singles along r put v(z)=f(z)+f(z+r), one value per unordered pair. Their sum is d. Take the nonzero functional α on A with kernel ⟨d⟩. We have αC=0. In J/⟨r⟩ the four heavy positions all map to zero. Applying this quotient to the equation ∑α(a)z=0 therefore gives

    ∑_{four pairs} α(v(z)) [z]=0,        ∑_{four pairs} α(v(z))=α(d)=0.

The four images [z] are the four distinct points of an affine two-plane. An even subset of these points with zero sum is empty or the whole plane, since a pair of distinct points cannot sum to zero. Thus all four v's belong to the same coset of ⟨d⟩. Their sum being d forces the two possible values to occur one and three times.

By (2), each of these four pairs has actual X direction

    (v(z), b(z)+b(z+r), r)

with zero label component. Three of these directions are identical **in X**, not merely in F or K. But an X direction has at most two lifts to an original pair direction in ker(a), since the projection kills just ⟨g⟩. The original Sidon set cannot supply three distinct pairs with that direction. This contradiction proves the conclusion.

## 4. Physical controls

Run `python3 -BS controls.py` with assertions and compare controls.log. The code is an independent check of the single-cell mechanism, not an enumeration of all 40-side lifts. Use low four bits for J, then two W bits, then two A bits in X, and take θ=8, r=1, d=1 in the respective local coordinates. For example, the N input

    24,57,42,11,44,13,46,79,0,16,1,81

has zero total, exactly one equal-K pair (0,16), K moment of rank two, and the four displayed consecutive pairs of singles have differences 33,33,33,97. The capacity failure is literal.

For both N and Q, fixed heavy A positions and all eight A bits **per coordinate** on the singles give 2048 zero-sum rank-two choices and 14336 zero-sum rank-four choices. A rank-four control evading just the 1+3 test is printed. Separate enumeration of the two signed eight-point graph tables with the indicated fixed r gives 256 W choices in each case. In Q the ordinary heavy quartet is used and the first graph support normal is fixed at r; in N the W difference is 1 and both relative cosets of the second W pair are tried. The code combines representatives of all 16 A derivative patterns with all four constant W derivatives in each test. These are local controls only; the proof above requires neither their normalizations nor any search.
