# Polar-rank restrictions for a 77-point binary Sidon set in dimension 12

**Zhang, Yongxian.** Research note, 2026-12-11.

A binary Sidon set is a set with no zero sum of four distinct points. Suppose \(S\subseteq\mathbb F_2^{12}\) has size 77. Translate its total XOR to zero; put \(k(u)=|\{s\in S:u\cdot s=1\}|\), \(W(u)=77-2k(u)\), and \(q(u)=k(u)/2\bmod2\). The polar form of \(q\) is \(M(u,v)=\sum_{s\in S}(u\cdot s)(v\cdot s)\). Let \(r=\operatorname{rank}M\) and let \(m\) be the maximum affine eleven-section.

**Theorem.** Necessarily \(m\in\{45,46\}\) and \(r\ge4\). If \(m=45\), then \(r\in\{8,10,12\}\); if \(m=46\), then \(r\in\{4,6,8,10\}\). This is a restriction on a hypothetical size-77 set, not a proof of an upper bound of 76.

## 1. Fixed inputs and actual sections

We use the [fixed upper-bound-77 package](https://github.com/mxym/math/blob/ed7ebf7559e0a82f72ade9a0060c30b506f4cb60/research/theory-2026-12-11/sidon12-upper-77/README.md) and its [list of local inputs](https://github.com/mxym/math/blob/ed7ebf7559e0a82f72ade9a0060c30b506f4cb60/research/theory-2026-12-11/sidon12-upper-77/proof.md): the affine eleven-cap 46, the standalone H46 exclusion at max-ten 29, the residual-code obstruction, and Q22, T20, K9 and K8-low. K8-low is restricted to real peak-normal rank at most nine; no ordinary rank-ten exclusion is assumed here.

The off-principal Walsh moments \(T_2=309463\) and \(T_4=37071727\) are \(4096\cdot77-77^2\) and \(4096(3\cdot77^2-2\cdot77)-77^4\). Since \(T_4>81T_2\), some off-principal \(|W|\ge11\), so \(m\ge44\). A largest ten-half of size \(a\) in an H of size \(m\) has two exterior banks with sizes \(u+v=77-m\) and \(a+u,a+v\le m\); hence \(a\le m-\lceil(77-m)/2\rceil\). If \(m=44\), then \(a\le27\). Such an H spans its eleven-space by the known ten-bound 34; affine evaluation gives a binary \([44,12,\ge17]\), whose weight-17 residual would pad to the excluded \([28,11,\ge9]\). If the distance initially exceeds 17, set one coordinate of a minimum word to zero throughout the code and repeat: distance drops by one each time, preserving dimension. In the residual, modulo the weight-17 word one can use at most eight ones on its discarded support, giving a dimension-11 residual of length 27 and distance at least 9. Thus \(m\in\{45,46\}\).

When \(m=46\), every global ten-section has width at most 30 by comparison with its three parallel companions. Every H46 has a real A30: max-ten at most 28 gives the same excluded residual from minimum distance 18, and max-ten 29 is separately excluded. Comparing any C with its seven parallel banks gives a nine-cap of 22; a true C22 would have six width-8 and one width-7 companions, so a quotient two-plane avoiding the width-7 label would give a forbidden Q22 H46. The nine-cap is therefore 21, and each real A30 in an H46 has a real 21+9 split by Jaffe's code obstruction and local T20.


for every true 21+9 peak of the A30, K9 forces the other 16 points of the H46 to split 8+8 across its parallel 9-flat direction. Their XOR, taken with the natural full affine 10-chart, evaluates to zero on each peak normal. As K8-low forces these actual peak normals to span the entire 10-dimensional dual, the XOR of that 16-mate is zero. Therefore XOR(H46)=XOR(A30)≠0: in a real 21+9 split of A30 an actual affine binary functional takes value1 on an odd number of its points, so it pairs nontrivially with XOR(A30) (length30 even lets the affine constant cancel).

At centered S, any H46 is on side1 and W(u)=−15. Thus W=−15 implies M u≠0, where M u is the actual XOR of that side1. If max11=45 there is no W=−15 anywhere; in either case no radical frequency has W=−15. Conversely if max11=46, consider a real A30 and its three sibling ten banks of widths16,16,15. Its two actual H46 normals v,w differ by the real H45 normal v+w, and Mv=Mw=XOR(A30) by the preceding paragraph. This supplies a nonzero radical vector, so even r≤10.

## 2. Common signed moment identities

Let \(U\) be the physical annihilator of the common frequency kernel of the linear coordinates on which \(q\) depends. Its dimension is \(r\) if \(q\) vanishes on its radical and \(r+1\) otherwise. Label frequency cosets by \(z\in U^*\); each has \(n=4096/|U|\) frequencies.

For x∈U put a(x)=1_S(x), η(x)=1_Δ(S)(x) with η(0)=0, t(x)=number of unordered triples of distinct points with sum x, T(x)=number of unordered four-distinct sets with sum x. Then T(0)=0 by Sidon. On each tag cell, use averaging over its frequencies, and denote the unnormalized transform on U by a tilde. Direct Fourier orthogonality gives the averages
```
F0=1;
F1=ã;
F2=77+2η̃;
F3=229ã+6t̃;
F4=17633+908η̃+24T̃.
```
In the third moment repeated triples contribute 3·77−2 times the target indicator; in the fourth nonzero-target repeated part is [12(77−2)+8]η and principal fourth intercept is 3·77²−2·77. These are actual target counts, not latent solver variables.

Because k is even, W≡1 mod4. The eleven-cap implies |W|≤15 off principal; q=0 allows −11,−3,5,13; q=1 allows −15,−7,1,9. Their quartic elementary coefficients (s₁,s₂,s₃,s₄) respectively are (4,−154,−316,2145), (−12,−106,852,945), i.e. (−4+8σ,−130−24σ,268−584σ,1545+600σ). The only exception is W(0)=77, at the zero tag, where the q0 quartic evaluates to 32,440,320=4096·7920. Thus the averaged identity
```
F4=(−4+8σ)F3+(130+24σ)F2+(268−584σ)F1−1545−600σ+(32440320/n)·1_{v=0}
```
holds exactly, including the corrected principal slot, where n is the cell size.

Let \(K\) be the normalized inverse transform of \(\sigma\) on \(U\), and \(*\) denote convolution. The common pointwise formula obtained by inversion is
\[
 T=-382\delta_0+330\mathbf1-27a-27\eta-t+52(K*a+K)+2K*(t+\eta).
\]
The real center 0 is addable precisely when \(a(0)=t(0)=0\). Adding it contradicts the independently fixed upper bound 77.


## 3. Rank zero and elliptic rank two

### The case q=0

Nonprincipal W values are −11,−3,5,13. The full moments for 0th,1st,2nd,4th degrees are 4096, 4096a, 4096·77, 4096·(3·77²−2·77) with a=1_{0∈S}. Subtracting 77^j at the principal coordinate, the unique four multiplicities are (1400,308,1848,539) for a=0 and (1280,92,2128,595) for a=1. The low-order moment matrix on four distinct known signed values with exponents 0,1,2,4 is invertible: the Vandermonde factor is multiplied by their sum 4. The cubic moment equals 4096·(229a+6t₀), where t₀ is the number of distinct unordered 3-sets summing to zero. Substitution gives t₀=−25a. Nonnegativity forces a=0=t₀.

### Nonzero linear q

Write q(u)=u·α with α≠0, and let a=1_{0∈S}, b=1_{α∈S}, η=1_{Δ(S)}(α), T the number of 4-sets of distinct points summing to α. Set H={u:u·α=0}. On H the nonprincipal W palette is −11,−3,5,13; on the odd coset it is −15,−7,1,9. For each sign σ=+1/−1, the raw coset moments of degrees 0,1,2,4 are
(2048, 2048(a+σb), 2048(77+2ση), 2048(3·77²−2·77+σ(908η+24T))).
Subtract the principal term 77^j on the plus coset only. The signed fourth moment's repeat count 908η = [12(77−2)+8]η counts a unique α-pair and a repeated third point, or a threefold α-pair endpoint. The two moment systems uniquely determine their spectra by the Vandermonde factor times (respectively +4,-12). The compatibility equations from the two third moments, which count (229(a+σb)+6(t₀+σtα))·2048 ordered triples, are
```
3t₀ = −712−77a+2b+52η+2T,
3tα = −278+2a−77b+23η+T.
```
One can derive these without a solver: for each palette, write w⁴−s₁w³+s₂w²−s₃w+s₄=0, then obtain the coset's cubic moment from the four lower/upper known moments. The signed cubic counts 229 ordered repeats at any actual target in S (three orderings of a repeated arbitrary point with the target, except the three-equal once), plus six per actual 3-set.

Eliminate T to get t₀=2tα−52−27a+52b+2η. For any physical target, all distinct 3-set representations are disjoint: sharing two points forces equality, and sharing one would produce four distinct points summing to 0. Hence tα≤25; and tα=0 if α∈S, since a nontrivial triple summing to such a point would violate Sidon. If b=0, nonnegative t₀ requires a=0, η=1, tα=25, and t₀=0. If b=1, the identity requires a=0 and t₀=2η. Only a=0,b=η=1 has t₀>0. Then T=332 by the second equation and its odd spectrum is (212,868,188,780) in the stated odd-coset palette order.

### Exact exclusion of this last case

On the odd coset every k≡2 mod4. Use 11 independent variables u for its affine parameterization. The integer k(u) is the sum of affine binary evaluation functions. Integer XOR inclusion–exclusion makes every squarefree coefficient of degree d≥1 divisible by 2^(d−1); affine constants only change the signs, not these factors. Since k−2 is divisible by 4 at every Boolean input, each coefficient in its unique multilinear integer expansion is divisible by 4, by Boolean-cube Möbius inversion. Therefore r(u)=(k(u)−2)/4 mod2 is cubic (degrees ≥4 have factor 8 and vanish). On the actual four-value odd palette r=1 is exactly −15 and 1. Its weight is 212+188=400, a nonzero weight below twice the RM(3,11) minimum, 512. Kasami–Tokura says this weight must be 512−2^j; 112 is not a power of two. This excludes the only obstructed extension case.

### Elliptic rank two, zero restriction to the radical

For the two-dimensional elliptic quotient \(2K=(-1,1,1,1)\); write \(A=\sum_{x\in U\setminus\{0\}}a(x)\), \(G=\sum_{x\ne0}\eta(x)\). Applying the pointwise formula at zero gives \(2t_0=t(p)+t(s)+t(p+s)-78-53a_0+26A+G\).

### Bounds and the one obstructed case

Distinct triple representations of a fixed physical x are disjoint, because sharing two points forces identity and sharing exactly one would violate Sidon. Thus t(x)≤25(1−a(x)), since if x∈S no distinct triple can sum to x. Therefore the right side is at most A+G−3−53a₀. Its nonnegativity forces a₀=0 and t₀≤1. If t₀=1, then A+G≥5. The case A=3 is impossible: the three nonzero points' three pair differences are exactly the same three points, so G=3 and all t(p),t(q'),t(r)=0, making the displayed right side 3, not the even 2t₀. Accordingly A=2, G=3, and the missing physical nonzero point has 25 triple representations. Relabel U so a=[0,1,1,0], η=[0,1,1,1], t=[1,0,0,25] in order 0,p,q',r.

