# A quadratic obstruction for a 76-point binary Sidon set: the zero restricted form

Author: Zhang, Yongxian.

**Theorem.** Let S be a Sidon set of 76 points in V = F₂¹². Suppose every affine hyperplane contains at most 45 of its points. Write g for the sum of S and suppose g≠0. For a frequency v let

    k(v) = #{x∈S : v·x=1},      q(v) = binom(k(v),2) mod 2.

Then q does not vanish identically on H = g⊥.

Here Sidon means that sums of unordered pairs of distinct points are all different. The theorem does not settle the existence of 76-point sets; in particular this argument concerns the **zero function** on H, not every quadratic function with zero polar form. The [separate nonzero-linear obstruction](https://github.com/mxym/math/commit/d8bfb526a5aa9ecf27256e0d1ca6d2314db200e3) can be combined with it to rule out polar rank zero on H.

We write W_f(v)=∑_x f(x)(−1)^(v·x) and normalize the inverse transform by the group order. Convolution * is by addition, without a normalization factor. We write convolution powers as f^{*j}. The symbol δ_x denotes unit mass at x, in the relevant space.

## 1. A signed modification

Suppose q vanishes on H. It is quadratic since it is the sum, over unordered pairs of S, of the products of their evaluations. Its polar form vanishes on H×H. Therefore on the odd coset outside H the function q is affine-linear. Translating S by t replaces k(v) by 76−k(v) whenever v·t=1. This changes q(v) by v·t on the odd coset and does not change q on H, by binomial parity. An affine-linear function on that coset is the restriction of a linear functional on V, so we may make one translation for which q vanishes everywhere. As 76 is even, g is unchanged.

In these coordinates k(v) is congruent to 0 modulo 4 on H and to 1 modulo 4 off H. Put

    f = 1_S,     d = δ₀−δ_g,     F = f+d.

Thus W_F(v) is 76−2k(v) on H and 78−2k(v) off H. Its principal value is 76, and all its other values lie in {−12,−4,4,12}: indeed 31≤k(v)≤45 when v≠0. The signed modification does not assume whether 0 or g belongs to S.

Define the frequency sign and its inverse by

    σ(v) = (−1)^((W_F(v)+4)/8),     K = inv(σ).

We will bound the average autocorrelation of σ along H in opposite directions.

## 2. Two large inverse coefficients together

Let η be the indicator of the pair sums of S, and τ(x) the number of three-element subsets of S summing to x. We have

    f^{*2} = 76δ₀+2η,     f^{*3} = 226f+6τ,     f^{*4}(0) = 17176.

The second formula separates the repeated-entry triples. The last one counts repeated-entry quadruples, as Sidon excludes a zero sum with all entries distinct; it equals 3·76²−2·76. Also d^{*2}=2d. Write b=f(0)−f(g) and e=η(g). The four nonprincipal levels of W_F give

    W_F⁴ = 160 W_F²−2304+32440320 δ₀.

Here the correction at the principal frequency is 76⁴−160·76²+2304. Inverting at the origin and using F^{*2}(0)=78+2b gives

    F^{*4}(0) = 160(78+2b)−2304+7920 = 18096+320b.

On the other hand, the convolution binomial expansion gives

    F^{*4}(0) = 17176+4(226b+6(τ(0)−τ(g)))+12(76−2e)+16b+8.

Consequently

    τ(0)−τ(g) = e−25b.                                            (1)

The four sign values have the cubic interpolation

    σ = (W_F³−112 W_F)/384 −1120 δ₀,

including the principal correction because σ(0)=1. Thus

    128 K(x) = (F^{*3}(x)−112F(x))/3 −35.

For the difference of this identity at 0 and g, the numerator on the right has difference

    226b+6(τ(0)−τ(g)) + 6(76−2e) + 12b + 8 −112(b+2),

by expanding F^{*3}=f^{*3}+3f^{*2}*d+6f*d+4d. From (1),

    128(K(0)−K(g)) = 80−8b−2e ≥ 70.                               (2)

For a frequency shift a write

    D(a) = average_v σ(v)σ(v+a).

The inverse expansion gives D(a)=∑_x K(x)² (−1)^(a·x). The annihilator of H is {0,g}, so (2) implies

    average_{a∈H} D(a) = K(0)²+K(g)² ≥ 70²/(2·128²) = 4900/32768.   (3)

## 3. Every nonzero even shift has small autocorrelation

Take a∈H∖{0} and let C be the true section of S with a·x=1. Write n=|C|. We have n∈{32,36,40,44}. Both correction sites 0,g have a·x=0. Thus

    U(v) = ∑_{x∈C} (−1)^(v·x) = (W_F(v)−W_F(v+a))/2.

The two Walsh values are both 4 modulo 8. Therefore U(v) is divisible by 4 and

    σ(v)σ(v+a) = (−1)^(U(v)/4).

Use affine coordinates on the eleven-space of C, writing W for the resulting Walsh transform of its indicator. A character there has two lifts, represented by v and v+a, and its Walsh value agrees with U(v) up to sign. Hence D(a) is the mean of the sign

    α(u) = (−1)^(W(u)/4)

on the eleven-dimensional frequency space. Its exponent modulo 2 is quadratic, possibly with a constant term: writing W(u)=n−2ℓ(u), the count ℓ(u) is even and ℓ(u)/2≡binom(ℓ(u),2) modulo 2.

Write J=inv(α), so D(a)=J(0), and let s=α(0)=(−1)^(n/4). If the polar rank is r, it is even, and J has 2ʳ nonzero entries of magnitude 2^(−r/2), with (2ʳ−s·2^(r/2))/2 negative. For completeness, squaring the unnormalized transform and summing over differences leaves only differences in the polar radical: outside it the inner character sum vanishes. On the radical the difference of the exponents is a linear functional, so the square is either zero or the space size times the radical size. Parseval and ∑J=s give the stated counts.

Away from the principal character of C, both lifts are nonprincipal for F. The possible values of W are in {0,±4,±8,±12}; the sign α is positive at 0 and ±8, negative at ±4 and ±12. Consequently

    W⁴ = (112−48α)W² −1152(1−α) + 2048 c_n δ₀,
    c_n = (n⁴−(112−48s)n²+1152(1−s))/2048.

The section itself is Sidon. Writing η_C for its pair-sum indicator, inversion at zero gives

    (n−24)J(0)+2∑_x η_C(x)J(x) = (112n−1152+c_n−3n²+2n)/48.       (4)

Indeed inv(W²)=nδ₀+2η_C and inv(W⁴)(0)=3n²−2n. If J(0)>1/8, then r≤4 and J(0)=2^(−r/2). Since η_C is an indicator, the left side of (4) is at least

    (n−24)2^(−r/2)+s−2^(r/2) ≥ (n−24)/4+s−4.

For every possible section size this is strictly too large:

| n | s | c_n | Right side of (4) | Lower bound if J(0)>1/8 |
|---:|---:|---:|---:|---:|
| 32 | +1 | 480 | −2 | −1 |
| 36 | −1 | 720 | −9/2 | −2 |
| 40 | +1 | 1200 | −4 | 1 |
| 44 | −1 | 1680 | −11/2 | 0 |

Thus D(a)≤1/8 for each of the 2047 nonzero elements of H. Including D(0)=1, the average over H is at most

    (1+2047/8)/2048 = 4110/32768,

contradicting (3). This proves the theorem without any enumeration or symmetry assumption.
