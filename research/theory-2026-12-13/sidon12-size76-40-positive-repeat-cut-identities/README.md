# Repeats and twelve-valued frequencies in the positive rank-six chart

Use the [signed-coset setup](https://github.com/mxym/math/tree/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset): a binary Sidon set of size 76 in dimension twelve, affine hyperplane width at most 45, sum g nonzero, quadratic polar rank ten on g⊥ and q(a)=0 at its nonzero radical element. The split by a is 36+40, and the projected 40-list in X=ker(a)/⟨g⟩ has second-moment rank two with image W. We retain multiplicities. Write Y=X/W, and mark W={0,u,v,w=u+v} so the negative-chart character ξ has negative points u,v.

Assume **λ=1/8 and Z empty**, just one of the four positive rank-six cases in SIGNED.md. We give necessary conditions, not an exclusion. In particular neither injectivity on Y nor the earlier nonprincipal bound eight on adjacent cuts is assumed.

## 1. Projected occupancy

Let m(x) and ℓ(x) count unordered pairs of distinct indices with projected sum x in the 36- and 40-lists respectively. Every such pair in either translated section has its original difference in ker(a). The projections onto X admit at most two lifts of each direction, and at zero only one possible nonzero lift, g. Thus m(x)+ℓ(x)≤2 and m(0)+ℓ(0)≤1. An index pair of the same X value uses the difference g in the original set. A second pair, even from the other section, would violate Sidon.

Write ρ=ℓ(0)+ℓ(u)+ℓ(v)+ℓ(w), the number of 40-side pairs identified on Y. Expanding equation (2) of SIGNED.md gives

    3 = ρ + 2[(2−m(u)−ℓ(u))+(2−m(v)−ℓ(v))+m(0)+m(w)].

Consequently ρ is 1 or 3. A fiber of size k costs binom(k,2). Thus there is either one doubleton, three doubletons or one tripleton, with other occupied fibers singletons. In the latter two cases the bracket vanishes: both u,v capacities are saturated and m(0)=m(w)=0.

In a tripleton the three pair differences are u,v,w once each if its X values are all different. Otherwise they are 0,d,d for some nonzero d∈W, since only one repeated pair is allowed. The latter uses the unique zero direction and both slots of d, hence m(d)=0. In the all-different case m(u)=m(v)=1. A triple of one and the same X value is impossible. These are occupancy restrictions, not assertions that every pattern occurs.

## 2. Which four-cell facts survive

Let s be the sign on the negative affine chart from SIGNED.md, and R its two-dimensional polar radical on Y*. The inverse of s is supported on K=R⊥ in Y, since its value at zero is nonzero. It is ±1/8 there. In particular s is **constant** along R. By equation (1) of SIGNED.md, reducing modulo two, the parity of the 40-list pair count on Y is exactly the indicator of K, including at zero. This uses Z empty: 24 times the inverse is odd on K and zero off K.

Here is why the relevant parts of [CELLS.md](https://github.com/mxym/math/blob/12a08fab6d27a80bb5115769cb6e668f47673b3c/research/theory-2026-12-13/sidon12-size76-q0-40-signed-coset/CELLS.md) apply in this list setting.

* All moments on Y use indices, including repeated coordinates. The total and first moments vanish modulo two, as does the second moment since its image W was killed. The divided-square calculation in §2 of CELLS sums over unordered **indices**, not unequal vector values: the diagonal correction there removes identical indices. For the indicator of K the quadratic term is again the product of the final two coordinates in an adapted basis. Lower terms, including its value at zero, do not enter. Thus the third moment T has T^[2]=vol_K and equation (5) of CELLS holds. In particular the four cells have even sizes and zero Y sum, and the two different label-half second moments on K have wedge zero.
* For each of the three positive sheets η≠ξ the signed Walsh sum Fη is 0,±8 outside the unique principal exception 40 on the trivial sheet. Its cubic reduction Fη/8 modulo two has the same cubic term T by summing over indices. In its square the diagonal still contributes 40; the off-diagonal signed pair count Lη includes pairs at zero. Consequently the sign transform in equation (6) is still −64δ₀−16Lη+48·1_{η trivial}, divisible by sixteen. Section 4 of CELLS uses only this divisibility and equation (5) to cancel the coefficient of the product of the label-frequency bits. The two independent positive nontrivial characters then recover zero W sums and the trivial sheet gives sizes divisible by four, exactly as in §5 there.
* Thus labeling by any basis of R gives four cells with **actual X sum zero**, sizes (12,12,8,8), (16,8,8,8) or (12,12,12,4). These conclusions count entries with multiplicity. The common direction is E, the inverse image of K in X. No reversal of s along either bit has been shown; in fact it does not reverse. We therefore do not invoke the old eight-bound geometry.

For each nonzero t on E consider the four extensions of t to X. Suppose k of their full 40-side Walsh values have magnitude twelve. There are six cuts consisting of two cells, two halves for each of three label partitions. At this t the total number of magnitude-twelve cut coefficients across those cuts is exactly binom(k,2). Indeed each unordered pair of extensions determines a unique nonzero label-frequency difference. The two halves of that partition have coefficients half the sum and half the difference of the two extension values (up to sign), at the corresponding common restricted frequency. All full values here are bounded by twelve. Exactly one half reaches magnitude twelve if both do, otherwise neither. At t=0 the nonprincipal label frequencies of the cuts are just the size differences, to be counted separately if applicable.

## 3. The exact 20-cut identities

Consider any two of the cells whose sizes add to 20, in their nine-dimensional section, retaining the indices. More generally it suffices that T consists of two positive even cell sizes divisible by four, each with sum zero in E, total length 20, pair capacities as above, and absolute nonprincipal Walsh bound twelve. This last bound holds here since each nonprincipal cut frequency is half the sum or difference of two nonprincipal full values. Use F for the cut transform, γ=(−1)^(F/4), J for the normalized inverse of γ on the nine-space, and r for its polar rank. By the zero sum γ has quadratic exponent; it does not depend on the cell-frequency bit since the separate cell transforms are divisible by four. Thus J is supported inside E and r≤8.

Let f be the number of equal-X index pairs in T, at most one. Let D count four-distinct-index sets summing to zero and dᵢ those through index i. Such a set cannot contain both copies of a repeated value, since the two other indices would have to repeat too. In fact **no geometric plane contains a repeated point x**: two copies paired with an adjacent vertex y and the opposite pair of that plane would use x+y at least three times. Thus D counts the actual geometric planes without multiplicities and dᵢ=0 at a repeated point.

Let H count nonprincipal frequencies of magnitude twelve. With δ₀ the principal indicator and L the indicator of magnitude twelve, the scalar identities are

    F⁴ = 64F²−384(1−γ)+512·264δ₀+12288L,
    F³ = (40+24γ)F+512·15δ₀+128FL.

The second moment is 20+2f. In the fourth moment the all-equal and two-pair terms give 3·20²−40. A 3+1 pattern of unequal indices requires their values to be equal and contributes 8f ordered tuples. A 2+1+1 pattern requires the two singleton indices to have equal values and contributes 12·18f. So the fourth moment is

    3·20²−40+224f+24D.

Averaging the first scalar identity now gives

    D = 16J(0)+H−4f.                                                 (1)

At index i with value x and multiplicity mₓ, count ordered triples summing to x. All three indices identical gives mₓ. Exactly two identical gives 3·19mₓ since the other index must have value x. For three distinct indices, those not containing i contribute 6dᵢ; those containing i contribute 6(f−[mₓ=2]) since the other two indices must be an equal-value pair not using i. Put

    hᵢ = ∑_{|F(t)|=12} sign(F(t)) χ_t(x).

The inverse cubic at x equals 40mₓ+15+24∑_{y∈T}J(x+y)+3hᵢ. Thus

    8 ∑_{y∈T} J(x+y) = 6mₓ+2dᵢ+2(f−[mₓ=2])−5−hᵢ.                       (2)

The summation still counts indices, and only the same cell as i contributes on the left.

## 4. The even-H condition

If H is even, the right side of (2) is odd. Since inverse magnitudes on the support are 2^(−r/2), ranks at most four are then impossible. **Only for H even and r=6** we further deduce four odd fibers per cell. Indeed the inverse support is an affine coset h+N inside E with N a six-space. For an occupied fiber b of one cell in E/N, (2) implies the fiber at b+[h] of that same cell has odd cardinality. This makes it occupied and the reverse implication makes b odd. The reasoning includes [h]≠0. Since each cell has even cardinality and zero sum, two distinct odd fibers alone are impossible; hence all four fibers are occupied and odd. When H is odd the parity on the right changes and this conclusion is not asserted.

## 5. Literal controls

Run `python3 -BS controls.py` with assertions and compare controls.log. Each example lists actual points in a nine-space with the low eight bits for E. The fixed P has twelve entries, the variable I has eight, distinguished by bit 8. The supplied mask assigns bit 9 to lift the twenty indices; the program verifies all 190 pair sums are distinct upstairs. It checks every scalar spectral identity, the literal ordered fourth and third counts, the equations at each index and the actual inverse-support cosets.

| f | H | D | 512J(0) | offset mod N | fiber conclusion |
|---:|---:|---:|---:|---:|---|
| 1 | 8 | 4 | 0 | 17 | four odd per cell, support misses zero |
| 0 | 4 | 2 | −64 | 0 | four odd per cell |
| 1 | 9 | 5 | 0 | 4 | not four odd; I has only three occupied fibers |

The third example prevents dropping H even from this local argument. These are controls for the list identities only, not examples satisfying the full signed chart, the other cells or the original 76-point problem.
