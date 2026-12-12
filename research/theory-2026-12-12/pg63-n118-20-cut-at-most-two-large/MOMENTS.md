# Exterior moment constraints at a 43-point section

Author: Zhang, Yongxian.

Let C be a 118-point cap in PG(6,3). We work on the conditional branch

    (L) every hyperplane of width at least 44 contains at most eight cap points on each of its solids.

Equivalently there is **no** pair consisting of a solid with at least nine cap points and a containing hyperplane of width at least 44. This is not assumed proved in general. It is compatible as a hypothesis with the presence of nine-point solids in other hyperplanes. We derive necessary tests, not a nonexistence result.

## 1. Why all widths over a nine-solid are 1 modulo 3

Fix a nine-point solid J. For a projective 4-space through J with k cap points the four containing hyperplanes have widths summing to 118+3k. By (L) all four widths are at most 43; hence k≤18. This is a bound on 4-spaces through J, not a bound on all 4-spaces. The thirteen such 4-spaces correspond to points P of PG(2,3), and the hyperplanes through J to its lines. Put d(P)=18−k(P). The sum of the deficits is 13·18−118−12·9=8. The deficit sum on a line l is s(l)=45−w(l)≥2, where w(l) is the hyperplane width, since the four corresponding 4-spaces in it have total w(l)+27.

At a point P the sum of the four incident line sums is 8+3d(P). Thus every line through a zero point has sum 2. Every positive point lies on a line of sum greater than two, and every such line consists of positive points. Their union has size at most eight; three different lines have union of size at least nine. Thus there are only one or two such lines. With one, all weights on it are two by considering any other line through each point. With two, every line off their intersection meets the two in points of weight one each, leaving weight two at the intersection. Consequently d is the sum of two line indicators, possibly identical, and s(l) is 2, 5 or 8. The only widths through J are therefore 43, 40 and 37; all are 1 modulo 3. Equivalently this is the no-unit regime of the deficit projection. The argument is valid separately at each J.

## 2. The first moment

Fix a hyperplane H₀ of width 43 containing at least one nine-solid, and a nonzero linear form h₀ with kernel H₀, working in the seven-dimensional vector space. Normalize **each of the 75 cap points outside H₀** by h₀(x)=1. Define

    T = ∑_{x outside H₀} x.

This sum belongs to the vector hyperplane H₀ because h₀(T)=75=0 in F₃. No vector representing one of the 43 points in H₀ is used in this definition.

For any linear form ℓ with nonzero restriction to H₀, let K=H₀∩ker ℓ have k cap points. Write w_t for the width of ker(ℓ−t h₀), t=0,1,2. The normalized exterior points with ℓ(x)=t form exactly a bucket of size b_t=w_t−k. In F₃,

    ℓ(T) = ∑_t t·b_t = b₁−b₂ = w₁−w₂.

An extension of ℓ off H₀ changes the indexing by a translation, which does not affect the sum. If the restriction vanishes on a nine-solid J in H₀, all three widths are 1 modulo 3 by §1, so ℓ(T)=0. Therefore **T belongs to the intersection of the vector subspaces of all nine-solids in H₀.** In particular the zero vector is always allowed by this linear test. For any K, the widths sum to 75+3k, divisible by three. Thus ℓ(T)=0 exactly when the three companion widths are congruent modulo 3; otherwise they have three distinct residues, in an order determined by ℓ(T).

These are literal tests on the other three banks. Choose in H₀ a vector z with ℓ(z)=1, and a vector e off H₀ with h₀(e)=1, ℓ(e)=0. In the common vector cut K write the three lists as x+e+t z with x∈B_t⊆K. Then

    T = ∑_t ∑_{x∈B_t} x + (|B₁|−|B₂|) z.

Each B_t must be transported to this same coordinate system before summing, including every sign and shift. In particular a simultaneous change of lift e↦e+u with u∈K has no effect because 75u=0.

## 3. A second independent test

Form the symmetric matrix G=∑_{x∈C} xxᵀ in the same coordinates, using the normalized exterior points and either sign for each point in H₀. This is sign-independent in F₃. A row form u satisfies uGuᵀ=118−|C∩ker u| in F₃ if u is nonzero. Whenever u vanishes on any of the nine-solids, the right side is zero by §1. In particular, if G₀ and G_out denote the upper six by six blocks contributed by the inside and outside lists in coordinates where h₀ is the last form, then

    a (G₀+G_out) aᵀ = 0

for every form a on H₀ annihilating one of these solids. These conditions are linear in the symmetric matrix entries. The mixed entries of G are exactly the coordinates of T, and the final diagonal entry is zero. This second test imposes constraints not captured by the first-moment sum.

## 4. Direct application to the local Delta sample

