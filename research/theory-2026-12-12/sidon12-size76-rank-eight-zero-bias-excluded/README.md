# Polar rank eight with nonzero radical restriction is impossible at width 45

Author: Zhang, Yongxian.

**Theorem.** Let S be a Sidon set of 76 points in V=F₂¹², where Sidon means that all unordered pairs of distinct points have different sums. Suppose every affine hyperplane contains at most 45 of its points, and g=∑S≠0. For v∈H=g⊥ write

    k(v)=#{x∈S:v·x=1},       W(v)=76−2k(v),       q(v)=k(v)/2 modulo two.

If q has polar rank eight then it vanishes on its polar radical.

This excludes the zero-bias branch at rank eight: a quadratic with nonzero restriction to its radical is balanced, and one vanishing there descends to a nonsingular quadratic of nonzero bias. Together with the [negative-bias exclusion](https://github.com/mxym/math/blob/0f2da7b2439375f265096ec67e543705d74f0a18/research/theory-2026-12-12/sidon12-size76-rank-eight-negative-bias-excluded/README.md), rank eight would therefore require mean (−1)^q equal to +1/16. Neither positive bias nor rank ten is excluded here. The unrestricted upper bound remains 76.

The argument uses no enumeration. Section 2 gives a common third-moment identity in nine dimensions; the two ways of applying it are in Sections 4 and 5.

## 1. Directions preserving q and the zero budget

Suppose for a contradiction that q is nonzero on the three-dimensional polar radical R. Put U=ker(q|R), of dimension two. Choose coordinates

    H=Y ⊕ U,       Y=H/U ≅ F₂⁸ × F₂,       s=(y,z)∈Y,      u=(u₁,u₂)∈U,
    q(s,u)=q₀(s)=Q(y)+z,       ζ=(0,1)∈Y.

Here Q is nonsingular with polar matrix B; put J=B⁻¹. We use columns for vectors and linear forms, paired by transpose. Thus

    Ω={s:q₀(s)=1}={(y,1+Q(y)): y∈F₂⁸}.

No two elements of Ω differ by ζ, since q₀(s+ζ)=q₀(s)+1.

Away from the principal frequency, |W|≤14. On H the possible nonprincipal magnitudes are 0,8 when q=1 and 4,12 when q=0. Let Z be the total number of zeros on H. We first show

    Z ≤ 200.                                                      (1)

On H* let m count the projections of unordered sums of distinct points in S. Each projected sum has only two possible lifts, so m≤2. Write σ=(−1)^q and Λ for 16 times its normalized inverse Walsh transform. This is supported on the 256 labels restricting to q|R on R and takes values ±1 there. Indeed, translating by each radical direction gives the support condition, and the transform of a nonsingular eight-variable quadratic sign has magnitude 16 before normalization. The latter follows by squaring and grouping by differences. Since ∑Λ=16, precisely 136 labels are positive.

Let M denote the mass of m on this support. The normalized inverse of W² on H is 76δ₀+2m. Inverting its restriction to R at the nonzero label q|R gives

    16M = 76² + ∑_{a∈U∖{0}} W(a)² − ∑_{a∈R∖U} W(a)²
        ≥ 76² + 3·16 − 4·64 = 16·348.

Now average (1−σ)(64−W²) over H: it is 128 precisely on the Z zero frequencies, zero elsewhere. Using Λ(0)=0 and the inverse of W² gives

    Z = 2∑mΛ − 192 − 32m(0)
      ≤ 2(4·136−M) − 192 ≤ 200,

as asserted.

Define h(v)=⌊k(v)/4⌋ modulo two. On Ω×U this is the indicator of W=0. For each nonzero a∈U the difference D_a h is quadratic. Indeed the section a·x=1 has length N divisible by four since q(a)=0; the change k(v+a)−k(v) is N−2b, where b counts the ones of v on that section. This is a multiple of four, so b is even and

    D_a h=N/4+binom(b,2) modulo two.

Consequently h has the form

    h(s,u)=λ(s)u₁u₂+G₁(s)u₁+G₂(s)u₂+c(s),                       (2)

with λ affine-linear and both G_j quadratic, since any squarefree monomial containing u has degree at most three.

We use three derivative exclusions:

    D_a h ≠ 0,       D_a h ≠ 1+q,        mean (−1)^(D_a h) ≠ +1/2    (a≠0 in U).  (3)

The first two inequalities concern whole functions. Here and below we make the single translation used in [Sections 2, 2.1 and 4 of the negative-bias proof](https://github.com/mxym/math/blob/0f2da7b2439375f265096ec67e543705d74f0a18/research/theory-2026-12-12/sidon12-size76-rank-eight-negative-bias-excluded/README.md). We detail the common hypotheses to avoid assuming the branch being excluded. Extend q to the whole frequency space by binom(k,2) modulo two. For a fixed v₀ outside H the function q(v₀+v)+q(v) is affine on H; translating S by t adds (v₀+v)·t on that odd coset and changes nothing on H. Thus one translation makes this difference zero for every v∈H. For every a∈U the section a·x=1 now has true point sum zero by polarization against H and v₀. Its complement has sum g. Translation preserves width, g, Z, and the polar form on H. On H it replaces h by h(v)+(1+q(v))(v·t), since the changed weights become 76−k(v). We take h, λ and G in (2) for this translated set.

The proof of (3) in the cited sections uses only these two sums, the lengths N∈{32,36,40,44}, and the nonprincipal bound 14: the sign (−1)^(D_a h) is the projected section sign, the product of the two projected signs is −σ, neither projected sign can be identically positive by the signed and unsigned section moments, and bias +1/2 for the true-zero-sum side is excluded by its fourth moment. These arguments concern a single direction a with q(a)=0 in the radical, not the other directions, the ambient bias or the part sizes. In particular they apply to U here.

## 2. The common third-moment identity

Choose **any affine map** r:Y→U. Write

    E={s∈Ω:h(s,r(s))=1}.

Over F₂ the moments of E of orders zero through two vanish, and for affine forms L_i(s)=a_iᵀy+b_i z+c_i,

    ∑_{s∈E} L₁(s)L₂(s)L₃(s)
      = b₁ a₂ᵀJ a₃ + b₂ a₃ᵀJ a₁ + b₃ a₁ᵀJ a₂.               (4)

In particular the right side is a trilinear form on the linear parts in Y*. We give a proof with the matrix normalization explicit.

Take any affine section z=A(y) and restrict W to (y,A(y),r(y,A(y))). This is a Walsh transform of a signed integral list on eight coordinates, because each original entry now contributes one signed character. Its square has even normalized inverse everywhere: in the convolution the off-diagonal terms pair, while the sum of the squares at zero is even by the even number of entries.

Write q_A(y)=Q(y)+A(y), I={y:q_A(y)=1,W≠0} and L={y:|W|=4} on this section. With ρ=1 if the section passes through the principal frequency and 0 otherwise,

    W²=144·1_{q_A=0} −128·1_L +64·1_I +5632ρ δ₀.

Let Λ_A(x)=(1/16)∑_y(−1)^(q_A(y)+xᵀy). Completing the square makes it a sign whose exponent has polar matrix J. Inversion on 256 labels, with hats denoting unnormalized transforms of indicators, gives an even integer

    72δ₀(x)+22ρ+(9/2)Λ_A(x)−(1/2)L̂(x)+(1/4)Î(x).

Hence Î is even and L̂≡Λ_A+Î/2 modulo four. Evaluate the second difference at x,x′, subtracting the values at x and x′ from the value at x+x′ and adding the value at zero. An indicator transform gives four times the number on which both evaluations are one. The sign Λ_A gives 2xᵀJx′ modulo four. Thus

    ∑_{y∈I} yyᵀ = J.

Even size follows from Î(0), and zero sum from the diagonal. The whole q_A=1 set has zero moments through order two, by summing polynomials of degree at most four on eight bits. Its complement to I within that locus, exactly the y-coordinates of E on the section, therefore also has even size, zero sum and second moment J.

Adding the identities for A=0 and A=1 gives zero through order two in y for E. On the slice z=1 the first two lower moments vanish and the second moment in y is J, giving the moments with one z factor. Finally subtract the y-second moments on z=A(y) and z=0: this gives ∑_E A(y)yyᵀ=0 for every affine A. These are exactly the pure y cubic moments. Using z²=z proves (4), including the lower-degree assertions.

### 2.1. The two contractions

For one affine form L with linear part (a,b), (4) says that the support E_L={s∈E:L(s)=1} has even size, zero sum and second moment

    T_L=∑_{s∈E_L} ssᵀ = [ bJ   Ja  ]                            (5)
                         [ aᵀJ   0  ].

* For b=1 this has rank eight: the upper block is invertible and the matrix is alternating of odd size. Thus |E_L|≥10 by the rank bound |E_L|−2 for an even list with zero sum (its rows lie in the even-weight subspace whose dot product has a radical of dimension one).
* For b=0, a≠0 it has rank two, with image spanned by (Ja,0) and ζ. Hence **|E_L|≥6**. Indeed four distinct points with zero sum form an affine plane x+⟨v,w⟩, whose second moment is vwᵀ+wvᵀ with image ⟨v,w⟩. If that image contains ζ then the plane contains x and x+ζ, impossible on Ω as noted in Section 1. Smaller even sizes cannot give rank two.

For two affine forms L,M, (4) gives the vector in **Y** (identifying (Y*)* with Y)

    C(L,M) = ∑_{s∈E} L(s)M(s)s
           = (b_L J a_M + b_M J a_L, a_LᵀJ a_M).             (6)

We also have ∑_E LM=0. These are the same contractions for every r; both bounds in a comparison will always use the same E.

## 3. Quadratic weight estimates

For a quadratic p on an affine space of dimension d, write β(p)=mean (−1)^p. With q′ the quadratic restricted to that space and o the number of ones of q′ there, the weight w of p among these o points is

    w = o/2 − 2^(d−2)(β(p)+β(p+1+q′)).                         (7)

This follows by expanding the two indicators. Unless p=0 or p=1+q′ as a whole function, neither bias on the right is +1. If a bias is +1/2 its function is an indicator of a codimension-two affine flat: a rank-two quadratic of nonzero bias is constant on radical cosets and this sign selects one of the four cosets as negative.

We use the following bounds outside those two exceptional functions. The last column applies when **neither** bias in (7) is +1/2.

| d | polar rank of q′ | o | w at least | w at least without +1/2 |
|---:|---:|---:|---:|---:|
| 9 | 8 | 256 | 56 | 80 |
| 8 | 8 | 120 | 24 | 36 |
| 8 | 8 | 136 | 28 | 36 |
| 8 | 6 | 128 | 24 | 32 |

Here are the details. For polar rank i the bias is zero or ±2^(−i/2), by squaring and grouping by differences. The two ranks i,j in (7) sum to at least the specified rank of q′. If their sum equals that rank and both biases are nonzero, their product must be β(1+q′): their polar radicals then intersect exactly in the radical of q′ by dimension. Hence the joint quotient maps onto the product of the two individual quotients, on which each function separately descends, giving independent values. This rules out two positive biases in the equality-of-ranks case in every row except the third. Thus the maximal bias sums in order are bounded by 9/16, 9/16, 5/8, 5/8; without +1/2 they are bounded by 3/8, 3/8, 1/2, 1/2. Substitution gives the table. The short script checks these inequalities with exact fractions.

## 4. All fibers even

In (2) the parity of the four values over each s∈Ω is λ(s). The constant λ=1 is impossible by (1) since |Ω|=256. First suppose λ=0 identically. Put p_a=a·G for a∈U, so D_a h=p_a. For every a≠0, (3) excludes the two exceptional functions as well as β(p_a)=+1/2.

At a point of Ω where G≠0 the fiber has weight two, and where G=0 its weight is zero or four. Writing w_a for the weight of p_a on Ω,

    Z=∑_{a≠0} w_a + 4B₀,

where B₀ counts weight-four fibers, because each nonzero G has two nonzero evaluations. Call a label low if w_a<80. There are at least two low labels since 56+2·80>200. For each low label the function

    F_a=p_a+1+q₀

is the indicator of a codimension-two affine flat by the first row of the table and (3). All three cannot be low: their indicators would sum to 1+q₀ of polar rank eight, though each has rank two. Thus two are low, denoted a and b; the third has weight at least 80. Consequently w_a+w_b≤120 and B₀≤2. Take w_a<64 by interchanging the two if needed.

The normal planes N_a,N_b in Y* of the two flats are disjoint except for zero. Indeed p_{a+b}=F_a+F_b has polar rank at most four. If this rank were at most two then β(p_{a+b})≤0 by (3), and the other rank in (7) is at least six, so w_{a+b}≥128−128/8=112. But w_{a+b}≤200−2·56=88. Hence it has rank four. The polar image of each indicator is its normal plane, since it is a product of two independent affine-linear factors. This proves the disjointness.

The first flat has a normal with nonzero z coefficient: otherwise translating by ζ preserves it while interchanging q₀=0,1, which would give w_a=64. Consider the span of C(L,M) in (6) when L vanishes on the first flat and M on the second. The linear parts of these forms range over N_a,N_b. This span has dimension **at least two**, already after projection to the first eight coordinates:

* If all normals of the second flat have zero z coefficient, choose L with b_L=1 and vary M, obtaining J a_M on a plane.
* Otherwise each normal plane has one nonzero normal of z coefficient zero. With the other argument chosen to have z coefficient one, (6) gives the J-images of these two distinct nonzero normals in the first eight coordinates, hence independent vectors.

For the **same contraction** take r=0 in E. Outside the two flats both p_a,p_b vanish on Ω, so G=0 there. The only elements of E outside their union are among the B₀≤2 weight-four fibers. The product LM is zero on the union, and ∑_E LM=0 by Section 2. Therefore C(L,M) is the sum of an even subset of a fixed set of at most two points, so its span in Y has dimension **at most one**. The contradiction excludes λ=0.

## 5. Mixed fiber parity

Suppose now λ is nonconstant. Write Y_i={s:λ(s)=i}, Ω_i=Y_i∩Ω and o_i=|Ω_i|. The Y_i are parallel eight-spaces. If λ changes along ζ, both restrictions of q₀ are nonsingular, and {o₀,o₁}={120,136}. Otherwise q₀ restricts with rank six and is balanced on both: the y directions form a hyperplane in a symplectic eight-space and ζ is still available to switch values. Thus o₀=o₁=128 in this case.

For a≠0 put p_a=a·G on Y₀. Each D_a h on Y₁ is balanced in u by the quadratic term u₁u₂, while on Y₀ it equals p_a. Hence p_a is not identically zero on Y₀, since otherwise the full mean sign of D_a h would be +1/2. At most one nonzero a can give the exceptional function p_a=1+q₀ on Y₀, by linearity.

Let m count the points of Ω₀ with G≠0, let B₀ count weight-four fibers on Ω₀, and let E₁ count weight-three fibers on Ω₁. Every fiber on Ω₁ has weight one or three. Thus

    Z=o₁+2m+4B₀+2E₁,        m+2B₀+E₁ ≤ o₀/2−28.                (8)

### 5.1. No exceptional function

If none is exceptional, the three weights w_a of p_a on Ω₀ sum to 2m. By Section 3 this requires

| o₀ | m at least | m at most by (8) |
|---:|---:|---:|
| 120 | 36 | 32 |
| 136 | 42 | 40 |
| 128 | 36 | 36 |

Only o₀=128 is possible, and then all three weights equal 24 and B₀=E₁=0. Each of the three functions, or its partner differing by 1+q₀, is an affine codimension-two flat indicator on Y₀. Call the chosen indicators F₁,F₂,F₃, with the first two corresponding to the coordinate directions.

Their sum is either zero or 1+q₀ on Y₀. The second alternative would have rank six, forcing the three normal planes to span six dimensions. Thus all three functions would be constant along the common two-dimensional radical of q₀ on Y₀: the joint annihilator of the normals has dimension two and lies in the radical, so equals it. This is impossible since q₀ is balanced there and in particular changes along ζ. Hence F₁+F₂+F₃=0 as whole functions. The first two 64-point flats have symmetric difference of size 64, so their intersection has size 32. Their product therefore has degree at most three, being the indicator of an affine five-flat in Y₀.

Identify both parallel spaces by affine coordinates (λ,t) with t on eight bits. If F_j=G_j+ε_j(1+q₀) at λ=0, the same expression at λ=1 has the form F_j(t)+A_j(t) with A_j affine, because the full expression has degree at most two. Thus on Ω₁ the product G₁G₂ agrees with a polynomial of degree at most three in t: the top product F₁F₂ has just been treated, and each other term contains an affine factor.

At every point of Ω₁ there is a single one in the fiber of h since E₁=0. Comparing c in (2) with the expansion of a single point indicator shows c=G₁G₂ there. Take r=0. The indicator of E on Y₁ is therefore a polynomial of degree at most five on eight bits, obtained by multiplying that degree-three polynomial by q₀. Its second moment vanishes since the tested polynomials have degrees at most seven. But (5) for L=λ gives rank two, a contradiction.

### 5.2. One exceptional function

Change the u basis so G₁=1+q₀ on Y₀; under a basis change the quadratic term has the same leading coefficient and any additional linear terms from it vanish on Y₀. The quadratic G₁+1+q₀ vanishes on the entire hyperplane λ=0, so equals λA with A affine, by writing it in (λ,t) coordinates. Choose the **one affine map** r(s)=(0,A(s)). Translating the u coordinate by this map changes the first linear coefficient in (2) to G₁+λA=1+q₀. On Ω it is thus zero, and the other coefficient remains G₂. In particular on Ω₁ the translated fiber is

    u₁u₂+G₂u₂+h(s,r(s)).

It has weight one if its constant is zero, three if it is one. Hence the same set E of Section 2 has exactly E₁ points on Y₁. On Ω₀, m is the weight of G₂ alone; it is a nonexceptional weight since the other two directions are not exceptional. Outside these m points on Ω₀, membership in E requires a weight-four fiber.

If λ changes along ζ, (5) gives E₁≥10. For o₀=120 this forces m≤22 by (8), contradicting m≥24. For o₀=136 it forces 28≤m≤30 and B₀≤1. By the table, on Ω₀ the support of G₂ is the trace of one affine codimension-two flat in Y₀. Hence E∩Y₀ lies in that flat with at most one exception. Its second moment cannot have rank eight: its affine span has dimension at most seven and even size and zero sum make the matrix invariant under translation to a linear span. This contradicts (5) for L=1+λ.

Finally suppose λ does not change along ζ. Then E₁≥6 by the four-point obstruction in Section 2.1. Now 24≤m≤30 by (8). Again the table shows that the support of G₂ on Ω₀ is the trace of a codimension-two flat in Y₀. Since m<32 and the flat has 64 points, its direction cannot contain ζ, which would pair its points with opposite q₀ values. Choose an affine form L on Y vanishing on this flat with z coefficient one: such a normal exists on Y₀ and extends to Y since ζ lies in the direction of Y₀.

Use (5) for L and L+λ, both with z coefficient one, always with the single r above. Each gives at least ten points. On Y₁ every element of E contributes exactly once between the two counts. On Y₀ only exceptions outside the flat can contribute, each at most twice. Thus

    20 ≤ |E_L|+|E_{L+λ}| ≤ E₁+2B₀ ≤ 36−m ≤ 12,

the last bounds from (8) and the weight table. This final contradiction excludes all nonconstant λ and proves the theorem.

The optional command `python3 -BS check.py` verifies the numerical bounds, the two-bit identities and the small rank arithmetic. It does not search for Sidon sets.

[Reproduction archive](sidon12-size76-rank-eight-zero-bias-excluded-20261212.zip), SHA-256 `ef7b46d070eb16b6869a7d943a9f4ed3717d4717e7ecd24bd5db2f5920b42476`.
