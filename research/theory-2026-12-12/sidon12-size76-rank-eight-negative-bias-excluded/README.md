# Negative bias is impossible at polar rank eight in the width-45 binary Sidon problem

Author: Zhang, Yongxian.

**Theorem.** Let S be a 76-point Sidon set in binary twelve-space, with at most 45 points on any affine hyperplane, and nonzero point sum g. On the eleven-dimensional space H=g⊥ form q by taking half the evaluation weight modulo two. If q has polar rank eight, the mean of (−1)^q cannot be **−1/16**.

This excludes precisely the negative-bias branch at rank eight. It does not exclude positive bias or zero bias at rank eight, rank ten, or 76 points in general. Negative bias implies that q vanishes on its polar radical R, since a radical direction with value one would negate the total sign sum.

The proof needs no enumeration. We split S according to R. The [affine section argument](affine-section.md) proves a common Gram identity and excludes rank three of the part-sum map for even lists. We retain its equation numbers with prefix A. Sections 1–3 below rule out odd lists and the even rank-two case. Sections 4–6 rule out the last two ranks, using the same calibrated translation. Optional arithmetic checks:

    python3 -BS check.py
    python3 -BS arithmetic.py
    python3 -BS low-ranks.py

## 1. Common notation

Use the notation of the [affine section argument](affine-section.md): (y,u)∈X* × R is a frequency on H, Q(y)=q(y,u), B is its nonsingular eight-dimensional polar block and Ω={y:Q(y)=1} has 136 points. We have the projected lists C_i of lengths n_i and sums d_i on the parts with labels i∈R*. Their sum map is affine by the constant and linear moment argument in Section 2 of that file, regardless of parity. All n_i have the same parity: modulo two they are orthogonal to all monomials of degree ≤2 on three bits. Indeed these sums are respectively the even total size, the zero projected point sum and the zero block of the polar matrix on R. Those monomials span the seven-dimensional space orthogonal to constants.

Let Z_y be the zero set of W(y,·) in R for y∈Ω. Its size has the common parity of the n_i by inversion over R. We have

    Z = ∑_{y∈Ω}|Z_y| ≤ 224

by (A3). Its proof uses only the width, the Sidon condition and the assumed quadratic type, not the ranks of the list sums or their parity.

Put h(y,u)=⌊k(y,u)/4⌋ modulo two. On Ω this is exactly the indicator of Z_y. For any fixed direction a∈R, D_a h(y,u)=h(y,u)+h(y,u+a) is a quadratic function of all eleven coordinates. Indeed the count k changes by n′−2m′, where n′ counts the points with a·i=1 and m′ counts those among them on which (y,u) evaluates to one. This change is divisible by four since q is unchanged. Thus n′ is a multiple of four by taking (y,u)=0, m′ is even, and the derivative is n′/4 + binom(m′,2) modulo two. Consequently in the squarefree expansion of h, every monomial involving u has total degree at most three.

For any one affine map r:X*→R define I_r={y∈Ω: h(y,r(y))=0}. We repeatedly use this consequence of (A1):

> If an eight-variable Boolean function J has degree at most five, then the set with indicator 1_{I_r}+J has at least **ten** points.

Indeed the size, first moment and second moment of J vanish in the binary field by degree, since each weighted monomial has degree at most seven. Adding J therefore preserves the even size, zero sum and invertible second moment of I_r. The resulting set is a symmetric difference; J need not have any particular value on the image of r.

## 2. Odd lists: selecting the single point of a cubic

For this section suppose the n_i are odd. We first translate S into a convenient position without changing the hypotheses. Extend q to the full frequency space as binom(k,2) modulo two, and fix a frequency u₀ with u₀·g=1. Translation by a vector x changes this extension on the odd coset by the linear function v↦v·x, and does not change it on H, as seen by replacing k by 76−k. The difference q(u₀+v)+q(v) is affine-linear on H. Thus one translation makes q(u₀+v)=q(v) on H. This only permutes the list sizes. For every nonzero a∈R the original points in the section a·i=1 now sum to **zero in twelve-space**: their sum annihilates H by the polar radical condition, and also u₀ by the calibrated polarization at (u₀,a). In fact the polarization of binom(k,2) equals the sum of products of evaluations plus the product of the two weight parities, the latter zero here.