### Exact cubic weight contradiction

For each tag z=1,2,3, q=1, so the signed W palette is (−15,−7,1,9). The normalized first, second, third moments above, together with tag size 1024, give the unique four multiplicities by the nonsingular Vandermonde system of degrees 0,1,2,3. The three rows are
```
(102,366,114,442);
(102,366,114,442);
(114,490,86,334).
```
There is no principal subtraction in these three cells. On the actual affine 10-dimensional frequency cell, k≡2 mod4. The integer multilinear expansion of k−2 has every coefficient divisible by 4 by Boolean-cube Möbius inversion, and terms of degree at least four originally have the XOR factor 8. Hence (k−2)/4 mod2 is a cubic on each cell. Its ones are precisely W=−15 or W=1, with weights 216,216,200. For RM(3,10), any nonzero weight below 2·128=256 is 256−2^j by Kasami–Tokura (DOI 10.1109/TIT.1970.1054545). None of 40,40,56 is a power of two. Contradiction to t₀=1.

Thus the center is addable in each preceding case.

## 4. Hyperbolic rank two, zero restriction to the radical

For the hyperbolic quotient \(q(z)=z_1z_2\) and \(2K=H=(1,1,1,-1)\). We apply the common pointwise identity at zero, where \(T(0)=0\), and the three mandatory quadruple intervals below. Two different triples for a fixed target are disjoint, and a point of \(S\) has no triple representation. If there are 25 distinct triples, their 75 points have XOR equal to that target; hence the two leftover points have the same XOR and form the unique corresponding distinct pair. Any actual triple involving a point of \(S\cap U\) corresponds to the unique required complementary pair, if it exists. This justifies the exact integer enumeration's elementary triple intervals.

