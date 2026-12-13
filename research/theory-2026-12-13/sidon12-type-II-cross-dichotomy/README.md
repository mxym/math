# Three cross histograms in Type II: a weight dichotomy and 128 sign choices

Assume a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, second-weight-bit polar rank ten on g⊥, q(a)=0 at the nonzero radical element, 36+40 split, projected 40-side rank two, λ=1/8, Z empty, L nonconstant. Use [the six Type II frames](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md), where a now denotes the separate four-bit frame parameter.

We prove a necessary condition applying uniformly to all three physical size profiles 16,8,8,8 and 12,12,8,8 and 4,12,12,12. In particular the 16,8,8,8 profile [already excluded separately](https://github.com/mxym/math/blob/3e83016e63ed0cbd729c3ad8c071afa93b72eeae/research/theory-2026-12-13/sidon12-type-II-no-sixteen/README.md) is not needed as a premise. The sign counts below are for one cross histogram, not counts of simultaneous cells or lifts. No new size profile is excluded here.

## 1. Ordinary transform and label differences

In X/W=K⊕B use the six-space K and the binary label plane B, ordered H,N,C,D as 0,1,2,3. For each label i let Yᵢ be its list in K of length nᵢ. Repeats count as different indices. Use unnormalized Walsh sums Fᵢ(t)=∑_{y in Yᵢ}χ_t(y), χ_t(y)=(−1)^t(y), and ordinary parities qᵢ=Fᵢ/4 modulo two. They are defined at **all** 64 frequencies, including qᵢ(0)=nᵢ/4 mod 2.

Indeed the [positive chart, §§1–2](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) gives zero sums, sizes divisible by four and the ordinary full character values 0,±8 off the principal character. Thus each Fᵢ is divisible by four, ∑ᵢ qᵢ=0 in the binary field, and for t≠0 the four Fᵢ(t) have at most 64 total squared magnitude. At t≠0 there are only four patterns: completely zero, a single magnitude eight, two fours, or four fours. In the last case their signs have negative product: a positive product would give a label character up to sign and a forbidden magnitude sixteen.

For d≠0 in B let j,k be the other two nonzero labels. Define P_d(u) on K by counting unordered pairs at projected difference (u,d), from the two label pairs (0,d) and (j,k). The parity of pairs is supported precisely on K by the cited positive chart, and each projected direction has only eight original lifts. Hence P_d(u) is 0,2,4,6 or 8, including at u=0. Put

    D_d(u)=P_d(u)−3,          E_d(t)=D̂_d(t)/16.
    16 E_d = F₀ F_d + Fⱼ Fₖ − 192 δ₀.                                  (1)

The factor 192 is 3·64. The convolution counts each pair just once because the two endpoint labels are distinct. At t≠0, four fours cancel in (1), and exactly two fours contribute ±16 only to their own label difference. For the principal term, direct size substitution gives:

| profile | (n₀n_d+nⱼnₖ)/16 | E_d(0) |
|---|---:|---:|
|16,8,8,8 or 4,12,12,12|12|0|
|12,12,8,8 pairing equal sizes|13|1|
|12,12,8,8 pairing unequal sizes|12|0|

Thus E_d has values 0,±1. Its binary support f_d and the binary sum of two different supports satisfy, **including the principal position**,

    f_d = q₀ q_d + qⱼ qₖ,
    f_i + f_j = (q₀+q_k)(q_i+q_j) = q₀+q_k      ({i,j,k}={1,2,3}).     (2)

Here f_d indicates precisely that the four q bits have weight two and the occupied labels differ by d. The three supports are disjoint. The signs on a support are additional data.

## 2. Weights

Write w_d=wt(f_d) and s=w₁+w₂+w₃. Because D_d is odd on all 64 points,

    256 w_d = 64 ∑_u D_d(u)² ≥ 64²,        w_d≥16.                       (3)

Equality holds precisely when all 64 counts P_d are 2 or 4. Let ρ=1 or 3 be the total number of unordered coincident index pairs inside the four projected lists as in the positive chart. Write δ=1 for profile 12,12,8,8 and 0 otherwise. The principal energy ∑ᵢ nᵢ²/16 is 28−2δ. Thus the total nonprincipal energy of the four ordinary lists in units of sixteen is

    ∑_{t≠0} ∑ᵢ Fᵢ(t)²/16 = 4(40+2ρ)−(28−2δ) = 132+8ρ+2δ.

There are s−δ nonprincipal positions of energy two; each other nonempty nonprincipal position has energy four. Hence the number of completely zero **nonprincipal** positions is

    63 − (s−δ) − [132+8ρ+2δ−2(s−δ)]/4 = 30−2ρ−s/2.                      (4)

In particular s≤60−4ρ≤56.

Now use Type II. In frame frequency coordinates (x,l,w), take **linear** coordinates y=x+la and b=(l,w); the ordinary origin stays fixed. Write Q(y)=y₁y₂+y₃y₄ and E=⟨1,4⟩ in low bit notation. By the frame formulas the two quadratic functions

    A=q_H+q_N,                R=q_H+q_D

have the forms

    A=Q(y)+affine,            R=y₂y₄+affine.                             (5)

To check this, the translated low argument in those formulas is y+a on both halves. The marked parity sums for H,N and H,D are respectively Q(y+a) and 1+1_E(y+a)+L. Replacing each marked parity by its ordinary one adds an affine function: the polar is unchanged, being the moment of the list (or note that the sign correction to F/4 is half a Walsh sum on an even number of negative indices). The polar of Q has rank four, that of y₂y₄ rank two, and their sum rank four, since a vector in the radical of Q+y₂y₄ first has second and fourth entries zero and then first and third zero. All polarizations vanish on the b directions.

By (2), the weights of A,R,A+R are the three sums of two distinct w_d. They lie between 32 and 40. A six-variable quadratic of polar rank r has weight 32 or 32±2^(5−r/2): its sign sum vanishes if it changes along the radical, and otherwise descends to a nonsingular r-space with absolute sign sum 2^(r/2), multiplied by the radical size. The nonsingular estimate follows by squaring and summing over each difference. Consequently R has weight 32 and each other pair-sum weight is 32 or 40. Since each w_d≥16, the only distributions, up to order, are

    (16,16,16),             (24,16,16).

Indeed the two summands of wt(R)=w₁+w₂ are both 16. If a 24 occurs it is w₃, for (H,D) and (N,C). It requires ρ=1 by (4).

## 3. A peak restriction in the 24 case

For each t the nonzero pairs (A,R)=(0,1),(1,1),(1,0) are respectively the supports of f₁,f₂,f₃ by (2). In this case A and A+R both have weight 40. In (5) the b dependence is affine; a nonzero b coefficient would produce weight 32 by cancellation. Thus A and A+R, and therefore also R, depend only on y.

The union of the supports has 56 points. Its complement is exactly the eight positions lying over two values of y, since each b fiber has size four. The two values of y form an affine line, so this complement is a translate of a three-dimensional subspace. Every **nonprincipal** ordinary peak (a cell coefficient of magnitude eight) must lie there: by energy all other cell coefficients vanish and all q bits are zero there. Not every position in the complement is asserted to be a peak.

In the profile 12,12,8,8 the principal position has one f_d=1 by the principal table. Since f_d depends only on y, the line of the two remaining y values does not contain zero. Hence the sum of any two points of the peak-containing coset lies outside it.

* In particular no eight-list can have affine dimension at most four in this case. All nonzero members of the annihilator of its affine direction would be peaks, including two independent ones and their sum.
* Specifically, when c=0 and N is an eight, its moment has rank two with image J=⟨16,32⟩. Its affine direction has dimension four even with repeats, by [the Type II eight dictionary, §1](https://github.com/mxym/math/blob/b1e95d1d2520b134d0185f9c2e0b1f69cc107c04/research/theory-2026-12-13/sidon12-type-II-eight-dictionary/README.md) and §5 of the frame proof: the augmented Gram bound gives at most four; a full three-flat would give rank zero, and a repeated three-space case has two doubles off a plane, giving six pairs at their common difference. The direction contains J since the even zero-sum list may be translated into it without changing the moment. Its three nonprincipal ordinary peaks all have l=w=0 and therefore three distinct y values. This contradicts the two-y restriction directly.
* For any two different ordinary peaks t,u of the **same twelve-list**, choose the two minority indices for each evaluation. They cannot be the same pair because t+u would then give magnitude twelve off the principal frequency. If the pairs shared one index then t+u would again be a peak, outside the allowed coset. Thus they are disjoint, giving a symmetric difference of four and |F(t+u)|=4. The ordinary parity q has q(0)=1, q(t)=q(u)=0, q(t+u)=1, so its polarization vanishes on (t,u). In particular the peak span is totally isotropic for this list's moment. This argument uses indices, allowing repeated points.

The last restrictions involving an origin-free coset use the double-twelve profile; the principal table is different for the other profiles.

## 4. All three weights sixteen

Now P_d(u) is 2 or 4 everywhere. For a fixed d the sign on the sixteen positions of E_d must give

    |∑_t E_d(t) χ_t(u)|=4            at every u,                         (6)

since D_d is that sum divided by four. We count exactly **128** possible assignments for (6) alone on each support. In particular this count does not impose a possible prescribed principal sign, or require the products in (1) to be realizable. These tests may reduce it further.

Let α,β be the b-linear parts of A,R in (5). Both A and A+R are balanced. Their four-variable parts have rank four and cannot be balanced, hence α and α+β are nonzero. If β is also nonzero, dependence would mean α=β in the binary field, contrary to α+β≠0. Thus there are just two cases.

### 4.1 Independent α and β

Each nonzero fiber of (A,R) is a graph over all 16 y. Write its sign as (−1)^e(y). For fixed fiber values (u,v), the two b coordinates α(b),β(b) equal u+Q(y)+a₁(y), v+y₂y₄+a₂(y), respectively, with a₁,a₂ affine. The character with exponent mα(b)+nβ(b) on this same graph therefore adds mQ(y)+ny₂y₄ up to affine terms to the **same** e(y). All m,n∈{0,1} must work. Therefore each of these four functions must have constant Walsh magnitude four. Such a function has degree at most two: the sign sum on each affine hyperplane of eight points is half the sum or difference of two Walsh values, and is 0,4 or −4, so the weight on each hyperplane is even. In particular all third differences in independent directions vanish because each such sum is over an affine hyperplane; dependent directions cancel in pairs. Equivalently, taking the three coordinate differences of the square-free polynomial for the function kills all terms missing any of those bits, so no monomial of degree at least three can occur. For a quadratic the Walsh condition is equivalent to nonsingular polar, by the radical argument in §2.

Write S for the alternating matrix of e and sᵢⱼ for its entries. Its Pfaffian is s₁₂s₃₄+s₁₃s₂₄+s₁₄s₂₃. Requiring this binary Pfaffian to equal one before and after the two polar additions gives

    s₁₂+s₃₄=1,          s₁₃=0,          s₁₄=s₂₃=1.

Indeed the polar of Q flips entries 12 and 34 and the other flips 24, so the combined change adds the individual changes. This leaves four matrices (s₁₂ and s₂₄ free), each with 32 possible affine terms, as claimed.

### 4.2 β zero

The function R is balanced on y, so its linear part is nonzero on E, the radical of y₂y₄. Let h be the unique nonzero element of E annihilated by this linear part. Use b coordinates α(b) and an independent bit. On a given nonzero fiber of (A,R), there are eight values of y: the equation on R selects them, α(b) is then prescribed by A, and the independent bit is free.

Pair the two signs over each such y. Taking their half-sum or half-difference gives two arrays of values 0,±1 on the five coordinates (y,α(b)), with disjoint supports partitioning the eight projected positions. By (6) both arrays have constant Walsh magnitude two. Each has exactly four entries by Parseval. The four signs have negative product at the zero character; multiplying them by any character still gives sum ±2 and therefore negative product. Thus the four positions sum to zero and form an affine plane. Conversely each four-point affine plane with sign product negative gives this constant magnitude. The two arrays must therefore partition the projected support into affine planes.

There are exactly two such planes. In fact projection to y preserves dimension on such a plane since α(b) is prescribed. Its y direction is isotropic for both the polar of Q (the equation giving α(b) is affine on the plane) and that of y₂y₄ (the level of R). The latter implies a nonzero direction in E because the quotient by E is a nonsingular two-space. Such a direction must be h by the linear part of R. The former now places the whole plane at one fixed value of B_Q(h,y), where B_Q denotes the polar of Q.

Conversely at either fixed value the equation R=constant is affine there: h⊥ for B_Q has dimension three and contains E, so the polar of y₂y₄ restricts to zero. This affine equation is nonconstant because the linear part of R on E is nonzero. Its solutions are a two-plane whose direction contains h and lies in h⊥, hence is also isotropic for B_Q. Thus the graph into (y,α(b)) is affine there. These two distinguished four-point planes partition all eight positions. Choose either as the half-sum support, with the other the half-difference support, and choose a negative-product signing on each. The original signs are recovered uniquely by adding and subtracting the arrays. This gives 2·8²=128 possibilities.

This proof supplies a precondition on the ordinary spectra without assigning any W lifts or enumerating a pair of twelve-lists.

Proof archive: `sidon12-size76-40-type-II-cross-dichotomy.zip`, SHA-256 `390ec1c42b19e32c575ed6700ca714e22dcc157a425d7792d9d2c53850236360`.
