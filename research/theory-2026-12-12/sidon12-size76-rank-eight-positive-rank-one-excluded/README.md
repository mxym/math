# Positive polar rank eight and even parts: rank one of the fiber-sum map is impossible

Author: Zhang, Yongxian.

**Theorem.** Let P be a Sidon set of 76 elements of F₂¹², with every affine hyperplane containing at most 45 elements, and total sum g≠0. On H=g⊥ put k(v)=#{s∈P:v·s=1}, W=76−2k, and q=k/2 modulo two. Suppose q has polar rank eight and mean sign +1/16. Assume the eight parts of P indexed by evaluations on the radical R of q all have even sizes.

Write H=X⊕R, q(y,u)=Q(y), Ω={y:Q(y)=1}. Then the affine extension of

    ℓ(y)=∑_{u∈R: W(y,u)=0} u     (y∈Ω)

cannot have rank one. Combined with the earlier [rank-three and missing-zero exclusion](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md) and [rank-zero exclusion](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md), this leaves only rank two **under the stated hypotheses**. No conclusion on arbitrary odd parts, rank ten of q, wider sections, or the general bound 76 is claimed.

## Reproduction

Use Python 3.10+ and GNU C++17, keeping assertions on.

    sha256sum -c SHA256SUMS
    python3 -BS check.py
    mkdir replay && cd replay
    python3 -BS ../solo.py > solo.log
    for p in zero reduce finish; do
      g++ -O3 -march=native -std=c++17 ../$p.cpp -o $p || exit 1
      ./$p > $p.log || exit 1
    done
    cmp canonical.txt ../canonical.txt
    for p in solo zero reduce finish; do cmp $p.log ../$p.log || exit 1; done

The first two searches handle a vanishing trace on one slice; the last two handle both traces nonzero. The separate short Python check verifies small algebraic facts, the six normal triples and the physical moment equations for every retained row. It does not replace the searches.

## 1. Coordinates, budgets and the physical inverse

The nonzero sign bias implies q vanishes on R. On the eight-space X its nonsingular polar form is B. The 120-element set Ω has character sum

    F(x)=∑_{y∈Ω}χₓ(y)=128[x=0]−8(−1)^Q(x),      χₓ(y)=(−1)^B(x,y).

Hats below use this unnormalized B transform on all 256 points. For a point of P write its projection to H* as (Bx,i), with i∈R*. In these coordinates write Cᵢ for the list of x in part i, nᵢ for its length, dᵢ* for its binary sum and Vᵢ(y) for its χᵧ sum. Thus

    8Vᵢ(y)=∑_u (−1)^(i·u) W(y,u),    Vᵢ(y)≡nᵢ−2B(y,dᵢ*) mod 4.

The dᵢ* form an affine function of i: their components are orthogonal to the constant and linear functions of i by the total projected sum and the vanishing cross block of the polar matrix. The affine functions on three bits are self-dual.

