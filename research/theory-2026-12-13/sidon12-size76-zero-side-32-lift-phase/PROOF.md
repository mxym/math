# A forced nonconstant lift phase for the 32-point auxiliary Sidon set

Let P be a 76-point Sidon set in binary twelve-space of affine hyperplane width at most 45 and sum g≠0. On H=g⊥ let q be half the evaluation weight on P, reduced modulo two. Assume the polar form of q has rank ten, and let a span its radical, with q(a)=1. We use the [zero-side reduction Z](https://github.com/mxym/math/blob/563e276b8b6a3bbff00c82e08a6e6043c26d394b/research/theory-2026-12-12/sidon12-size76-zero-side-bent-reduction/PROOF.md).

**Theorem.** Suppose the true zero-sum side E has size 34 and projected polar rank two, and Z gives its **ordinary 32-point** auxiliary Sidon set D (either multiplicity pattern). Normalize lifts as in §1, giving a signed copy d of D. Then the sign

    (−1)^(d̂/4)

is nonconstant. Equivalently the subset of D assigned negative lift signs in d has nonzero binary sum. This holds for either allowed normalization when there is a repeated projection.

This does not exclude a nonconstant phase, the signed construction on a 33-point set and one negative entry in Z, or size 76 itself. No search assumptions are used.

## 1. Joint coordinates and normalization

Translate the two sides E and F separately into ker a, using X=ker a/⟨g⟩ and lift bit λ along g. Their original sums are 0 and g respectively, and |F|=42. Let A,B denote the two binary second moments ∑yyᵀ on X, counting projected entries with multiplicity. Restriction H→X* is onto with kernel ⟨a⟩: the characters on ker a that vanish on g extend to the full space. For characters z,z′ in H the sum of z(y)z′(y) on either side is unchanged by its translation, since its size is even and its sum pairs to zero with H. Thus A+B is exactly the descended polar form, of rank ten. By the [g-side rank theorem G](https://github.com/mxym/math/blob/25ebe20c8d29a50b0f1143b1bacb491e7a9fb39a/research/theory-2026-12-12/sidon12-size76-g-side-projected-ranks/PROOF.md), B has rank 8 or 10 (here this also follows from rank subadditivity). Only at rank 8 does this imply the direct sum

    X = W ⊕ Y,     W=im A,   Y=im B.

Write U,V for the ordinary Walsh sums on E,F and L,K for the same sums weighted by (−1)^λ. Write 𝔼 for average over the 1,024 frequencies. By G,

    U,V,L ≡ 2,    K ≡ 0  (mod 4),
    |U|+|V|≤14 off zero,      |L|+|K|≤14 everywhere.

Use Z's normalization α=(−1)^((U−2)/4)=ĵ/2, where j(0)=−1, j=1 on W∖{0} and j=0 elsewhere. Let c be the projected multiplicities of E, and e,f the number of projected equal pairs in E,F, respectively. Then e+f≤1. In the cases considered here:

* D=c−j is a 32-point Sidon set containing 0. We also use D for its indicator. Its transform D̂ has principal value 32 and is 0 or ±8 elsewhere. Its moment sums of degrees zero, one and two vanish over the binary field: evaluation weights are divisible by four, so two one-sides intersect evenly by the weight identity.
* D∩W={0} when e=0, or {0,w} when e=1 with the double projection of E at w. In either case take the three distinct nonzero positions of W as anchors, one entry at each. By a common linear shear of λ on X and a possible constant lift flip on E, make the three anchor signs positive. They are affinely independent. In the double case one may choose either lift as the anchor before making the changes. The two signed spectra still share coordinates, as a shear frequency-shifts both and the constant flip changes only the sign of L.

Subtract j from the resulting signed multiplicities on E. The result d has sign +1 at 0 and, if e=1, −1 at w; elsewhere on D it keeps the original sign. Thus

    Λ=d̂=L−2α,       Λ≡0 (mod 4).

Indeed D̂ is divisible by eight and the number of negative entries in d is even by the zero true sum of E. The parity Λ/4 is affine, with linear part given by the sum of the negative entries: subtract twice their character sum from D̂.

Let m count projected pairs of F by sum. Set I equal to the number of nonprincipal positions where |U|=|V|=6, and r₊,r₋ count the pairs of F whose projected direction is x∈D∖{0} and whose lift sign is respectively d(x) or −d(x). Each X-direction is used at most twice by projected pairs across the two sides together, and then with opposite signs. Also

    r₊, r₋ ≤ 21.                                                    (1)

Indeed at each of the two lifts of zero, these are triples consisting of one original non-anchor of E and two points of F, with fixed true sum. Their F-pairs are disjoint: a common F point would force equal F-pairs or a repeated true direction. Translating the sides does not change this property.

## 2. Coupled counts and the constant negative case

The following identities are useful:

    𝔼 L²K² = 588−8(e+f)−I,
    𝔼 D̂²V² = 1888+2I,       𝔼 Λ²K² = 800−2I+8r₊.                    (2)

For the first use 𝔼(U²V²+L²K²)=2·34·42 by true Sidonicity, and expand (U²−4)(V²−4), which off zero is 1,024 on the I positions and zero elsewhere. The ordinary second moments are 34+2e and 42+2f. For the second, D̂ has 496 nonprincipal nonzeros by Parseval. Where D̂ is nonzero off zero, |U| is 6 or 10 and |V| is 2 except on the I positions. Hence the mean is (32²·42²+64·4·496)/1024+2I. Finally 𝔼(D̂²V²+Λ²K²) is twice the true mixed moment for the signed lift of D and F. Its diagonal contribution is 2·32·42; all pairs of D not through 0 already belonged to E, so the additional contribution is exactly 8r₊.

Put t=2^(rank(B)/2), α′=(−1)^((V−2)/4), u=𝔼α′V. The number of projected directions used twice by F is

    81 + f + 24u.

Indeed from G §2 we have 𝔼V⁴=88(42+2f)+192u−720+2880. Counting quadruples directly gives 3·42²−2·42+4·42f plus eight per double direction. Also u≤42/32 for t=32. For t=16 the inverse of α′ lives on a coset of Y with values ±1/16. Any such coset contains at most (42+3·10)/4=18 entries by quotient Walsh inversion, so u≤18/16.

The 496 pair directions of D meet exactly 136+I/2−16f pairs of F, by the middle equality of (2) after removing 32(42+2f) and dividing by four. Outside those directions F can put at most 527+f+(81+f+24u) pairs, counting the zero direction separately. Since F has 861 pairs,

    I ≥ 234−48u+28f ≥ 171+28f.                                    (3)

If Λ/4 were everywhere odd, then 𝔼Λ²K²≥16(42−2f). By (1),(2) this implies I≤148+16f, impossible.

## 3. Consequences of the constant positive case

Henceforth suppose Λ/4 is everywhere even. Since |L|≤14, now αΛ∈{−16,−8,0,8}. Put

    P₀=Λ²+8αΛ,       β=(−1)^(K/4).

P₀ is 128 at −16 and 8, zero otherwise. At these two values |L| is 14 or 10, so K is zero or ±4. Therefore P₀K²=8P₀(1−β). By (2), expanding L²=(Λ+2α)², and using 𝔼αΛ=(−1−e)/2, we obtain

    𝔼 P₀ = 28−4e,       𝔼 P₀K² = 40−16e−8r₊,
    r₊ ≤ 5−2e,            𝔼 βP₀ = 23−2e+r₊.                        (4)

### The duplicate case e=1

Here f=0. For each nonzero y∈W let I_y count the I positions with restriction to W the unique nonzero character trivial on y; I₀ counts those with zero restriction. Thus I is the sum of four counts. On the zero-restriction slice, the sum of D̂ is 256·2 and the sum of D̂² is 256·(32+2). Indeed the only nonzero W-direction of a D-pair is w: all other W-directions are used twice by the two anchor pairs involving the duplicate, and w itself already occurs via {0,w} in the Sidon set D. Removing the principal term leaves 120 nonzero terms of magnitude eight with sign excess 60. Since |U|=6 on this slice requires D̂=−8,

    I₀ ≤ 30.                                                       (5)

Take T=D∗(m+19δ) as in Z (5)–(6), where ∗ denotes XOR convolution and δ is the point mass at 0. Since α on the four restrictions is (+,−,−,−),

    T(0)=55/2+(I−2I₀)/8,     T(y)=55/2−(I−2I_y)/8    (0≠y∈W).

But T(0)=19+r₊+r₋, so (1),(4) imply I−2I₀≤124. Write W∖{0}={w,b,c₁} and v=m(w). We have m(b)=m(c₁)=0. The duplicate blocks all directions x+w for x outside W in D, so T(w)=19+v, or I−2I_w=68−8v.

Each of b,c₁ is targeted by six projected E-triples. Indeed the E-pair counts on W at (0,w,b,c₁) are (1,1,2,2), with no exterior contributions as shown above, and substitution in Z (2) gives 5+7+6−2·2−8=6. All these triples target the missing lift. At b, the number of triples with one E and two F entries is (c∗m)(b)=T(b)+v, also all at that missing lift. The triples there are disjoint and avoid the occupied anchor: a triple containing it would require pair sum g, already used by the two w lifts. Consequently T(b)+v≤34−1−3·6=15 and likewise at c₁. This gives

    I−2I_b ≥ 100+8v,     I−2I_c₁ ≥ 100+8v.

Adding and using the equation at w gives I+2I₀≥268+8v, contradicting I−2I₀≤124 and (5).

## 4. A correlation on the 32 points

Only e=0 remains. By G §2, β is a quadratic sign of polar form B. Its normalized inverse J is supported on a coset of Y with values ±1/t. The inverse of αβ has full support with values ±1/32, since its polar form is A+B. Denote its sign by ρ. Define

    h = #{x∈D : d(x) ≠ ρ(x)},        R = 𝔼 βΛ².

Then 𝔼 αβΛ=1−h/16. Also h is even: ρ has quadratic exponent and the binary moments of D through degree two vanish; d has an even number of negative signs. Equation (4) gives

    R = 15+r₊+h/2 ≥ 15.                                            (6)

We will contradict (6) for each rank of B. Direct inversion gives R=∑_{x,y∈D} d(x)d(y)J(x+y).

## 5. B of rank ten

Write J(x)=ε(−1)^Q(x)/32 with ε=±1 and Q(0)=0. The polar form M of Q is B⁻¹, alternating. In this section W is isotropic for M. Otherwise A, viewed as a map from X* onto the plane W, satisfies AB⁻¹w=w on W: in coordinates adapted to W both the active 2×2 block of A and the W restriction of B⁻¹ are the unique nonsingular alternating binary two-by-two matrix. This contradicts nonsingularity of A+B.

Index by x,y∈D and set

    S_xy = (−1)^M(x,y),       u_x = d(x) ε(−1)^Q(x).

Then u₀=ε, R=ε uᵀSu/32, and

    (S²)_xy = D̂(M(x+y,·)).

The diagonal is 32. Off the diagonal the entries are 0 or ±8, with **an even number of nonzeros per row**. Here are details of the parity. The function D̂/8 modulo two has binary degree at most three, with cubic coefficients T_ijk=∑_{x∈D} x_i x_j x_k for i<j<k. Indeed expand the characters as products of (1−2x_i z_i); divisibility of values by eight implies divisibility of the coefficients by finite differences. Summing this function at M(x+y,·) over y∈D kills all degrees below three by the vanishing moments. The top terms give

    ∑_{|I|=|J|=3} T_I T_J det M[I,J] = 0

over the binary field: the off-diagonal terms cancel by symmetry and the diagonal minors vanish by alternation. The diagonal entry 32 contributes zero modulo two after division by eight.

Consequently u_x(S²u)_x≤32+30·8=272. Cauchy gives R²≤272. By (6) and parity, h=0 or 2, and h=2 forces R=16.

For x∈X put π(x)=M(x,·)|W. The four classes D_t of D according to t=π(x) have even sizes n_t≤14, all congruent modulo four: their Walsh coefficients are 32 and three numbers among 0,±8. Their binary vector sums are the same p, by the degree-one and degree-two vanishing moments. By inverse convolution with j/2,

    s_x := ρ(x) ε(−1)^Q(x) = (1/2)∑_{w∈W} j(w)(−1)^(Q(w)+π(x)(w)).

Since Q is linear on W, s is positive on exactly one label and negative on the other three. In particular ∑s≤−4; the vector u differs from s at h entries.

### Two disagreements

If h=2 then L₀=∑u≤0 and L₀ is divisible by four. Set z=Su−16εu. We have uᵀz=0 and z₀=L₀−16≤−16. Every z_x is divisible by four, since a row of S contains an even number of negative entries by the D weights. Let b=∑_{x≠0} z_x². Using the other 31 row bounds but retaining the zero row gives

    z₀²+b = uᵀS²u−32·16²
           ≤ 240+u₀(S²u)₀
           = 240+16L₀+ε∑ z_x ≤ 240+|z₀|+√(31b).

Hence b≤√(31b), so b≤31. But ∑_{x≠0}|z_x|≥16 by uᵀz=0, requiring b≥64 by divisibility. This is impossible.

### No disagreements

Now u=s. For each nonzero x∈D,

    (Ss)_x = (1/2)∑_{w∈W} j(w)(−1)^Q(w) D̂(M(x+w,·)).

Since D∩W={0}, these values are multiples of four of magnitude at most 16. Call a row maximal if εs_x(Ss)_x=16. The zero row contributes εs₀(Ss)₀=∑s≤−4. By (6) more than 20 nonzero rows must be maximal (20·16+11·12−4<32·15).

Write H_xt=∑_{y∈D_t} S_xy, and let s(t) be the sign at label t. At a maximal row, all four Walsh terms above must attain the required sign and magnitude eight. Four-point inversion gives

    H_xt = 4ε s_x s(t)    for every t.

Thus n_t≥4 and M(x,p)=n_t/2 modulo two at all these rows, by counting negative terms in H_xt. If p≠0, at most 20 entries of D lie in either such affine half-space, by the D spectrum. Therefore p=0 and every n_t is divisible by four. Size four is impossible since the class would sum to zero in D. Thus n_t=8 throughout, and ∑s=−16. To reach 32·15, all nonzero rows must now be maximal.

This contradicts symmetry: for t≠0 the sum of S over D₀×D_t is 8+7·4ε s(0)s(t), whereas over D_t×D₀ it is 8·4ε s(0)s(t). These cannot agree.

## 6. B of rank eight

Now X=W⊕Y as in §1. Split D according to its four labels i∈W, writing D_i for the corresponding points in Y and n_i for their sizes. All four vector sums in Y equal a common p by the degree-one and degree-two moment conditions on D. Let k be the number of nonzero coefficients among the three nonprincipal Walsh coefficients of the n_i. Four-point inversion from 32 and three values among 0,±8 gives the complete list, up to ordering:

    k=0    (8,8,8,8)
    k=1    (10,10,6,6)
    k=2    (12,8,8,4)
    k=3    (10,10,10,2) or (14,6,6,6).

For every nonzero frequency on Y the character sum on any D_i has magnitude at most eight by the same inversion (all four extensions are nonprincipal).

Write a_i for the affine dimension of D_i in Y. In particular

    n_i        6      8      10     12     14
    a_i ≥      4      6       7      7      8.

The pair count proves the bounds for 6 and 12. At 14 the nonprincipal character bound forces full span. At 8 and 10, the binary kernel of the augmented columns (1,y) has dimension n_i−1−a_i and minimum nonzero weight at least six by Sidonicity. A two-dimensional subspace at 8 or three-dimensional subspace at 10 would need total weight at least 18 or 42, respectively, but each coordinate is used at most twice or four times. If p≠0, size six has dimension five. At size ten, p=0 implies dimension eight: a dependency using all ten precludes any other nonzero one because its complement would have weight at most four.

Write supp J=v+Y with v∈W. Its sign on that coset has nonsingular alternating polar form M on Y. For i and i+v, the signs contributing to 16R on their rectangle have the form

    (−1)^(b_x+c_y+M(x,y)),         x∈D_i,  y∈D_{i+v}.              (7)

The lift signs are included in the offsets. Taking double differences, or equivalently restricting on both sides to the even-weight spaces, gives a binary matrix of rank at least a_i+a_{i+v}−8, since the row and column direction subspaces are paired by M.

### Different labels: v≠0

Count a negative entry once per unordered pair of labels, and let l count such entries over both rectangles. Then 16R=∑ n_i n_{i+v}−4l. If k₊ of the k active frequencies annihilate v (at most one), the correlation sum is 256+16(2k₊−k). By (6),

    l ≤ 4(1+2k₊−k).

Each rectangle needs at least its double-difference rank in negative entries. At k=0 this requires eight in total, exceeding four. At k=3 even the best budget is zero and at least one rectangle has positive rank by the table. At k=2 a nonnegative budget requires k₊=1, giving four. This pairs 12 with 8 and 8 with 4 (pairing 12 with 4 would give correlation 224). The first requires at least five.

At k=1 the cross-size pairing has budget zero and positive rank. The equal-size pairing has budget eight. Its 10-by-10 rectangle has at least eight negatives: two identical rows require their point difference to annihilate the column directions, a space of possible differences of dimension at most one. By Sidonicity at most one row pair can coincide, so at most two rows can be wholly positive. When p≠0 the 6-by-6 rectangle needs at least two more negatives. When p=0 the 10-point column set spans Y so all ten rows are distinct, requiring at least nine negatives. Both are impossible.

### Equal labels: v=0

Put ε=16J(0) and J(y)=ε(−1)^Q(y)/16 on Y with Q(0)=0. In each part the signed contribution to 16R is the sum of ε(−1)^G over the whole square, with a simple graph on the part given by

    G_xy = b_x+b_y+M(x,y),    (−1)^b_x=d(i+x)(−1)^Q(x).

The restriction of G to the even-weight subspace has rank between 2a_i−8 and a_i. The number of pairs of identical rows is at most 2^(8−a_i)−1 by the same annihilator and Sidon argument. Since ∑n_i²=256+16k, the negative-diagonal case ε=−1 has 16R≤256+16k−64. To reach 240 it needs k=3 and all graphs complete. A complete graph on an even part has rank n_i−2 on the even subspace, so size 14 is impossible. In the other k=3 list there is a size-two part, hence p≠0. At size ten, completeness forces a_i=8 and the even restriction has rank eight. Its one-dimensional kernel must be generated by the all-ones vector, hence the total point sum is zero (the restriction is the pullback of the nonsingular M by the surjective sum map from the even subspace). This again is impossible.

If ε=+1 the total number of edges must be at most 4+4k. We detail the minimum edge requirements used below.

* Size six with p≠0 needs at least one edge by rank. Size eight needs at least three: at most three pairs of rows can coincide, so four isolated vertices are impossible.
* Size ten needs at least five edges. In dimension eight all rows are distinct. In dimension seven at most one pair coincides, so a four-edge graph would consist of a matching plus two isolates. With an isolate the even restriction has the full graph rank (use the differences against that vertex), here eight, too large. With five edges in dimension seven there would be 8, 9, or 10 nonisolated vertices. For 10 it is a perfect matching, giving rank at least eight after losing at most two upon restriction. For 9 there is one three-vertex path and three single edges, of total rank eight, with an isolate. For 8 there are already two isolates so no other rows can coincide. The only possibility is one four-vertex path and two single edges: each component has size at least two, there are at least three components since there are five edges, and three-vertex paths and stars repeat rows. Again the rank is eight.
* In particular size ten with p≠0 needs at least six even in dimension eight. Indeed with five edges and distinct rows there can be no isolate (the three-vertex path repeats rows), so the graph would be a perfect matching. Its even restriction has kernel the all-ones line, forcing p=0 as with the complete graph.
* Size twelve needs at least seven. With at most six edges at least ten vertices must be nonisolated; for ten, two isolates already exhaust the row coincidences and a matching on the ten vertices or a four-vertex path plus three single edges is required. For eleven one gets a three-vertex path and four single edges. Each has rank ten with an isolate. For twelve a perfect matching gives rank at least ten on the even restriction. All exceed eight.
* At size fourteen any two rows differ in at least three positions: the difference is an affine nonconstant character evaluated on the part, with sign sum of magnitude at most eight. Thus at most one vertex has degree below two, so the total degree is at least 27 (an isolate would force all others to have degree at least three). If p=0, all degrees have the same parity by the graph formula. If odd they total at least 40. If even and there is no isolate, total degree at most 32 would require at least twelve vertices of degree two; their neighborhoods must be pairwise disjoint since two degree-two rows sharing a neighbor would differ in at most two positions. This cannot fit on fourteen vertices. Thus for p=0 this part alone needs at least 17 edges.

The lists for k=0,1,2 therefore need at least 12,10,13 edges, exceeding 4,8,12 respectively. At k=3 the size-two part, when present, implies p≠0, so the three ten-point parts need at least 18. In the remaining list, the 14-point part either needs 17 by itself or needs at least 14 together with at least one in each six-point part. This exceeds 16 and finishes the proof.
