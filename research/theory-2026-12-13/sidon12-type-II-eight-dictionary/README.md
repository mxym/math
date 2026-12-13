# A common-coordinate dictionary of the Type II eight-lists

Use the six frames and the hypotheses of the [Type II frame proof](https://github.com/mxym/math/blob/8c4c4800e5f3d776bd02c0e25cca2390b8419b8c/research/theory-2026-12-13/sidon12-type-II-two-plane-reduction/README.md): size 76 binary Sidon in dimension twelve, affine width at most 45, nonzero sum g, polar rank ten, q(a)=0 at its nonzero radical element, a 36+40 split, projected 40-side rank two, λ=1/8, Z empty, L nonconstant and Type II. Frame parameters (c,a) below use the separate four-bit parameter a and the order H,N,C,D of that proof.

For each remaining individual size-eight slot we give actual projected lists in K up to translation, for its fixed binary moment M, together with all even ξ sign masks up to complement giving its specified parity and placing all its marked peaks in the positive locus p=1. This is **single-cell data**; lists or sign masks are not claimed to be compatible between cells or to admit full lifts. In particular this is not an exclusion of Type II.

## 1. Rank two without a prescribed extra direction

Write R=im M, a two-plane in the physical six-space K. The rank bound and the repeated-case argument in §5 of the frame proof give affine dimension four for a rank-two eight-list. That argument uses no special relation of R to the distinguished vector T: any two doubles in a three-space outside a plane would have difference in its direction, exceeding the [five-pair bound](https://github.com/mxym/math/blob/3eb7fc29c82bbbe87c3dfc37905e38d52e1a58db/research/theory-2026-12-13/sidon12-size76-40-five-pairs-and-two-low-eights/README.md). All affine directions contain R because the zero-sum, even list can be translated without changing its moment.

There are 35 such four-dimensional directions D: they correspond to two-dimensional subspaces of K/R, numbering 15·14/(3·2). We do not assume T is inside or outside any one of them.

**Injective case (three per D).** The augmented dependency code has dimension three and contains the all-ones word. Each of its six other nonzero words has weight four because complementary weights two and six are impossible. In a generator starting with ones the remaining two-bit columns have all three nontrivial character sums zero and thus each occur twice. Any two of the four pairs form a dependency, hence all pairs have one common displacement d. If the four starts are yⱼ, then

    M=dvᵗ+vdᵗ,                 v=∑ⱼ yⱼ.

Consequently d is a nonzero member of R and v mod d is the unique nonzero class of R/⟨d⟩. In D/⟨d⟩ the four starts form an affine basis with this fixed sum. There are 8·7·6·4/24=56 affine bases without ordering, their nonzero sums equally distributed by linear symmetry. Translations act freely because an invariant four-set under a nonzero shift would have sum zero. The eight bases of any fixed sum therefore form a single translation class. A concrete choice of starts is 0,x,y,x+y+v with x,y independent modulo R. We include all three d choices.

**Repeated case (twelve per D).** The same frame proof shows there are two doubles outside a plane, and the remaining four entries form the plane. Its moment has image R. Translate that plane to R. The two double positions must occupy two different nonzero classes of D/R by affine dimension. There are three unordered choices of the two classes. Order those classes by their smallest representatives and translate by a member of R to place the first position at its representative. This leaves four possible positions for the second. All are included; signs do not fix this ordering.

This gives 35·15=525 templates before the marked test. In particular a positive or negative sign on a double is not assumed.

## 2. Other ranks

For rank four we use the geometry in [the eight-cell templates, §2](https://github.com/mxym/math/blob/ad3c0ae0167112baca0612a464de1df012689ac0/research/theory-2026-12-13/sidon12-size76-40-type-I-eight-cell-templates/README.md), **without** the Type I sign or T conditions. Here are the geometry-only reasons. An injective eight-list spans at most five dimensions by the augmented Gram bound, and cannot span four by the four-parallel-pairs argument above. Its two nonconstant complementary dependencies give two planes of independent directions, whose tensors sum to M. Their directions span im M; the relative offset is outside it. Ten unordered complementary orthogonal splittings and three nonzero offsets modulo im M suffice. Indeed any offset change inside the sum can be absorbed into the two plane origins under translation. A repeated list leaves six distinct points with zero sum on removal of a double, as deletion of a second pair would leave rank at most two. Their direction is im M by the sum and rank. They form a six-cap unique up to translation for fixed M: the 720 permutations preserve its sole full dependency and act affinely, with distinct symplectic linear parts since a nonzero translation would repeat a difference. These exhaust the 720 symplectic maps, so the linear part of any fixed-M equivalence can be cancelled. Add two copies of any one of 64 positions, including positions already occupied. This gives 94 raw templates.

For rank six use §6 of the frame proof. All 36 ordinary parities are translates of the marked parity by positions where the marked parity vanishes. Each gives a 28-edge label set. For adjacent edges e,f use those two and all their common neighbors except e+f; adjoining zero to this star gives the translated list. The rank-zero eight-slot at (c,a)=(1,0) was already excluded by the uniformity and half-Parseval obstruction in that proof; it is not processed as a new local exclusion.

## 3. Signs and actual output

Use bit t for frequency t and the frame coordinates of the cited proof. For each list Y in its given order take every even mask on the eight indices with last bit zero (overall flip is irrelevant). Compute

    v(t)=∑ⱼ (−1)^(fⱼ+t·Yⱼ).

Keep the mask if v(t)/4 mod 2 equals the actual gᵢ in the common coordinates and every |v(t)|=8 has p(t)=1. Keep a list when at least one mask passes. Translating the list only multiplies v(t) by a character, preserving both tests. The dictionary has retained all sign masks for the chosen ordering even at repeated points. Nonzero internal pair counts are at most five, also checked on each retained list.

The table gives numbers of projected lists in the four positions. Each position is counted separately; these are **not** counts of joint placements.

| c | a | H | N | C | D |
|---|---|---:|---:|---:|---:|
|0|0|20|450|73|12|
|0|1|12|450|73|20|
|0|2|12|450|77|16|
|1|0|10|–|438|76|
|1|1|10|438|81|76|
|1|2|10|438|75|12|

At ranks two, four and six the respective list counts with position multiplicities are 2,745, 492, 92 and the numbers of marked rows are 10,382, 924, 92. In pilot.log each row line gives c,a, slot index, list index, the eight K coordinates, then pairs sign-mask:peak-mask. Indices start at zero. The cell summary gives c,a,slot, rank, parity weight, raw and retained list counts, mask count and list counts by 0,1,2,3 coincidences.

## 4. Reproduction

Run python3 -BS replay.py with assertions enabled, Python 3.10+ and a C++17 compiler on an x86 host with population count. It checks SHA256SUMS, rebuilds the dictionary in a fresh temporary directory and compares both logs and exit codes.

The Python test independently generates the plane pairs, cap and repeated placements at rank four. At rank two it generates the four-spaces from pairs of cosets and tries all four-start choices of the correct sum, collapsing translations. It compares entire sets of translation classes, not just counts. At rank six it checks the required count from the positive zero positions of gᵢ and verifies distinct classes, moments and markings. All parities are checked at zero and six basis vectors after fixing the polar from the actual moments; the difference is affine. The Python peak sets are evaluation masks up to complement. For the first retained row of each processed slot, check.log also gives a literal positive example: frame and slot, eight entries, sign mask and peak mask. The script recalculates all 64 signed values directly on those controls.

Reproduction archive: `sidon12-size76-40-type-II-eight-dictionary.zip`, SHA-256 `4941099c4a6b30e4a22cd92c329bdbb11f8f8ea842a533c1a55103622e333eb6`.