The coefficient of the three-variable cubic in u is one: it is constant by Section 1 and is one on Ω by the parity of the zero counts. The coefficients of the three quadratic monomials in u are affine in y. Thus there is a **single affine map** r such that

    h(y,u) = 1_{u=r(y)} + L(y)·u + c(y)                    over F₂,      (1)

where L has three quadratic components. Indeed the coefficient of u_j u_k in the point indicator is 1+r_l for the remaining coordinate l. This determines the three components of r; the remaining linear coefficients in u have degree at most two in y.

Write P=#{y∈Ω:L(y)≠0}. At L=0 each fiber has weight one or seven, at L≠0 weight three or five. At the smaller of these weights in each case 1_{I_r} agrees with 1_{L≠0} on Ω. Therefore

    P≤44,       | I_r △ {y∈Ω:L(y)≠0} | ≤ (224−136−2P)/2.                 (2)

### 2.1. No nonzero scalar component is identically zero

Fix a≠0 and write p=a·L. The mean sign of D_a h on H is half the mean sign of p on X*: in (1) the two point indicators in the derivative are disjoint and comprise two of eight labels. Suppose p is the zero function. We show that mean 1/2 is impossible.

Write N for the size of the section a·i=1 in S. It is one of 32,36,40,44 by the width and q(a)=0. In affine coordinates on its eleven-space its unnormalized Walsh sum V is divisible by four (the true point sum is zero), and has magnitude at most twelve off the principal frequency. Indeed the difference of the two ambient Walsh sums at a pair of lifts is twice V up to sign; off the origin both lifts are nonprincipal. The quadratic sign γ=(−1)^(V/4) on that eleven-space of frequencies restricts on the hyperplane annihilating g to (−1)^(D_a h) on H/⟨a⟩ by the same difference calculation. Write J for its normalized inverse, so J(0)+J(g)=1/2.

For polar rank s the values of J are zero or ±2^(−s/2) by the quadratic character sum formula, and ∑J=ε=(−1)^(N/4). The restriction has rank two by its bias, so s is two or four. If s=4 then J(0)=1/4; for s=2 we have J(0)≥0.

Here is the fourth-moment check, included to specify the origin term. Let η be the indicator of the pair sums of this true section, distinct by Sidon. From the possible nonprincipal levels of V,

    V⁴=(112−48γ)V²−1152(1−γ)+2048 C_N δ₀,
    C_N=(N⁴−(112−48ε)N²+1152(1−ε))/2048.

The fourth moment is 3N²−2N by paired repetitions, and the inverse of V² is Nδ₀+2η. Thus

    (N−24)J(0)+2∑ηJ = (112N−1152+C_N−3N²+2N)/48.

The right sides are −2,−9/2,−4,−11/2 in the indicated order of N. The left is at least ε−2 if s=2, and at least (N−24)/4+ε−4 if s=4, by the total negative mass of J. Both are strictly too large. This proves the assertion about p.

### 2.2. Three flat indicators and their intersection

For quadratic p put β(p)=mean (−1)^p. The number w(p) of ones of p on Ω satisfies

    w(p)=68−64(β(p)−β(p+Q)).

Unless p is 0 or 1+Q as a **function**, we have w(p)≥28. Indeed p=1 or p=Q has 136 ones there. Otherwise both terms of the bias difference have magnitude at most 1/2 and the polar ranks sum to at least eight. The greatest possible difference is 1/2+1/8. In particular vanishing on Ω requires p=0 or 1+Q.

Among the seven nonzero a, at most one can give a·L=1+Q by Section 2.1 and linearity in a. There must be one, since

    ∑_{a≠0} w(a·L)=4P≤176<7·28.

