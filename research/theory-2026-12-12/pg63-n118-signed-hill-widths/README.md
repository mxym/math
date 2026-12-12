# Opposite-sign Hill triples and the first base width for a 118-cap with all solids small

Author: Zhang, Yongxian.

## A finite-model lemma

Work in V ⊕ F₃², with V=F₃⁵. Orient a projective ray by a nonzero vector u in F₃²; the labels of a cap on u are the x for which (x,u) represents a cap point. Reversing u negates all labels.

Let A be either of the following fixed affine 36-sets. Normalize vectors in F₃⁶ projectively by the first nonzero coordinate. Use the 56 representatives with support among 123,124,245,345,135,146,156,236,256,346 or with full support and an even number of entries equal to one. Take the normal 000001 for model D and 000111 for G. For each point not on its kernel scale to have normal evaluation one and delete the pivot coordinate of the normal. All labels, including matrix columns in the script, are base-three integers in most significant trit order.

Suppose that three distinct rays, with orientations u,v,u+v, have labels containing a+X, b+Y, c+Z with X,Y,Z subsets of **the same** A of size 25 each. Offsets are arbitrary. No independent rotations of the three copies of V are allowed. Then the fourth ray is empty.

For t=c−a−b there can be no equality

    x+y−z=t,     x∈X, y∈Y, z∈Z.

Indeed the first two corresponding points would add to the third. The direction u−v is also v+(u+v)=−(u+v)−u in characteristic three. A possible label there, after subtraction of a−b, avoids

    (X−Y) ∪ (t+Y+Z) ∪ (−t−Z−X).

Here (b+c)−(a−b)=t and (−c−a)−(a−b)=−t. For any common affine map x↦Mx+d preserving A, the shift transforms to **Mt+d**, not Mt. The union then transforms by M alone. positive.py checks two maps of each A, invertibility on all 243 inputs and the image of all 36 labels. It constructs disjoint shift orbits exhausting the 243 shifts. The equation above is tested even at t=0; no diagonal shortcut for the other sign applies.

## Exhaustive check

The source triple.cpp, digest 859d0ef849bdb333996e38dde251d57a11867f201c76ed1c84ac23910bbdea19, is unchanged from the complementary-sign argument described below. It takes **all triples supplied to it**, with no symmetry assumption on the three groups. For each shift the relation is generated literally. A pair of second and third labels fixes the first one, so inserting the incident edges at a new first label and undoing them on return preserves the exact edge set.

Select or skip each first label until exactly 25 are selected, skipping at most eleven. The graph on the remaining two copies contains the pairs ruled out by any selected label. They would have to be covered by the eleven deletions in each copy. A matching of 23 edges therefore prunes a branch. The script verifies the endpoints and the corresponding edges; an unsuccessful matching attempt deletes nothing. When the first selection is complete, include or skip a chosen second label, banning its third-copy neighbors when it is included. More than eleven bans or skips on the corresponding side is impossible. At a node where no undecided second label has an available neighbor, save a box consisting of all included or undecided second labels and every unbanned third label. Every possible solution is in a saved box. The Python layer verifies all boxes and expands every pair of 25-subsets; overlaps are harmless.

|Model|Shift representatives|First-search nodes|First selections checked|Boxes|Expanded triples|
|--|--:|--:|--:|--:|--:|
|D|9|2,609,241|1|1|1|
|G|4|1,185,992|0|0|0|

For every expanded triple the difference-union covers all 243 labels, leaving the fourth ray empty.

## Conditional consequences at 118 points

Suppose C is a 118-cap in PG(6,3) with at most eight points on every projective solid. Let h be the maximum size of a hyperplane section. Then **h≥45**; if **h≤45**, there is no 20-point 4-space section. This is not an exclusion for all larger widths or for the case of a solid with nine points.

Here are the fixed inputs and the proof. Only the first item uses the size-118 low-cut result; every pencil total below is recalculated.

