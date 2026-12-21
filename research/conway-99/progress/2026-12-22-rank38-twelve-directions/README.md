# Eleven hyperplanes, a fourth-moment fiber identity, and twelve marking directions

Zhang, Yongxian

**Result.** In any rank-38 Conway graph the actual five families 024, 026, 121, 125 and 228 occupy **at least twelve distinct native projective directions**. The earlier mixed bound D+A≥14 remains valid, with A counting the distinct directions supporting 024, 026 or 121. No family absence or graph symmetry is assumed. This does not prove that a graph exists at twelve directions, nor exclude rank 38.

We prove the finite-geometric statement that a cover of the singular points of a six-dimensional minus space over F7 by eleven distinct perpendiculars of nonsingular directions contains an entire projective line of normals. The prior coverage and [ten-hyperplane result](../2026-12-22-rank38-eleven-directions/README.md) (eb185a71) then apply. The constants recalled here are the same: there are 17,200 totally singular projective lines and 400 of them are contained in an individual nonsingular perpendicular. Thus at least 12,800 singular lines L are contained in none of the eleven hyperplanes. Fix any such L.

### The fourth-moment identity, with its degree-seven issue

Choose Witt coordinates x₀y₀+x₁y₁+q(z)=0, with z∈F₇², q anisotropic binary, and L given by y=z=0. Each of the eleven hyperplanes meets L once, covering its eight points with three extra section multiplicities. The possible patterns are a quadruple, a triple and a double, or three doubles. A change of coordinates on the first hyperbolic half (and its contragredient on the second) allows the indicated repeated slopes to be put at ∞; at ∞ and 0; or at ∞,0,1, respectively. For three repeats any three distinct points of the projective line can be so labeled.

As before, the finite hyperplanes are x₀+t x₁+A_t y₀+B_t y₁+C_t(z)=0, and the infinite ones replace x₀+t x₁ by x₁. Here each C is a homogeneous linear form; the constants can differ among the copies. Fix a singleton finite slope s and y=(1,s). The seven singular points over z are parameterized by x₁ with x₀+s x₁=−q(z). At all except at most eight z, hyperplane s misses this fiber (the exceptional set is a translate of a level of q). The other ten hyperplanes now supply all of F7 plus three values. In particular their fourth elementary symmetric function e₄ vanishes, because the elementary symmetric functions of F7 in degrees one through five vanish by X⁷−X. Write

    u_t=λ_t q−λ_t(A_t+sB_t+C_t),    λ_t=1/(t−s),
    u_∞=−A_∞−sB_∞−C_∞,              λ_∞=0.

The multiset of λ's is itself F7 plus three extras, so e₄(λ)=0 and e₄(u) has total degree at most seven. Its degree-seven homogeneous part is q³ times a linear form. We justify that e₄(u) vanishes *as a formal polynomial*, even though the elementary total-degree bound 7·7 does not suffice.

Its value function is supported on at most eight points of a single anisotropic affine conic (possibly just one point). No three points of this set are collinear: every affine line has nonzero quadratic leading coefficient because q is anisotropic. At each candidate point z₀ there exists a polynomial of degree at most four that is nonzero at z₀ and vanishes at the remaining at most seven candidates. Pair them on their secant lines, using for a final singleton any line avoiding z₀, and multiply the equations. The sum over F7² of this product times e₄(u) is zero, since the combined degree is ≤11. Indeed a monomial gives nonzero sum only when both individual exponents are positive multiples of six. Thus e₄(u)(z₀)=0 too. Reduction by z_i⁷=z_i gives the zero polynomial (both individual degrees below seven and the reduced polynomial vanishes everywhere). At total degree ≤7, its original degree-seven part must therefore be a linear combination of z₁⁷,z₂⁷, itself a pure seventh power of a linear form. It cannot also be divisible by the irreducible q unless it is zero. The remaining polynomial of total degree ≤6 is identically zero. The same argument applies after adding an arbitrary common linear form in z to every output: the good fibers are still F7 plus three extras.