Let a₀ be that unique label. The other six occur in three cosets of ⟨a₀⟩. Choose one scalar component from each coset, with weights w₁,w₂,w₃ on Ω, which do not depend on the choices. We have

    84 ≤ w₁+w₂+w₃ = 2P ≤ 88.

In particular each weight is at most 32. Inside each coset the two biases sum to (68−w_i)/64≥9/16, because the two functions differ by 1+Q. Thus one has bias **+1/2**: both magnitudes are at most 1/2, and without a positive 1/2 each value is at most 1/4. Choose that function in each coset, calling them p₁,p₂,p₃. Each is an indicator of an affine codimension-two flat: its polar rank is two and nonzero bias makes it constant on cosets of the radical, with exactly one of four cosets negative in sign.

The three coset labels sum to zero in R/⟨a₀⟩. Thus p₁+p₂+p₃ is either the zero function or 1+Q. The latter is impossible since the sum of three rank-two polar forms has rank at most six whereas Q has rank eight. Hence the **whole functions**, not just their quadratic parts, satisfy p₃=p₁+p₂ on X*. Consequently the two 64-point supports of p₁,p₂ have symmetric difference of size 64 and intersection of size 32. This nonempty intersection is an affine flat of dimension five, so its indicator p₁p₂ has degree at most three (three independent affine equations), not merely the generic bound four.

On Ω, the union of those two supports is exactly L≠0. Its indicator on Ω extended by zero elsewhere is

    Q (p₁+p₂+p₁p₂),

of degree at most five. By (2) and P≥42, it differs from I_r at no more than two points, contradicting the minimum ten in Section 1. This excludes odd lists.

## 3. Even lists: reducing the part-sum rank two to a scalar error

By Section 2 the lists are even. The rank-three case is already excluded in [affine-section.md](affine-section.md). Suppose the list-sum map has rank two. As in the proof of (A3), for y∈Ω the binary sum of the zero labels Z_y is ℓ(y), an affine map of rank two. If its image misses zero then each fiber has at least two zeros, exceeding 224. Thus, in a suitable basis of R, we can write

    ℓ(y)=(a,b,0),       y=(a,b,t)

in affine coordinates with six remaining bits t. Denote by Y_z the six-space at z=(a,b), and let o_z=|Y_z∩Ω|. We write 0 for the zero pair as well.

### 3.1. Fiber costs

As the weight on Ω is even, the coefficient of u₁u₂u₃ in h vanishes identically. The three quadratic coefficients in u are ℓ_j on Ω: the coefficient of u_k u_l is the sum of h on the slice u_j=0, which equals its sum on u_j=1 by even parity. Thus with the notation G and A of (A4), for y∈Ω we have the function equality over the binary field

    h(y,u) = 1_{u=0}+1_{u=ℓ(y)} + G(y)·u + c(y).

Only G being quadratic will matter. Translating u by an affine r(y) replaces G by G+ℓ×r, up to a change of c. We may also add any constant vector times 1+Q to G since it vanishes on Ω.

On Y₀ the fiber weight is four when G≠0, otherwise zero or eight. On the three other slices put

    p_z(y)=a G₁(y)+b G₂(y).

If p_z=1 the weight is four, since the two toggled points have opposite values in the affine part. If p_z=0 the weight is two or six. At weight two the indicator 1_{I_r} is one exactly when G+ℓ×r≠0: the two points of Z_y have difference ℓ, and one is r precisely when (A4) holds with that r. At weight six this rule reverses.

Put m₀=#{y∈Ω∩Y₀:G(y)≠0}, m_z=#{y∈Ω∩Y_z:p_z=1} for z≠0, and M=∑_{z≠0}m_z. Define the excess over two zeros on every active fiber by

    Δ=Z−2(136−o₀) ≤ 2o₀−48.
    4m₀+2M ≤ Δ.                                                 (3)

