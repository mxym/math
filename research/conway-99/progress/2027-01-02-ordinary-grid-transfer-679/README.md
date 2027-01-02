# Rank 38: T + 13N is at least 679, and at least 682 below 25 Fano axes

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station 7-rank 38, let T,N,F count genuine unoriented 026, 018 and Fano axes. With no absence assumptions,
~~~
                           all graphs       at most 62 grids
T + 13N                       ≥679                ≥679
T + 13N when F ≤ 24           ≥682                ≥683 .
~~~
In particular the second entrance, with no 018, needs at least 679 genuine 026 axes. Equality in the first row requires F=25, at least 21 strong Fano pairs and N≤2. Below 63 grids equality requires all 28 allowed strong pairs and N=0. This is not an exclusion of any main entrance.

## A joint improvement, not two new objectives

Retain the [empty-site ledger](../2027-01-02-ordinary-empty-height-678/) and its notation: D ordinary 016 axes, m the number through a site, k its used tips, P its full-label pair collisions. Put
~~~
K = 2354099 + Σ(19012 k + 292 P − 13133 m)/4 .
~~~
We prove K≥1988781 instead of 1987800. Let R denote the grid degree-square sum (to avoid using K for two quantities), and h the number of strong Fano pairs, of absolute product four. We have
~~~
2399(T+13N) ≥ K + 292(binom(F,2)+3F−h) − 18600F + 964N + 882(830−R).
~~~
Indeed the [original 221 price](../2026-12-31-whole-026-fano-ordinary/) includes 882 times its nonnegative sixth slack c6. This term was dropped explicitly at the [square-star step](../2026-12-31-rank38-ordinary-square-stars-313/), before the ordinary and mixed 024 estimates. The latter do not use that stock. Its literal-line component satisfies c6≥830−R by the same physical inventory: base≥ℓ≥3696−R−4I−J, where I,J count original genuine 339s with independent and one-edge positive sets, respectively. The [marked-terminal theorem](../2027-01-02-grid-joint-828/) gives R≤828, or 826 below 63 grids. Retain this term just once. The remaining terms are exactly the empty-site inequality. We use its F≤25 and the same h upper bounds.

Hereafter e,n count empty and single sites (m=0,1). The preceding 678 checker already gives K≥1989311 outside three ranges: (1,0), (1,n≥4), and (2,n≥1). The previously settled case of at least eight singles on a single ordinary support is left unchanged. In the last two ranges we can thus assume there are at most seven singles per support. All checks below use the old local domains, including the relaxed 22-axis, twelve-tip stars. The result does not depend on any later exclusion of such stars.

## One empty, no singles

Keep the 678 combination at denominator 40,000,000,000 and constant 576355739400000. Write r for the empty site. Of the remaining sites, 14 are near (neighbors of r) and 84 far. Let z be the number of axes with an exterior height-two contact there, Y=2z−m+π in the previous notation. Thus ΣY=0, and π=0 at a near site. Let c be the combined local integer cost from the earlier checker. The old low-D price with 127 instead of 128 already suffices for D≤127. For 128≤D≤136, retain both of the following lower bounds on each far cost:
~~~
c ≥ z₀ = −156457126485280,
c ≥ z₀ + 810724620 + 500000000000·(3(22−m)+1−Y).
~~~
The second is checked pointwise on exactly the same keys. It penalizes low total load while retaining the signed height correction.

The near source type of the earlier proof has m=22, z=0, directed load eleven into r and minimum cost z₁=−156456008785660. Not all fourteen are sources, since the total directed load into r is divisible by four. For K<1988780 the total excess above 84z₀+14z₁ must be strictly below 143667008362760 after applying the constant and scale. Each nonsource costs at least 19824506778680 above z₁. Use 1 to 7 nonsources, retaining their (m,z,a) where a bounds their directed load into r from below. For fixed m,z we may relax a downward if the cost does not increase. The 65 nondominated affordable rows cover all possibilities.

Let S,Z be the near sums of m,z. S must be even. As in the previous proof, with j nonsources the number of axes blind at r is at least
~~~
B = max(0, D−S/2+ceil((11(14−j)+Σa)/4)).
~~~
The near rows must have Σ min(z,B)≥2B. Indeed the actual blind count satisfies the inequality, since each blind axis is high at two or more neighbors. It remains necessary at a smaller nonnegative B by concavity and the value zero at zero. For j=1 through 7 this leaves respectively 0,1,2,0,0,13,6 choices of multiset and D. Among far sites Σm=16D−S, ΣY=S−2Z. Adding the larger of the two **summed** far bounds above gives total excess at least 175015141540160, already unaffordable.

## One empty and at least four singles

Use the e1-n2 combination with its original two-single test and initial six-site boundary charge. The lower bound on the number of nonsingle neighbors on ordinary support edges (the boundary) is seven at n=4 through 7 and eight or more for n≥8. Each extra boundary site contributes 60191667·10⁶ to the numerator. At n=4 through 7, if all nonsingles have m=22, total multiplicity is 22·98−21n. Modulo 16 the residues are 8,3,14,9, never zero or one. Thus either two nonsingles have m≤21 or one has m≤20, since Σm=16D. The verifier takes the cheaper of the two extra per-m costs and the eighth boundary fee. It uses only the old local minima, with no change in which singles are tested.

## Two empties, at least one single

Use the exact two-moment prices of the 678 proof. Only n=12,13,14 and boundary size eight need a sharper argument. In these cases **all contributing supports contain just one single each**. To see this, a support with three to seven singles already uses at least seven boundary vertices. Any additional singleton support adds at least two (its four boundary vertices are on one shore), and any support with two or more singles adds at least two by the intersection bound of four. A support with two singles uses at least six boundary vertices. If it uses more than six it cannot coexist with any other contributing support within eight. Otherwise its two-point complement inside the eight must be included in every singleton boundary, and all two-single complements are disjoint. With exactly one two-single support the remaining pairs of the singleton boundaries must be disjoint, so there are at most three singleton supports. With two there is at most one singleton; with three or four there are none. None reaches twelve singles.

Thus at least 48 **distinct edges** go from singles to boundary vertices. They are all once-used. A site of load 22 has at most two once-used tips: deleting the owners of three such tips would retain at least 19 axes on at most 11 tips, impossible by the input to the 678 ledger. Even two unrestricted boundary sites and six of load 22 account for only 2·14+6·2=40 edges. At least three nonsingle rows have m≤21. The restricted rate-12 minimum −135763000 therefore replaces −156901200 three times. The result in this case is K≥1989264. All other positive-single cases with two empties give at least 1988780.

## Final arithmetic and reproduction

The estimates give K≥1988780. In fact K is odd: Σk counts used edges twice, ΣP counts four corners per square collision, and Σm=16D. Hence K≥1988781. At F=25 and h=28 the new joint numerator is at least 1626869 before 964N, exceeding 678·2399=1626522. Below 63 grids it increases by another 1764. The final loop also checks the F≤24 bounds and equality restrictions.

Run `python3 -IBu verify.py` in a full progress checkout. Optional arguments: the common directory of the older packages, then the directory containing the 678 checker. Requires Python 3.10+ and a C++17 compiler. The script pins and rebuilds the existing row domains, checks the new integer inequalities and carries over the unchanged published bounds; no discovery solver or local input table is read.
