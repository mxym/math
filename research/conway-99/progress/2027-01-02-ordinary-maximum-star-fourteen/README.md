# Twenty-three ordinary axes at a point force all fourteen tips to be active

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) of station 7-rank 38, **a point with exactly thirteen active tips belongs to at most 22 ordinary 016 axes**. Equivalently, if a point belongs to 23 ordinary axes then all fourteen incident edges are used. This latter implication also uses the [twelve-tip cap](../2027-01-01-ordinary-twelve-tip-cap-twenty-two/), the [eleven-tip cap](../2027-01-01-ordinary-eleven-four-cap-eighteen/) and the [smaller caps](../2026-12-31-second-active-star-tariff/). No palette is excluded. We use the [all-rank light-pair exclusion](../2027-01-02-all-rank-ordinary-no-light-pair/) to discharge the no-light hypothesis of several rank-38 lemmas. The proof does **not** exclude all 23-line stars.

## The forced eleven

Let x lie on 23 axes using thirteen of the fourteen tips in its neighborhood. Orient the axes positively at x. Let u be the inactive tip, q its unique mate, and t the load of xq. The [saturation theorem](../2027-01-02-ordinary-thirteen-saturation/) forces exactly 38 distinct full tip pairs at x. Every one of the 84 nonneighbors of x is positive in at least one through-axis.

The twelve remote neighbors of u are the nonneighbors of x labelled by the nonmate pairs {u,j}. Each occurs positively **once**, since u is inactive and the label cannot be full. Sum the 23 eigen-equations at u. Its named neighbors x and q contribute 23−t in total, and the remote positives contribute twelve. There must therefore be 35−t negative occurrences among those twelve nonneighbors of x. The [opposite-nonedge theorem](../2027-01-01-ordinary-no-opposite-triple/) allows at most two per site. This is the [inactive-tip identity](../2027-01-01-ordinary-twelve-tips-inactive-mates/), giving t≥11. By the [edge cap](../2027-01-02-ordinary-coedge-cap-twelve/) t≤12. At twelve the [endpoint bound](../2027-01-02-ordinary-twelve-endpoint/README.md) would already give at most eighteen axes at x. Thus t=11.

Call the eleven axes using q old and the twelve others new. Every old block consists of q and three of the twelve remaining tips. Let y count the old blocks peripheral at q and d count distinct full labels through xq. By the [eleven-occupant theorem](../2027-01-02-ordinary-eleven-deficit-nineteen/) and [lone-tip exclusion](../2027-01-02-ordinary-lone-eleven-not-full/) the only possibilities for (y,d) are

    (0,11), (1,10), (2,10).

The number of distinct tips besides q in the old blocks is ℓ=d+y. All occupancies are at most four by the [fivefold-square bound](../2027-01-02-fivefold-ordinary-ten-occupants/).

## Generating every old frame

Retain just the full labels initially. Old blocks give triples, or on a peripheral use, pairs. No two blocks together use a label pair more than once. Their products are 4 for intersecting blocks and 0,1,2 otherwise. Deleted private tips are distinct; putting one fresh tip back into each short block does not change these intersections. The natural mate matching on twelve tips restricts to a matching of at least d−6 on the unused pairs of the d full labels.

At (0,11), if a label occurs only once, forget **one** such label. Its block becomes a pair, giving the abstract (1,10) problem. The intersection graph, all products and the matching requirement are preserved (the matching need only have size four after deletion). Restoration just names a fresh tip, so it gives the original four-tip blocks at x up to relabelling. This is not an assertion that the physical block is peripheral at q: we impose neither an opposing private-tip assignment nor any other constraint requiring that assertion. In particular ℓ stays eleven. The new full-pair budget below depends only on ℓ, not on which q-pairs in the original graph were full.

For the two reduced ten-label cases use the [missing graph generator](../2027-01-02-ordinary-coedge-cap-thirteen/), as in the eleven-occupant theorem. The graph has 45−33+2y unused pairs and minimum degree at least one. There is a degree-four label since 33−y>30. Run the [complete four-anchor enumeration](../2027-01-02-ordinary-eleven-two-peripheral/) on **all** resulting block lists, keeping every Gram record which passes the necessary 72-remote-station cancellation bounds. These only use the intersections: each disjoint pair contributes two minus its product, with at least sixteen cancellations overall and at most eight per line.

For the remaining (0,11) case all eleven label degrees are 2, 3 or 4 with sum 33. Thus if i have degree two then i have degree four. Reuse the [twelve-edge rooted generator](../2027-01-02-ordinary-twelve-endpoint/) at the six populations i=0,...,5. Assign degrees to eleven labels only and leave a twelfth permanently unused for the mate test. The distinguished maximum-degree label is still 0; the residual degrees and pair exclusions, not an assumed block count, determine termination. Apply the four-anchor screen, retaining any list without such anchors. Apply the complete three-anchor Gram generator to the retained lists. All lists have a clique of three, and the program asserts this. No product record is discarded on account of a numerical rank estimate.