Every additional weight-six fiber costs four, and each weight-eight fiber costs eight.

### 3.2. Quadratic costs on the four parallel six-spaces

The common rank h′ of Q restricted to their directions is four or six. If four, the restriction to exactly one slice is constant along its two-dimensional polar radical, by nonsingularity on the eight-space: shifts give all four linear functions on the radical. The other three are balanced. Since ∑o_z=136, the counts are 40,32,32,32. At rank six they are a permutation of 28,36,36,36 by the sign formula.

For a quadratic function p on one such slice whose homogeneous quadratic part is neither zero nor that of Q, its number of ones on the slice inside Ω is

    o_z/2 − 16(β(p)−β(p+Q)),

with biases now over the slice. The following lower bounds follow:
 
| h′ | o_z | lower bound |
|---:|---:|---:|
| 6 | 28 | 2 |
| 6 | 36 | 6 |
| 4 | 32 | 4 |
| 4 | 40 | 4 |

At h′=6 the ranks sum to at least six, so the bias difference is at most 3/4. At h′=4 the upper bound one suffices for o_z=40. For o_z=32 a difference greater than 3/4 would require two rank-two quadratics of nonzero bias. Their polar radicals then intersect precisely in the polar radical of Q: the intersection has dimension at least two and is contained in that two-space. Both functions are constant along it, contradicting balance of a rank-four Q there. In fact if both ranks are two in this balanced row at least one of the biases vanishes, improving the lower bound to eight. For a nonzero **affine** function on any slice the number of ones inside Ω is at least twelve: a nonzero constant is immediate, and a nonconstant affine function has bias zero, giving the bound o_z/2−16·2^(−h′/2).

We claim the homogeneous quadratic parts in t of G₁,G₂ lie in the span of the quadratic part of Q in t. Otherwise at least two of the three combinations p_z are outside that span. Their quadratic parts are independent of the slice chosen for evaluation, so one of them also gives the indicated lower bound on m₀ on the zero slice. Use

    m₀+M/2 ≤ (o₀−24)/2.

At o₀=28 this gives the impossible 2+(6+6)/2≤2. At 36 it gives 6+(2+6)/2≤6. At 32 it gives 4+(4+4)/2≤4. At 40 the lower bound 4+(4+4)/2 would require equality. The combination used on Y₀ would have to attain four there, hence its two ranks must both be two. On its own balanced active slice the same two ranks then give at least eight, not four. This proves the claim.

Subtract multiples of 1+Q from the first two components to make them affine in t on each slice. Both vanish identically on Y₀, since any nonzero affine restriction would cost at least twelve whereas m₀≤8. Thus both are sums of a and b times affine functions. Every nonzero p_z on its active slice costs at least twelve, so by (3) there is at most one such slice.

### 3.3. A single affine map and a single small correction set

First suppose all three p_z vanish on their respective slices. Write

    G₁=bU,       G₂=aV,

where U,V are affine in (a,b,t). Indeed G₁ vanishes on b=0 and G₂ on a=0 by the slice equations. Since U=V at z=(1,1), their t-linear coefficients agree. Choose an affine scalar R with these t-linear coefficients and constants on the three nonzero slices prescribed by U on (0,1), V on (1,0), and their common value on (1,1). This is possible because the three nonzero pairs are affinely independent. With r=(0,0,R) the first two components of G+ℓ×r vanish identically. Call the remaining component F.

If instead exactly one p_z is nonzero, name that slice (1,1) by a change of basis on the image of ℓ. Here G is transformed as a covector in the three labels, and p_z is its evaluation at ℓ, so both the costs and the fiber identity are unchanged. Equivalently one can make this change before the preceding calculations. Now M≥12 forces m₀≤(o₀−24)/2−6≤2. The table shows that G₃ too has quadratic part in t in the span of that of Q: in fact o₀≥36 for this branch and both corresponding lower bounds exceed two. Subtract a multiple of 1+Q to make it affine in t. It too must vanish on the zero slice, whence m₀=0. Write

    G₁=bU,       G₂=aV,       G₃=aR₂+bR₁

