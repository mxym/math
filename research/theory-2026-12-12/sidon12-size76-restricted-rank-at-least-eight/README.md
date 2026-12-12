# A 76-point binary Sidon set of width at most 45: the nonzero restricted form has rank at least eight

Author: Zhang, Yongxian.

**Theorem.** Suppose S is a Sidon set of 76 points in V = F₂¹², every affine hyperplane containing at most 45 of its points. Let g be the sum of its points and suppose g≠0. On the even-frequency hyperplane H=g⊥ define

    k(v)=#{x∈S : v·x=1},          q(v)=k(v)/2 mod 2    (v∈H).

If q is not identically zero, then its polar rank is either eight or ten. In conjunction with the [separate zero-form obstruction](../sidon12-size76-zero-restricted-form-signed-cubic/README.md), the rank conclusion holds without the nonzero-function assumption. This is a necessary condition, not an exclusion of all 76-sets.

Here Sidon means all unordered pairs of distinct points have different sums. The Walsh sums are unnormalized; inverse transforms are normalized by the size of the group. All polynomial degrees over F₂ are in squarefree coordinates. We use the elementary minimum-weight bound: a nonzero polynomial function of degree at most d≤m in m binary variables is 1 at least 2^(m−d) times. Indeed if it depends on a coordinate, the difference in that direction is nonzero of degree at most d−1 on the other m−1 variables, and every nonzero difference accounts for a 1. Induct, starting with constants.

## 1. Counting zero Walsh sums

Write W(v)=76−2k(v), and η for the indicator of the pair sums. The function q on H is quadratic since its values equal binom(k(v),2) mod 2, the sum of products over pairs of evaluations. On H* = V/⟨g⟩ let ηπ(x)=η(x̃)+η(x̃+g) for either lift x̃. These values are at most two, and e=ηπ(0)=η(g)≤1. Put σ=(−1)^q and let K be its inverse transform on H.

For polar rank r, which is even, K has 2ʳ nonzero entries of magnitude t=2^(−r/2), of which P=(2ʳ+2^(r/2))/2 are positive. In fact, squaring the unnormalized transform and summing over differences leaves only differences in the polar radical. The quadratic restricts to a linear function there, so the square is zero or the group size times the radical size. Parseval and ∑K=1 give the counts. For an arbitrary quadratic sign whose value at zero is s, the corresponding positive count is (2ʳ+s·2^(r/2))/2. In particular the absolute bias of a quadratic sign is zero or 2^(−r/2).

If q(v)=1 then W(v) is 0 or ±8, since |W(v)|≤14 off the origin. Let Z count the zeros there. As the inverse of W² restricted to H is 76δ₀+2ηπ, averaging (1−σ)(64−W²) yields

    Z/32 = ∑_x ηπ(x)K(x) − e − 6(1−K(0)).                      (1)

If K(0)≤0, the sum is at most 2tP; if K(0)>0, it is at most 2t(P−1)+et. For rank zero the case K(0)>0 would mean q=0, and otherwise the right side is negative. Rank two likewise gives a negative right side. Rank four requires K(0)=1/4 and Z=0. For rank six we get

| K(0) | +1/8 | −1/8 | 0 |
|---|---:|---:|---:|
| Z at most | 112 | 72 | 96 |

## 2. A difference cannot vanish identically

Let R be the kernel of q on the polar radical inside H. On H put h(v)=floor(k(v)/4) mod 2. Thus on q=1, h is exactly the indicator of W=0: k is 34, 38, or 42.

We fix a translation of S once and for all. Extend q to V by binom(k(v),2) mod 2 and choose an odd frequency u outside H. The difference q(u+v)+q(v) on H is affine-linear. Translating S by t leaves g and q on H unchanged, and adds w·t to q(w) at every odd w, because replacing k by 76−k changes the binomial parity precisely when k is odd. Thus we may arrange q(u+v)=q(v) for all v∈H. Translation preserves Z. Use h for the actual function after this translation.