Apply the simultaneous translation of [the derivative lemma, §1](https://github.com/mxym/math/blob/7aae22b26ec13745da3603406c295d2aeafb5b6f/research/theory-2026-12-12/sidon12-size76-rank-eight-zero-bias-excluded/README.md). Only its single-direction assertion is used: q vanishes on R and each nonzero direction of R now cuts a zero-sum one-side and a g-sum complement. In particular for h=⌊k/4⌋ modulo two, no derivative in such a direction is 0, 1+Q, or has sign bias +1/2.

By [the input note](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/necessary-zero.md), ℓ extends affinely and has zero in its image. Assume its rank is one and take coordinates

    ℓ(y)=z(y)e₁,       z(y)=B(a,y)+c,    a≠0.

The coefficient of the three-bit product in h is zero, and its quadratic coefficients in u are the complementary components of ℓ. These are identities on all X, by their affineness and the affine span of Ω. Thus

    h(y,u)=1_{u=0}+1_{u=z(y)e₁}+G(y)·u+C(y),

with G quadratic componentwise. On Ω, h indicates W=0. In particular p=G₁ is D_{e₁}h. A quadratic vanishing on Ω equals 0 or 1+Q as a function: the two exponents obtained by adding 1+Q have biases summing to 15/16, impossible for two nonconstant quadratics whose ranks sum to at least eight. Thus p has nonzero trace on Ω, of weight at least 24 by [the scalar weight argument, §1](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md).

Let Yᵢ={z=i}, Ωᵢ=Ω∩Yᵢ, oᵢ=|Ωᵢ|, wᵢ=|p∩Ωᵢ| (identifying functions with supports). By F(a), o₀=56 for Q(a)=c and 64 otherwise. Write S(y) for half the number of zeros of W(y,·) on Ω, zero elsewhere. With f₀=1_{G≠0} on Ω₀, m₀=|f₀|,

    S=2f₀+4b₀ on Ω₀,       S=1+p+2b₁ on Ω₁,

where b₀ is allowed only off f₀ and b₁ only off p. These denote binary indicators; we use |bᵢ| for their sizes. Indeed on the active slice the two toggles are in opposite linear levels when p=1, and in the same level otherwise.

Write m(x) for the number of unordered pairs of distinct original points with projected sum (Bx,0). Sidon gives m(x)≤2 and e=m(0)≤1. Put d(x)=2−m(x) for Q(x)=0, x≠0, zero elsewhere, and D=∑d. Let j count the nonprincipal radical magnitudes twelve; for x≠0 with Q(x)=0 write jₓ for their number on (x,R). The energy computation of [the constant-sum proof, §3](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md) before specialization gives

    ∑m=330+8j,    ∑S=120−2D−14e−8j,
    m₀+w₁/2+2|b₀|+|b₁|+D+7e+4j=o₀/2.                             (1)

Also D≡e modulo two. In fact the sum of Q over all within-list pair differences equals ∑ᵢQ(dᵢ*)+∑ᵢnᵢ∑_{x∈Cᵢ}Q(x) modulo two by polarization. The first sum vanishes by degree and the second by even lengths. This is the negative-site mass of m modulo two; its total mass is even.

The following simultaneous conditions will be used in **the same linear coordinates**:

    16m(x)=24−8S(x)−Ŝ(x)+2d̂(x)−2e                       (x∈Ω),
    8jₓ=32−Ŝ(x)−2d̂(x)+16d(x)+2e                     (x≠0,Q(x)=0). (2)

Indeed A=(χₓ(y)) on Ω×Ω has row sums eight and A²=128I−8A by F. A character of a Q=0 point is an eigenvector of eigenvalue eight there. Averaging W² over R gives 76+2m̂, equal to 64−16S on Ω and 16+16jₓ at the other nonprincipal fibers. Thus A(m|Ω)=12−e−8S+d̂ on Ω. Applying (A+8I)/128 gives the first formula. Transforming it at nonzero x with Q(x)=0 gives the contribution −12+e−Ŝ(x)+16d(x)−d̂(x) from Ω to m̂(x), again by F. The other contribution is 14+e−d̂(x), proving the second formula.

## 2. Slice weights

Each Yᵢ has the same polar restriction of Q of rank six. The slice of size 64 inside Ω is balanced (Q changes along the radical), the one of size 56 has sign bias 1/8. For a quadratic P on the seven-space its trace on Ωᵢ has weight

    oᵢ/2−32(β(P)+β(P+1+Q)),

where β is the sign mean on that slice. All weights are multiples of four. Any nonzero trace has weight at least 12 on the balanced slice and eight on the other. Indeed for positive polar ranks with sum at least six, the sum of biases is at most 5/8 except possibly for ranks {2,4}. In that case if both biases are nonzero, the two radicals intersect exactly in the radical of Q by dimension, both exponents descend, and the biases multiply to β(1+Q) by the complementary quotient dimensions. This is impossible in the balanced case and gives opposite signs in the other case. For an affine exponent, or an affine one after adding 1+Q, a nonconstant affine function has weight at least 28 or 24 respectively on the two slices, by the rank-six bound on the other term. Constants are immediate. This also proves the only lifts of a zero trace are 0 and 1+Q.

On Ω₀ consider the linear map b↦b·G|Ω₀ for b∈R, of rank h₀. Each kernel element satisfies b·G=ε_b(1+Q) on Y₀, linearly in b. For b outside ⟨e₁⟩ the derivative D_b h is balanced in u on Y₁ since four distinct labels are toggled. Hence ε_b=0 is impossible in the kernel for such b, by the derivative bias prohibition. Thus h₀≥1, and h₀≥2 if w₀≠0. For o₀=64 we obtain

    m₀≥12,18,21 for h₀=1,2,3

by adding the weights on the 2^h₀−1 nonzero traces in the image (each supported position counted 2^(h₀−1) times).

## 3. The smaller inactive slice, and a zero active trace

First let o₀=56 and w₁>0. Then w₁≥12, and

    H=2∑_{Ω₁}S−∑S=8+2w₁+4|b₁|+2D+14e+8j.

If c=1 then a∈Ω₁ and Ŝ(a)=H. The first formula of (2), with S(a)≥1, is impossible. If c=0 then Q(a)=0 and Ŝ(a)=−H. The second formula gives 8jₐ≥40+2w₁+16e+8j. Hence w₁=12, j=e=0 and jₐ=8. At zero, h(0,u) is linear and W(0,u)=±4 off zero, so the list sizes are 6 and 10 (the principal value replaces −4 by 76). At a all eight magnitudes are 12, so Vᵢ(a) are multiples of six bounded by 10. They are all congruent modulo four: for y∈Ω,

    (Vᵢ(y)−V₀(y))/2 ≡ i·ℓ(y) mod 2

by inverting W/8, so B(y,dᵢ*+d₀*)=i·ℓ(y). Thus dᵢ*+d₀* is a multiple of a. All Vᵢ(a) therefore vanish or all have magnitude six, incompatible with ∑Vᵢ(a)²=144.

For **either** o₀ with w₁=0, subtract a multiple of 1+Q from p to make it vanish on Y₁. Then p=(1+z)A on Ω with A=B(b,y)+η affine, b independent of a (a constant trace on Ω₀ is impossible by (1) or w₀+w₁>0). Take baseline S*=z+2p on Ω, zero elsewhere. There are at most four correction units

    r=(120−∑S*)/2=o₀/2−w₀≤4

by the affine bounds. The following interval test is used here and later. Corrections to S* on Ω have size twice a nonnegative integer δ(x). At nonzero Q=0 points use d(x) as correction, and put u=δ+d. Then ∑u+7e+4j=r. In (2) the terms depending on all corrections except the local ∓16u(x) have absolute change at most 2r. At each point take the least allowed correction placing the local value within 2r of one of the permitted right-hand values, namely 0,16,32 or 0,8,…,64. Discard the row if the sum of these minima exceeds r. Here δ is bounded by 2−S* and d by two.

The script solo.py uses standard Q=∑x₂ᵢx₂ᵢ₊₁; the digits of integer masks are numbered from zero. The choices (Q(a),c,Q(b),η,B(a,b)) suffice by Witt extension of the isometry on the span of the two independent vectors. Exactly three choices pass intervals, of residual budgets 2,0,2 after the forced corrections. Hence e=j=0 in each. Testing all remaining multisets with D even in (2) gives respectively 13,770, 1 and 13,400 checks, none successful.

## 4. Zero trace on the larger inactive slice

Now o₀=64, w₀=0 and p=zA on Ω with A=B(b,y)+η affine as in §3, b independent of a. On Ω₁ we have w₁∈{24,28,32}, by the character sums of an affine function on the Q=1 part of the unbalanced slice. In particular w₁=28 exactly for B(a,b)=1. Let Dᵢ be the deficit on Yᵢ and Sᵢ the restriction of S to Ωᵢ, extended by zero.

### 4.1. c=0 and Q(a)=1

At a∈Ω₀ the first equation of (2) reads

    16m(a)=16+2w₁+4|b₁|+4D₀+12e+8j−8S(a).

Thus necessarily w₁=24, S(a)=4, |b₁|=D₀=e=j=0. Now S₁=1_{Ω₁}(1+A) with ordinary addition. For y∈Ω₀, Ŝ₁(y) is a multiple of eight: the transform of 1_{Ω₁} at both y and y+b is 8 modulo 16 by F (B(a,b)=0), and the coefficients in this linear combination are 3/2 and ±1/2.

Put x=y+a, so Q(x)=0 and z(x)=0. For x≠0 the difference of (2) at x and y gives

    jₓ=2m(y)+1+S(y)+Ŝ₁(y)/4,

an odd number. Here h(x,·) is affine, so the Walsh values on that fiber are a signed character times 4, multiplied by −3 at the jₓ exceptional positions (on Q=0 the same bit h corresponds to 4 and −12, or to −4 and 12). Hence Vᵢ(x)≡2jₓ modulo four for all i. But nᵢ∈{6,10} as before, so B(x,dᵢ*)=0 for every such x. These x span Y₀: they are the Q=0 graph over the six-dimensional quotient by ⟨a⟩ and are cut out there by a nonaffine quadratic graph function, since Q(a)=1. Removing zero does not change their span. Thus Vᵢ(a)≡2 modulo four, contradicting S(a)=4, which makes all Vᵢ(a) zero.

### 4.2. c=1 and Q(a)=0

Now a is on the nonzero Q=0 side with z(a)=1. The second formula of (2) gives

    8(j+jₐ)+4|b₁|+4(D₁−d(a))+12e=40−2w₁+12d(a).                (3)

Thus d(a)≥1. To control d(a)=1, write S=S*+2T with S*=1_{Ω₁}(1+A) and T=f₀+2b₀+b₁. On Ω,

    (T−d)^ = 12−e−4S*−Ŝ*/2  mod 8.                            (4)

Here the hat on a parenthesis means its full character transform. The right side is constant plus four times an affine bit on Ω. Indeed, writing σ=(−1)^(Q(b)+η), τ=(−1)^B(a,b), one has

    Ŝ*/2 ≡ 3(1+χₐ)−σχ_b(1+τχₐ) mod 8

there by F. Substitution of χₐ=2z−1, χ_b=1−2B(b,x) shows the mixed term cancels that of 4S*.

Put U(x)=(1,x)(1,x)ᵀ in column notation, J=diag(0,B⁻¹). It follows that

    ∑(T(x)−d(x)) U(x) ∈ {0,J}         over F₂.                    (5)

In detail, N=T−d has even total by (1), D≡e and divisibility of w₁ by four. By (4), L(y)=∑ₓN(x)[B(x,y)=1] is constant modulo two on Ω, hence even everywhere by linearity modulo two and affine span. So ∑N(x)x=0. Then L/2 modulo two is quadratic with polar matrix B(∑N(x)xxᵀ)B, by the XOR addition rule for bits. It agrees with an affine bit on Ω by (4). The only quadratics vanishing on Ω are 0 and 1+Q, proving (5).

Contract (5) with the affine coordinate z: the XOR of the b₁ support and the odd deficits in Y₁ is 0 or a. If d(a)=1, (3) forces w₁=24 and |b₁|+D₁−1=1. The one additional site is neither 0 nor a, impossible. Hence d(a)=2, and e=0 by (1) since m₀≥12.

We will also use the following observation. Whenever b₁=0, w₁≠28 and d is even at all sites in Y₁, adding the first equation of (2) at x,x+a∈Ω₁ gives

    16(m(x)+m(x+a))=48−2Ŝ₁(x)−16S₁(x)+4(d|Y₁)^(x).

Here S₁(x+a)=S₁(x) by B(a,b)=0, and Ŝ₁(x) is a multiple of eight as before. It follows that D₁≡0 modulo four. In particular h₀≥2 is impossible: m₀≥18 would force equality in (1) with w₁=24, D₁=2 solely at a, and b₁=0.

Thus h₀=1. Then f₀ agrees on Ω₀ with a single quadratic scalar, so ∑f₀ U=0 over F₂ by degree (including the factors Q and 1+z, the degree is at most seven). The odd columns left in (5) come from b₁ and d and number at most six by (1) after the two units at a. They cannot realize J of rank eight, nor can a nonempty set of at most six distinct augmented columns have Gram zero. Indeed n such columns span dimension at least 1+ceil(log₂ n) and Gram zero forces this dimension to be at most n/2. Hence b₁=0 and d is even everywhere.

To exclude w₁=28, take a second scalar in the trace kernel on Ω₀ independent of e₁, calling its component G₂. It equals ε(1+Q) on Y₀. Thus G₂+ε(1+Q)=zL for an affine L, and a single affine shift u↦u+r(y) with r₃=L makes G₂ vanish on Ω: this adds (ze₁)×r to G. In these shifted coordinates let E(y)=h(y,r(y)) on Ω, zero elsewhere, with h here in the original coordinates. By [the affine selector identity, §1](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md), ∑EU=J. On Ω₁ with A=0 the shifted h has weight two since b₁=0. Its value at the selected origin is 1+G₃′ (prime denotes the shifted coefficient): when G₃′=0 precisely the two toggled labels remain, and when it is one the toggles delete two of four. Therefore

    B(a,b)=∑ E z(1+A)=∑ Q z(1+A)(1+G₃′)=0  over F₂

by degree. This use of the Gram and the scalar trace is on the very same y coordinates. Now D₁ is a positive multiple of four. Formula (3) forces

    w₁=24,    D₁=4,    j+jₐ=1,    m₀+2|b₀|+D₀+4j=16.

### 4.3. The six normal triples

Use the standard paired-bit Q of §3. Write the two double deficits on Y₁ as a and c′. Thus Q(a)=Q(c′)=B(a,c′)=B(a,b)=0 and η=1+Q(b) since w₁=24. Normalize a=1 and b=4 or 12 according as Q(b) is zero or one. If c′ lies in their span it is b or b+a, possible only for b=4; otherwise B(b,c′) determines the remaining isometry type. In every case the correspondence on the span is a linear isometry (the whole dependence data, Q values and pairwise polar products agree), so extends by Witt's lemma for nonsingular quadratic spaces. The six ordered pairs (b,c′) used with a=1 are

    (4,4), (4,5), (4,8), (4,16), (12,4), (12,16).

They are six types of **normal triples**, not six representatives of inactive supports. For each of the six we check **all** possible weight-12 and weight-16 traces f₀. Indeed Ω₀ is the graph (1+Q₆(v),1,v), where Q₆ is the sum of three adjacent pair-products. Restriction of a quadratic to this graph lies in the span of 1, the six bits, their fifteen pairwise products, and the six bits times Q₆. All 2²⁸ combinations are covered by Gray order in zero.cpp. Besides zero, the weights through 16 are 12 and 16, with 2,016 and 26,796 supports. For each support try the empty set of extra sites (including m₀=12,j=1), and, when m₀=12, all pairs of distinct sites in Y₀ off the support (j=0). Each is either an extra double deficit or a b₀ site according to Q. This gives

    28,812 + 2,016·binom(116,2)=13,475,532

tests of (2) per normal triple, with no survivor.

## 5. Both traces nonzero: the common chart

The only remaining case has o₀=64 and w₀,w₁>0. By §2, h₀≥2 and m₀≥18. Pick a second inactive scalar p′ independent of p there, taking the lighter of p′ and p′+p. On Ω₀ put E=supp p′∖supp p. Then

    |p′|+|p′+p|=w₀+2|E|,     m₀≥w₀+|E|≥12+w₀/2.

Since w₀+w₁≥24, (1) gives

    w₀+w₁≤40,    |p′|≤32−(w₀+w₁)/2≤20,
    0≤r:=32−w₀−|E|−w₁/2≤8.

Both wᵢ are at most 28 by (1) and m₀≥max(18,w₀). All weights are multiples of four, so |E| and r are even. We retain only a lower bound on f₀, allowing any further additions compatible with (2).

Take affine chart coordinates (v,t,z) of lengths (6,1,1), in increasing bit positions, such that

    Qc(v,t,z)=Q₆(v)+(1+z)t.

For existence, take the radical direction a of the slices as the t direction. On Y₁ the quadratic descends to the nonsingular plus quotient of dimension six; use hyperbolic coordinates and an affine origin making it Q₆. Moving to Y₀ adds t plus an affine function of v. A shear of t by that affine function on both slices does not change Q on Y₁. This constructs the chart. True linear coordinates of a chart point i are **x=i+o**, where the origin o runs over all 136 chart points with Qc(o)=0. The true Q(x) is Qc(x+o), with B still the paired-bit exchange form. In particular, origins are not silently fixed to zero.

The two restrictions of the **same** quadratic p can be written

    Ω₀:    L(v)(1+Q₆(v))+R(v)+A₀(v),
    Ω₁:    (L(v)+λ)t+R(v)+A₁(v),

where L is linear, R a sum of the fifteen distinct pair monomials, Aᵢ affine and λ a bit. Indeed the coefficient of t on Y₀ may have a constant term; absorb its product with 1+Q₆ into R and A₀, since Q₆=1 on Ω₁. The affine functions may be enumerated independently, but neither L nor R may be chosen independently on the two slices.

### 5.1. Coverage of the common quadratic

For T symplectic on the six-space and arbitrary h, the map

    v ↦ Tv+h on Y₀,       v ↦ Tv+h′ on Y₁,
    t ↦ t+λ_T(v)+Q₆(h),     λ_T(v)=Q₆(Tv)+Q₆(v)+B(Tv,h)

is an affine chart isometry when Q₆(Tv+h′)=Q₆(v). Such h′ exists: the polar forms agree, so one translation cancels the linear part; the remaining constant must be zero by the equal nonzero biases. The two offsets in v depend affinely on z. Normalize nonzero L to the first bit using symplectic transitivity. For fixed normalized L use only T preserving L. Modulo affine terms the new common quadratic is

    R∘T + Lλ_T + L(h)Q₆.

Indeed this is the expansion on Ω₀; on Ω₁ the last summand is constant and the coefficient of t can be rephased. In reduce.cpp, orbs uses the shifts h from coordinate axes (T=I) and transvections T(v)=v+B(v,u)u with L(u)=0 and h=0. For the shifts the contribution is L·B(v,h)+L(h)Q₆, and for transvections λ_T=(1+Q₆(u))B(v,u). These are invertible operations on the coefficient set. The traversal visits all 32,768 masks for each L, giving 14 and 12 representatives. No assertion that the generators exhaust the isometry group is needed.

All affine phases and both λ values are tried, and every origin o is available for each accepted trace pair. Under any preceding affine chart isometry the origin changes with the chart; on true coordinates its linear part transports both positions and physical labels (the latter via B). The second trace is enumerated anew by the full 28-generator graph span from §4.3. The supports of weight 20 number 1,090,656, in addition to the earlier weights. Only the distinct masks E matter. Requiring |E|≤28−w₀ is safe since w₁≥8.

### 5.2. Recovering the residual Gram in true coordinates

Use the baseline S* equal to 1+p on Ω₁ and twice the indicator of supp p∪E on Ω₀, zero elsewhere. Apply the interval test of §3 also before inserting E, at residual budget r₀=r+|E|. In that first test only, the total inactive correction is at least 18−w₀, so use the larger of this and the sum of the individual inactive minima. Use ordinary minima after inserting E. For both tests

    S=S*+2δ,       u=δ+d,     0≤u≤2−S* off zero,      u(0)=0,
    ∑u=r−7e−4j.

Let N=δ−d and L_N(x)=∑ᵧN(y)[B(x,y)=1]. From (2), on Ω,

    N̂ ≡ 12−4S*−Ŝ*/2−e mod 8,
    L_N ≡ R*(x)−(D+3e+2j) mod 4,
    R*(x)=(r−12+Ŝ*(x)/2+4S*(x))/2.                             (6)

This uses ∑N=r−7e−4j−2D, and all displayed halves must be integral. Put ε=((D+3e)/2+j) modulo two, so the offset in (6) equals 2εQ on Ω modulo four. To recover a baseline matrix K, first solve for R* modulo two as a linear function v·x on Ω. Then subtract the integer ∑vᵢxᵢ and halve; solve modulo two for a quadratic with **zero constant** on Ω. Each solution is unique if it exists by the vanishing lemma of §1, and nonexistence is impossible for a true solution. Indeed modulo four each bit B(x,y) has the integer expansion

    ∑ᵢ xᵢ(By)ᵢ − 2∑_{i<k} xᵢxₖ(By)ᵢ(By)ₖ.

Thus v gives the first moments of By, and the off-diagonal coefficients of the second solve give its second moments up to the correction εB. All unknown linear carry terms in the second solve are allowed. Apply the paired-bit swap to return from By to y, and augment with top left zero and top row the first moments; the diagonal of the lower block is the same first moment vector. Finally translate columns by o to chart coordinates via augmented congruence, calling the result K. The actual upper left entry is e by parity of ∑u, so in chart coordinates

    ∑_y u(y) U(y+o)= K + εJ + eU(o).                            (7)

J is fixed under the translation and the basis swap. The implementation recovers K before inserting E, using r₀, and XORs in the columns U(i) of the inserted chart points i∈E. This follows also by counting E as extra positive δ corrections in (6). The origin in the Gram computation and in every entry of (2) is the same.

### 5.3. Rank and isometry checks

If t single sites have u=1, the matrix on the right of (7) has rank k≤t≤r−7e. If it is nonzero with first row zero, the matrix of augmented columns has rows in the even-weight subspace of length t, where the dot product has rank t−2, so k+2≤t. We use these necessary bounds (or weaker ones) before the second interval test, allowing both ε where relevant. For r=0 we require K=0.

The retained configurations need only specify (Q,z,S*,r,K) on the chosen origin chart. The split of the inactive union between p and E plays no further role: **all** remaining site corrections permitted by the displayed caps are tried. In true coordinates reduce.cpp seeks an invertible linear map P between configurations, preserving Q, z and S* on all 256 points, hence preserving B and the physical character matrix. The hash and the point colors using Ŝ* only suggest matches. No match is accepted without a full basis extension, testing all points. The routine checkmap further checks bijectivity, linearity and the stated data directly. It also pushes K by the same affine chart change i↦P(i+o_old)+o_new and tests its exact equality with K_new. Thus it preserves (2), (7), the correction caps and all pair sites (Bx,0) under the induced isomorphism. A timeout in the partial basis search only retains another row.

The first search has 3,524 pairs before the joint weight bound w₀+w₁≤40. The counts below are after inserting E at specific origins; k in reduce.log is the minimum accepted rank from its preliminary tests.

| r | After rank | After second interval | Retained for final test |
|---:|---:|---:|---:|
|0|136,960|0|0|
|2|740,080|0|0|
|4|921,000|114,432|11|
|6|97,088|40,424|25|
|8|15,232|12,736|16|

There are 167,540 explicitly checked transports and 52 retained rows; minimality of this count is not needed. Each canonical.txt row is the inactive union mask, both active p masks by t, origin o, r and K. The masks index the six-bit word v and are hexadecimal; o and r are decimal. The hexadecimal K uses bit 0 for the upper left entry, 1–8 for first moments, then all off-diagonal pairs of the eight bits in lexicographic order.

## 6. Completing the corrections without a symmetry assumption

The program finish.cpp now works in true coordinates, but its augmented columns are (1,x+o) for the same chart origin as in canonical.txt. For e,ε∈{0,1}, try every t≡e modulo two from e through r−7e. Let the right side of (7) be K′. The single columns form a matrix C with CCᵀ=K′. Their span contains im K′, and its dimension is at most floor((t+k)/2) by the rank inequality for a product. We use the rank bounds of §5.3.

* For k=t the span equals im K′. Removing the first of t independent columns decreases the rank by one. The routine full recursively tries all eligible augmented columns in the current image in increasing physical order with this required rank drop. This includes t=0.
* Otherwise t is even: the only possible e=1 has t=1 and top left entry one. Enumerate all extensions of im K′ to dimension floor((t+k)/2). The standard nonpivot vectors for the image give a complement, in which every extension is listed by reduced row echelon form. If even the maximum number of augmented vectors in that dimension is too small, there is no solution. The extended spaces have at most 64 vectors starting in one (k≤t−2 here: the first coordinate vector is characteristic for this Gram and has norm zero; either the form is alternating or this vector splits off a nonsingular two-plane together with a partner, leaving an alternating orthogonal complement). Alternatively the code asserts the size bound at each visited space. Restrict to the sites with capacity. Enumerate subsets of size t with Gram K′ by splitting increasing lists at t/2 and matching full XOR keys, insisting that all first-half indices are below all second-half indices. The hash is only an accelerator. Repetitions in different extensions are harmless.

For every single-site solution try j≥0, leaving n=(r−7e−4j−t)/2≥0 double sites, and each count c of those on Q=0. Check D and ε from those counts. If n>0 the XOR z′ of the physical double sites is prescribed: modulo 16 their nonlocal contribution to the first expression of (2) is

    4(2c−n)−8B(x,z′).

The local term is a multiple of sixteen. Eight independent x∈Ω determine z′, checked against all Ω. Then try increasing eligible double sites outside the single support, forcing the last one by this XOR and checking c. In all cases apply both exact formulas (2) to the completed correction.

The 52 retained rows gave 2,363,152 single-support occurrences, 1,194,853 budget and parity assignments, 14,224 passes of the double-site XOR screen among assignments needing doubles, and **1,291,115 completed tests with no survivor**. These are search counts, not counts of Sidon realizations. This finishes precisely the rank-one exclusion.


The complete rank-one search was independently replayed from the pinned archive. See [independent replay](INDEPENDENT-REPLAY.txt) and the [reproduction archive](sidon12-size76-rank-eight-positive-rank-one-excluded-20261212.zip), SHA-256 `651e69ec6bb077f132af5cd6e6882ed93f0fe7e3e7be4ebbbfb8b25e5ff71abf`.
