# At least 238 maximum hyperplanes in the width-45 case of the binary Sidon problem

Author: Zhang, Yongxian.

**Theorem.** Let S be a set of 76 points in binary twelve-space such that no two different unordered pairs of distinct points have the same sum. If every affine hyperplane contains at most 45 of the points, then at least **238** affine hyperplanes contain exactly 45, and at least **6,307** affine ten-flats contain exactly 29.

There is no additional rank, sum or symmetry hypothesis. More specifically, the point sum g is nonzero and there are only the following possibilities for the polar rank of half the weight modulo two on H=g⊥.

| Rank | Additional condition | Minimum number of 45-point hyperplanes |
|---|---|---:|
| 8 | quadratic zero on the radical, positive bias | 297 |
| 8 | quadratic zero on the radical, negative bias | 321 |
| 8 | quadratic nonzero on the radical | 315 |
| 10 | quadratic zero on the radical | 238 |
| 10 | quadratic nonzero on the radical | 242 |

In particular rank eight requires at least 7,871 of the ten-flats. These are necessary conditions only. There is no exclusion here of width 45 or of all 76-point sets.

## 1. Scope, dependencies and a uniform count

We use the [width theorem](https://github.com/mxym/math/blob/8e15cd1ba904868fc9632b6a2e295d1e463ac59e/research/theory-2026-12-12/sidon12-size76-width-at-least45/README.md): there is at least one 45-point hyperplane. Thus g is nonzero, since otherwise the number of points on either side of every hyperplane would be even. Write W for the unnormalized Walsh sum on S. For v in H let k(v) be the number of ones of v on S and q(v)=k(v)/2 modulo two. The prior [zero-form obstruction](https://github.com/mxym/math/blob/e99fad33c69bb229c15e86e2a4367e74c337e094/research/theory-2026-12-12/sidon12-size76-zero-restricted-form-signed-cubic/README.md) and [lower-rank obstruction](https://github.com/mxym/math/blob/e99fad33c69bb229c15e86e2a4367e74c337e094/research/theory-2026-12-12/sidon12-size76-restricted-rank-at-least-eight/README.md) imply polar rank r≥8. An alternating matrix has even rank and dim H=11, so r is 8 or 10.

We use the normalization and moments from Sections 1–2 of the [earlier count](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/count.md), giving the scaling explicitly since both ranks occur in our argument. Choose u with u·g=1. Translate S so the extension binom(k,2) of q satisfies q(u+v)=q(v) for v∈H: the discrepancy on that coset is affine-linear, and translation by t adds (u+v)·t there and zero on H. We use the translated S throughout. Set

    σ(v)=(−1)^q(v),       T(v)=σ(v) W(u+v).

The possible T are −14,−6,2,10, since T is 2 mod 8 and |W|≤14 off the principal frequency. The number P of 45-point hyperplanes is the number of occurrences of −14. On H the magnitudes off zero are 4,12 when q=0 and 0,8 when q=1. Let Z count zeros there.

Write Y=V/⟨g⟩=H*, d=2^(r/2), and Λ for d times the normalized inverse Walsh transform of σ. With R the polar radical and c=q restricted to R, the support of Λ consists of the labels of Y restricting to c. On this support its values are ±1, with (d²+d)/2 positive. Indeed translation by elements of R forces the support restriction; on a complement the nonsingular quadratic sign has Walsh magnitudes d by squaring and summing over differences. Also ∑Λ=d. Put κ=Λ(0). On Y let m count projections of distinct unordered pairs of S by their sums; m≤2 and e=m(0)≤1. Define

    M=∑_{Λ≠0} m,                  D=∑_{Λ=1} (2−m),
    n=#{s∈S : Λ(s mod g)≠0},
    w=#{s∈S : (−1)^(u·s) Λ(s mod g)=−1}.

With a=32/d and b=mean T=(n−2w)/d the moment calculation is

    Z=a∑mΛ−32e−192+6aκ,
    P=384−16b−12e−5aκ−Z/4.                                  (1)

For clarity, the inverse on H of W² is 76δ₀+2m. Average (1−σ)(64−W²), which is 128 on zeros and zero elsewhere, for the first identity. The even second moment is 76+2e. There are 1024−32aκ frequencies with q=1; the even fourth moment including the principal value is 23776+320e+60aκ+3Z by the levels of W. As the full second and fourth moments are 76 and 3·76²−2·76 by the Sidon condition, the odd moments of orders two and four are 76−2e and 10576−320e−60aκ−3Z. Using (T+14)(T+6)(T−2)(T−10)=0 and counting −14 by −(T+6)(T−2)(T−10)/3072 gives the second identity. Since ∑mΛ=2(d²+d)−2D−M, this yields

    r=8:    P=160+M/2−n−4e−13κ+D+2w,
    r=10:   P=−96+M/4−n/2−4e−13κ/2+D/2+w.                  (2)

## 2. Rank eight and its radical fibers

Write Y=X × R* where X has dimension eight and R* has dimension three. Split the projected list into eight parts C_i by their R* coordinate i, with sizes n_i. Thus n=n_c. Their eight Walsh sums are W on R.

If c≠0 there are three nonzero directions of R with q=0. Let j count the magnitudes 12 among these, and l the magnitudes 8 on the four remaining directions. Then

    n ≤ (76+12+8j+32)/8 = 15+j,
    M = (76²+48+128j−64l)/16 ≥ 348+8j.

The second formula inverts the squared sums at c and halves the ordered count. Consequently (2) with κ=0 gives P≥315.

If c=0, let j count the nonprincipal magnitudes 12 on R. Then

    n ≤ 13+j,        M = (76²+112+128j)/16−38 = 330+8j.

Here we removed the diagonal. Thus κ=−1 gives P≥321. For κ=+1 we also have **D even**, whence D≥2 from the principal label and P≥297.

Here is the parity argument. Use X coordinates in each list and put d_i=∑_{x∈C_i}x in the binary field. The vector (n_i mod 2) is orthogonal to every polynomial in i of degree at most two: the constant and linear moments vanish by size and projected sum, and the second moments vanish by the radical property. Indeed the polar matrix is the sum of xxᵀ over all projected entries in Y by the weight formula. Thus all n_i have the same parity. Likewise each coordinate of d_i is orthogonal to all affine functions of i, so itself affine. These claims follow by dimension: the space of degree at most two in three variables has dimension seven and is orthogonal to constants; the affine functions form a four-dimensional self-dual subspace.

On X write Λ=(−1)^Q with Q(0)=0. If B is the nonsingular X block of the polar matrix, Q has polar matrix B⁻¹ by completing the square in the quadratic character sum. For each list,

    ∑_{x<y in C_i} Q(x+y) = (n_i mod 2)∑_{x∈C_i} Q(x) + Q(d_i)   over F₂.

Here x<y means distinct list indices. The sum over i of Q(d_i) is zero by degree. The sum over all lists of Q(x) is zero too: the linear part vanishes by the projected sum and the remaining pairing of B with B⁻¹ equals four modulo two, in a symplectic basis of four exchange blocks. Hence ∑m Q=0 in X modulo two. Since M is even, the mass on Λ=+1 is even as claimed.

One additional restriction when c=0 is useful for checking the radial split. If the n_i are odd, then

    Z=236+12κ−16j−4D−32e ≥ 128−8κ.                           (3)

In fact each coset of R with q=1 has a positive odd number of zero entries: inverting the Walsh transform in the R coordinate writes the sum on each C_i as a sum of ±1 over the nonzero entries there, because those entries have magnitude eight. When the n_i are even, put t equal to the rank of the linear part of i↦d_i. Then instead

    Z ≥ 2 max(0, 128−8κ − (2^(7−t)+8)).

To see this, a q=1 fiber with no zeros gives eight sums on the lists which are all equal modulo four, by summing the eight signs against all characters of R. At frequency y on X the actual sums are n_i−2 y·d_i modulo four. Equality modulo four confines y to a possibly empty affine solution set of codimension t when nonempty. The restriction of q to that set has rank at least 8−2t, so at most 2^(7−t)+8 ones by the quadratic sign formula. Each other q=1 fiber has at least two zeros by parity. In particular t=3, κ=−1 forces j=D=e=0 in this even case.

## 3. Rank ten: a calibrated row bound

Here R=⟨a₀⟩, identifying c with its single bit q(a₀). Split the projected list into C on the support of Λ and E on the other coset, with sizes n,N=76−n. Let X be the ten-space of labels vanishing on R. In this section we use either c≠0 or c=0, κ=+1.

For c≠0 choose a label r₀ outside X with Λ(r₀)=1 and identify C with its translates into X by r₀. For c=0 choose any label r₀ outside X and C already lies in X. Parameterize one representative of each coset of R in H by v∈X*, extended by zero on r₀. In X coordinates the sign on the support of Λ is L(x)=Λ(x+r₀) in the first case and L(x)=Λ(x) in the second. In either case L(0)=1 and

    L(x+y) = L(y) σ(φx) (−1)^((φx)·y),                       (4)

where φ is the inverse of the nonsingular polar matrix B on these representatives. Indeed L is the normalized quadratic sign transform there multiplied by 32. Shifting the summation frequency by φx gives (4).

Average T(v) and T(v+a₀). The terms on E cancel since σ(v+a₀)=(−1)^c σ(v) and the label changes the character by its own R sign. Thus

    T_C(v) := σ(v) ∑_{s∈C} (−1)^(u·s) (−1)^(v·y_s) ≤ 10,

where s indexes actual entries of S and y_s is their X coordinate. Write A for the w mismatches on C and R_F(x)=∑_{y∈F} L(x+y) for a list F in X. Equation (4) gives

    R_C(x) = T_C(φx)+2R_A(x) ≤ 10+2w.

If c≠0 then M=nN, n=34,38 or 42 by W(a₀). All the supported pairs are cross pairs, so

    2112−2D−nN = ∑_{x∈E} R_C(x) ≤ N(10+2w).

By (2) the minimum before adding D/2+w is respectively 240,242,236 at e=1; D is even by integrality. At n=34, P≤241 would require w≤1 and D≤2, already impossible. At n=42 it requires D/2+w≤5, but 684−2D exceeds 34(10+2w) throughout that triangle. Thus P≥242.

In the preserving case c=0, κ=+1, translate E into X. Put H_F=∑_{x∈F} R_F(x) for F=C,E. Now the supported pairs are exactly the within-list pairs and the diagonal contributes 76. By symmetry of L(x+y),

    H_C+H_E = 76+2(2112−2D−M),
    H_C ≤ 10n+2∑_{x∈A} R_C(x) ≤ 10n+20w+4w².                (5)

## 4. A mixed fourth-moment bound for the other list

Continue with c=0, κ=+1. Here n,N are multiples of four. Both projected lists have sum zero: the original sums lie in {0,g} by the radical condition, and calibration gives ∑(u·s)(a₀·s)=0 over S by polarizing its extension. Thus E has original sum zero and C has original sum g. Translation into X does not affect within-list sums.

Let U,V be the unnormalized transforms of C,E on X, and m_C,m_E their projected unordered pair counts. Put h=m_C(0), f=m_E(0), so h+f=e≤1. For each z∈X use the following values, pairing z with frequency φz:

    x=|U(φz)|/4,      y=|V(φz)|/4,
    c₁=m_C(z),        m₁=m_E(z),        s=L(z).

The letters x,y in this section are scalars. They are integers by the zero projected sums. Away from zero x+y≤3, since both the sum and difference of U,V are bounded by 14 from the two lifts and are multiples of four. Also c₁+m₁≤2 from Sidon, including z=0. Throughout the space

    s=σ(φz)=(−1)^(x+y+1),

by (4) at zero and the parity of W/4=19−k/2.

For N=32,36,40 the [projected rank theorem](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md) gives rank at least four for the matrix of E, using its original zero sum. Hence y is odd at least 384 times: the parity of V/4 is quadratic with that polar matrix, so its sign has bias at most 1/4 in magnitude.

Weight each E entry by its sign L and let a_E(z) be the unordered pair sum count weighted by the products of these signs. Its magnitude is at most m_E(z). From (4), expanding the square and then summing it over E gives

    H_E² ≤ N∑_{x′∈E} R_E(x′)²
         = N (N²+2∑_z a_E(z) V(φz))
         ≤ N (N²+2∑_z m₁ |V(φz)|).                            (6)

Indeed the sum over x′ of the character at the pair label z is V(φz) by the symmetry of φ. To bound the last sum use the pointwise inequality

    40 m₁ y ≤ 92m₁ + 5y² + y⁴−16m₁² + 2x²y²−32c₁m₁
              + s(y²−4m₁) − 7(y mod 2).                      (7)

This uses exactly the ten nonnegative integer pairs x+y≤3 and the six nonnegative integer pairs c₁+m₁≤2. The 60 substitutions are checked in check.py. No statement at the principal point is assumed.

For summing (7), the following are full-space identities, with one inequality:

    ∑m₁ = binom(N,2),            ∑(y mod 2) ≥ 384,
    ∑y² = 64(N+2f),              ∑(y⁴−16m₁²) = 4(N²+4Nf),
    ∑(2x²y²−32c₁m₁) = 8(nN+2nf+2Nh),
    ∑s(y²−4m₁) = 2N.

The middle terms come from Parseval on U²=n+2 m̂_C, V²=N+2 m̂_E and their product. For the last one, ∑σ V²=32 H_E by the sign transform, while H_E=N+2∑s m₁. Subtract the principal right-hand side of (7), computed at (n/4,N/4,h,f,1), then add 10Nf to account for its left-hand contribution to 10∑m₁|V|. Using (6) and rounding H_E down to a multiple of four gives:

| n | h=f=0 | h=1 | f=1 |
|---|---:|---:|---:|
| 36 | 804 | 808 | 816 |
| 40 | 692 | 696 | 704 |
| 44 | 584 | 588 | 596 |

The rounding is valid since N is divisible by four and changing a sign on one unordered pair changes H_E by four.

## 5. Small deficits in the preserving case

Here c=0 and M=binom(n,2)+binom(N,2). With κ=−1 equation (2) already gives P≥239. For κ=+1 the minima of the right side before D/2+w, taking e=1, are respectively 238,228,226,232 at n=32,36,40,44. Thus D is even and at least two, the principal label contributing 2−e.

We need two small refinements when κ=e=1 and n=36 or 40:

* D≥6;
* if n=40 and D=6, then w is odd.

We give the precise reliance on the [prior endpoint argument](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/PROOF.md). Let R₁ be the positive sites with just one projected pair, and let t be the sum of the exponents of L on C modulo two. As in identity (3) of the earlier count, R₁ contains zero, has even size, zero sum, and second moment matrix equal to that of C for t=0 and that of E for t=1. The derivation uses only zero projected sums, list lengths divisible by four, and the nonsingular ten-dimensional pairing, not their order. Also w≡1+t modulo two by the original sum of C. The rank of this matrix is at most |R₁|−2≤D−2 by the even-weight subspace bound, and at least two for C or four for E by the projected rank theorem.

If D=4 this forces t=0, |R₁|=4 and projected rank two for C. If n=40 and D=6 with w even it forces t=1, |R₁|=6 and projected rank four for E. In either case the span of R₁ equals the image of the indicated matrix and every positive site outside R₁ has two pairs. Indeed R₁ contains zero and has zero sum, so its span dimension is at most |R₁|−2, and the rank attains that bound. For n=40 these are exactly the two spectral cases excluded in the prior endpoint argument **after** its reduction to two cases. The actual contradictions, from the section-energy inequality (6) there and its rank-four support analysis, use only the indicated ranks, the saturated positive sites and the two list sizes, not the numerical value of w or P.

For n=36 and D=4 use the same section-energy inequality with the indicated 36-list now C. Its sign β=(−1)^(U/4) has mean 1/2 at rank two by the projected rank theorem. Its normalized inverse J is supported on the four points of R₁ (the image plane, since J(0)≠0), all L-positive. Since ∑J=−1, there is one entry +1/2 and three −1/2. The other sign has mean p=−∑LJ/32=1/32. Put F=2m_E+m_C, so 1≤F≤2 on R₁. The inequality gives

    10(1−J(0))+F(0) ≤ ∑FJ+24(p+1/32)+17/4.

Its left side is at least six, and the right at most −1/2+3/2+17/4=21/4, impossible. This proves the two refinements.

## 6. Completion

Suppose P≤237 in the remaining case κ=+1.

* For n=44, D+2w≤10, so w≤4. The sum in (5) is at least 1376, exceeding 584+596.
* For n=36, D+2w≤18, or ≤10 if e=0. Thus w≤6. For w=6 necessarily D≤6 and the sum is at least 1456, exceeding 624+816. For w≤5 it is at least 1408, exceeding 560+816.
* For n=40, D+2w≤22, or ≤14 if e=0. Thus w≤8, and w=8 is excluded by Section 5 since it would require e=1 and D=6. For w=7, D≤8 and the sum is at least 1448, exceeding 736+704. For w≤6 it is at least 1392, exceeding 664+704.

This proves P≥238. A ten-flat with b points has three companions of sizes at most 45−b, giving b≤29. At equality their sizes must be 16,16,15, so exactly two 45-point hyperplanes contain that flat. By the [local degree theorem](https://github.com/mxym/math/blob/8ab74b99789d6b844a2a131c6a4a4fe36b5ad419/research/theory-2026-12-12/sidon11-size45-at-least-53-ten-sections/PROOF.md), each such hyperplane has at least 53 ten-flats with 29 points. Thus their number is at least ⌈53P/2⌉, as asserted.

Run `python3 -BS check.py` for the finite arithmetic, including an alternative verification scanning the entire bounds 0≤D≤1056 and 0≤w≤n in rank ten. Here 1056 is twice the 528 positive sites, so there is no numerical cutoff. No optimization solver or floating point is used.