For every a∈R we now have q(v+a)=q(v) on V, including the odd coset. Moreover k(v+a) and k(v) have the same parity, so k(v+a)≡k(v) mod 4. For nonzero a∈R let C be the true section a·x=1 in S, of size n=k(a)∈{32,36,40,44}. Its unsigned Walsh sum in the ambient coordinates is

    U(v) = (W(v)−W(v+a))/2 = n−2 m_a(v),
    m_a(v) = #{x∈C : v·x=1}.

Then U(v) is divisible by four, and m_a(v) is even. In particular

    D_a h(v) := h(v+a)+h(v) = U(v)/4 mod 2
              = n/4 + binom(m_a(v),2) mod 2                       (2)

on H. This is quadratic in v. We claim that

    D_a h is not identically zero on H for any nonzero a∈R.         (3)

Indeed, in affine coordinates on the eleven-space of C its Walsh transform T has values ±U(v) according to the chosen origin. The sign α=(−1)^(T/4) is well defined on the quotient of frequencies by ⟨a⟩. It is quadratic in the sense of (2), since U/4 modulo two is invariant under negation. For a nonprincipal character of C both lifts are nonprincipal on V, so |T|≤14, hence |T|≤12 by divisibility.

Suppose D_a h vanishes on H. Then α is +1 on the hyperplane H/⟨a⟩. Its exponent is therefore a product of a linear form with an affine-linear one, so its polar rank is at most two. Also α(0)=+1 and its inverse transform J satisfies J(0)≥0, because at least half of α is positive. The total absolute mass of its negative entries is at most 1/2 by the quadratic sign counts. We have n=32 or 40 since n/4 is even.

At every nonprincipal character T is in {0,±4,±8,±12}, with α positive at 0 and ±8, negative at ±4 and ±12. Therefore

    T⁴=(112−48α)T²−1152(1−α)+2048 c_n δ₀,
    c_n=(n⁴−64 n²)/2048.

The section C is Sidon, so the inverse of T² is nδ₀+2η_C for a pair indicator η_C, and the inverse of T⁴ at zero is 3n²−2n. Inversion gives

    (n−24)J(0)+2∑_x η_C(x)J(x) = (112n−1152+c_n−3n²+2n)/48.

The right side is −2 for n=32 and −4 for n=40; the left side is at least −1. This proves (3).

## 3. Rank four

In rank four, K(0)=1/4 implies q vanishes on the entire polar radical R, of dimension seven. Indeed a radical vector on which q is nonzero would negate the total sign sum by translation. The quotient H/R has dimension four, and its six labels with q=1 affinely span it: each nonprincipal character sums to ±2 on them by the quadratic sign formula, not ±6. Hence the locus q=1 affinely spans H as well.

Here Z=0, and h is zero on q=1. Each quadratic D_a h for a∈R therefore vanishes on that locus. Its difference along any b∈R is affine-linear and also vanishes there, so vanishes everywhere. Consequently D_a h descends to a quadratic on H/R, and the map a↦D_a h is linear, by the difference rule. It is injective by (3). But the space of quadratics in four variables has dimension 11, and vanishing on the six indicated labels imposes at least five independent conditions, already by restricting affine functions. There is no injection from dimension seven into dimension at most six.

## 4. Rank six: a small kernel on the q=1 locus

The three possibilities from (1) have the following parameters. Write d=dim R, let L=H/R, and let Ω be the labels in L with q=1. The function q descends to L. When K(0)=0 its restriction to the original polar radical is nonzero, so R then has codimension one in that radical.

| K(0) | d | dim L | size of Ω | Z at most |
|---|---:|---:|---:|---:|
| +1/8 | 5 | 6 | 28 | 112 |
| −1/8 | 5 | 6 | 36 | 72 |
| 0 | 4 | 7 | 64 | 96 |

A quadratic p on H vanishing on q=1 must be either 0 or 1+q. To see this, put ρ=(−1)^p. The bias of ρ minus that of ρσ equals 1−K(0)≥7/8. If neither exponent is constant, each bias has absolute value at most 1/2 and the next possible magnitude is 1/4. The difference would require both polar ranks to be two, impossible since their polar forms sum to one of rank six. If one exponent is constant, vanishing of p on q=1 gives the two stated choices.

