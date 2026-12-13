# Type III: no low 4+12 or low 8+12, hence two high eights

Assume the [nonconstant two-partition hypotheses](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md): a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. Suppose the partitions have **Type III**. Call cells with Aᵢ=0 low and the other two high, regardless of physical sizes. We prove that the high sizes must be 8+8. Neither this remaining possibility nor Types I and II are excluded here.

The coordinates on the 40-side are a two-bit label, a six-bit projected position in K, the two bits of W and a further lift bit along g. We keep all multiplicities. Below a positive character means a character of W other than the marked ξ. We use the [positive chart facts](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md): each cell has size divisible by four and zero sum through its W coordinates, and on positive sheets the full transform is 0 or ±8 except for the principal value 40. Thus at a fixed K frequency t the four cell transforms Fᵢ are divisible by four and the sum of the Fᵢ/4 is even. By orthogonality over the four label extensions ∑Fᵢ²≤64, with the sole exception of the trivial W character and t=0.

## 1. A nonconstant half on each positive nontrivial sheet

First suppose the low sizes are 4+12. We use the [preceding common-direction result](https://github.com/mxym/math/blob/bc9b06e7d1055dd6118d7eea09df003934b38d16/research/theory-2026-12-13/sidon12-size76-40-type-III-low-four-twelve/README.md), §§1–4. In its simultaneous coordinates the low cells are

    N=(0,1,18,19),   Y=(0,8,4,13,2,10,6,15,32,33,48,49).

W is zero on N and the negative ξ signs on Y are at indices 0 and 4 (zero-based). The ordinary low parities Fᵢ/4 mod 2 sum to t(3) as a Boolean function of t. The high cells both have size twelve and together have exactly one within-cell pair of equal projected K values; its ξ product is negative.

Let η be either nontrivial positive character, and f the negative η mask on Y. Its weight is even. Changing the trivial sheet to η leaves the plane unchanged; the sum of the two low parities becomes

    b + t(k),       b=wt(f)/2 mod 2,       k=3 + ∑_{i:fᵢ=1} Yᵢ.      (1)

Here K addition is bitwise XOR. Indeed wt(f+e)=wt(f)+wt(e)−2 wt(f∩e) for the evaluation row e=(t(Yᵢ))ᵢ.

In fact k is nonzero for **both** choices. Consider the four pairs of displacement 2 in Y. The common coordinate label on bits of values 4 and 8 is indicated in the last column, as an integer retaining just these two bits:

| indices | points | label |
|---|---|---:|
|0,4|0,2|0|
|1,5|8,10|8|
|2,6|4,6|4|
|3,7|13,15|12|

The ξ products are all positive. Since η and ξ determine a W value, for each η product there are only two possible actual directions, corresponding to the two g bits. Sidon forces two pairs of each η product. The 4,8 bits of k in (1) are just the XOR of the two labels with negative η product: the last four entries of Y and the constant 3 have zero in both bits. The labels are distinct, so this projection is nonzero. This test is unaffected by a residual affine shear on W: adding a linear function on K and a cell constant changes all four products by the same factor, and complementing the selected pair of labels does not change their XOR. Equivalently the sum k is the linear part of the combined low parity, unchanged by translating the common frequency origin.

## 2. The forbidden signed count

Choose the nontrivial positive character η giving **positive** product on the unique high coincidence. Exactly one works: the two nontrivial positive characters have product ξ, and ξ is negative on this pair. Continue to use this same η for all four cells.

The two high parities also sum to (1). On its 32 positions of value one, one high coefficient has magnitude four and the other is zero: the latter is divisible by eight, and a nonzero such value would exceed the total energy bound. There is no principal exception on this nontrivial W sheet. Let ℓ_H^η(k) denote the sum of η products over unordered pairs of projected direction k **within the two high cells**, excluding any cross-cell pairs. Orthogonality on this half gives

    16·32 = 32(24 + 2 − 2(−1)^b ℓ_H^η(k)).                          (2)

Indeed the diagonal contributes 24, the positive coincident pair gives 2, and the only other contributing direction is k. If b=0 the half has t(k)=1 and the required signed count is +5. If b=1 the half has t(k)=0 and the required count is −5. Neither is possible. At this nonzero direction each sign of η has only two W values and two g choices per value, at most four actual pair sums. This rules out low 4+12.

## 3. A two-coordinate obstruction for low 8+12

The Type III low polar matrices coincide since the two marked parities sum to L. Call the common matrix M=∑ yyᵗ, using K coordinates in either cell. Its rank is at most two since each low parity vanishes on a half. Write D for the affine direction of the eight-list and d=dim D. Its augmented columns (1,y) have rank d+1, and the augmented Gram matrix has zero first row and column by even size and zero sum. Sylvester gives 2(d+1)−8≤rank M≤2, covering ranks zero and two, including repetitions. Thus d≤4. Also im M⊆D by translating the eight-list into D, which preserves its matrix.

Every nonzero t∈D⊥ gives ordinary magnitude eight on this list. Hence the twelve-list must vanish in ordinary transform at every such t, i.e. it projects uniformly to K/D. If d≤3 the denominator 2^(6−d) cannot divide twelve. If d=4 each of the four two-bit values occurs three times. The mixed second moment counts the value 11, so is one over the binary field. But the twelve-list has the same matrix M, which projects to zero modulo D. This rules out low 8+12.

## 4. Allocations

In either high cell the polar restriction to T⊥ has rank four. Thus a four-cell can never be high: its four augmented columns have a nontrivial all-ones dependency by zero sum and even size, so even the augmented Gram matrix has rank at most three. For low 8+8 use [the prior two-low-eight obstruction](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md), §2 and its cited [16+8 case](https://github.com/mxym/math/blob/83ecb4bf45ea5c89966be826b8a4c3c08ce5b097/research/theory-2026-12-13/sidon12-size76-40-type-III-two-low-eights/README.md).

| sizes | low | high | status |
|---|---|---|---|
|12,12,12,4|12+12|12+4|high four impossible|
|12,12,12,4|4+12|12+12|§§1–2|
|12,12,8,8|8+8|12+12|prior two-low-eight obstruction|
|12,12,8,8|8+12|8+12|§3|
|12,12,8,8|12+12|8+8|not excluded here|
|16,8,8,8|8+8|16+8|prior 16+8 case|
|16,8,8,8|8+16|8+8|not excluded here|

## 5. Controls

Run python3 -BS controls.py and compare controls.log. This checks the twelve explicit local lifts in the common-direction result, including their 120 distinct pair directions, both choices of nontrivial positive character, all 64 evaluations in (1), invariance under residual shears, both half signs in (2) and the two-coordinate count. Only the low cells are present in the lifted controls; they illustrate why an additional condition involving the high cells was needed. The proof does not depend on exhaustiveness of these controls.