### The first interpolation

Let P(T) be the product of T−t over all *finite extra* slopes, with their multiplicities. Choose one of each finite slope as baseline. If the three extra λ-values are k₁,k₂,k₃, deleting λ_i from the whole slope multiset leaves third elementary symmetric function −∏(λ_i−k_j). The degree-seven coefficient identity therefore becomes

    Σ_{t≠s} P(t) C_t/(t−s)⁴=0,

up to a nonzero scalar depending on s. This follows from λ_t−1/(r−s)=(r−t)/((t−s)(r−s)); repeated slopes do not contribute and at infinity λ=0. Coefficientwise interpolate the *seven samples* P(t)C_t by a polynomial G(T) of degree at most six. The sum is −G⁽⁴⁾(s)/24, by expanding G(s+r) and summing r^j for −4≤j≤2 over F7*: only j=0 survives, with sum −1. At least five different singleton s are available and the degree of G⁽⁴⁾ is ≤2. Hence G has degree ≤3. In the three cases below we exploit this restriction and the degree-six term of the same identity.

For reference, in writing u_i=λ_i Q_s+δ_i with Q_s=q plus a linear form, the coefficient of δ_iδ_j Q_s² in e₄ is

    h(x,y)=x²+xy+y²−e₁(λ)(x+y)+e₂(λ),  x=λ_i, y=λ_j.

The Q_s⁴ coefficient is zero. In each case after the stated shifts the linear part of the Q_s³ coefficient is zero, by the degree-seven identity (including its stated common-shift version). It follows that, modulo q, the homogeneous degree-six equation after removing q² is simply Σ_{i<j}h(λ_i,λ_j)ℓ_iℓ_j=0 mod q, where ℓ_i is the linear part of δ_i: the remaining term is a scalar multiple of q. All terms involving three or four δ's have degree ≤5.

### Three doubled slopes: ∞, 0, 1