Thus there are at most two a∈R for which D_a h vanishes on the q=1 locus. In fact (3) allows only a=0 for the zero function, and two different a giving 1+q would have zero difference in their sum direction since q is R-invariant. We refer to this bound of two below.

Choose linear coordinates on H splitting L and R and write h_c for h on the fiber of c∈L as a function on R. Each h_c has degree at most three, with the same homogeneous cubic part in these coordinates for every c. Moreover its quadratic coefficients are affine-linear functions of c. Indeed every difference in an R-coordinate is quadratic on H by (2), so any monomial involving an R-variable has total degree at most three. For c∈Ω the sum of the weights of h_c is Z.

## 5. Rank six: ruling out the cubic and quadratic parts

If the common cubic part is nonzero, every h_c has weight at least 2^(d−3). Comparing with the table, only the first row can survive, and there every c∈Ω has weight exactly four. A degree-at-most-three function of weight four on five variables has a two-dimensional affine plane for its support: the sum of the four support points is zero, as the sum of the function times each coordinate vanishes by degree less than five. Four distinct points of zero sum form an affine plane. These planes have the same direction. Indeed the difference of two such functions has degree at most two, so the difference of their directional derivatives is affine-linear. A direction parallel to one plane gives zero derivative there; if it were not parallel to the other, it would give a derivative of weight eight, impossible for an affine-linear function on five variables. This common two-dimensional direction supplies four a∈R whose derivatives vanish on q=1, contradicting the bound of two.

Suppose next that the cubic part is zero but the quadratic coefficient vector is not identically zero. The number of c∈Ω with a nonzero coefficient vector is at least 12, 16, 28 respectively in the three rows. In fact a nonzero affine-linear component is nonzero on at least that many Ω labels: a nonprincipal character on L sums on Ω to 0 or ±2^(dim L−4) by the rank-six Gauss formula. A nonzero constant component gives all of Ω. Each such quadratic has weight at least 2^(d−2). This already excludes the second and third rows; in the first row at most 14 labels can have nonzero coefficient vector.

In that first row the vector function has only one independent nonzero component as a function of c. Otherwise two independent component functions and their sum would each be nonzero on at least 12 labels; counting their union gives at least 18 labels since each active label is counted twice. So every nonzero quadratic part is the same. Its polar rank must be two: a rank-four quadratic on five variables has weight at least 12 by the Gauss formula, too costly on at least 12 labels. Write B≤R for its three-dimensional polar radical.

There are at most two exceptional labels in Ω where a derivative in B can be nonzero. Indeed for active labels the basic cost is eight, and a nonzero derivative in B is constant one, forcing weight 16; for inactive labels a nonzero derivative also costs 16. After at least 12·8 the remaining budget is at most 16. For each a∈B, D_a h is constant on every R-coset, so descends to a quadratic p on L. If p is nonzero somewhere on Ω then qp is nonzero of degree at most four and has weight at least four, impossible on only two exceptional labels. Thus all eight a∈B give derivatives vanishing on q=1, again impossible.

## 6. Rank six: the affine case

Finally every h_c is affine on R. For c∈Ω with a nonzero linear part it has weight 2^(d−1), so at most 7, 4, 12 labels respectively have such a part. For a∈R, D_a h descends to a quadratic p on L. Except for at most two a, the product qp is nonzero and its weight is at least 2^(dim L−4). Count the pairs (a,c) with c∈Ω and D_a h equal to one there. Each label with nonzero linear part contributes 2^(d−1) pairs, the rest none. The lower and upper bounds are incompatible:

| row | Lower bound | Upper bound |
|---|---:|---:|
| first | 30·4=120 | 7·16=112 |
| second | 30·4=120 | 4·16=64 |
| third | 14·8=112 | 12·8=96 |

This eliminates rank six. The polar rank on the eleven-space H is even and at most ten, leaving eight and ten as claimed.
