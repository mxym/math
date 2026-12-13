# Excluding the positive exterior ten-cut model

Author: Zhang, Yongxian.

## Result

Consider a 118-cap X in PG(6,3) with maximum hyperplane width ≤46, maximum projective four-space width ≤19, pencil widths (46,43,43,43) at every true 19-cut, and at most eight points of X in every solid inside every hyperplane of width ≥45. Suppose its Gram is zzᵀ over F₃ with z an exterior point. **No 46-section can be of type W10** (ten 19-cuts). In particular every 46-section under these hypotheses must be of type W12 by mxym/math c1b44174c94e130d121ec2acee868768315dcc2f. This does not exclude that last model or give a new overall bound.

## The 115 uniform directions

Suppose H is a W10 section. Use it as infinity. The cited result, including its low-rank and Hill-parent inputs, identifies H in chart (1,4601685028) with z=001120 and gives these properties:

* all 19-cuts contain z and all 105 size-18 cuts miss z;
* the normals p whose cut in H contains z give exactly the widths 10,16,19 with multiplicities 21,90,10;
* every other width-46 hyperplane is also W10 about the **same physical z**;
* at the ten 19-cut normals and the 105 size-18 normals the three exterior counts are 24,24,24.

The script reconstructs the section H and its Gram zzᵀ directly. Its 72 exterior points have unique representatives (x,1), x in F₃⁶. The ambient Gram zzᵀ (with transverse coordinate zero) minus the Gram of H therefore gives Σx=0 and Σxxᵀ=0. For a projective normal p in the coordinates of H let h(p) be its cut width in H and nᵢ(p) the number of exterior points with p·x=i. All three counts are multiples of three by these moments and their total 72. The hyperplane for phase i has width h(p)+nᵢ(p).

## The affine space of residues

Use integer representatives 0,1,−1 for ternary inputs. For the integer dot product u of centered p,x we have u³≡center(u mod 3) and 2u²−u⁴≡1_{3∤u} modulo nine by substitution. Sum over the 72 labels and reduce higher powers of p by pⱼ³=pⱼ on the centered grid. The resulting polynomials evaluate modulo nine to n₁−n₂ and n₁+n₂ respectively. Each coefficient is divisible by three: the values vanish modulo three and the reduced monomials (individual exponents ≤2) are independent as functions on the ternary grid, by interpolation one variable at a time. Divide the coefficients by three before reducing modulo three.

Thus (n₁−n₂)/3 is represented in degrees 1,3 and (n₁+n₂)/3 in degrees 2,4. Use the 115 uniform rows. The first matrix has rank 56 of 56, so n₁≡n₂ modulo nine everywhere. Since 9 divides 72 and 3 divides each nᵢ, all nᵢ are congruent modulo nine. Put

    ρ(p) = (24−nᵢ(p))/3  mod 3.

This is phase- and sign-independent. The second polynomial has value 16+ρ≡1+ρ, prescribed as one on the 115 rows. This consistent system has rank 101 of 111. All 3¹⁰=59,049 resulting profiles are tested. For h=16 the width limit gives nᵢ≤30. The complete table of sorted triples and residues is

    ρ=0: 24,24,24
    ρ=1: 12,30,30 or 21,21,30
    ρ=2: 18,27,27.

## Same-cell certificates

Take a projective line of normals p,q,p+q,p−q. A phase pair i,j at p,q forces phases i+j,i−j on the other two, adjusted by the same signs as any normal rescaling. These four hyperplanes are the pencil on one projective four-space. If s is the solid size cut out inside H, then 3s=Σh−46 by counting once off the solid and four times on it. The number of exterior labels in this cell is (Σn−72)/3 by the same count on the four affine lines through (i,j). Hence the true four-space width satisfies

    k = s+(Σn−72)/3 ≡ s+8−Σρ  (mod 3).

1. Enumerate the 120 lines of type (16,16,16,19). In **58,689** profiles some such line has the three size-16 residues 1,1,0 in some order. Choose width 46 at the two residue-one positions by taking one phase with n=30 at each. The directions are distinct, so this phase pair determines a cell. At both **forced** other phases the counts are 24: the third size-16 direction has residue zero and the size-19 direction is uniform. Thus the widths sum to 46+46+40+43=175=118+3·19. This would be a true 19-pencil with two 46-sections, impossible.
2. In each of the remaining **360** profiles there is a size-16 direction p with residue one. Choose a full phase on p to obtain H′ of width 46. Among the 40 lines of normals through p that annihilate z, the script gives a line with s+8−Σρ equal to zero (173 cases) or two (187 cases) modulo three. Use the chosen full phase and any phase on a second direction of this line, with the two remaining phases forced as above. The common four-space is a cut **inside H′** containing z because the transverse coordinate of z is zero and both normals annihilate z. By the no-mixing result cited above H′ is again W10; the same z is its common point. Its cuts containing z have size 10,16 or 19, always one modulo three. This contradicts the cell residue, independently of any distribution of the unspecified phases.

## Replay and indexing

Use Python 3.10+ with assertions. The earlier low-rank census and uniformity proofs are dependencies, not being rerun here.

    sha256sum -c SHA256SUMS
    python3 -B -S positive10.py > replay && cmp replay positive10.log
    sha256sum -c SHA256SUMS

Indices are zero-based. Projective normals are lexicographic six-trit tuples normalized to first nonzero 1. space.txt stores a particular profile followed by the ten homogeneous changes from ordinary ternary elimination. Profile number j adds the changes with successive coefficients given by the base-three digits of j, least significant first. lines.bin stores one byte per profile: the first applicable index in the 120 lexicographically sorted triples of size-16 indices, or 255 when the second certificate is used. For that second case residue.json records [j, four normal indices starting with p, s, four residues, k mod 3]. The replay regenerates and byte-compares all three files.