Here P=t(t−1), and G has roots 0,1. Hence C_t=a+t b for all five ordinary finite slopes, for linear forms a,b. Absorb these by setting X₀=x₀+a(z), X₁=x₁+b(z); Q_s=q−a−sb. Set k=−1/s and l=1/(1−s). Let D₀ be the product of the residual C's at the two zero hyperplanes, D₁ the corresponding product at the two unit-slope hyperplanes, and E the product at infinity. These forms do not depend on s. Only the six special outputs have nonconstant δ; their linear parts are minus the residual forms, multiplied by k and l respectively in the first two pairs. The λ's are F7 plus k,l,0, so the h coefficient on distinct special slopes is zero, and on an equal special pair at r it is (r−r')(r−r''), for the other two special slopes. We obtain modulo q

    kl E + k³(k−l)D₀ + l³(l−k)D₁ = 0.

Divide by kl, using k−l=kl. This becomes E+k³D₀−l³D₁=0. The pairs (k³,l³) at s=2,3,4 are (−1,−1),(1,−1),(−1,1). Hence q divides E, D₀ and D₁ separately. Products of two base-field linear forms have this property only if one factor is zero. Therefore the five ordinary slopes and at least one from each doubled pair have matching affine z coefficients, a total of eight.

### One triple at infinity, one double at zero

Now P=t and G(0)=0. For all six ordinary finite slopes C_t=a+t b+t²c. Remove a+t b by the same coordinate change; write D₁,D₂ for the remaining coefficients at zero and E₁,E₂,E₃ at infinity. Add 2s c to every output. With k=−1/s, the nonzero slopes can be modeled first by baseline linear parts −c/x at all six x=λ∈F7*, plus one further copy at x=k; the two copies at k require the additional linear corrections −kD₁,−kD₂. Indeed for t=s+r, t²/r=s²/r+2s+r; thus Q_s=q−a−sb−s²c and the remaining baseline term is −r c. The three infinity linear parts are L_i=−E_i+2s c. The slope multiset adds k,0,0 to F7, so h(x,y)=x²+xy+y²−k(x+y).

The six distinct finite baseline terms contribute 2c² to Σhℓ_iℓ_j. In detail, Σ_{x≠y}x/y=1 in F7, binom(6,2)=1 in F7, and terms in 1/x+1/y sum to zero. The extra k term contributes zero with the six baselines, since h(k,x)=x² and Σ_{x≠0} x=0. Each of the two corrections −kD_i also sums to zero against its other baselines (removing its own k from the seven leaves a multiset of x's with zero sum). The two corrections together give k⁴D₁D₂. An infinity term contributes −kc L_i since h(0,x)=x²−kx and h(0,0)=0. Altogether, using ks=−1, the equation modulo q is

    c² + k c(E₁+E₂+E₃) + k⁴D₁D₂ = 0.

As k runs over F7*, the functions 1,k,k⁴ are linearly independent. Thus q divides c² and D₁D₂: c is zero and one zero-slope coefficient vanishes. The six ordinary slopes and at least one zero hyperplane have matching z coefficients, a total of seven.

### One quadruple at infinity

Here P=1, so C_t=a+t b+t²c+t³d on all seven finite hyperplanes. Remove a+t b and then add 2s c+3s²d to all outputs. Polynomial division at t=s+r gives Q_s=q−a−sb−s²c−s³d and the six finite linear terms at nonzero x=1/r are

    ℓ_x=−(c+3s d)/x−d/x².

At the four infinity hyperplanes the linear terms are L_i=−E_i+2s c+3s²d. Now h(x,y)=x²+xy+y². Writing C=c+3s d, the finite pairs contribute 2C² by the same sum as before; the terms in C d and d² cancel because scaling all six nonzero slopes by a common scalar scales their sums by that scalar to power −1 or −2 respectively. Each infinity term contributes d L_i since Σ_{x≠0} x²ℓ_x=d. Consequently

    2(c+3s d)² + d(−Σ_iE_i+8s c+12s²d)=0 mod q.

At all seven s the quadratic coefficient in s yields 30d²=2d²=0 mod q. Thus d=0 and then c=0. All seven finite hyperplanes have matching affine coefficients.

### Common intersections and completion

In each case at least seven of the eleven hyperplanes contain the same anisotropic two-space J(L)={(−a(z),−b(z),0,0,z)}⊂L-perp. Constants A,B have no effect here, and a,b denote the affine coefficients found in the relevant case.

If seven or more normals are collinear but their eighth projective point is missing, its perpendicular has at least 351 singular points; at most 64 lie in the common pencil perpendicular and the four outside normals cover at most 4·64=256 of the rest. This fails since 351−64>256, by the same two-normal count as the ten-hyperplane paper. Thus assume no seven collinear.

At most eight linear three-spaces contain seven or more of the eleven normals. Choose one projective plane U maximizing m≥7 of the eleven. For a fixed line of U with k normals on it, another qualifying plane through that line requires ≥7−k distinct points outside U, and different planes through that line use disjoint outside sets. For m=7, only k=3,…,6 can occur in an intersection with such a second plane. Its contribution is ≤floor(4/(7−k))≤binom(k,2)/3. Summing over lines gives at most binom(7,2)/3=7 other planes. For m=8 the range is k=4,…,6 and floor(3/(7−k))≤binom(k,2)/5, giving ≤5 other planes. For m=9 use k=5,6 and floor(2/(7−k))≤2binom(k,2)/15, giving ≤4. At m=10 only k=6 is possible, giving ≤binom(10,2)/15=3 others. At m=11 no second qualifying plane exists. These are upper bounds; no incidence symmetry is being assumed.

For each qualifying L choose seven normals whose common perpendicular J contains J(L). Since no seven are collinear, dim J≤3. If dim J=2 it equals the anisotropic J(L), and L is in its split four-space perpendicular with 16 singular lines: at most binom(11,7)·16=5280 lines. For dim J=3, L pairs with J with rank ≤1, so it passes through a singular point of J-perp. This three-space contains at most 15 (its ternary quadratic is not identically zero), and each point lies on 50 singular lines. The eight-plane bound gives ≤8·15·50=6000 lines. The total ≤11,280 contradicts the required ≥12,800. This proves that a full line of normals is forced.

All eight normals on that line are nonsingular, hence its two-space is anisotropic. Four square normals can only carry 125 and each has 336 pencil-private singular points. A private point requires another hit by the single-125 theorem. The three normals off the pencil cannot cover 4·336=1344 such points, since 3·400=1200. Thus D=11 is impossible, and the preceding theorem excludes smaller values. This does not rule out 12 directions without a pencil. The following refinement rules out complete pencils with fewer than 15 directions.

### A stronger condition when there is a complete pencil

Write the native space as an orthogonal sum of the anisotropic pencil plane L and a split four-space W. For any direction x outside L, the intersection of x-perp with W has 8 or 15 singular points, according as the nonzero projection w of x to W is nonsingular or singular. For each of the four square pencil normals d, the common perpendicular of d and x has at most 64 singular points and contains these shared points in W. So one extra direction covers at most 4·(64−8)=224 of the 1,344 private points. Five directions are insufficient. Six can only suffice if all six reach all four bounds of 56 and none of their private coverages overlap.

For a direction reaching all four bounds, w has nonzero norm and the span of x with each square d is anisotropic (its perpendicular is split). Use coordinates on L in which its form is x₁²+x₂², and write x=u+w with u in L. Scale x so that Q(w) is 1 or 3 according to its square class. For each square d normalize its norm to 1, and let a be the coefficient of u along the perpendicular unit direction in L. The corresponding two-space Gram determinant is Q(w)+a². It must be a nonzero square because the two-space is anisotropic and −1 is a nonsquare in F7. The four unit directions in L are the two axes and (2,2), (2,−2), up to sign. If Q(w)=1 then only a=0,±1 is allowed. The axes give u₁,u₂ in {0,±1}, and the remaining two constraints 2u₁±2u₂ in {0,±1} force u=0. If Q(w)=3 then only a=±1 is allowed. The axes require u₁,u₂=±1, but one of 2u₁±2u₂ then vanishes. Thus every maximizer lies in W and has square norm.

Two distinct such maximizers x,y have overlapping private coverage for every square d. Indeed the split four-space orthogonal to d and x meets y-perp in a three-space with either an eight-point nonsingular conic or a fifteen-point tangent section. Its intersection with W is at most a projective line, since L is not contained in the span of d,x,y. A nonsingular conic is not contained in a line, and fifteen points cannot lie on a line. Hence at least one of the common singular points is outside W: it is private to d within the pencil but covered by both extra normals. The six directions therefore cannot cover 1,344 private points. At least seven extra directions are needed, proving **D≥15 for covers that contain a full pencil**, not for arbitrary covers.

### Sharpness of the purely geometric relaxation at 12

The abstract bound of 12 is sharp even if every normal must have nonsquare norm. In a three-space use
`Q(x,y,z)=3x²+5y²+3z²+2xy+5xz+yz` over F7. Its Gram determinant is 2, so this nondegenerate form embeds as an orthogonal summand in the six-dimensional minus space. Select the seven points `(x,x⁴,1)` for x∈F7 and the five points at infinity `(1,m,0)` with m∈{0,1,2,5,6}. These five slopes are exactly the secant slopes of the graph of x⁴. Every affine line of a slope not in this list (including the vertical direction) contains one graph point, and the lines with a listed slope are blocked by its selected infinity point. This blocks all the projective lines, including the infinity line. The squared norms of the twelve displayed representatives are 3,5,6,6,5,5,5 and 3,3,6,5,6 respectively, all nonsquares. Every perpendicular hyperplane of the ambient space meets this three-space in at least a line, and so meets one of the twelve normals. This is a small model of the **geometric relaxation only**: it does not produce any actual graph fields or a Conway graph. Raising the physical lower bound past twelve therefore requires a property beyond coverage and the prohibition on a lone square direction.
