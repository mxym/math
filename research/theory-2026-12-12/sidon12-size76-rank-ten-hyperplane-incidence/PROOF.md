# The endpoint 229 cannot occur

This sharpens [the accompanying count](count.md) in its **same hypotheses**: a 76-point binary Sidon set in dimension twelve with nonzero point sum, affine hyperplane intersections at most 45, and polar rank ten on the annihilator of its point sum must have at least **230** different 45-point hyperplanes and at least **5,865** ten-flats with 29 points. This does not improve the unrestricted upper bound 76.

Keep the notation of the count. Only κ=1, e=1 and n=36 or 40 can give P=229. For n=36 equation (1) there gives P=228+D/2+w. The same calculation (3) works for this order too: both projected ranks are at least two by the [rank preliminaries](rank-preliminaries.md). Hence D≥|R|≥4, which suffices.

For n=40 we have P=226+D/2+w. By (3), its rank bounds and the parity of w, equality P=229 leaves exactly:

* t=0: w=1, D=|R|=4, the 40-list has projected rank two;
* t=1: w=0, D=|R|=6, the 36-list has projected rank four.

Indeed the rank in (3) is at most |R|−2. In both cases R includes 0, and every Λ-positive site outside R has **two** projected pairs since D=|R|. The span W of R has dimension |R|−2 since R contains zero, has zero point sum and realizes that second-moment rank. Its span is therefore the image of the second-moment matrix of the indicated list.

## A section-energy inequality

Let V be the Walsh transform of this indicated projected list of size N, and U that of the other list of size n′=76−N. Let m_V,m_U count projected unordered pairs within the respective lists. Put

    F=2m_U+m_V,     m=m_U+m_V,      m≤F≤2m,      F(0)≥1.
    α=(−1)^(U/4),      β=(−1)^(V/4),      p=mean α.

Thus αβ=−σ, where the normalized inverse transform of σ on X is Λ/32. The normalized inverse J of β is supported on a coset of W, with each nonzero entry of magnitude 2^(−dim(W)/2). Indeed translating a quadratic sign by an element of the polar radical multiplies it by a constant sign, giving the coset condition by orthogonality; its support has the full coset size by the quadratic sign formula. In particular

    p=−∑ΛJ/32.

Use the inequality in Section 2 of the rank preliminaries, before maximizing its right side:

    (n′/2−10)(1−J(0))+F(0) ≤ ∑FJ + 24(p+1/32) + d_N,       (6)

where d₄₀=0, d₃₆=17/4.

For N=40 the preliminaries give J(0)=1/2 at rank two. Its support W is R itself, all Λ-positive. Since ∑J=1, p=−1/32. There are three positive entries of J and one negative; at all four sites 1≤F≤2. The left of (6) is at least five and the right at most 5/2, a contradiction.

## The rank-four support

Now N=36. Write j=4J, with six positive and ten negative sites since ∑J=−1. Write a,d for the counts of Λ-positive sites among these six and ten sites, respectively. Then

    96p = (3/2)(d−a−2).

Write L₊ and L₋ for the sums of F on j=+1 and j=−1, respectively. Since L₊≤24, the following consequence of (6) also bounds L₋ from above:

    24−L₊+L₋ ≤ 10 j(0) + (3/2)(d−a−2).                     (7)

If j(0)=0, the support misses W, hence misses R. All d sites have two pairs; L₋≥2d, impossible in (7).

If j(0)≠0, the support is W. Write r for the number of j-positive sites in R. Then d≥6−r and

    L₋ ≥ 2d−(6−r).

We also have an upper bound on L₊+L₋. On W⊥ the sign β is constant −1, so α=σ. At each such frequency except zero,

    U²+V²/2 ≤ 48+24σ,

by the same elementary levels as in (6). At zero the excess is 40²+36²/2−72=2,176. Average over the 64 frequencies of W⊥. Since U²+V²/2=58+F̂ and the mean of σ is ∑_W Λ/32, this gives

    L₊+L₋ ≤ 24 + (3/4)∑_W Λ = 12+(3/2)(a+d).

Combining this bound with (7) and the lower bound on L₋ yields

    d+2r ≤ 10 j(0)−3.

This excludes j(0)=−1. For j(0)=+1, it requires r=1, since 0∈R and d≥6−r.

In fact r is even. To see this, let D′ be the invertible four-dimensional block on W of the binary second-moment matrix of the 36-list, in a physical basis starting with W. It equals ∑_{x∈R}xxᵀ by (3), using only W-coordinates. The exponent of j on W is quadratic with polar matrix (D′)⁻¹: β descends through its radical when J(0)≠0, and completing the square gives this inverse polarization. Summing the exponent over R cancels the constant and linear parts by its size and zero sum, leaving

    ∑_{i<k} (D′⁻¹)_{ik} D′_{ik} = 2 mod 2 = 0

by taking a symplectic basis. Thus the number of negative j signs on R is even, and so is r. This final contradiction excludes P=229. The incidence conclusion follows from the local degree 51 in Section 4 of the count, since 230·51/2=5,865.
