# Balanced octads and low station loads in two coherent ordinary families

Zhang, Yongxian

Use any two disjoint families of ordinary 016 axes, oriented with real product +2 within each and with zero product between families. A word is a subset of the labels whose binary support indicators (99 bits, one per site) sum to zero over the binary field; equivalently each site lies on an even number of selected axes. Require an even number of labels in each family. An octad is such a word with eight selected labels.

* At any station rank, both projections of the word space are injective. Each octad is split **4+4**, has at most two sites of multiplicity four and no higher multiplicity, and gives at least **16 genuine unoriented 028 axes** disjoint from the within-family differences.
* For a configuration of 17+17 or 18+16, let z be the number of sites missed by both families. If the even-even word space has dimension at least 13 there are at least **26 − 3z/2** octads; at dimension at least 12 the lower bound is **5/2 − 3z/4**. One may round each up and also retain the bound of 14 at dimension 13.
* At station rank 42 with 34 ordinary axes and a Fano, **at least one octad is compulsory**. In the 17+17 case there are at least 272+16=288 genuine 028 axes. In the 18+16 case there are at least **two** octads and at least 273+32=305 genuine 028 axes. The [earlier physical Fano theorem](../2026-12-24-no-orthogonal-fano/#from-eligible-roots-to-all-physical-fano-fields) implies that this is the only Fano axis at this rank. No feasibility is claimed.

## The binary space

For a putative strongly regular graph with parameters (99,14,1,2), in the rational minus-four space take the primitive integer lattice L: its rank is 44 and its determinant is 9 times 7 to the Seidel rank, by the [point-Gram determinant theorem](../2026-12-22-point-gram-square-minors/README.md). Every vector has coordinate sum zero, so the lattice is even. Its reduction L/2L embeds in the physical 99 binary coordinates by primitivity, preserving the polar form. The nonsingular quadratic form is q(x)=x²/2 modulo 2. Its Arf invariant is zero at rank 42. Here is a direct discriminant check. In a symplectic basis lifted modulo eight, split off successive nonsingular two-dimensional blocks by orthogonal elimination (their determinants are odd), with diagonal 2a,2b and odd off-diagonal. Each determinant is −1+4ab modulo eight. A change of basis contributes an odd square, equal to one modulo eight. The full determinant is 1 modulo eight, and the number of blocks is even (22); hence the sum of the block Arf invariants ab is even.

The minus-four residual quadratic space modulo seven at rank 42 is an anisotropic plane: the ordinary neutral field pairing reduces there and is the ordinary dot product modulo seven, as in the [rank-42 bucket theorem](../2027-01-02-rank42-ordinary-heavy-bank/README.md). Each Fano f has norm 14, hence zero image; only one such axis is needed here. The Hoffman 22-ends C are the seven-point signed shores with their fifteen blind sites. The two ends overlap in the fifteen blind points, by the [physical Fano description](../../four-root-exclusion/README.md). In particular this uses actual configurations, not a presumed extension with a fixed marking.

For each end C the vector 9·1_C−2·1 is a neutral integral minus-four field with norm 1386 and mod-two support C. Its mod-seven image is zero by anisotropy, so C·u is divisible by seven for every ordinary signed field u. Each shore of u meets C in at most five by the [Hoffman five-cap](../2027-01-02-hoffman-ordinary-shore-cap-five/README.md); hence C·u=0. Alternatively a putative absolute value seven would produce the impossible charge-two cost-24 shell. Thus all ordinary supports in L/2L are orthogonal to the two ends. Their quadratic values are zero and their mutual polar products zero in the [two-bucket configurations](../2027-01-02-ordinary-orthogonal-eighteen-seventeen/README.md): here the bucket sizes are 18+16 or 17+17, the within-bucket real products are +2 after orientation, and the cross products are zero.

Already for **one** Fano, its two end reductions have quadratic value one and mutual polar product one. They span an anisotropic plane. The remaining 42-space is of minus type, so a totally singular subspace has dimension at most 20 (a totally singular half-space gives a hyperbolic basis). The binary support rank is therefore at most 20. Among 34 labels the space of relations has dimension at least 14; imposing the two family parities leaves at least 12 dimensions. This is the rank-specific input, not needed for the octad structure.

## Unrestricted word space

If a,b are the selected multiplicities, half the sum of the corresponding oriented signed fields is an integral vector of norm [a(a+7)+b(b+7)]/2. It has coordinate sum zero, so its norm is even. For a,b even, this forces a+b divisible by four. The following physical statements apply to any such even-even word.

## Physical restrictions on a word

Within each coherent bucket two fields meet in exactly one positive-positive and one negative-negative site. The [no-light intersection classification](../2027-01-02-all-rank-ordinary-no-light-pair/README.md) already gives this except for an intersection consisting solely of two same-shore sites. That exception is excluded, at every rank, by the [complete pure-red result](../2026-12-28-allranks-pure-red-two-edge-complete/README.md), whose result paragraph includes the other edge counts. For perpendicular cross fields each sign cell has at most one site by the [no copositive zero theorem](../2026-12-26-zero-016-no-copositive/), so total contact is 0, 2, or 4; four means one per sign cell and two is split one per sign at exactly one end.

A site used by a word is in at least two selected supports. Four labels cannot form a word: even at split 2+2 the maximum pair-intersection sum, 2+2+4·4=20, is less than the necessary 8·4=32. (The other splits have an even smaller cap.) Nor can an even nonempty word be in one bucket: taking the binary product with the positive shore of each label i gives the selection bit of i (eight self hits, one per other selected label), which must vanish. More generally let R_AB(i,j)=1 if the fields have two contacts, split at A_i; define R_BA analogously. For every even-even word (x,y), the same product gives x=R_AB y and y=R_BA x, so both projections are injective.

An eight-word cannot have split 2+6. A large-bucket field has ten intersections counted with its five same-bucket peers and can receive at most eight from the two small-bucket fields. At its sixteen sites the multiplicities of the other fields are positive odd, so the cross count is even and at least six. Cross count eight would mean two full four-contacts, giving 5+4=9 intersections on each eight-point shore, impossible since eight odd numbers sum to an even number. Therefore all six large-bucket fields receive six cross hits, with exactly one other field on each of their sites. Every point of multiplicity at least four would contain a large-bucket field; hence all occupied points have multiplicity exactly two. The two small-bucket fields then require only 2·(16−2)=28 cross hits, not the 36 supplied. This also excludes 6+2.

In split 4+4, each field receives three same-bucket hits on each own shore. Its cross count on each shore must thus be odd and at least five. Write E for the sum of all sixteen cross-intersection sizes. A full cross contact pays an even amount per shore; a two-contact gives odd counts at only its split end. Consequently each of the eight fields needs at least one such split-end cross contact, and at least eight of the sixteen cross pairs have size two. It follows that 40≤E≤48. For physical site multiplicity m, counting all 128 signed-unit incidences and all intersection pairs gives

    Σ m(m−2) = 2(E−40) ≤ 16.

Thus no site has multiplicity six or more, and at most two have multiplicity four. In fact E=40,44,48 according as there are zero, one or two.

## Integer moment and station correction

For the remaining counting bounds use the stated family sizes. Let A_w count weight-w words in a 13-dimensional subspace of the length-34 even-even code (if available) and B_i count its dual weight-i words. The polynomial f(w)=(12−w)(16−w)(20−w)(24−w)(28−w) has binary Krawtchouk coefficients, starting at degree zero,

    1035/2, 270, 285/2, 135/2, 45/2, 15/4.

Here K_i(w) is the sum of the characters of weight i on a word of weight w. Summing over the code gives 8192 B_i. Among the possible primal weights f is nonzero only at 0,8,32, with values 2580480,122880,−122880. Hence exactly

    A_8 = 27/2 + 18B_1 + (19/2)B_2 + (9/2)B_3 + (3/2)B_4 + B_5/4 + A_32.

At dimension 12 the entire right side apart from A_32 and the subtraction of 21 for the zero word scales by a half. In other words put

    b = 18B_1 + (19/2)B_2 + (9/2)B_3 + (3/2)B_4 + B_5/4.
    A_8 = −15/4 + b/2 + A_32                     (dimension 12).

We prove b≥(50−6z)/4 in both cases. Every station gives a dual word: take its row of incidence in the 34 supports, of weight t. The total of 6−t over the 99 stations is 594−544=50. Exclude the z empty rows and drop negative terms, so the rows of weights 1 through 5 must pay at least 50−6z. If B_1 is nonzero, b≥18 already suffices. A weight-two row occurs at most four times since a pair of axes has at most four common stations. A weight-three or weight-four row occurs at most twice since a same-family pair is present. These give at least (6−t)/4 per station at t=2,3,4.

**Weight-five rows cannot repeat.** Suppose x and y have the same row of weight five. If all five belong to one family, their signs reverse between x,y since two fields of that family already share exactly one station per sign. If the stations are adjacent, the five fields need 5·3 distinct further neighbors of x, disjoint by the same overlap rule, with only 13 available. In the nonadjacent case they need 5·4 of 14. If four are in one family, the same argument at a nonedge needs 16 of 14; at an edge the fifth field must also reverse since each shore of an ordinary axis is independent. In a 3+2 split both groups must reverse by the intersection rule. Thus in the mixed cases write a,b for the two nonzero unsigned loads, and k,l for the family sizes. The row of signed fields at y is the negative of that at x. Subtract the two real span projectors from the full −4 projector and scale by 126 as in the [two-bucket formula](../2027-01-02-rank42-ordinary-two-bucket-thirty-seven/). The residual diagonal at both sites is 11+v, where v=9(a²/(k+7)+b²/(l+7)). The off-diagonal is 2−18[x~y]+45−v≥29−v. As v≤9·17/23<9 the off-diagonal exceeds the diagonal, contradicting positive semidefiniteness. This proves the required one-to-one count at weight five.

Substituting b proves the two bounds. For 18+16 the [eighteen-family theorem](../2027-01-02-ordinary-eighteen-one-empty/) gives z≤1, so the dimension-12 bound is at least 7/4, rounded up to two. For 17+17 the [coverage theorem](../2027-01-02-ordinary-coherent-coverage/) gives z≤3. The lower bound is then at least 1/4, rounded up to one.

## Disjoint 028 axes

For each octad, choose two positive and two negative coefficients in each four-label part. Half their signed field sum is integral, with squared norm 28 by 14I+2J in each block. There are 36 choices, or 18 up to sign. The products with the individual ordinary fields are ±7 at precisely the eight selected labels and zero elsewhere. This recovers the word and all signs, up to reversal. A double entry is possible only at a site of multiplicity four. At that site all four signed contributions must agree; within each bucket the original fields have the same sign there. Balance therefore requires that the site use exactly two labels in each bucket; its two chosen signs per bucket are then uniquely prescribed by the sign of the double. A four-site can spoil at most one of the 18 choices up to reversal. With at most two such sites, at least 16 choices are genuine unit fields. Difference lines of same-bucket pairs are also genuine 028, as the two overlaps agree; their ordinary products are ±14 at the two source labels and zero on the others, so this last collection is injective and disjoint from the octad collection.

Run `python3 -IB verify.py` using the standard library to check both dimensions, the four-label and octad arithmetic, the signed choices and the low-weight prices. The cited structural facts are not assumed proved by the finite arithmetic alone.
