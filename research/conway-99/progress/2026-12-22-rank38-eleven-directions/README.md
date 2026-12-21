# Ten nonsingular hyperplanes do not cover the singular points without a full pencil

Zhang, Yongxian

**Rank-38 application.** Actual 024, 026, 121, 125, 228 markings occupy **at least eleven distinct native projective directions**. This strengthens the [nine-hyperplane result](../2026-12-22-rank38-ten-directions/README.md); the [additional mixed bound D+A≥14](../2026-12-22-single228-quotient-exclusion/README.md) still holds. No graph symmetry or family absence is assumed, and this does not exclude rank 38.

**Geometry to prove.** Work over F7 in the six-dimensional minus quadratic space V. A family of ten distinct projective **nonsingular** normals whose perpendicular hyperplanes cover the 2,752 singular projective points must contain a full projective line of eight normals. There are 17,200 totally singular projective lines, fifty through each singular point; each perpendicular to a nonsingular normal contains 400 such lines. Thus at least 13,200 singular lines are not wholly contained in any of the ten hyperplanes. Fix one of these L. A hyperplane meets L in one point and all eight points must be covered. The only possibilities for the multiplicities of the ten sections are one triple and seven singletons, or two doubles and six singletons. These multiplicities are for each individual L, not global assumptions.

Use Witt coordinates Q=x₀y₀+x₁y₁+q(z) for a nonsingular anisotropic binary form q, with L given by y₀=y₁=0,z=0. A hyperplane over finite slope t has equation x₀+t x₁+A_t y₀+B_t y₁+C_t(z)=0; over infinity replace x₀+t x₁ by x₁. Every C_t is homogeneous linear. Fix any singleton finite slope s. Put (y₀,y₁)=(1,s). The fiber over z consists of the seven x₁-values, with x₀+s x₁=−q(z). H_s covers the whole fiber only when q(z)=A_s+sB_s+C_s(z), which has at most eight solutions by completing the square and the norm-fiber count in F49; it otherwise misses it. Over the other ≥41 values of z the nine other hyperplanes give the multiset F7 plus two values (which may coincide). Its third elementary symmetric function vanishes: the elementary functions of F7 of degrees one through five are zero, since its monic root polynomial is X⁷−X. Denote this necessary identity by e₃(u)=0.

Write λ_t=1/(t−s), λ_∞=0, so u_t=λ_t q−λ_t(A_t+sB_t+C_t), u_∞=−A_∞−sB_∞−C_∞. The nine λ, counted with multiplicity, are also F7 plus two extras. Therefore the homogeneous degree-six term of e₃(u) is zero. Its degree is at most five, so the ≥41 zero pairs in F7² (more than 5·7) make this a polynomial identity for every fixed s. Adding the same linear form in z to each output preserves this reasoning: the good fiber still supplies F7 plus two values and the degree-six term is still zero. Write p_i=Σu^i when using Newton's identity 6e₃=p₁³−3p₁p₂+2p₃.

### One triple over infinity

All seven finite slopes are singletons. In the degree-five part of e₃, use q² times the linear part of one output, multiplied by e₂ of the remaining slopes. Here the slopes are F7+0+0, so after deleting λ, this e₂ is λ². Thus Σ_{t≠s} C_t/(t−s)³=0. Interpolate t↦C_t coefficientwise in degree ≤6. The sum just given equals −C'''(s)/6: expand C(s+r) and sum over r≠0, using that the sum of r^j for −3≤j≤3 is zero except at j=0 where it is −1. Hence C_t=a+t b+t²c for homogeneous linear forms a,b,c.

Replace x₀ by x₀+a(z) and x₁ by x₁+b(z); the remaining infinity coefficients are D_i=C_i−b. After adding 2s c(z) to the outputs, the six finite ones take the form
     
    u_r=Q_s/r−r c+k_r,   r=t−s nonzero,
    Q_s=q−a−s b−s²c,     k_r=−(A_t+sB_t)/r,

while the three infinity outputs have linear terms −D_i+2s c. The linear part of p₁ is consequently d_s=−Σ_iD_i+6s c; the finite sum contributes only a constant. The cubic part of p₂ is 2q c (the cross term −2Q_s c summed six times); higher parts vanish. The quartic part of p₃ is 3q²Σ_r k_r/r² and higher parts vanish: use Σ r^j=0 for j=−3,−2,−1,1,2,3 to cancel the pure Q_s³ term and the cross terms Q_s² c and Q_s c². In the quartic part of the Newton identity this gives

    q Σ_r k_r/r² = c d_s.

If c≠0, irreducibility of q excludes a nonzero scalar multiple of q being a product of two homogeneous linear forms. Hence d_s=0 at every s. Since d_s=−Σ_iD_i+6s c, taking two different s contradicts c≠0. Thus C_t=a+t b on all seven finite hyperplanes. They all contain the anisotropic two-space J(L)={(−a(z),−b(z),0,0,z)}, which lies in L-perp.

### Two doubles over zero and infinity

Choose one baseline hyperplane from each doubled slope to go with the other six, and let the other two be the extras. Fix any s≠0 and put k=−1/s. The multiset of all nine λ's is F7 plus k and 0. On deleting one λ, the second elementary symmetric function of the remaining slopes is λ(λ−k). Thus the degree-five identity comes only from the finite baseline slopes and reads

    −Σ_{t≠s} C_t/(t−s)³ + k Σ_{t≠s} C_t/(t−s)²=0.

The result is independent of which of the two finite-zero hyperplanes was called baseline, because its slope is k and its combined coefficient vanishes. As above, interpolate C_t on the seven baseline finite slopes and sum powers. This gives sC'''(s)+3C''(s)=0 for all six nonzero s. The degree is at most four, hence the equation is identically zero. In C(T) the coefficient of T^j is multiplied by j(j−1)(j+1); for 0≤j≤6 precisely j=0,1,6 may survive. As t⁶=1 for t≠0, on all six singleton finite slopes one has C_t=a+t b.