Use the 43 labelled six-tuples in delta-witness.json (from mxym/math commit 2c2155da9cb13a083b32ffe726e07cff480fc306), appending a seventh coordinate zero. Set h₀(x)=x₇ and ℓ(x)=x₆. Then K is the 20-point Delta cut. The six nine-solids give 19 distinct projective forms on H₀ annihilating at least one of them. The linear span of the forms has rank five. Their joint kernel is precisely the line spanned by p=(0,1,0,0,0,1,0), the sample point of zero-based index 24. Their quadratic tests give 13 independent equations on the 21 symmetric coordinates. In particular, since ℓ(p)=1,

    T = (w₁−w₂) p.

If the companion widths in order (w₀,w₁,w₂) are (46,45,44), the sign is +; for (46,44,45) it is −. For any ordering of (46,46,43) the value is zero. These arithmetic assignments are necessary conditions only; **the 43-point sample has not been extended to 118 points**. A different local 43-point set may have a different intersection subspace.

Run with CPython 3.10+ and assertions:

    sha256sum -c SHA256SUMS
    python3 -B -S -u check.py

The checker reconstructs the solid intersections, the two ranks and the complete ordered width table for the two displayed multisets. The theorem and sample do not assert (L) for arbitrary 118-caps.

## 5. The complete nine-cell projection for a single solid

In this sample all six solids J have four incident cut sizes in H₀ equal to 18,18,17,17. Use the two forms f,g of cut size 17, sorted lexicographically in projective normalization. They form a basis for the annihilator of J in H₀. Extend them with zero final coefficient. Define

    N(u,v) = #{normalized points outside H₀ : f(x)=u, g(x)=v}.

In the projective plane of §1, H₀ is the line at infinity and has sum 2. The deficits at infinity are 0,0,1,1, with the two ones on the directions determined by f and g. Thus the deficit lines must be distinct, neither is at infinity, and they meet that line in different points. In the affine chart they have equations f=i and g=j. In each affine direction the corresponding 4-space has size 9+N(u,v), since it intersects H₀ in J. Consequently there are exactly nine possible tables at the level of this necessary condition:

    N(u,v) = 9 − [u=i] − [v=j],          i,j in F₃.

No assertion is made that each table extends to a cap satisfying L. Each table meets both moment tests. The first is the vanishing of both coordinate sums. For the second, 43−17=26 inside points are nonzero on each of f,g, and the mixed inside sum ∑ f(x)g(x) vanishes: the two diagonal directions at infinity each have nine points outside J and the other directions contribute zero. Thus the exterior row and column indexed by zero must each sum to 2 modulo 3, and ∑ uv N(u,v)=0 modulo 3. These are equivalent to the four quadratic equations on the projective forms spanned by f,g, by polarization in characteristic three.

## 6. Comparison on genuine normalized triples

This is diagnostic, not part of the proof in README.md. Use the physical rows in that file as actual banks B₀,B₁,B₂ in the coordinates (x,t,1) of §2. Each row together with K is a 95-point cap. The 43-point input shares K but is a separate fixed choice of H₀. We do not claim compatibility between its other 23 points and the 75 exterior points; indeed the fourth-label tests in README.md leave no compatible point. Changing the relative placement, even by a shear that preserves K, can change the diagnostic. In particular the shift orbits used for the fourth-label proof are **not** used to infer coverage of all relative placements for the moment tests.

For every row, take each of the six solids separately. The columns are exclusive counts. First means the linear equations of that solid; second means the quadratic equations on its forms in the specified zero-final-coefficient extension. The latter gate alone, without the first, need not be invariant under changing the extension.

| Shift, first size | Neither | First only | Second only | Both but wrong table | Exact table |
|---|---:|---:|---:|---:|---:|
| 12, 27 | 12 | 0 | 0 | 0 | 0 |
| 40, 27 | 122,109 | 15,190 | 4,638 | 539 | 0 |
| 40, 26 | 155,521 | 19,509 | 5,644 | 520 | 0 |

Thus neither individual gate implies the other even on real three-bank inputs; the two together still do not imply the nine-cell table. COMPARISON.txt gives zero-based row and solid indices for examples, with codes 0,1,2,3,7 in this column order. For all six solids imposed simultaneously, 50 and 94 of the two q=40 lists pass the first gate; none of these also passes the second. Neither q=12 row passes the first gate for all six.

For a positive control use physical-q40-x27.bin, row 7160 (zero-based), and add t·(0,0,1,0,1) to each base label of bank t. This is a new physical placement. The script verifies all 95 cap points explicitly and uses **the same** x₇=1 normalization, fixed H₀ and six solids. At solid 5 (zero-based, ordered by the nine sorted point indices), the table is

    9 9 8
    9 9 8
    8 8 7

All three tests pass for this individual solid. The six codes are 0,0,1,0,1,7. This is not an all-six-solids positive and is not a 118-cap. The positive control is separate from the displayed counts. Run compare.py from this directory for the comparison, without compiling the search source.
