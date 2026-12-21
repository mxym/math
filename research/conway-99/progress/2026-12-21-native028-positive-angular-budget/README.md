# A positive angular budget at every genuine original norm-28 direction

Zhang, Yongxian

Work in Seidel rank 38 on the six-type face {016,020,125,127,226,337}, with 018 and 026 absent. The markings of squared norm m belong to the original even level-seven lattice K′ in the real minus-four eigenspace; the centered charge-three cosets are included. Put Y_m={y∈7K′* : y²=m} and y₂=|Y₂₈|. This native shell may contain nonneutral centered vectors and is not identical to the stock of neutral unit 028 lines.

Fix an actual **signed-unit neutral** d∈Y₂₈. For j>0 define X(n,j) to count x∈K′ of squared norm 2n with x·d=7j, and Y(n,j) to count y∈Y_{14n} with y·d=7j. These are **positive signed counts**, not counts of absolute products. The negative counts equal them. N014,N016,N020 count oriented genuine neutral fields; B=N022+2N333 counts the entire original norm-22 shell.

The following identity has only nonnegative populations:
```
  3X(13,2) + X(12,1) + 16X(12,2) + 7X(11,1) + 70X(11,2)
 +30X(10,1) + 240X(10,2) + 315X(8,1) + 2016X(8,2) + 861X(7,1)
 +83Y(2,1) + 200Y(2,2) + 2Y(3,1) + 5Y(3,2)
 = 112096 + 273N014 + 90N016 + 6N020 + B + 2y₂.
```
Here X(13,2)/2 counts all actual unordered 337 switches along the unmarked line ±d, **including** switches in which positive sites move. Indeed the norm-26 shell is exactly the two opposite centered 337 cosets, and when x·d=14, x−d has the same norm and stays in the same charge coset. Each physical switch contributes one positive product in each of the two signed cosets. Nothing in this formula alone supplies a lower bound greater than zero for this count.

### Harmonic and angular derivation

Use the quadratic and quartic two-cusp recurrences from [the original covariance calculation](../2026-12-21-fricke-original28-covariance/README.md) and [the quartic Fricke computation](../2026-12-21-negative-triangle-fricke-level7/README.md). For x of squared length m put s=x·d/7. In real dimension 44 the two harmonics with leading powers of s are
```
 H₂=s²−m/77,   H₄=s⁴−(m/14)s²+m²/2254 .
```
These follow by applying the ordinary Laplacian on the eigenspace and using (d/7)²=4/7. Write O_n for the sum of a chosen harmonic on the original norm-2n shell and R_m for its sum on the **unscaled** native Y_m. The quadratic relation is
```
 4018 O₇+1512 O₈+160 O₁₀+42 O₁₁+8 O₁₂+O₁₃ +336 R₂₈+7 R₄₂=0;
```
the quartic relation is
```
 574 O₇+252 O₈+40 O₁₀+14 O₁₁+4 O₁₂+O₁₃ −44 R₂₈−R₄₂=0.
```
For example, both use the q¹³ coefficient at infinity and the q³ coefficient after Fricke, with O₉ and R₁₄ zero. The unscaled Y terms have different factors because the two harmonics have degrees two and four.

The positive products on original shells up through norm 26 can only be 7 and 14: s is integral, and s≥3 would shorten x−d to at most 12, below the positive original norm minimum 14; zero would require x=d. Even s=2 is impossible at original norm 14. Otherwise x and d−x would be two norm-14 Fanos of product zero, forming d; since d is unit their orthogonality would force disjoint supports, which is impossible by the [Fano angular corollary](../2026-12-21-norm16-long-sum-and-unit028-marks.md). On Y₂₈ the positive levels can be 1,2,4, where level 4 occurs solely at d by equality in Cauchy–Schwarz. Level 3 would translate to empty Y₁₄. On Y₄₂ the levels can be 1,2,3; level 4 would also translate to Y₁₄ and higher levels exceed Cauchy–Schwarz. Translation by −d identifies positive level 3 there with negative level 1 on Y₂₈.

Expand six times the quadratic relation plus seven times the quartic and divide by 56. The X(13,1) coefficient vanishes; the X(13,2) coefficient is 3. For the radial terms substitute the three [scalar identities](../2026-12-21-negative-triangle-fricke-flag-census/README.md):
```
 a₁₃=113176+7N014−2N016+7N020+2B+C,
 49y₂=−46424+35N014+25N016+8N020+3B+C,
 |Y₄₂|+39y₂=206192+406N014+125N016+7N020+B,
```
where C=2N335. This gives the stated budget. The accompanying standard-library verifier recomputes the three modular coefficient rows from finite products and checks the whole substitution with rational arithmetic. For the finite products it uses the equivalent normalized weight-w generator (η(z)η(7z))^{3a} φ^r for w=3a+r, with φ=Σ q^{i²+ij+2j²}, and t=(η(z)/η(7z))^4. The weight-one binary theta φ has the usual discriminant −7 character, φ² is the normalized weight-two E and φ(η(z)η(7z))³ is the weight-four h₄ of the cited scalar computation: equivalently these identities follow by matching initial coefficients through the weight-two/four level-seven Sturm bounds, using their eta and divisor-sum expansions. Thus the integer rows agree with the earlier generators at all three weights.

### An obligatory geometric debit before any 337 assumption

Let e be the number of edges in each d shore. Let t count physical triangles with |Σ_T d|=2. Such a triangle uses one of the two shores' 2e edges and has a d-zero as cap; there are no monochromatic triangles. The two signs of the native triangle normals 7P_E1_T belong to Y₂₈. The exact tight-frame identity Σ_T(Σ_T d)²=3·28=84 gives Y(2,1)≥84−4t and Y(2,2)≥t.

For each ordered graph nonedge ij, D_i−D_j is a native Y₄₂ vector with a unique +3 at i and −3 at j. Its normalized product with d is d(i)−d(j). The number of these roots at positive level 2 is 14²−(56+2e)=140−2e. The number at level 1 is 2(14·71−(140−4e))=1708+8e, since a given sign shore has 140−4e edges to the outside. Thus the four dual terms already use at least **11088+6e−132t ≥11088−258e** units of the budget, without assuming any 337 switch. This lower payment applies even if every 337 has triangle-free negative shore; it neither forces a particular d to carry a switch nor excludes the last face.
