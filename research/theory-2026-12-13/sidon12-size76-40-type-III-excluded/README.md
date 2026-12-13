# Type III is impossible in the nonconstant, positive, empty-Z chart

Assume a binary Sidon set of size 76 in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at the nonzero radical element, split 36+40, projected 40-side rank two, λ=1/8, Z empty and L nonconstant. We exclude **Type III of the [two-partition theorem](https://github.com/mxym/math/blob/b12894a26d1865d08642d50b3069dd43a650f4c3/research/theory-2026-12-13/sidon12-size76-40-nonconstant-two-partitions/README.md)**. We do not rule out Types I and II, nor do we change the unconditional upper bound.

The last allocation has low sizes 8+16, high sizes 8+8. A small calculation solely on the projected lists suffices. No assumptions of independent character sign choices or independent offsets for different tests are required.

## 1. Exact input

Use the [common high pair geometry](https://github.com/mxym/math/blob/1634bc0d75a73ca1289c17ab3b4adfd128b69ae2/research/theory-2026-12-13/sidon12-size76-40-type-III-high-pair-geometry/README.md), including its earlier size reductions. Write U,V,H,G for the four lists of projected coordinates in the six-space K. These names refer to cells here, not full-section transforms. Their two-bit labels are 00,01,10,11; U,V are the low cells, H,G the high cells. Entries are indices, so equal projections do not erase multiplicity. For each list X write M_X=∑ xxᵗ over the binary field, F_X(t)=∑ (−1)^t(x) for the ordinary Walsh sum, and P_X(x) for the number of unordered pairs of distinct indices of X of sum x. Cross lists use one index from each cell.

* U has size eight and affine direction D of dimension four. Its moment is the same rank-two matrix as that of V, with image plane N containing the nonzero linear part T of L. The sixteen entries of V are uniform modulo D: a nonprincipal frequency annihilating D gives ordinary magnitude eight on U, forcing V to vanish there.
* H and G are injective eight-lists. Each is the union of two affine planes whose directions sum directly to A, the common four-dimensional image of M_H=M_G. Their nonzero affine annihilators r and s are distinct and form a basis of A⊥. Write z=r+s. Then r(T)=s(T)=1 and z is nonzero. Their combined pair parity on K is z(x); the parity of H by G cross sums is the indicator of one of the two affine halves normal to z.
* By [projected occupancy](https://github.com/mxym/math/blob/ffd93177f65da3fcae5755227fe54bcf472d77d5/research/theory-2026-12-13/sidon12-size76-40-positive-repeat-cut-identities/README.md) the total projected coincidences are one or three. All pair counts at zero label difference are odd, including at zero, and all those at nonzero label difference are even. At any nonzero x with zero label difference the sum of the four internal counts is [at most five](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md). For nonzero label difference the capacity is eight by the eight possible original lifts. The ordinary transform of all 40 projected entries with labels takes values 0,±8 at every nonprincipal frequency. In particular ∑ F_X(t)²≤64 at every t≠0 by taking the four label extensions.

The proof is by an exhaustive cover of necessary conditions. It is harmless to keep more rows than would satisfy the marked sign data. A common linear transformation on K sends moment images covariantly and frequencies by the inverse transpose. Adding a constant plus a linear function of the two label bits to the projected coordinate translates the four lists by four vectors with XOR zero, and conversely every such set of translations is allowed. It permutes the frequencies or adds common phases in the full ordinary test, and permutes K positions within each label-difference test. The even sizes and zero sums make the moments translation invariant. In all normalizations these actions transport the other cells, their common r,s,z data and the remaining signs together. Nothing requires an independent normalization of two lists already fixed.

## 2. Reducing the low sixteen to quartets (pilot.cpp)

Use integer bit coordinates D={0,…,15} and N={0,1,2,3}, writing plus for XOR in K. The [local models](https://github.com/mxym/math/blob/282ef274e204aeedcb1465f6ddd5efc827a3d2d4/research/theory-2026-12-13/sidon12-size76-40-empty-half-local-models/README.md) and the dimension-four conclusion of the high pair geometry give the alternatives

    0: U = (0,1,4,5,8,9,14,15),
    1: U = (0,1,2,3,4,4,8,8).

In case 0 use the common pair displacement as 1; the four starts modulo this line form an affine basis. Translate and send their three other classes to 4,8,14 modulo 1. Their XOR is 2 modulo the line, giving the displayed N. In case 1 the direction of the four-point plane is N and the two doubled positions are independent modulo N after translating the plane to N; they can be sent to 4,8. In both cases the stated moment is immediate.

Write elements of V as (x,j) in D plus a two-bit quotient, with four entries over each j. Put bⱼ equal to the XOR of their four x coordinates. The sum of V gives ∑ bⱼ=0, and its moment has image in D, so the two mixed columns give ∑ j₁ bⱼ=∑ j₂ bⱼ=0. Hence **all four bⱼ are the same vector b**. In particular comparing just the D by D moment in the program suffices when constructing lists with that common b: all mixed terms vanish and the quotient block is zero by the fourfold multiplicities.

Since H,G have no coincidences and U has zero or two, V has an odd number, necessarily one or three. If b=0 each quartet with a repetition must have two doubles or four equal entries, both contributing even pair counts. So b≠0. A quartet is now either four different entries, one double and two singletons, or one triple and a singleton. The respective internal coincidence costs are 0,1,3. The quartet cost patterns are therefore

    case 0: (1,0,0,0), (3,0,0,0), (0,1,1,1);
    case 1: (1,0,0,0).

For each fixed nonzero b enumerate multisets (0,x,y,b+x+y) in sorted order and retain the lexicographically least sorted translate. This covers every translation orbit, since the least translate contains zero. There are 7,7,1 representatives at costs 0,1,3. As an independent check controls.py begins with all unrestricted four-element multisets on sixteen values, takes all sixteen translates and checks the counts at each b.

Here is why the four representatives can be used simultaneously.

1. Every permutation of the four quotient values is affine, since the affine group on the binary plane acts faithfully and has size 24. Apply its linear part to the quotient, leaving D pointwise fixed, and implement its constant by a label translation applied to V and one high cell. This fixes U. We may order the cost pattern as above and sort the three same-cost representatives.
2. A shear adding a linear map of the quotient bits into D, plus a D translation at the V label and one high label, still fixes U. It can prescribe any three shifts on the V quartets at labels 0,1,2 of the quotient (an affine basis). Thus the first three quartets can be taken exactly as their representatives. **The fourth still has a free translation o∈D**, and the program tries all sixteen values. It retains precisely the correct moment. In fact changing o alters that moment by obᵗ+boᵗ, with kernel ⟨b⟩, so there are at most two choices. There is no omitted independent quartet phase.
3. These operations have transported the not-yet-chosen high lists and their frequencies into the same coordinates. The next step computes z anew in those coordinates and retains every necessary ordered role for r,s.

There are 84 unordered triples with repetition from seven representatives. The number of shape tuples per b before trying o is therefore (7+1+7)·84=1260 in case 0 and 7·84=588 in case 1.

## 3. Low-list gates and high frequencies

Since the total parity on K is one, P_U+P_V modulo two must be 1+z. The values on the six basis directions determine z; require z≠0 and all 64 values to agree. The low cross histogram has the same parity as the high cross histogram because the label differences coincide; require its parity to be a constant plus z. Require P_U(x)+P_V(x)+z(x)≤5 for nonzero x and the ordinary two-cell energy at most 64 for nonzero t.

Try every r with 0<r<s=r+z. This orders the two high cells by their actual annihilators: swapping the two high labels while fixing the low labels is an affine permutation of the label space. Both r and s must give zero ordinary coefficient on both low lists, since at each one a high ordinary peak occurs. Require also that r not annihilate N, since r(T)=1. This last condition is only a necessary test, not a choice of T.

The output pilot.log contains a pass line for every retained low row and a summary for each case and b. A pass line lists case, b, cost-pattern index (in the above order), o, z, the sixteen V entries, then R and the allowed r values. The totals are:

| stage | case 0 | case 1 |
|---|---:|---:|
|shape tuples over all b|18,900|8,820|
|moment-matched tuples with o|4,464|2,142|
|nonzero z and internal parity|4,416|2,100|
|low cross parity|4,416|2,100|
|five-pair test|1,224|556|
|low energy|132|16|
|rows admitting r|66|16|
|rows with r,s specified|336|96|

## 4. High pair in the same coordinates (physical.cpp)

Fix r,s from one such row. Then A=ker r∩ker s. For H the two supporting planes have ordered directions P,Q in A with direct sum A. Their relative offset y modulo A satisfies r(y)=0, s(y)=1. Take the first integer y giving these values. Every such H is a translate of

    P ∪ (y+Q).

Indeed the physical offset differs from y by a member of A, which is a sum of one vector in P and one in Q. Adjust the base points within the two planes by these two vectors. The same construction for G interchanges r,s. This enumerates all ordered decompositions: of the 35 planes in A there are sixteen complements per plane. Group the 560 ordered choices by their actual six-coordinate moment tensor. In each high role this gives 28 keys, each with 20 choices; match only identical keys. Hence there are 11,200 high pairs per specified r,s.

With U,V fixed, translating **both** high lists by the same vector is still allowed (a linear shear of the label bit separating high from low). Take H as displayed, leaving G translated by a single completely free δ∈K. No second phase is chosen at any other test.

First require the internal five-pair bound for the four lists. Then test ∑ F_X²≤64 and ∑ F_X divisible by eight for t≠0. The latter is independent of δ since each F_X is divisible by four. For any position with all four coefficients nonzero their magnitudes must all be four. Their signs must have negative product: positive product would be a label character up to common sign on four labels, giving a full coefficient of magnitude sixteen. Negative product conversely gives magnitude eight on each label extension. A translation of G changes this product by (−1)^t(δ), hence the bit-mask test intersects exactly these conditions on the same δ over all positions.

For every surviving δ, at each of the three nonzero label differences the two cross histograms must sum to an even count at every position. For example at the first difference these counts are

    C_UV(x) + C_HG(x+δ),

where C uses the untranslated representatives. The other two choices pair U with H or G. When the translated list occurs in the first histogram the program simply indexes x by x+δ instead; the test still uses all 64 positions and the same δ. The parity gate leaves no cases, so the subsequent capacity-eight test is redundant.

| stage | case 0 | case 1 |
|---|---:|---:|
|matched high pairs|3,763,200|1,075,200|
|all internal capacities|188,928|160,128|
|ordinary energy and parity|13,824|192|
|pairs admitting a phase|13,824|0|
|actual allowed shifts|110,592|0|
|even cross counts|0|0|

This contradiction excludes the last allocation and finishes the Type III claim.

## 5. Independent terminal and replay

The calculations concern only projections to the eight bits K plus the two label bits. The file physical.rows contains every input to the phase gate: each trial line has the case, zero-based low pass-row number, r,s, then 40 projected K values in U,V,H,G order before the final shift. These are necessary-condition candidates, not verified full lifts or counts of inequivalent objects.

The separate literal.cpp does not use the sign-product formula or the paired cross-histogram implementation. At each of all 14,016 trials it appends the label bits, tries all 64 literal shifts on the last cell, computes the ordinary Walsh transform of the full 256-position **multiplicity** table, and checks the 780 unordered pairs for every shift surviving the transform. Of 884,736 shifts in case 0, 774,144 fail on spectrum and the remaining 110,592 all fail cross parity. All 12,288 in case 1 fail on spectrum. The small controls independently check individual failures, including trial zero, shift 34, passing the full spectrum but giving three pairs in direction 64. They also recheck each low output's moments, quartets and list of root pairs.

With Python 3 and g++ supporting C++17, run:

    python3 -BS replay.py

This checks the manifest, recompiles in a fresh temporary directory, and matches all four outputs byte for byte, including the raw trials and zero exit statuses. Keep assertions enabled.

## Archived verifier

```
printf '%s  %s\n' c64ef9667018f7b5014fb8c95f0249341eb1e5ac992ddab0d62b50d117dcd34e sidon12-size76-40-type-III-excluded.zip | sha256sum -c
unzip sidon12-size76-40-type-III-excluded.zip -d sidon-iii-replay
cd sidon-iii-replay
python3 -BS replay.py
```