For x≠0, if η(x)=0, project along x. There are at most 2047 nonzero directions and two lifts per direction, with C(77,2)=2926 distinct physical pair sums. A double occupied direction gives one pair partition of a real quadruple of sum x, three partitions per quadruple. So T≥(2926−2047)/3=293, and T≤floor(2926/6)=487, since a physical pair has at most one partner pair of XOR difference x. If η(x)=1, no quadruple of sum x can contain either of the two points of that pair: the other endpoint of the pair would complete a forbidden three-plus-one distinct sum0. Remove the pair. Their pairs to the other 75 points occupy both lifts of 75 distinct directions, disjoint from the remaining C(75,2). This gives ceil((2775−1972)/3)=268≤T≤floor(2775/6)=462.

### Common cubic and real projected Fourier support
On each frequency cell define ρ=(k−2q)/4 mod 2. It is cubic or lower. Indeed k as an integer polynomial in any Boolean frequency coordinates is the sum of 77 affine binary evaluations. A coefficient in degree j≥1 is an integer multiple of (−2)^(j−1); each coefficient of k−2q is divisible by 4 on a fixed cell by integer Möbius inversion. Three-direction coefficients of ρ in common radical coordinates are independent of the cell, since changing the affine origin multiplies the contributions from each evaluation by ±1, immaterial after dividing by 4 and reducing mod 2. Thus the trilinear highest component, and codimension of its annihilator, are identical in all four cells. Complementation does not change it. The weight of any dimension-10 cubic is divisible by 8: in the signed integer expansion of the XOR of ANF monomials, a product of j monomials contributes a power at least 2^{j−1+10−min(3j,10)}, divisible by 8 for all j≥1; a constant term also gives a multiple of 8.

