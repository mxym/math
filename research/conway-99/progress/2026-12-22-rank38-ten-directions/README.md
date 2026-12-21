# Nine nonsingular hyperplanes do not suffice for the five-family hit directions

Zhang, Yongxian

**Result.** At native Seidel rank 38, the actual fields of types 024, 026, 121, 125 and 228 occupy **at least ten different native projective directions**. Their previous [weighted bound D+A≥14](../2026-12-22-single228-quotient-exclusion/README.md) remains valid; A counts directions hit by 024, 026 or 121. The proof below rules out nine directions even if every one is heavy. It excludes neither the rank nor the graph.

**The finite cover problem.** Work in the six-dimensional minus space V over F7. Each of 2,752 singular projective points must lie in the perpendicular hyperplane of some realized nonsingular direction, by the [five-family hitting theorem](../2026-12-21-five-family-hit-ranks36-38-40/polar-cover.md). There are 17,200 totally singular projective lines: through a singular point the four-dimensional minus link gives 50 lines, and every line contains eight points. A nonsingular hyperplane cuts V in a nondegenerate parabolic five-space; it contains 400 totally singular lines (400 points, 8 lines per point, 8 points per line).

We prove that **any nine distinct nonsingular normals covering all singular points of V contain a full projective line**. This part is finite-field geometry, without any physical or automorphism assumptions. At least 17,200−9·400=13,600 singular lines are contained in none of the nine hyperplanes. Fix any such line L. Every hyperplane meets L once, and all eight points must be covered: precisely one slope is duplicated. Choose Witt coordinates in which

    Q(x,y,z)=x₀y₀+x₁y₁+q(z),   z=(z₁,z₂),   L: y₀=y₁=z=0,

with q anisotropic binary, and choose the basis on L so its repeated hyperplane section is the infinity slope. The hyperplanes have equations

    x₀+t x₁+A_t y₀+B_t y₁+C_t(z)=0  (t∈F₇);
    x₁+A_i y₀+B_i y₁+C_i(z)=0          (i=∞₁,∞₂),

where each C is a homogeneous linear form in z.

Fix s∈F₇, set y₀=1, y₁=s, and vary z over F₇². The seven singular points for this fiber have x₀+s x₁=−q(z). Hyperplane s contains the entire fiber precisely when q(z)=A_s+s B_s+C_s(z), and otherwise misses it. Completing the square in the nonsingular binary form, such an affine norm equation has at most eight solutions in z: a nonzero norm fiber in F49 has 8 elements, the zero fiber just 1. Hence for at least 41 of the 49 z's, the eight other hyperplanes produce exactly the seven values of x₁ plus one repeated value. Write

    u_t=(q(z)−A_t−sB_t−C_t(z))/(t−s),   t≠s,
    u_i=−A_i−sB_i−C_i(z),                  i=∞₁,∞₂.

Since Σ_{x∈F₇}x=Σ_{x∈F₇}x²=0, we have Σu_i²=(Σu_i)², summing the eight displayed values. As an identity in z its difference has total degree at most four. A nonzero polynomial of that degree in two variables over F₇ has at most 28 zero pairs. Therefore it vanishes identically for every fixed s.

**The two coefficient comparisons.** The coefficient of q in Σu is zero, since Σ_{t≠s}1/(t−s)=0. Its square thus has total degree at most two. In Σu² the degree-four term vanishes (Σ_{t≠s}1/(t−s)²=0), while the degree-three term is

    −2 q(z) Σ_{t≠s} C_t(z)/(t−s)².

As the polynomial ring is an integral domain, the indicated sum of linear forms is zero. Interpolate t↦C_t coefficientwise by a polynomial C(T) of degree ≤6. Expanding C(s+r)/r² and summing over r≠0 gives −C''(s)/2, since the exponents −2,−1,0,…,4 have sums zero except −1 at exponent zero. Thus C''(s)=0 for all s, so C_t=a+t b for two linear forms a,b. This uses degree <7 and characteristic 7.

Change coordinates to X₀=x₀+a(z), X₁=x₁+b(z). The finite hyperplanes have no remaining z terms. In the singularity formula the new polynomial is q_s(z)=q(z)−a(z)−s b(z); the two infinity hyperplanes retain homogeneous linear terms D_i=C_i−b. Set A'_t=A_t+sB_t. The finite outputs are now (q_s(z)−A'_t)/(t−s). Their sum is constant in z; their sum of squares equals

    −2 q_s(z) Σ_{t≠s} A'_t/(t−s)² + constant.

Each infinite output is a constant minus D_i(z). Repeating the same permutation identity (equivalently add b(z) to every old output) and taking its homogeneous degree-two part gives

    −2 q(z) Σ_{t≠s} A'_t/(t−s)² = 2 D_∞₁(z)D_∞₂(z).

The coefficient on the left is scalar; q is anisotropic binary, so no nonzero multiple of it factors over F₇ as a product of linear forms. The identity forces at least one D_i to vanish identically. It follows that the seven finite hyperplanes and at least one infinity hyperplane all contain the *same anisotropic two-space*

    J(L)={(−a(z),−b(z),0,0,z): z∈F₇²} ⊂ L-perp.

**Count the lines.** For j among the nine hyperplanes write J_j for the intersection of all except j. Every one of the at least 13,600 chosen lines thus has J(L)⊂J_j∩L-perp for some j. If the eight corresponding normals span at least three dimensions, dim J_j≤3. For dim J_j<2 there are no such L. For dim J_j=2 it must be anisotropic, so every such L is contained in J_j-perp, a split four-space with 16 singular lines. For dim J_j=3, the pairing of L with J_j has rank at most one, as its kernel in J_j contains J(L); hence L meets J_j-perp in a singular point. This three-space has at most 15 singular projective points, because the Witt index of V is two and a nonzero ternary quadratic has at most 2·7+1 projective zeros. Each of these points is on 50 singular lines. Thus no j contributes more than 750 lines. Nine choices cover at most 6,750, short of 13,600. Some eight normals therefore span at most two dimensions. Being eight distinct projective points, they form the full projective line.

**Return to the graph.** That line consists solely of nonsingular directions, so its two-space is anisotropic and splits four square/four nonsquare projective points. Among the five types only 125 is square. The perpendicular hyperplanes of two pencil members meet in exactly the same split four-space of 64 singular points, whereas an individual member covers 400. Each of the four square normals has 336 singular points not covered by any other pencil member. These sets are disjoint. A singular point may not be covered by a lone 125 direction, by the already proved [rank-four-quotient single-125 obstruction](../2026-12-22-single125-quotient-exclusion/README.md); indeed arbitrarily many fields on that direction still do not suffice. All 4·336=1,344 singular points would have to be covered by the one remaining hyperplane, of capacity 400. This is impossible. The same argument forbids any full pencil when D≤11; the new covering classification is used only for D=9. The previous eight-direction exclusion completes the threshold. In particular, this strengthens the earlier [nine-direction structural condition](../2026-12-22-rank38-nine-all-heavy/README.md).