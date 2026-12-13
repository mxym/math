# The two five-dimensional partitions in the nonconstant positive chart

Keep the hypotheses of the [positive chart parity theorem](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md): a 76-point Sidon set in binary dimension twelve, width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8 and Z empty. Suppose the common affine function L is **nonconstant**. We classify two coupled partitions of the signed frequencies. This is a necessary condition, not an exclusion of the nonconstant case.

## 1. The partitions and the high positions

Use the notation of the cited theorem. The positive sign indicator on K* is p=(1+s)/2. The six-dimensional sign s is quadratic and nondegenerate and has sum eight. Write J:K*→K for its polar matrix, ŝ(x)=8(−1)^Q(x) for the unnormalized transform. The quadratic form Q has zero constant term and polar pairing B(x,y)=⟨J⁻¹x,y⟩ by shifting the frequency by J⁻¹x. Put

    L(t)=c+⟨t,T⟩,      U={t: ⟨t,T⟩=0},      z=J⁻¹T,      Sⱼ={t:L(t)=j}.

Here T≠0. The restriction of the polarization of p to U is an alternating form P of rank four and radical ⟨z⟩: the orthogonal complement of U for the original form is exactly this line and z lies in U. Regard P as a map U→U*. Its image is the annihilator of z. Use any origins to identify each Sⱼ with U.

As in the parity theorem, gᵢ=vᵢ/4 modulo two are the parity functions of the four ξ-weighted 40-side cells. They are quadratic, with polar matrices Mᵢ given by the second moments on K. Define

    Aᵢ=gᵢ|S₀,              Dᵢ=(gᵢ+p)|S₁

over the binary field. The one-sets of the Aᵢ partition S₀ and those of the Dᵢ partition S₁, allowing empty parts. Indeed ∑gᵢ=1+2pL as integers; on S₁ adding p modulo two replaces three ones by one whenever p=1. For each i the two polar matrices differ by the same P.

Here is a common location constraint. The only cell magnitudes are 0,4,8 by ∑(vᵢ/4)²=1+2k and the counts of odd cells. The sets Hᵢ={t:|vᵢ(t)|=8} are disjoint. Their union H lies in the positive set, since k=0 at negative positions. When a cell has magnitude eight, gᵢ=0 there; hence Hᵢ is outside Aᵢ on S₀, inside Dᵢ on S₁. We have

    |pL| = 16+4(c+Q(T) mod 2),            XOR H = z.

In fact the first formula follows by character expansion. For the second sum vᵢ²=16gᵢ+64·1_{Hᵢ} over i and invert on K. For the signed within-cell counts ℓ⁻ this yields

    40δ₀+2ℓ⁻=16δ₀+(1/2)widehat{pL}+widehat{1_H}.

The [occupancy lemma](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) gives odd ℓ⁻ everywhere, including at zero. Writing ε=(−1)^c gives

    widehat{pL}(x)=16(δ₀(x)−εδ_T(x))+2((−1)^Q(x)−ε(−1)^Q(x+T)).

Consequently widehat{1_H}(x) is congruent modulo four to 2(1+c+Q(T)+⟨x,z⟩). Subtraction from the value at zero gives XOR H=z. In particular H has even intersection with each half, since z annihilates T and |H| is even.

## 2. Three types of paired partitions

Up to simultaneous relabeling the possible part sizes and polar structures are as follows. The row notation concerns the two **frequency partitions**, not the four physical cell sizes. For a rank-two alternating matrix R write E=im R for its normal plane; it determines R since the field is binary. On im P use the nondegenerate pairing induced by the inverse of P: pair Px and Py by ⟨Px,y⟩.

**Type I.** All eight parts have size eight. For each label the two normal planes are nondegenerate orthogonal complements in im P. In either partition all four normals coincide, or there are two different normals each used twice.

**Type II.** The sizes in order are (12,0,8,12) and (0,12,12,8). The polar matrices are respectively

    (P,0,R,P+R),            (0,P,P+R,R),

where R has rank two with a totally isotropic normal plane in im P.

**Type III.** The A partition consists of two complementary rank-four parts and two empty parts; D is empty at the first two positions and complementary of rank four at the other two. All nonzero polar matrices equal P. Each complementary pair has sizes 12+20 or 16+16. In particular g₁+g₂=1+L and g₃+g₄=L as Boolean functions.

In Types I and II all eight indicators are constant along z in their own half. Thus

    gᵢ(t+z)+gᵢ(t) = e L(t),                Mᵢ z = e T,