Take f to be ρ or its complement, whichever has weight w≤512. For 0<w<256, Kasami–Tokura's classification (DOI 10.1109/TIT.1970.1054545) applies, since RM(3,10) minimum is 128. The alternatives, up to an invertible affine coordinate map, are:
* w128: x₁x₂x₃, highest rank 3;
* w192,224,240: x₁(x₂x₃+⋯+x_{2μ}x_{2μ+1}) for μ=2,3,4, highest rank 5,7,9;
* w224: x₁x₂x₃+x₄x₅x₆, highest rank 6.
The ranks refer to the codimension of the contraction annihilator of the fully polarized cubic, not to a quadratic rank. The listed active coordinate dimensions are exact: monomial contractions are independent, and for the second form the contraction is v₁ times a symplectic bilinear form on the paired variables plus the product of the root linear form with the contraction of that symplectic form; all coefficients vanish only if every active coordinate of v vanishes. For a midweight w≥256 we allow every rank 3 through 10; rank0 additionally allowed only for w=512 or w=512−2^(9−s), s=1,…,5, the quadratic/affine spectrum (character square calculation). This deliberately overestimates the alternatives. Weight0 has rank0.

For frequency-cell origin u_z, the Walsh transform of the function W(u_z+v), v∈rad M, in the radical coordinates has values Σ_{x∈S∩(y+U)} (−1)^(u_z·x). Therefore its absolute value is at most actual S occupancy of the physical affine U-coset y+U; at y=0 it is exactly F₁(z). A Fourier support subspace of dimension j lifts to a physical subspace of dimension j+2. Let A=|S∩U| and E=Ση, and let
B=min(4−A, {1 if E=0; 2 if E=1 or 2; 3 if E=3}).
Every nonzero physical U-coset has occupancy at most the second bound (three points entail all three distinct U pair directions); the preimage of a single frequency character direction is a three-space cap4, so its one external U-coset has occupancy ≤B. All needed small-dimensional caps are known or previously proven: dimension5 ≤7, 7 ≤12, 8 ≤18, 9 ≤24 (Czerwinski–Pott, On large Sidon sets, https://arxiv.org/html/2411.12911v3#S6.T2), 11 ≤46 from the old fixed result.

For a normal form f of density δ=w/1024, put X=mean(Wf). Fourier Parseval gives the following bounds |X−δF₁|≤numerator/denominator:
* Rank3/minimum weight: (7−A)/8. Fourier coefficients have absolute 1/8 on a three-dimensional support.
* Rank5,7,9 of type II: (C−A+(2^μ−2)B)/2^(μ+2), where C=12,24,46. The root-direction Fourier magnitude is (2^μ−1)/2^(μ+2); all other nonzero-in-support magnitudes are 1/2^(μ+2). This follows by writing the Boolean sum of the pairs as (1−(−1)^Q)/2; Q has normalized bent spectrum ±2^-μ in its paired variables, and multiplication by the root bit duplicates the coefficients with factor 1/2. The full-support physical occupancy is ≤C, and the heavy external fiber contributes ≤B. Coordinate changes and translations only permute characters or their phases.
* Rank6/type I: (46−5A)/32. The two pure three-dimensional supports have nonzero coefficients at magnitude 3/32 and combined dimension-6 support at all other nonzero coefficients magnitude 1/32. This follows by expanding f=f₁+f₂−2f₁f₂ for the two independent cubics. Their physical lifts contain U, so the pure external occupancies total ≤14−2A, and full external occupancy ≤18−A.

### Finite integer check and its precise conclusion
The verifier enumerates all a∈{0,1}⁴ with |a|≤3 and all η with η(0)=0 and the actual within-U pair flags. Its triple ranges obey the bounds above. It only asks about a(0)=1 or τ(0)>0. It applies the quartic identity at 0 and the other three quadruple intervals. For each of the four cells every one of the four palette multiplicities is recovered *exactly* by Lagrange inversion of moments 0..3, removing the single W=77 contribution in cell 0, and must be a nonnegative integer. In either palette ρ=1 at slots 0 and 2 and ρ=0 at the other slots; principal 77 has ρ=0. The sum 1024X is computed directly from counts and may be complemented by subtracting from 1024F₁. The four cells must share a common allowable contraction rank after the Fourier inequalities.

Running the sibling file verify.py with Python 3 gives zero survivors with the strong fiber bound and checks the ten-record weak-bound diagnostic. When the heavy fiber estimate is weakened to the cap4 bound alone (B=4−A), 10 records survive. All have a=0000, η=0110, τ(0)=6, cell 3 spectrum (88,392,104,440) and common rank5. For these, f=ρ at cell 3 (w=192), F₁=0 and X=(−15·88+104)/1024=−19/16. The true fiber bound B=2 gives |X|≤(12+2·2)/16=1, ruling them all out. This is a useful positive diagnostic of the last decisive inequality.

Thus the center is also addable in the hyperbolic case.

## 5. Nonzero radical restriction and the maximum-45 threshold

### The missing −15 criterion

Let U=(common kernel of all linear coordinates on which q depends)^⊥ in physical space. Its dimension is r for q zero on its radical and r+1 otherwise; in the latter case choose q=Q(z₁,…,z_r)+z_{r+1}. Every frequency coset on U's annihilator has size n=4096/|U|. For a(x)=1_S(x), η(x) the indicator of a distinct pair summing to x, and τ(x) the number of unordered distinct triples summing to x, the first three W moments on a tag z are F₁=â, F₂=77+2η̂, F₃=229â+6τ̂, with unnormalized transform on U.
If q(z)=1, its palette W=[−15,−7,1,9] has normalized first-bin multiplicity
count(−15)/n=(28−28â+η̂−τ̂)/512.
One can check this by the Lagrange cubic with roots −7,1,9 and the exact moments above. The total multiplicity of bins −15 and 1, divided by n, is (−96â−12η̂−4τ̂)/512. If the −15 bin is absent, substitute τ̂=28−28â+η̂ into this nonnegative quantity: it is then (â−η̂−7)/32. Therefore â−η̂≥7 at each real q1 tag with no −15. There is no principal-frequency exception because q(0)=0.

If q is nonzero on its radical and rank M=2, dim U=3. Take the real frequency coset z given by the unique nonzero radical q1 tag, represented by a radical character on physical U. It has no −15 by the previous geometry. Let A± be the counts of real S points in its sign sides on U, and E± the counts of occupied distinct pair directions in its sign sides on U. We have η(0)=0 and the negative side has four possible directions, so E₋≤4. All pairs of the real A₊ points, and all pairs of the real A₋ points, have positive sign and must be distinct: E₊≥C(A₊,2)+C(A₋,2). Thus
â−η̂ = A₊−A₋−E₊+E₋ ≤ 4+(A₊−C(A₊,2))−(A₋+C(A₋,2)) ≤ 5.
This contradicts 7. No sampled numerical data or RM classification is needed in this radical-nontrivial rank-two branch.

### The maximum-45 threshold
With σ(z)=(−1)^q(z), let K be its normalized inverse transform on U. Summing the missing-bin rule on every q1 tag (now every such tag has no −15) gives
a(0)−Σ_x K(x)a(x)+Σ_x K(x)η(x) ≥ 7(1−K(0)).
Indeed Σ_z (1−σ(z))â(z)=|U|(a(0)−Σ_x K(x)a(x)), and similarly for η with η(0)=0. For quadratic polar rank r>0, elementary Gauss sums give K=0 outside one real r-dimensional affine subspace, and K takes exactly signs times 2^(−r/2) on it. In coordinates adapted to the radical the sum cancels unless the radical component matches the linear term, and on the remaining nondegenerate r-dimensional part the squared Gauss magnitude is 2^r before normalization (square and sum over differences). Because Σ_x K(x)=σ(0)=1, the total positive mass is (2^(r/2)+1)/2, regardless of Arf type or whether 0 lies in the support.

If a(0)=0, the left side is ≤positive mass+s₂(r)·2^(−r/2), using the actual affine r-flat supporting K. If a(0)=1, η(x)≥a(x) for x≠0 by the real distinct pair {0,x}; the same side is ≤1−K(0)+positive mass. The rank-two case has already been excluded; for r=4 or6 the displayed bounds give strict contradiction:
- r4: right ≥7·(1−1/4)=21/4; left ≤5/2+6/4=4 if a(0)=0 and ≤1+1/4+5/2=15/4 if a(0)=1.
- r6: right ≥7·(1−1/8)=49/8; left ≤9/2+9/8=45/8 if a(0)=0 and ≤1+1/8+9/2=45/8 if a(0)=1.

The exact small Sidon caps s₂(4)=6 and s₂(6)=9 are summarized in Czerwinski–Pott, On large Sidon sets, Table 2 (https://arxiv.org/html/2411.12911v3#S6.T2). Thus an actual max11=45 case requires r≥8. The hypothetical size-77 case itself remains open.


## Reproduction and references

Run `python3 verify.py` (Python 3.10 or later). It uses the standard library and exact integer or rational arithmetic. It checks the finite spectra and the hyperbolic integer enumeration, not the previously fixed geometric/coding inputs or the Reed–Muller theorem.

- T. Kasami and N. Tokura, [On the weight structure of Reed–Muller codes](https://doi.org/10.1109/TIT.1970.1054545), IEEE Transactions on Information Theory 16 (1970), 752–759.
- I. Czerwinski and A. Pott, [On large Sidon sets](https://arxiv.org/html/2411.12911v3#S6.T2), Table 2 for small-dimensional caps.
- D. B. Jaffe, [Optimal binary linear codes of length ≤30](https://doi.org/10.1016/S0012-365X(99)00135-1).