Replace x₀,x₁ by x₀+a(z),x₁+b(z), so these six singleton hyperplanes now have zero linear z part. At the two finite-zero hyperplanes denote the surviving z parts by D₁,D₂, and at the infinity pair by E₁,E₂. All four are independent of s. For the chosen singleton s the outputs are λ_i Q_s+δ_i, where Q_s=q−a−s b and δ_i is constant on the five singleton outputs other than s. Its linear parts for the two zero slopes are −kD₁,−kD₂; for the infinity pair, −E₁,−E₂.

Expand e₃=0 by powers of Q_s. The Q_s³ term vanishes. The Q_s² coefficient is c_s=Σ_i λ_i(λ_i−k)δ_i, a constant because all four special slopes have λ_i=0 or k. For a pair i,j, the Q_s δ_iδ_j coefficient is k−λ_i−λ_j. Only two nonconstant δ's can contribute to the homogeneous degree-four part: the equal-pair coefficients are −k for the finite-zero pair and k for the infinity pair; a mixed pair contributes zero. The three-δ term has degree ≤3. Dividing the quartic identity by q gives

    c_s q + k E₁E₂ − k³D₁D₂ = 0.

Reduce modulo the irreducible binary q. Taking two nonzero s with different k² shows D₁D₂ and E₁E₂ both vanish modulo q. Each is the product of homogeneous linear forms, so at least one D and one E are identically zero. Together with the six singleton hyperplanes we have at least eight hyperplanes containing J(L)={(−a(z),−b(z),0,0,z)}⊂L-perp. We need only seven.

### Counting the seven-hyperplane intersections

If seven of the normals were collinear on a projective line but the eighth projective point d of the line were missing, its perpendicular would contain 400 singular points if d is nonsingular, and 351 if d is singular (the cone on its 50-point rank-four minus link). Remove the common perpendicular of the line: it has at most 64 singular points, since the linear two-space is not totally singular and its complement has 50, 57 or 64. Thus at least 287 singular points orthogonal to d are orthogonal to none of the seven normals. Each of the at most three remaining normals covers at most 64 of those, by the same two-normal count for its span with d. This is impossible. Hence we may suppose that no seven normals are collinear, as otherwise the desired full line already occurs.

There are at most seven distinct linear three-spaces containing seven or more of the ten normals. To see this take a projective plane U with maximal number m≥7 of normals. If m=7 another such plane contains at least four points on its intersection line with U. A seven-point set has at most two lines containing four of its points (two such lines already use all seven, and a third meets them in at most two points). For each such line, a second qualifying plane must contain one of the three outside points, so there are at most six others. If m=8 or 9 any other qualifying plane needs at least five or six points on its intersection line respectively; two such lines would exceed m, so there is at most one such line and at most 10−m other planes. For m=10 no second plane can contain seven of the points, given no seven collinear. If there is no seven-point plane at all, the bound is trivial.

For every previously fixed L there are at least seven hyperplanes with J(L) in their common intersection J. With no seven collinear this intersection has dimension at most three. If dim J=2, it is the anisotropic J(L), and L lies in its split four-dimensional perpendicular with just 16 singular projective lines. At most binom(10,7)·16=1,920 lines can arise this way. If dim J=3, the pairing of L with J has rank at most one and L must pass through a singular point of J-perp. The three-space J-perp has at most 15 singular points (it is not totally singular since the Witt index is two). With fifty lines through each such point and at most seven distinct three-spaces containing seven normals, these account for at most 7·15·50=5,250 lines. The sum 7,170 is less than 13,200. This contradiction proves the covering theorem.

Every line containing eight nonsingular normals is anisotropic. Its four square points can only be 125 directions and so cannot be unique hits at a singular point (the [local single-125 theorem](../2026-12-22-single125-quotient-exclusion/README.md)). Their disjoint pencil-private sets contain 4·336=1,344 singular points, as in the preceding proof. Two normals off the pencil cover at most 800 of them. Hence the five-family cover in rank 38 cannot have ten normals. The previous result excludes nine or fewer.