1. The size-118 large-section result, mxym/math commit 977bec411913bbafca5c80ba271e1417ec586772, directory research/theory-2026-12-12/pg63-n118-large-section, gives a 4-space with at least 19 points under the solid bound. In its smallroute118.tar.gz, component three118 (SHA-256 c66da2d689a74e299ecfe3856f2be820a5e2a3480f2fcc3a8506f010db0dbc9d), the other orientation u+v+w=0 of the three 25-point sets in translates of the same A forces the fourth ray to be empty.
2. The local common-cut certificate (archive commoncut SHA-256 15d4824fdeabfa919f0cdb485febafe6e968157cc1747baddf3fb0fbf88274e9) in the no-nine branch, commit add49445486c2b428dcb3683525174fd72d747e7, supplies the common coordinates. For a true 20-cut and widths at least 44, or a true 19-cut and widths at least 44 when no 20-cut exists, the applicable local classifiers put each exterior in a signed translate of the **same** D or G model. The map on the cut is fixed before the individual transverse orientations. The omitted point of a punctured cut is not added to C. A choice of orientations putting the labels in translates of A leaves a dependence among any three oriented rays with coefficients ±1. Two coefficients agree. Permuting and scaling the relation gives exactly the two cases u+v=w or u+v+w=0; there is no assumption that a sign may be switched while keeping the labels unchanged.
3. For a true k-point 4-space section the four widths sum to **118+3k** by partition of the exterior. If h≤44 this excludes k≥20 since 178>176. Thus item 1 gives a true 19-cut, with widths summing to 175 and necessarily 44,44,44,43. The three large members give exterior sizes 25,25,25, whereas the remaining member needs 24. Item 1 and the opposite-sign lemma rule this out in the common coordinates of item 2.
4. For h≤45 the same sum excludes k≥21. A true 20-cut has only the two profiles 45,45,45,43 and 45,45,44,44. In the first, three 25-point exteriors and the remaining 23 points are impossible by the two sign cases. In the second, all four apply to item 2. Their total exterior is 25+25+24+24=98, so the four signed parents of 36 points would lose 46 points in total. Use only the pure four-bank lower bound of 48 deletions for all signs and shifts in signed119 (archive SHA-256 15ed61d2074ef89f1daad966a9391e76da7c31a6ab003f7a04066d3b61ec6b8b at the same commit as item 2). This gives a contradiction without importing any numerical target for an ambient cap of size 119.

## Reproduction of the new sign

Linux x86-64, CPython 3.10+ with assertions enabled, GNU C++17, POPCNT and executable memfd support:

    sha256sum -c SHA256SUMS
    python3 -B -S -u positive.py

Compare stdout with receipt.txt after its three header lines and before its actual last exit line. After each orbit list the seven fields are model, shift index, forbidden triples, first-search nodes, complete first selections reaching the second recursion, boxes, and pairs of 25-subsets expanded. This is the new-sign verification only; the fixed results in the four items above are external inputs.

## Three-bank consequence at all widths

Use the hypotheses and the two external inputs commoncut and signed119 stated above. Concretely assume every solid of the 118-cap has at most eight points. Define a member to be large as follows:

| Actual 4-space size | Model | Large width | Maximal deletions |
|--:|--|--:|--:|
| 20 | D | 43 or more | 13 |
| 20 | G | 44 or more | 12 |
| 19, when there is no 20-cut | D or G | 44 or more | 11 |

At most **two** members are large. For four large members there would be only 144−(118−k)=26+k deletions, at most 46. This contradicts the geometric four-bank part of signed119.

For exactly three, let r be their total deletions. Then the fourth member has r+10−k exterior labels. In case 20/D that number is at most 22, hence r≤32. The signed119 Delta computation allows up to 13 deletions per bank, and shows at every first covering set of at most 32 deletions that **not even one** fourth label can survive, including the possibility of further deletions up to 32. A fourth label is needed: any cover in D has ≥27 deletions by the checked incidence weights. In case 19/D or 19/G, r≤33; at r≤32 the same Delta reasoning or the Gamma absence of any such cover applies. The per-bank limits of 13 and 12 in those checks are both relaxations of the actual 11. At r=33 the losses are exactly 11,11,11, and the two orientations above exclude the required 24 labels.