| Reduced case | Initial lists | Lists passed to three anchors | Gram records |
|:--|--:|--:|--:|
| Central, no singleton | 1,976 + 3,492 + 12,746 + 20,530 + 8,990 + 899 | 47 + 2 + 35 + 20 + 4 + 0 | 2,253 |
| One pair | 5,786 | not needed | 1,412 on 64 lists |
| Two pairs | 60,344 | not needed | 10,151 on 262 lists |

## Which new tips are possible?

A new block is a four-set on the twelve exclusive tips. It cannot use q or u. Against an old triple test overlap 0,1,2 with respective allowed products {−1,0,1,2}, {0,1,2}, {4}; a triple cannot repeat. These are the [two-peripheral endpoint tests](../2027-01-02-ordinary-ten-two-eight-endpoints/), including the possible +2 at zero tip overlap. A zero-overlap product +2 uses one of the four remote negative sites of the new axis as an extra negative agreement. A zero-overlap product −1 or one-overlap product 0 requires both opposite orientations, using a positive of the new axis other than x against an old negative. In either test different old axes require different sites: old negative sites outside the x-star are disjoint by the shared negative q and the same-shore rule. The two budgets are therefore four and seven, separately.

For every old Gram matrix G the rank over the field of seven elements is five or six. Choose pivot columns I and check that the corresponding principal minor H is invertible. For each vector of products v on I, drawn from residues 0,1,2,4,6, the complete row is vᵀH⁻¹G[I,:]. The missing norm 2−vᵀH⁻¹v must be zero in rank six; in rank five its product with det(H) must be a square, including zero. This is the [one-dimensional complement test](../2027-01-02-ordinary-ten-three-eight-endpoints/); in particular the 37 rank-five records here are not dropped. Retain a four-set if even one product row works. Multiple new lines with the same four-set are forbidden by triple uniqueness. We do not require mutual product compatibility of the new lines.

## Count the new private pairs

There are **33** used pairs on the twelve tips from the old triples, three per old block and none repeated. In addition the ℓ pairs to q were used. Exactly eleven of the 33+ℓ used pairs are private. Thus 22+ℓ are full. The number of full pairs used by new lines and not used by old ones is exactly

    w = 38 − (22+ℓ) = 5 or 4.

Every such pair has both mates active. In each block using it, two other distinct tips occur; these cannot recur across its blocks. There are only 13−4=9 possible tips after excluding the two endpoints and their two mates. Its load is therefore at most four.

For an optional four-set let h count its old pairs, i.e. pairs among the 33. This is also the number of old triples it meets twice. If h=6 it has no possible private pair. Each chosen new block must have five full pairs, of which at most h are old. Consequently the twelve largest h among distinct options must sum to at least 60−4w. Apply this test before and after choosing the actual six mate pairs on the twelve tips. Every perfect matching avoiding the 33 old pairs is tried, and any new four-set containing mates is dropped for that matching.

For each surviving instance there are 66−33−6=27 available nonmate pairs not previously used. Let E be the union of such pairs over the remaining optional blocks. It must contain both the w new full pairs and the twelve distinct private pairs of the new blocks, so |E|≥w+12. For **each** w-subset W of E inspect every optional block. It may supply a private pair only if exactly one of its pairs outside the 33 is not in W. Collect these singleton choices as a set across all blocks. If W were the true full set, that set would contain all twelve different private pairs. No such W exists:

| Case | Gram records after first sum test | Matchings checked | After matching and sum test | Sets W checked | Most private options |
|:--|--:|--:|--:|--:|--:|
| Central, no singleton | 552 | 49,573 | 4,563 | 347,442,140 | 10 |
| One pair | 210 | 3,180 | 0 | 0 | – |
| Two pairs | 613 | 34,037 | 2,104 | 33,288,300 | 10 |

The counts use generated representatives, not distinct graph isomorphism classes. Even the largest possible count is below twelve. This proves the contradiction.

**Reproduction.** Run `python3 -IBu verify.py` in this directory. Python 3.10+ and a C++17 compiler (GCC or Clang) suffice. The pinned upstream directories may instead be supplied with `--up` (eleven-axis two-peripheral), `--gen` (thirteen-cap) and `--central` (twelve-axis endpoint). The replay rebuilds the incidence lists, products, all possible extension masks, matchings and final subsets; no prepared Gram lists or optimizer are required.