with all four functions affine. The same assumptions on b=0 and a=0 used above hold because the only exceptional slice is (1,1). Use the single affine map r=(R₁,R₂,U). Now G+ℓ×r has just the possible second component F=a(V+U).

In either case use the selected r and the degree-at-most-four function

    J=Q(F+1_{ℓ=0}).

For the **same** r, compare I_r to J. On active slices where p_z=0, the only errors are weight-six fibers. On Y₀ the error count is bounded by m₀ plus the number of weight-eight fibers. This leaves just the M exceptional locations where p_z=1. We may replace J by J+Q(aG₁+bG₂), still of degree at most five, flipping exactly these M positions without changing r. Choose the better of these two functions, J′. Its disagreement set with I_r satisfies

    |I_r △ supp(J′)| ≤ m₀ + M/2 + (Δ−4m₀−2M)/4
                      = Δ/4 ≤ 8.

By Section 1 **that very set** must contain at least ten points. This contradiction rules out rank two.


## 4. Derivative restrictions used for the two remaining ranks

Keep the even-list hypothesis and use the translation of Section 2, so that for every nonzero direction a∈R the section a·i=1 has true point sum zero. The complementary section has true sum g. This translation merely permutes the part labels and adds the same vector to all X-coordinates, which preserves the rank of the affine list-sum map because the lists are even. Define G from this **translated** set.

For every a≠0, the following are impossible on H:

* D_a h identically zero;
* D_a h equal to 1+Q as a function;
* mean sign of D_a h equal to +1/2.

The last exclusion is exactly the fourth-moment argument of Section 2.1, which uses no list parity. To see the first two, write V and U for the Walsh sums of the two sections, taken after translating them into ker(a) and projecting along g. The sign (−1)^(V/4) is that of D_a h, and the product of the two signs is −(−1)^Q: the sum of the signed transforms is W, whose quotient by four has parity 19−k/2. Both projected transforms are divisible by four since the projected sums are zero and the two lengths are multiples of four. So either forbidden identity would make a projected section sign identically positive.