For 20/G, the fourth bank has at most 23 labels so r≤33. The fresh gamma33.py takes all r≤33 and at most 12 deletions **on each of the three original banks**. In particular the patterns (9,12,12), (10,11,12), (11,11,11) and every permutation enter at total 33. No unproved symmetry exchanging two unequal targets is used. In fact the new computation has **no first-cover leaf at all**. Thus the three Gamma banks alone are impossible in this range, regardless of a possible fourth bank.

The code is obtained from signed119/gamma32.py (SHA-256 9f0be2423c3f0f1d4382dc8ca7e2632c263e1150a4f17651d0d684fb45d9c85f) by changing the loss parameter 32 to 33 and the necessary number of fourth labels at a leaf from r−9 to r−10. Its orbit lists are recomputed: use the third bank q+σA against the first two copies of A. An affine automorphism x↦Lx+d takes q to Lq+(2−σ)d, the fourth labels to their L-images. Actual maps cover all 243 shifts for each of the two signs.

For clarity, this search uses the following first-cover test. A crossing triple of parent labels has first plus second equal to third; at least one label must be deleted. Each of the three lists supplies at most twelve deletions. Given integral edge weights of total W with vertex loads bounded by D, any cover T satisfies

    D|T|−W = Σ(v∈T)(D−load(v)) + Σ(e) weight(e)·(|e∩T|−1).

For a partial T take just edges meeting T in the second sum. Both sums on the right are then nonnegative and nondecreasing in T. Exceeding 33D−W precludes all extensions. The solver excludes vertices by this bound and the three counters, forces a lone eligible vertex on any uncovered edge, and otherwise branches on the first chosen eligible endpoint of an uncovered edge. Every possible full deletion set therefore contains some first-cover leaf T. At t=|T| there are at most 33−t further deletions. For a fixed fourth label, each of the three pair representations in the difference-union test forms a matching between the two corresponding lists. If any of those matchings has more than 33−t edges still intact, that fourth label cannot be used. Even if this test overcounts possibilities, at least t−10 labels must remain possible since the true final r≥t. The program checks this necessary condition on every leaf, a vacuous check in this run.

The nine shift-and-sign representatives required 59,382,337 nodes. The number of first-cover leaves was 0; no leaf passes the necessary fourth-label bound.

For h≤45 these results in particular leave, under the small-solid assumption, precisely the necessary alternatives 45,45,43,42 and 45,44,43,43 on any 19-cut. Neither is asserted to occur. No 20-cut is possible there, even without this stronger three-bank consequence, by the earlier direct argument. The new conclusion is not a new ambient upper bound.

    python3 -B -S -u gamma33.py

The transcript gamma33.txt contains the printed data between its two header lines and terminal exit line.

## Direct checks and complete replay

At positive shift 13 on Delta there is an actual triple; this is a counterexample to excluding three 25-sets on the crossing equation alone. The three lists of 25 labels appear literally in verify.py. The checker separately tests the crossing equation on their entries, then constructs the three fourth-label sets and checks that their union is all of V. No fourth label survives.

    sha256sum -c SHA256SUMS
    python3 -B -S -u verify.py
    python3 -B -S -u verify.py --full

The short command checks source associations, exits, per-case counts and the actual 75 labels. The full command also recompiles the two included searches and compares each stdout with its transcript. The previously published threshold and negative-sign results remain external.

[Independent complete replay](INDEPENDENT-REPLAY.txt). [Source archive](plus118.tar.gz), SHA-256 `ca64ee755f574e93316e6728452b1a80f5b46af3e28a8472a54985bef462a55d`.
