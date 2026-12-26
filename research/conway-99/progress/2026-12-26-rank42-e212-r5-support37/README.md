# The true price-212 rank-five defect needs 37 physical stations

Zhang, Yongxian

On the selected rank-42 no-Fano determinant-49 N333=412, (M,S)=(0,1) face, E=212 and dim W=5 imply that the support of W has exactly **37** vertices. Thus necessarily **C=212, u=35, m=2**; rank five cannot occur at the remaining C=198 intersection. This is not an exclusion of true dimension six or seven, of E=212, or of the selected face. Here we close the physical 36-station case; combine with the separate 35-station exclusion.

## The 36-station Gram and population test

Reuse the [rank-five determinant and exact spectrum analysis](https://github.com/mxym/math/commit/34ac0110b318804d39e611603b3901d94affbc9a) with ceiling 3,428,628; integrate only hereditary obstructions valid on 36 stations. Notably an 022 pair of absolute product eight may now have unit 028 difference, so the previous 35-site matching restriction cannot be used for all such pairs. Instead use the *actual nonunit* matching only. Two 022s at products six or seven have a unit 032 or 030 difference, requiring union 38 or 37, so both are forbidden; product nine is allowed. For 022 with 026, products eight, nine, eleven give a unit difference and union 40,39,37. For 026 with 026, products ten through thirteen require union at least 38 (a 028 difference allows at most one opposite-sign overlap). Use the [true 028 A₂ obstruction](https://github.com/mxym/math/commit/9c6744e6cab2f0cfc3ad81b81e0952b971485a65). Do not forbid two 032s: on exactly 36 stations their separate mod-2 columns must differ on eight stations, so their union covers all 36. This follows from minimum weight eight by primitivity; coincident parities of distinct unit columns would make their half-sum and half-difference nonzero native integral vectors with total square at most 32, impossible by the minimum 22. The short-shell absolute pair caps and row magnitude bounds are the ones established in the [N412 ground geometry](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69).

The full enumeration gives 39,089 four-prefixes, 1,296,102 five-forms, 1,395 determinants, 4,787,445 arithmetic quintics, 2,621 real, 22 inertia-compatible. 6,644 supported labelled forms give 802 signed-permutation orbits; 796 pass the extended shells, 454 Gram/spectrum pairs pass Smith divisibility. The simple integer −1-root projection rules out 316: for primitive v with Bv=−v, a=gcd(Gv) divides 48 by LGv=−48v, while (vᵀGv)/a divides f′(−1) by the rank-one integral spectral projector. This quotient is 7-coprime by native residual anisotropy. Only simple roots with 7-free derivative part ≤13 are used for rejection.

The resulting 138 pairs have 129 distinct Grams. Require exactly 36 nonzero station rows (smaller supports already excluded), the outer-product sum G, leverage ≤4/9, native shell and mod-2 restrictions as before. An actual 028 has at most one doubled coordinate; two distinct such nonunit lines have |dot|=7 and cannot double at the same site. For each 022 the total number of opposite-sign overlaps in its aligned angle-eight pairs is ≤1 by the nonunit matching theorem (a unit difference contributes none). A pair at nine has no opposite-sign overlap, without requiring its 35-point union to be the entire container. **126** Grams have strict nonnegative-combination separating prices (maximum absolute coefficient 24; minimum strict margin one). On the remaining three each compatible spectrum is the same, with detG=2,568,384 and
$
 f_B(x)=x^2 (x^3+23x^2+36x-84).
$

## Compound-matrix projector on the physical two-dimensional kernel

Let U=ker B, V=im B, and P_U,P_V the mutually complementary G-orthogonal projectors. B is G-self-adjoint. On V its determinant is 84, and B annihilates U. Therefore the integral operator ∧³B equals 84∧³P_V. The complementary minors identify ∧²P_U with the signed transpose-complement of ∧³P_V. For instance apply the complementary-minor identity to P_U+tP_V (determinant t³, inverse P_U+t⁻¹P_V) and equate the constant terms of the 2-minors with those in t³ times complementary inverse 3-minors. Hence 84∧²P_U is integral too.

Take a primitive basis z,y of U∩Z⁵ and w=z∧y, a primitive integer bivector. With G₂=∧²G and a=gcd(G₂w), the same rank-one projector identity now gives detGram(U)/a dividing 84. The operator ∧²(LG) carries w to 49²w, so a divides 49². Modulo seven GLG=G and LGz=−49z give Gz≡0, and similarly Gy≡0. Thus 49 divides a. Since v₇(detG)=3 and the modular rank of G is two, the five 7-elementary valuations are 0,0,1,1,1. Every elementary valuation of G₂ is at most two, and w is primitive, so a=49. The two-plane Gram is 7 times an even integral binary Gram (all native norms are even): its minimum after division by seven is ≥4. Its determinant is therefore at least 12 by binary size reduction, is 0 or 3 modulo four, and divides 84. Only 12,28,84 satisfy these conditions.

Enumerate a size-reduced basis of that binary plane, 2|zᵀGy|≤zᵀGz≤yᵀGy. For reduced rescaled Gram `[[A,C],[C,B]]`, 4≤A≤sqrt(4·84/3), B≤84/A+A/4≤22, so actual norms of z,y are at most 74 and 154 (the checker uses 158 for y). Enumerate the exact boxes |zᵢ|²≤||z||²(G⁻¹)ᵢᵢ and likewise y. Require Gz,Gy≡0, and the gcd of their primitive coefficient plane's two-minors one. Up to the same bivector there are exactly two possible planes for each Gram; the actual two-plane Grams are [[28,−14],[−14,154]] or [[28,−14],[−14,56]] with harmless sign conventions.

## No compatible integral cubic action

For each of these six planes take a supplied 5-by-3 integer matrix T: the checker verifies its 3-minors have gcd one and UᵀGT=0, proving it is a primitive basis of V. Put S=TᵀGT, N=TᵀG. If Z represents B on V, it is integral and S-self-adjoint. On the full lattice B=T Z S⁻¹N is integral; T has an integral left inverse, so Z S⁻¹N is integral entrywise. The three roots of the cubic lie in (−22,−21), (−4,−3), (1,2), by signs. Hence in the S metric the norm of Z+10I is at most 12. For each row r of Z, in position i, this gives
$
 (r+10e_i) S^{-1}(r+10e_i)^t \le 144(S^{-1})_{ii}.
$
The coordinate boxes follow by Cauchy with S. Retain only rows with r S⁻¹N integral. Once the first two rows and trace −23 are specified, the bottom-right entry is fixed and the (1,3),(2,3) self-adjoint equalities fix the two remaining entries of the third row. Over six planes only 32 matrices satisfy integrality, self-adjointness and trace; **none has tr(Z²)=457** as required by the cubic. This excludes all of the 36-station case, independently of m or C.

The [true support containers](https://github.com/mxym/math/commit/33b34b6a09ec2ba053653aa906b2e8046defbf6f) have size ≤36 at radial price ≤198; at radial 212 the size is ≤u+m≤35+2. Combined with the previous small-support exclusions this gives the theorem. Run `python3 -I -B verify.py` (NumPy). No inequalities are decided in floating point; the 126 short prices and six complementary bases are included literally, and no special computer algebra dependency is needed.

Independent cold replay passed with all 126 station prices, all six candidate kernel planes, and all 32 integral self-adjoint actions checked exactly.
