# Every 76-point binary Sidon set in dimension twelve has a hyperplane with at least 45 points

Author: Zhang, Yongxian.

**Theorem.** Let S be a subset of V = F₂¹² in which all unordered pairs of distinct elements have different sums. If |S|=76, some affine hyperplane contains at least 45 elements of S.

This is a necessary condition, not an exclusion of all 76-point sets. The proof is purely analytic. We recall the small-width moment reduction in full; the last step applies the fourth moment a second time, to a signed copy of the original set.

## 1. A palette identity

Write g for the XOR of S. For a frequency u put

    k(u) = #{x∈S : u·x=1},        W(u) = 76−2k(u),
    q(u) = binom(k(u),2) mod 2,    σ(u) = (−1)^q(u).

Here W is the unnormalized Walsh transform of the indicator of S. The function q is quadratic, since it is the sum over unordered pairs in S of products of their two evaluations. Write η for the indicator of the 2,850 distinct pair sums, R(y) for the number of four-element subsets of S with sum y, and δ₀ for the unit mass at zero. Both η(0) and R(0) vanish. With the inverse Walsh transform normalized by the group size we have

    inv(W²) = 76 δ₀ + 2η,
    inv(W⁴) = 17176 δ₀ + 896η + 24R.

Indeed the ordered quadruples with repeated entries contribute 3·76²−2·76 at zero, and 12(76−2)+8 at each pair sum; the remaining quadruples have four distinct entries.

Suppose all affine hyperplanes contain at most 44 points of S. Then |W(u)|≤12 for u≠0. On H = g⊥ the values k are even, so q=k/2 mod 2. For nonprincipal u in H the two palettes for q=0,1 are respectively {±4,±12} and {0,±8}. In particular, throughout H,

    W⁴ = (112+48σ)W² − 1152(1+σ) + 32440320 δ₀.                 (1)

The principal correction is 76⁴−160·76²+2304.

## 2. The XOR vanishes and the polar rank is twelve

Let K be the normalized inverse transform of σ restricted to H, on the dual V/⟨g⟩. If the restricted polar form has rank r, then K has 2ʳ nonzero entries, of magnitude a=2^(−r/2), of which P=(2ʳ+2^(r/2))/2 are positive. Indeed, on squaring the unnormalized transform and summing over differences, only vectors in the polar radical contribute; the signed character restricted to the radical is a character there. Thus the square is either zero or |H| times the radical size. Parseval and ∑K=σ(0)=1 give the counts. The rank is even since the form is alternating.

First suppose g≠0 and put ε=η(g). By character orthogonality the averages of W² and W⁴ on the coset outside H are

    76−2ε,     17176−896ε−24R(g).

The values k on that coset are odd, so |W|≤10. From W⁴≤100W² we obtain R(g)≥399−29ε. On H the inverse transform adds the physical values in each coset modulo ⟨g⟩. Denote the resulting pair indicator sums by ηπ, bounded by two. Inverting (1) at zero gives

    17176+896ε+24R(g)
      = 112(76+2ε) + 48(76K(0)+2(K*ηπ)(0)) − 1152(1+K(0)) + 32440320/2048,

where * denotes ordinary convolution. Consequently

    R(g) = 251−28ε + 104K(0)+4(K*ηπ)(0).

This would require a(104+8P)≥148−ε≥147. The maximum of the left side over even r from 0 through 10 is 135.25. Thus g=0.

Now H is the whole space and ηπ=η. The corresponding inverse calculation at zero, with the principal correction divided by 4096, gives

    79 = 104K(0)+4(K*η)(0).                                     (2)

For r=0 the right side is either 104 or at most 4. For even r from 2 through 10 it is at most a(104+4P)≤69.25. Hence r=12.

## 3. The signed fourth moment

Let M be the invertible symmetric matrix of the polar form of q, and put φ=64K and s=φ(0)∈{−1,1}. Translating the frequency variable by M⁻¹x in the Gauss sum gives

    φ(x) = s (−1)^q(M⁻¹x),
    φ(x+y) = s φ(x) φ(y) (−1)^(xᵀM⁻¹y).

Equation (2) implies ∑_y η(y)φ(y)=1264−26s. Define

    b(x) = ∑_{y∈S} φ(x+y).

Summing over x in S counts each unordered pair twice and the diagonal 76 times. We get

    ∑_{x∈S} b(x) = 76s + 2(1264−26s) = 2528+24s ≥ 2504.       (3)

But |b(x)| is the absolute value of the Walsh transform of the **signed** indicator φ·1_S at frequency M⁻¹x. These frequencies run through all of V. In the fourth moment, orthogonality selects precisely the ordered quadruples in S summing to zero. Since S is Sidon, every such quadruple has each entry repeated an even number of times, so its product of signs is +1. Hence

    ∑_{x∈V} b(x)⁴ = 4096(3·76²−2·76) = 70352896.

Hölder's inequality applied to (3) would imply

    39313100640256 = 2504⁴ ≤ 76³ ∑_{x∈V} b(x)⁴ = 30883232874496,

a contradiction. This proof covers both signs of the full-rank Gauss sum and assumes no symmetry of S.