where e=1 for |pL|=16 and e=0 for |pL|=20. Indeed the derivative of p along z is constant on S₁; it reverses the sign there precisely for a balanced restriction, since rank four on the five-space has nonzero bias when constant on its radical.

## 3. Proof of the classification

On a five-space a nonzero quadratic Boolean function has weight at least eight, with equality only for the indicator of an affine three-flat. This follows by summing its sign on the radical, then using the nondegenerate quadratic sum. A rank-four function has weight 12,16 or 20. For empty parts in one half, the corresponding opposite parts have polar matrix P. There are at most two such empty parts; and if one half has any, the other must have an empty part too, since four nonempty parts all have size eight.

If a half has two empty parts, their opposites are disjoint rank-four indicators with the same polar matrix P, so their sum is affine. Its weight is at least 24 and hence 32. This forces Type III.

Suppose next that both halves have exactly one empty part. Their empty labels are different since P≠0. In either half, a rank-four part opposite the empty part has weight 12 or 16 (two other parts have size at least eight). Weight 16 is impossible: that function flips along z, and the two other parts would each be an affine three-flat. The direction of any such flat where the rank-four function is zero must be totally isotropic and hence contain z, a contradiction. So in each half the three nonempty sizes are 12,8,12.

Let R be the polar of the size-eight A part, the other nonempty A polars being P and P+R by summing all four. The remaining D polars are then P+R and R, forcing the indicated different positions for the two size-eight parts. The direction annihilating E=im R is a totally isotropic three-space for P as above. It contains z, so E⊆im P. Modulo ⟨z⟩ this direction is a Lagrangian plane (a maximal totally isotropic plane), and its image under P is E by dimension. Thus E is totally isotropic for the inverse pairing, proving Type II.

It remains to consider no empty parts. The sizes are all eight. The polar matrices for each label are two rank-two matrices summing to P. Their images therefore have direct sum im P; in a combined basis the two alternating pairs give a block diagonal matrix for P, proving the complementary nondegenerate plane assertion of Type I.

Within one partition every two normal planes meet nontrivially: otherwise the two prescribed restrictions of a frequency to their normals could be extended simultaneously, contradicting disjointness. Their span has dimension at most three. To see this, take two distinct planes meeting in a line. If a third misses that line it belongs to their three-space as it must meet both. No plane through the line outside the three-space can then meet the third. If instead all contain that line, different planes require opposite assignments on it, allowing at most two distinct planes.

For two or more distinct normals the span thus has dimension three in im P, so all the opposite normals contain its perpendicular line. Again different normals through that line require opposite assignments on it. Therefore there are exactly two distinct normals on either side, and in either partition each occurs twice: on their intersection line each of the two half-space values must receive sixteen points, eight per flat. This proves Type I, including the claimed invariance along z in Types I and II.

## 4. Rank and weight information

In Type I, if |pL|=16 then all four Mᵢ have rank four and all gᵢ have weight 24. If |pL|=20 then exactly one Mᵢ has rank two and its gᵢ has weight 32; the other three have rank four and weights 24.

Indeed on S₁ put rᵢ=|Dᵢ∩{p=1}|. Then wt(gᵢ)=16+|pL|−2rᵢ. At size 16 the derivative along z gives rᵢ=4 for every i, and the rank-two restriction on U extends to rank four because Mᵢz=T. At size 20, the restriction of p to each Dᵢ has polar rank two by the nondegenerate normal plane, constant along z. Thus rᵢ=2 or 6, and their sum 20 forces one value 2. Weight 24 requires rank four since the rank-two restriction can increase by at most two.

For rᵢ=2 the restricted function gᵢ on S₁ has weight 24 and polar the same rank-two matrix as Aᵢ. It is therefore constant on that matrix's radical, as is Aᵢ of weight eight. This common three-dimensional radical is then a radical on the entire six-space, giving rank two. This proves the assertions.

In Types II and III every cell with Aᵢ=0 has rank at most two: its gᵢ is divisible by L in the Boolean algebra, with affine quotient as seen in coordinates using L as one bit. This does not assert the converse.

## 5. Controls

Run python3 -BS controls.py with assertions enabled and compare controls.log. Small Boolean examples on both sizes exercise Type I with one or two normals, Type II, and Type III with either pair balanced or not. Every example checks quadraticity and the integer count of ones at each of 64 positions. Entries in the log are (A size, D size, rank M, weight g). The final loop checks the Fourier congruence for all 126 nonconstant affine rows in one nondegenerate sign model. These are controls of the partition algebra only; none is asserted to have admissible physical cell lifts.
