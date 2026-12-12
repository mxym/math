# Centered maximum-46 Sidon 77 sets cannot have ambient polar rank four

**Zhang, Yongxian.** December 12, 2026.

**Theorem.** Suppose a binary Sidon set S⊂F₂¹² has 77 points, maximum affine eleven-width 46, and contains its own total XOR. Its centered binomial phase does not have polar rank four. This says nothing about the missing-center rank-four branch, or about remaining ambient ranks six and eight.

## 1. Sign and origin conventions

Translate S by its total XOR. Since 77 is odd, the total XOR is now zero, and the theorem assumes 0∈S. Put C=S\{0}. For a frequency u let k(u) be the number of S points hit with value1, W(u)=77−2k(u), q(u)=k(u)/2 mod2, and σ(u)=(−1)^q(u). The centered XOR makes k even, and the polar form β of q has matrix M=Σ_{s∈S} ssᵀ. Its radical is R. We use the [fixed upper-77 and actual A30 inputs](https://github.com/mxym/math/blob/b9fd9463aefa0dad791bada0a265e98a59016cf0/research/theory-2026-12-11/sidon12-size77-polar-rank/README.md): every genuine H46 contains a genuine A30; 46-hyperplanes have W=−15 and none of their normals is in R. Two genuine H46s through an A30 differ by a genuine H45 normal in R, whose q is zero. In particular every W=−15 belongs to a tag containing at least two such frequencies.

Assume rank β=4. Write R₀=ker(q|R) and U=R₀^⊥ in physical space. A tag is an actual affine frequency coset of R₀. Let m=|U| and N=4096/m. Choose canonical active coordinates u of dimension four in cases H/E (trivial radical phase, hyperbolic/elliptic) or five in case R (nontrivial radical phase, with hyperbolic active part and an added phase coordinate). This last normalization is possible by adding the radical phase coordinate to active lifts. Let K be the normalized Fourier inverse of σ, on U. Its nonzero values are ±1/4 on a true affine four-flat, with ten plus and six minus, and K(0)=1/4,−1/4,0 respectively. There are m₁=m(1−K(0))/2 q1 tags, respectively 6,10,16. In case R choose the physical phase coordinate as bit 4 (the fifth coordinate); K is supported on its 1-side.

Let η indicate actual pair differences of the genuine 76-point puncture C. Its values are 0/1, and η(0)=0. Set E=4(K*η)(0), the sign-sum of actual C-pair directions on the kernel support. Thus E≤9 in H (positive origin is unavailable) and E≤10 in E/R. In a q1 tag u let w_u be the weight of ρ_u=(k−2q)/4 mod2 on the tag, and λ_u the number of its W=−15s. Write λ=Σλ_u and W₁=Σ_{q1} w_u.

The two exact identities are
```
λ = 158 − 208 K(0) − 2E;
λ_u = w_u/4 + N(6 + η̂(u))/128;
W₁ = 248 − 448 K(0) + 8E.
```
For the first, use the signed quartic in actual W:
```
W⁴−4W³=(106+48σ)W²−(220+96σ)W−1041−1104σ
        +32440320·1_{u=0} +49152·1_{W=−15}.
```
The term 49152 is specific to genuine −15s, not a generic sign count. The normalized unsigned first four inverse moments at 0 are 1,77,229,17633 because 0 actually belongs to S and there is no true zero triple. The normalized signed first and second moments are (K*f_S)(0) and 77K(0)+2(K*η_S)(0). Since η_S−f_S=η−δ₀ (the puncture is at the actual center), the identity at 0 reads 16717=14821+2496K(0)+96(K*η)(0)+12λ.

For the second, on the four q1 values −15,−7,1,9, the polynomial W²−2W−63 takes values 192,0,−64,0. The ρ1 slots are exactly −15 and 1. Summing on that genuine tag gives 256λ_u−64w_u = 2N(7−f̂_S(u)+η̂_S(u)) = 2N(6+η̂(u)). Finally Σ_{q1}η̂(u)=−(m/2)(K*η)(0), and Nm=4096, yielding the last formula.

## 2. The common cubic and the true minimum-support alignment

In each tag choose common coordinates v on R₀. The integer expansion of k(u+v) is a sum of affine binary evaluations. A squarefree coefficient of degree j≥1 in v is a multiple of 2^(j−1), multiplied by the relevant signed true point sum. On a tag k−2q is everywhere divisible by four, so all its integer multilinear coefficients are divisible by four (Boolean-cube Möbius inversion). It follows that ρ is of degree at most three. Its degree-three coefficients, after dividing by four and reducing mod2, are unaffected by the tag origin u, since the signs of the genuine point contributions disappear mod2. Equivalently all tags have the same third difference, an alternating trilinear form. Its contraction rank means the codimension of the common annihilator. A nonzero alternating three-form cannot have contraction ranks one or two. Rank four is impossible too: a three-form on a four-dimensional quotient is contraction of a volume four-form with a vector, and that vector is in its radical.

We use [Kasami and Tokura, *On the weight structure of Reed–Muller codes*, IEEE TIT 16 (1970), 752–759](https://doi.org/10.1109/TIT.1970.1054545); see their [indexed abstract](https://cir.nii.ac.jp/crid/1870302167870395904) and the restatement of the two forms in [Carlet and Solé, *The weight spectrum of two families of Reed–Muller codes*, Discrete Math. 346 (2023), 113568](https://doi.org/10.1016/j.disc.2023.113568). The applied range is strictly below twice the cubic minimum, on dimensions 7 and 8. The minimum N/8 is a product of three independent affine forms and has contraction rank three. Every other nonzero weight below N/4 has weight at least 3N/16 and contraction rank at least five: the independent monomial sum has contraction rank six, and a root variable times a sum of μ≥2 independent paired quadratic monomials has rank 2μ+1, as is seen by contracting the root and pair coordinates. Therefore if the common contraction rank were at least five, W₁ would be at least 6·48, 10·48, or 16·24, exceeding respectively 208,440,328 from §1. Only ranks zero and three remain.

In common contraction rank three every tag is nonzero. Every nonminimum tag has weight at least N/4. All minimum tags have true support an affine coset of the **same** subspace J⊂R₀, of codimension three. Choose shared quotient coordinates v₁,v₂,v₃ on R₀/J. The support on a minimum tag is exactly vᵢ=sᵢ(u).

Here is why those offsets are affine in the actual active tag, rather than independent unknown choices. Let v_j,v_k be coordinate directions, and let D_jk be the actual S points evaluating 1 on both. The coefficient of the coordinate monomial v_jv_k in integer k(u+v) is −2Σ_{s∈D_jk}(−1)^{u·s}. After division by four its parity is a constant plus Σ_{s∈D_jk}u·s, because |D_jk| is even (β vanishes on R₀). This is affine in u. In the minimum word ∏ᵢ(vᵢ+1+sᵢ(u)), that coefficient is exactly 1+sᵢ(u) for the remaining index i. Simultaneous affine alignment thus follows by a *linear* change of active lifts by vectors in R₀/J, and one common offset v₀∈R₀ remains. The phase q does not change.

Put L=J^⊥ in the actual physical space. It has dimension 7 in H/E and 8 in R. Define Ĝ(u)=Σ_{x∈S∩L}(−1)^{(u+v₀)·x} using the new active lifts. On an actual minimum tag, averaging W on its support yields from its two ρ1 slots
```
Ĝ(u)=1−16λ_u/w_u = −9−η̂(u).
```
This equality is exact by physical character orthogonality on J. The apparent fractional average is a signed sum of actual S points. The phase (−1)^{v₀·x} is trivial on U, so, in coordinates L=U⊕F₂³, it depends only on the three extra physical coordinates.

## 3. Trivial radical phase

First suppose the common cubic tensor vanishes. In any q1 tag whose weight is zero, η̂=−6 by §1. There is at most one such tag in the four-dimensional active dual: if two distinct nonzero characters both had η̂=−6, each of their negative halves would contain (|supp η∩U|+6)/2 of the used directions. The intersection would then contain at least six, but two distinct negative halves in four dimensions intersect in only four sites. All other quadratic weights are at least N/4=64, contradicting W₁≤208 (H) or ≤440 (E).

We are in common contraction rank three.

**H.** All six q1 tags must have weight 32, since one nonminimum weight would give total ≥224>208. Hence W₁=192 and E=7. Sum the exact minimum-tag equation in §2 over those six tags: the right side is −54+2E=−40. The center contributes +6. At nonzero active label the six-character sum has absolute value 2 by the explicit quadratic Gauss sum, while at active label zero it equals 6. The zero-label fiber in L is three-dimensional and has at most four actual points inclusive of the center; L is a seven-flat with at most twelve points. So the left side is at least 6−3·6−8·2=−28, a contradiction.

**E.** Let B be the actual set of minimum q1 tags and k=|B|. Since W₁=360+8E≤440 and each nonminimum adds at least 32 above minimum, 7≤k≤10 and E≥4(10−k)−5. Put a_x=Σ_{u∈B}(−1)^{u·x} on U. If p,n are the true counts of η on the positive and negative kernel sites (excluding zero), then p−n=E. A lower bound for Σ_{u∈B}η̂(u) is the sum of the p smallest a_x on the positive sites and the n smallest on the negative sites. The bundled check compares the resulting upper bound on −9k−Ση̂ to a valid physical lower bound for Σ_{u∈B} Ĝ(u), as explained in §4. It includes all 3,311 (B,p,n) profiles and both signs of the physical extra character, with smallest gap 12.

## 4. Physical capacity used in both integer comparisons

The small affine caps in dimensions 2,3,6,7,8 are respectively 3,4,9,12,18; see [Czerwinski and Pott, *On large Sidon sets*, Table 2](https://arxiv.org/html/2411.12911v3#S6.T2) (the dimension-2 and dimension-3 bounds also follow immediately by counting pair differences). Let a_x denote the current coefficient for actual points of label x. The center contributes a₀. We discard other nonnegative contributions for a lower bound. If the extra phase is trivial, only labels with a_x<0 can contribute negatively; their fibers are affine 3-flats, so at most four per fiber. Selected distinct pairs within these fibers all have physical directions in the same three-space, so Σ binom(m_x,2)≤7. This is a genuine global pair-direction budget, not a per-fiber heuristic.

If the phase is nontrivial, at every label only one phase half contributes negatively. Its phase bit is s=1 if a_x>0 and s=0 if a_x<0; these are physical affine 2-flats, at most three selected points per label. All within-selected-fiber pair directions now lie in the same physical 2-space, so Σ binom(m_x,2)≤3. Phase-zero and phase-one ambient halves of L each have dimension dim L−1. The center lies in phase zero, so the respective quotas for other points are 8/9 in the elliptic seven-flat and 11/12 in the radical eight-flat. The whole-flat global caps leave at most 11 or 17 noncenter points.

The verifier maximizes the magnitude of the negative contributions over precisely these necessary integer quotas, retaining the true a₀. All true point sets are covered; it does not claim any integer allocation is geometrically realizable. Its recursive step at each label chooses an integer between zero and that label's quota, subtracts its whole-flat and phase quotas, and subtracts its actual binomial pair cost. In the stronger filter below it also debits actual combined-sign quotas. This supplies an exhaustive elementary dynamic program, without an optimizer.

## 5. Nontrivial radical phase: contraction rank three

There are 16 q1 tags and minimum weight 16, so if d are nonminimum, W₁=248+8E forces d≤4 and E≥1+2d. Thus B consists of at least twelve actual minimum tags, aligned as in §2. The distinguished q1 tag r=(0,0,0,0,1) is a whole coset of actual ambient radical normals, so λ_r=0. Consequently η̂(r)=−6−w_r/4. Its value is at least −16. If r is a minimum tag then w_r=16; otherwise w_r≥32, w_r≤40, and it is divisible by four by this identity, so 32,36,40 is a safe full list regardless of surplus weight classification. If w_r>32 it uses an extra at least four of the aggregate W₁, strengthening E≥2+2d.

K is supported on the physical phase-one label half of U. For real counts p,n of η on its positive/negative sites and z on the phase-zero half excluding zero, the exact equations are
```
E=p−n,       p+n−z=6+w_r/4.
```
The verifier takes the respective p,n,z lowest a_x from those exact three lists, upper bounding the target in §3, with no choice of protective values omitted. It enumerates every B-size complement of size at most four.

If r∈B, then Ĝ(r)=+1: the actual ρ-support has no −15s in the radical tag. Its sign on a physical term is (−1)^{ε+s}, where ε is the active physical phase coordinate and s is the extra phase bit. The center contributes +1, so the noncenter counts of the two signs agree, and their total is even and at most sixteen. Each combined sign thus has at most eight. We may in the comparison add back an integer b after replacing a_x by a_x−b(−1)^ε; the true weighted sum has not changed because Ĝ(r)=1. The program tries b=−8,−6,…,8. This uses only a known true scalar equality, not an assumption on any other frequency. The basic phase quotas and even total suffice except for 180 necessary end profiles, and the true combined-sign quotas exclude all those too. The 14,134 sign-labeled integer profiles are all excluded; the smallest certified gap is 2. The 36 option is deliberately retained and included in the final counters.

## 6. Nontrivial radical phase: contraction rank zero

Every ρ is now quadratic or lower. In seven variables its possible weights are exactly among 0,32,48,56,64,72,80,96,128, by ordinary quadratic Gauss sums; a weight-32 word has rank-two polar form and support an affine codimension-two flat (complete its single quadratic pair, with no independent radical linear part). The distinguished actual radical q1 tag r has λ_r=0 as before, so its weight is 0 or 32 and η̂(r)=−6 or −14.

A true η mask consists of two 16-bit side masks (D₀ excludes 0, D₁ is unrestricted), with |D₀|−|D₁| equal to this value. `rank0.cpp` enumerates all 44,352,165 masks with difference −6 and all 465 masks with difference −14. For each active q1 tag it uses the actual Walsh η̂ and the scalar identity λ_u=w_u/4+6+η̂(u). We require 0≤λ_u≤w_u, λ_r=0, and λ_u≠1 by the genuine A30 partner. A zero weight forces η̂=−6. The bounded subset-sum program uses all allowed quadratic weights, with target W₁=248+8E, without merging geometrically inequivalent masks. Exactly six masks survive; all have E=9, W₁=320, precisely six q1 tags with η̂=−6, and ten with η̂=0. All six former weights must be zero and all others 32, by the target and the minimum nonzero weight. The latter have actual λ_u=14.

For every one of these six literal masks the six zero tags impose five independent conditions on affine functions of the five active coordinates. The single nonzero affine function ℓ vanishing on them has constant bit 1 and phase-coordinate coefficient 1; it equals 1 on the other ten tags. This is checked directly in `verify.py`, not via an assumed orbit. As in §2 all quadratic coefficients of the actual ρ_u are affine in u. They vanish on the six zero tags, so they must all be multiples of this same ℓ. The ten weight-32 words therefore share the same rank-two polar form, and their support directions share a kernel J of dimension five in R₀. Here L=J^⊥ is seven-dimensional. Each of the ten support averages of W is 1−16·14/32=−6, so the sum is −60. The center contributes +10.

The ten supports' codimension-two offsets need not be affine. Their **parities** do suffice. For any direction v_j∈R₀ let D_j be the actual S points evaluating 1 on it. Its cardinal is divisible by four because q(v_j)=0, and its XOR is Mv_j=0. The coefficient of v_j in the integer expansion of k is Σ_{s∈D_j}(−1)^{u·s}. Dividing by four modulo two gives |D_j|/4−|{s∈D_j:u·s=1}|/2, a quadratic function of the active tag u because that set's evaluations have even sum and its binomial phase is quadratic. Restrict to the q1 graph whose phase coordinate is 1 plus the hyperbolic quadratic on the other four labels. A polynomial of degree at most two in the five labels becomes degree at most three on the four graph inputs, so its sum mod2 over them vanishes. Since the six zero words have all linear coefficients zero, each of these coefficients sums to zero over the ten live tags. In the two active support coordinates the two offsets differ from the corresponding other linear coefficient by a constant 1, which also sums to zero over ten. Every linear combination of the two offset bits thus has even parity over the ten tags.

The ten active tags lie in the **linear** four-space ℓ=1 (the constant term of ℓ is 1). Their XOR is zero; their 16 unsigned character sums are one +10 and otherwise ±2, verified from the six literal masks. On L, project the active physical five-space along the single nonzero annihilator of this four-space, and keep the two extra physical coordinates. Each resulting physical label has two lifts, all with the same nonzero difference. Genuine Sidon permits at most one doubly used projected label.

On the zero extra coordinate, noncenter projected character sums have absolute value 2 (the center's other lift, if present, is +10). On any nonzero extra coordinate, the character sums are signed by a true combination of the two offset bits. Both the signs and the character restricted to the ten tags have even negative parity (the latter because their XOR is zero), so every resulting value is 2 mod4. The sum of their squares across the 16 characters is 16·10=160. Relative to base sixteen values of squared magnitude 4, there is budget 96, hence either one magnitude 10 or exactly three magnitudes 6, all others magnitude 2. In each of these three nonzero extra slices the total possible negative bonus beyond magnitude 2 is therefore at most 12. The at-most-one repeated projection can add at most another 8. The true seven-flat has at most 12 points including the center, so the total ≥10−2·11−3·12−8=−56>−60. This excludes the last rank-zero branch.

## Reproduction

```sh
sha256sum -c SHA256SUMS
python3 -B -S verify.py
g++ -O3 -std=c++17 rank0.cpp -o rank0
./rank0
```

The first program checks the stated integer capacities and six-mask geometry, and the second rebuilds the exact exhaustive pair-mask list by literal bitset operations. They do not require numerical optimization or a special solver. The verified inputs used for H46/A30 and small-dimensional caps are cited above. No noncentered candidate is excluded by these calculations.

See the [scoped independent audit](AUDIT.md).