Here we include the argument ruling this out, as in [Section 3 of the projected rank proof](https://github.com/mxym/math/blob/3dda7ecbdc9639507fc3509affe1b80912d5db46/research/theory-2026-12-12/sidon12-size76-rank-ten-hyperplane-incidence/rank-preliminaries.md). That part is independent of the ambient polar rank. Use N for the offending section size, V for its projected transform and h₀ for its projection multiplicity function on ten-space. Then N=32 or 40 and off the origin V takes only 0,±8, since each nonprincipal transform is half a sum or difference of nonprincipal ambient values and so is bounded by 14 in magnitude. Cubing and inverting gives

    h₀*h₀*h₀=64h₀+(N³−64N)/1024.

The final constant is 30 or 60. Repeated original entries contribute (3N−2)h₀(x) to the ordered triples at x, so no multiplicity can reach two. The counts of unordered distinct triples are respectively 5−5h₀(x) or 10−9h₀(x).

In the true eleven-dimensional section, use the other half of the frequencies, those taking value one on g. The values V′ there are the transform of h₀ with signs, on parametrizing this half by a fixed such frequency plus the ten projected coordinates. They have magnitude at most 14 by the same two-lift argument. Their second moment is N and their fourth moment is

    2(3N²−2N)−64N−(N⁴−64N²)/1024,

namely 3008 or 4480, using the full Sidon fourth moment and subtracting the one for V. For the true evaluation weight k′ on this section, the quadratic binom(k′,2) modulo two vanishes on the half annihilating g since V is divisible by eight. Thus on the other half it is affine, by factoring out one linear coordinate.

If the true point sum is zero, then V′ is divisible by four, and γ=(−1)^(V′/4) is an affine sign. Constant signs give fourth moments 64N or 160N−2304, both impossible. Otherwise the levels imply

    V′⁴=(112−48γ)V′²−1152(1−γ),

so the mean of γV′² is −12 or −24. But up to sign this is a nonprincipal-shift autocorrelation of the signed projection, of magnitude at most four: at most two unordered pairs have any given nonzero projected sum by the two possible lifts of an actual sum.

If the true sum is g, k′ is odd on this half. Its residue modulo four is determined by binom(k′,2) modulo two, so multiplying V′ by an affine sign makes it everywhere 2 modulo eight. Call this spectrum T. Its inverse is a translation and possible sign reversal of the signed projection. If z∈{−1,0,1} is the signed value at zero, and τ the signed unordered distinct triple count at zero after the same translation, then

    E T=z,           E T³=(3N−2)z+6τ.

Its possible levels −14,−6,2,10 satisfy

    T⁴+8T³−136T²−608T+1680=0.

Thus τ=−7−3z or −15−7z, respectively, whose magnitudes exceed 5−5|z| or 10−9|z| for every z. This completes the three exclusions.

For use in both remaining cases we need the fiber identity on **all** y, not just on Ω. The quadratic-in-u coefficients of h are affine in y by Section 1, and agree with the corresponding components of ℓ on Ω by Section 3.1. Since |Ω|=136>128, this affine agreement is global. Removing the two point indicators leaves a function affine in u. Hence

    h(y,u)=1_{u=0}+1_{u=ℓ(y)}+G(y)·u+c(y)                       (4)

on the entire space, with G quadratic. Unlike the auxiliary choices in Section 3 we do **not** modify G by multiples of 1+Q here.

## 5. List-sum rank one: two parallel seven-spaces

The image of ℓ must contain zero since otherwise Z≥272. Write ℓ(y)=z e₁, where z is a nonconstant affine bit. Let Y₀,Y₁ be its two level sets, with o_i=|Ω∩Y_i|. The restrictions of Q to these parallel seven-spaces have the same polar form, of rank six by nonsingularity on eight-space. Exactly one is balanced: shifting between the spaces changes the linear coefficient along the one-dimensional radical, since its polar annihilator is the common direction space. Thus {o₀,o₁}={64,72}.

Put

    m₀=#{y∈Ω∩Y₀:G(y)≠0},        m₁=#{y∈Ω∩Y₁:G₁(y)=1}.

On Y₀ a nonzero G costs four zeros; every active fiber on Y₁ costs at least two, or four when G₁=1. Consequently

    m₀+m₁/2 ≤ (224−2o₁)/4 = o₀/2−12 ≤ 24.                     (5)

For a quadratic p on a seven-space whose polar form is neither zero nor the restricted polar form of Q, the number of ones inside Ω is

    o_i/2 − 32(β(p)−β(p+Q)) ≥ 12.                                (6)

The two ranks are positive even numbers with sum at least six. On the 72-point side the bias difference is at most 3/4, with equality only for ranks {2,4}. On the 64-point side, simultaneous nonzero biases with ranks {2,4} are impossible. In fact the two radicals would intersect in the radical of Q by dimension, and both functions would be constant along it, contradicting balance. All other possibilities give bias difference at most 5/8, with equality only for ranks {2,6}. For a nonzero affine function, the lower bound is 28, by zero bias in the nonconstant case and the rank-six bound on its partner.

Let d be the dimension of the span of the three restricted polar forms of G, **modulo** the restricted polar form of Q. All are forms on the common seven-dimensional direction space. In the kernel K of this map from the three-bit directions, every a gives

    a·G|_{Y₀} = ε_a(1+Q)|_{Y₀}.

Indeed subtracting the appropriate multiple of 1+Q leaves an affine function, impossible if nonzero by (5) and the bound 28. The coefficients ε_a are linear in a. For a outside ⟨e₁⟩, (4) shows that D_a h is balanced in u for every y∈Y₁: the two indicators together with their a-translates toggle four distinct points. On Y₀ this derivative equals a·G. Thus a∈K with ε_a=0 must lie in ⟨e₁⟩, since otherwise the full mean sign is +1/2, forbidden by Section 4. In particular d≥1.

Choose a complement of K in the space of directions. For its 2ᵈ−1 nonzero elements (6) gives at least twelve ones each on Ω∩Y₀. Each y contributes at most 2^(d−1) to this count by linearity. Thus

    m₀ ≥ 12,18,21    for d=1,2,3, respectively.

If e₁∈K, the affine restriction of G₁+ε_{e₁}(1+Q) to Y₁ cannot vanish identically: otherwise G₁ would be identically zero or 1+Q on the full space, whereas (4) gives D_{e₁}h=G₁, forbidden in both cases. Hence m₁≥28, contradicting (5). This also rules out d=1: in that case dim K=2, so the kernel of ε in K contains e₁.

Now d≥2 and e₁∉K, so m₀≥18 and m₁≥12. Equality in (5) requires o₀=72, m₀=18, m₁=12 and d=2. Take the complement of K above to contain e₁. The three nonzero elements must all have exactly twelve ones on Ω∩Y₀. In particular **the same function G₁** has weight twelve inside Ω on both Y₀ and Y₁. But the polar forms of G₁ and G₁+Q on their common direction space are independent of the affine offset. By (6) the unordered pair of their ranks would have to be both {2,4} and {2,6}. This excludes rank one.

## 6. List-sum rank zero: an impossible even cover

Again ℓ must attain zero, hence now ℓ=0. Each nonzero a gives D_a h=p_a=a·G by (4). On Ω nonzero G costs four zeros. Thus for w_a the weight of p_a on Ω we have

    ∑_{a≠0} w_a = 4·#{y∈Ω:G(y)≠0} ≤ 224.

By Section 4 no p_a equals zero or 1+Q, and none has bias +1/2. Section 2.2 gives w_a≥28. Call a label low if w_a<36. Every low label makes

    F_a=p_a+1+Q

an indicator of a codimension-two affine flat: the bias sum of p_a and F_a is (68−w_a)/64>1/2, forcing F_a to have bias +1/2 by the same argument as in Section 2.2. A constant positive sign for either function was excluded in Section 4.

Three low labels cannot sum to zero: their flat indicators would sum to 1+Q, of polar rank eight rather than at most six. Thus the low labels are sum-free, of size at most four (a translate by any one of them is disjoint). There are at least four since 3·28+4·36>224. Hence there are exactly four, whose sum is zero: for any low label a the translate of the low set by a is its complement, so its three nonzero differences from a are the same three high labels. These four differences including zero form a subgroup: adding two differences gives the sum of two lows, which is a high label or zero. The lows are its other coset, with sum zero.

Every high label has weight at most 224−4·28−2·36=40. For any two distinct low labels a,b the difference F_a+F_b=p_{a+b} corresponds to such a high label. Its polar rank is at most four and must be four: at rank at most two its bias is nonpositive by Section 4 and the quadratic sign formula, while its partner p_{a+b}+Q has rank at least six, giving weight at least 68−64/8=60.

It follows that every two low flats intersect in exactly sixteen points. Indeed the two defining linear normals for each flat span the image of its rank-two polar form. If the two normal spaces did not span dimension four their sum form could not have rank four. Four independent affine equations in eight dimensions give the stated intersection size.

But the **four indicator functions** sum to zero, because both the four labels and the four copies of 1+Q sum to zero. Thus at every point the multiplicity v of coverage by the flats is 0,2 or 4, forcing binom(v,2)≥v/2. Summing over the full eight-space gives

    6·16 ≥ (4·64)/2,

which is false. This rules out the last list-sum rank and finishes the negative-bias exclusion.

[Reproduction archive](sidon12-size76-rank-eight-negative-bias-excluded-20261212.zip), SHA-256 `0614434c2ed5228a1b3a9e5d6cc31390c03cfdd51b381ab5b83edc5e6864c616`.
