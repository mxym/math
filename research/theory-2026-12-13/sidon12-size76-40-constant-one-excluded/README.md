# Exclusion of the constant-one positive chart by projected pair parity

Assume a binary Sidon set of size 76 in dimension twelve with affine hyperplane width at most 45, nonzero sum g, polar rank ten for the second-weight bit on g⊥, q(a)=0 at the nonzero radical element, split 36+40, and **rank two on the projected 40-side**. In the [positive chart](https://github.com/mxym/math/blob/46f7eb2c50f0007057efe773e271195080c002cf/research/theory-2026-12-13/sidon12-size76-40-positive-high-parity/README.md) suppose **λ=1/8 and Z empty**.

**Then the common affine function L cannot be identically one.** This closes only the constant-one branch in these hypotheses. It does not exclude nonconstant L or change the global upper bound.

## 1. Domain

Keep the [constant-one partition notation](https://github.com/mxym/math/blob/ba85260baf9fbd4bd3a06c7afe0cc5c08ce9acc5/research/theory-2026-12-13/sidon12-size76-40-constant-one-partition/README.md). Arguing by contradiction, suppose L=1. The partition theorem excludes sizes 12,12,12,4. The [sixteen-cell exclusion](https://github.com/mxym/math/blob/550197075f84d8d362f8142a48a6b7450a25bc39/research/theory-2026-12-13/sidon12-size76-40-constant-one-no-sixteen/README.md) excludes 16,8,8,8. We treat the remaining sizes 12,12,8,8.

Write X=ker(a)/⟨g⟩, W the image of the 40-side moment there, X=Y⊕W, Y=K⊕B, where K has dimension six and the label space B has dimension two. We use indices throughout. In particular a K-coordinate appearing twice is not a single point. The four cells have zero X sum. We need these [occupancy facts](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md):

* The number of pairs identified in Y is one or three. In particular no K-entry in one cell has multiplicity above three.
* On Y the unordered pair histogram of the 40-side has parity exactly the indicator of K, including at zero. At any nonzero projected direction there are at most eight pairs by Sidon, since the fiber of the original projection has size eight (the W and g bits). Thus at a nonzero point of K the **sum of the four within-cell counts** is odd and at most seven.

Use the [fourteen-position coordinates](https://github.com/mxym/math/blob/169bd02b7e4f00eb0717e6f9e4c0699b196033ea/research/theory-2026-12-13/sidon12-size76-40-constant-one-fourteen-positions/README.md) and the [six-position restriction and dictionary](https://github.com/mxym/math/blob/0ed664ccede41018954b6ec4d4437de892f35443/research/theory-2026-12-13/sidon12-size76-40-constant-one-six-positions/README.md). Bit pairs (0,1),(2,3),(4,5) are interchanged by J; the quadratic form Q is the sum of the three bit products. The positive set on K* is Q=0, with indicator p. Cell i has selector flat Dᵢ with normal plane Eᵢ=⟨x,y⟩ and moment Mᵢ=J+xyᵗ+yxᵗ. Write rᵢ=|Dᵢ∩{Q=0}|. The only required rows are as follows, in the order used by six.py. A pair of digits denotes the allowed low three bits of the frequency, and a single digit in row 0 the allowed low two bits. C denotes size twelve.

| row | selector labels | sizes | r in that order |
|---|---|---|---|
|0|0,1,2,3|88CC|10,10,10,6|
|1|01,24,35,67|88CC|12,10,6,8|
|2|01,24,36,57|88CC|12,10,6,8|
|3|04,15,27,36|88CC|10,10,10,6|
|4|04,15,27,36|8C8C|10,10,10,6|
|5|04,16,27,35|88CC|10,10,10,6|

## 2. Local signed test for twelve entries

An individual list Yᵢ of twelve K values affinely spans K by the nonprincipal trivial-sheet bound. Its binary sum is zero. By the cited dictionary the local relaxation has 30 affine types. For a prescribed M of rank four or six the counts modulo translation are 152,176 or 151,648 respectively. The ranking by affine type and the multiplicity factors in that theorem matter: completeness here is checked separately for each type.

In anchor.py take these three local models, writing vectors as integers in bit coordinates:

| r | plane basis | selector values there | rank M |
|---:|---|---|---:|
|6|16,32|1,1|4|
|10|16,32|0,0|4|
|8|4,16|1,0|6|

The supplied seed.py is unchanged from the six-position proof. For each of its representatives, anchor.py takes bases of covectors reducing the source and target moments to alternating standard blocks followed by the radical. If b and c denote the two matrices of basis rows, map y to c⁻¹by. The new moment is checked directly. For each rank we then generate translation classes by a subset of the transformations

    y ↦ y + ⟨n,y⟩ v,          v=Mn,

and at rank four the two elementary shears on the unused last pair of coordinates. For every transformation T the script checks the involution condition and TM=MTᵗ, hence TMTᵗ=M. The two incidence masks in signed.cpp are the multiplicities modulo two and the entries of multiplicity at least two. They specify the list even with a tripleton. To normalize translations, move a point of the second mask to zero if that mask is nonempty, otherwise a point of the first, and take the least resulting mask pair. This criterion is invariant under translation and compares actual translates. The search closes the generator images of each representative. There is no need to assume the chosen generators give the whole stabilizer: all images belong to the required orbit, and **each** count equals the independent orbit size from the six-position theorem.

Let e(t) be the 12-bit evaluation of a linear functional t on this list. The negative-chart character ξ on W gives an even sign row f on its indices, because the X sum is zero. For the signed coefficient v and parity g_f,

    v(t) = 12 − 2 wt(f+e(t)),           g_f(t)=v(t)/4 mod 2.

Necessarily g_f=p+1_D over the binary field, |v|≤8, and |v|=8 only on D∩{Q=0}, by the partition theorem. We do not require the existence of a compatible W lift. In particular signs at repeated K-entries are not identified, nor is their product assumed positive. Only the projected multiplicities are used for the global coincidence budget.

The rows e(t) and the all-ones row span a seven-dimensional space of even words. Killing seven pivot coordinates gives 16 even representatives s for the quotient. Every f up to overall sign is s+e(u) for one such s and u∈K*. For any even f,

    g_f(t)+g₀(t) = wt(f)/2 + ⟨t, XOR_{j:fⱼ=1} yⱼ⟩             (mod 2),

by expanding wt(f+e(t)). The target g and g₀ have the same polar M. If w is the linear part of their difference, the condition on u is therefore

    Mu = w + XOR_{j:sⱼ=1} yⱼ.

All solutions are taken, not just one: at rank four a consistent system has four. The constant term 1+wt(f)/2 must be g(0). On g=0 positions require weight six unless a magnitude eight is permitted; on g=1 positions disallow weights zero and twelve. These tests are sufficient for the stated local filters because the parity equality already holds identically. A translation in K changes v only by a character factor, preserving these filters.

| r | input translation classes | lists retained | sign rows retained, modulo overall sign |
|---:|---:|---:|---:|
| 6 | 152,176 | 19,050 | 59,370 |
| 8 | 151,648 | 24,352 | 50,176 |
| 10 | 152,176 | 25,270 | 76,510 |

The sign counts are for indexed entries, not orbits under permutations of identical entries. The subsequent test retains a list once if it admits at least one of these sign rows.

## 3. Common coordinates

For each target selector in the table, six.py gives a symplectic matrix G from the appropriate local model and the frequency correction α. It explicitly checks the pairing, the inverse transpose F=JGJ, and

    Q(Ft+α)=Q(t),           t∈D_model ⇔ Ft+α∈D_target

at all 64 frequencies. Thus the physical lists Gy with signing corrected by adding ⟨α,Gy⟩ give exactly the transported local tests. Conversely inverse transport recovers a local sign choice for any genuine list. Only the unsigned Gy are needed henceforth. This is a bijection onto a dictionary in **fixed target coordinates**, not a license to change a single cell after placing the others.

For each eight-cell take the dictionaries of §4 of the fourteen-position theorem. At r=10, for A=im M we use the ten splits into orthogonal symplectic planes with the specified offset, and the unique six-point class in A with a double in any of sixteen positions of the indicated other coset. The six-point set is chosen by taking the six-point level of Q on A, with the moment checked. At r=12 start with the origin, a basis and its sum, normalize the moment and close under the transvections above modulo translation. All 36 required classes occur. In all cases the moment and sum are verified on physical coordinates. The partition theorem allows a coincidence in at most one eight-cell; here the eight-cell coincidences are single doubles.

Denote the two twelve-lists by A,B and the two eight-lists by C,D in their respective table order, now using these letters for actual lists. Relabel their four labels by 0,1,2,3 in this order, possible since every permutation of the label two-space is affine. To check simultaneous positions we need only one aggregate translation z∈K of D. Indeed a common translation and a linear shear from the two label bits into K remove the offsets of any three cells (the three labels are affinely independent); the remaining offset is the XOR of all four. These changes preserve label differences, the parity condition (K is stable), the local sign tests and the trivial-sheet spectral condition since the four label extensions are permuted up to common sign. We test all 64 z, not individual offsets for different label differences.

## 4. The two keys and the final test

For each list i let Fᵢ(t) be its ordinary Walsh sum, fᵢ=Fᵢ/4 mod 2, and hᵢ the mask of nonprincipal frequencies of magnitude eight. Let cᵢ(x) be its unordered within-list pair counts, ρᵢ=cᵢ(0) and Pᵢ=cᵢ mod 2. These two bitmaps fᵢ,Pᵢ do not depend on translation. We require

    XOR fᵢ = 0,          XOR Pᵢ = the all-ones mask.

Indeed the first follows from divisibility by eight of the total trivial-sheet transform, including at zero, and the second is the projected occupancy parity on K. For any fixed C,D and any bucket of A, these equations specify exactly the bucket of B. The code loops over every entry in both matching buckets and requires ∑ρᵢ≤3.

For nonzero t the four extensions on the trivial sheet are 0 or ±8. The four-character squared-sum identity gives ∑Fᵢ(t)²≤64. Thus a magnitude eight in any cell requires zeros in all the others. This test, denoted energy, is applied to C,D already before bucket lookup, together with the at-most-one small coincidence. We then require ∑cᵢ(x)≤7 for every nonzero x in K as justified in §1.

At the remaining frequencies with four magnitudes four, their signs must have negative product. Otherwise they are, up to a global sign, one of the four label characters, giving magnitude sixteen at an extension. Conversely a negative product gives only magnitudes eight; at two active fours no sign condition is needed. Translation of D multiplies this product by (−1)^⟨t,z⟩. We keep precisely the z satisfying **all** these equations. At the zero frequency the sizes cause no such equation.

Finally for a pair of lists U,V put b(U,V) equal to the parity mask of their cross sums, counting indices. With τ_z the XOR translation, the required vanishing outside K reads

    b(A,B) = τ_z b(C,D),    b(A,C) = τ_z b(B,D),    b(A,D) = τ_z b(B,C).

The code matches these masks on the same domain of shifts, using τ_z²=1. All candidates fail. A later optional cross-capacity filter is therefore not used by the conclusion.

| row | C,D pairs | matched and ∑ρ≤3 | energy | within cap | nonempty sign solutions | actual shifts | pass all three parity equations |
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|100|129,274,080|69,120|69,120|69,120|371,520|0|
|1|520|20,479,040|15,264|15,264|10,464|16,800|0|
|2|520|10,046,176|3,648|3,648|1,392|1,968|0|
|3|100|130,781,184|19,968|18,240|4,800|17,856|0|
|4|140|72,331,648|2,304|2,304|2,304|2,304|0|
|5|140|72,950,488|672|672|240|504|0|

The last test is also reproduced without the bucket or convolution code. On each of the 88,320 positive sign inputs, direct.cpp re-evaluates the ordinary four label sums for both possible shift signs at each nonzero t, checking the entire 64-bit solution mask. For all 410,952 actual shifts it then enumerates the 780 unordered pairs of the literal forty indices in eight bits. For every tested list and shift there is at least one odd count somewhere outside K. The output gives, for each row, the first physical list before the final shift (low six bits in K, last eight entries to be shifted) and that list's allowed shift mask. It also checks all 186,056 listed local sign rows directly against their marked model, including the moment and high positions. These are checks on the reported inputs and outputs; the coverage proof is the dictionary and generation argument above.

## 5. Reproduction

In a fresh extracted directory with Python 3.10 or later, GCC with C++17 and assertions enabled:

    sha256sum --check SHA256SUMS
    python3 -BS replay.py

This creates a new raw directory, compiles the programs, requires zero exit codes and checks byte identity of the stage logs and controls. RAW-SHA256 binds the larger regenerated files:

* edges.txt is the earlier basis exchange tree. sigs.txt gives r, type ID, twelve model entries, sign mask and high mask in that order.
* six.txt specifies the two linear transports per row by r, six basis images and α, followed by the two eight-cell dictionaries, each with its length first.
* trial0.txt through trial5.txt each give the zero-based indices of A,B,C,D and the complete allowed shift mask, bit z corresponding to offset z. In each twelve-dictionary read the distinct lists in order of first occurrence for its r in sigs.txt, then apply the listed linear map. The six pass files are empty.
