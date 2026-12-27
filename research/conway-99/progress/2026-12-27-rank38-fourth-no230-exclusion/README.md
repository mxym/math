# Rank 38 without genuine 018 and 026 requires genuine 230

Yongxian Zhang

**Theorem.** Let a hypothetical SRG(99,14,1,2) have Seidel rank 38 over F7. Suppose neither genuine signed-unit 018 nor genuine signed-unit 026 occurs. The graph must contain genuine 230. This excludes both of the no-230 supports that remained in this branch.

The [six-support theorem](../2026-12-26-rank38-fourth-six-remaining-supports/) already forces 016, 020, 024, 121, 127, 226 and 337, and at least one of 125 and 230. The [no-125 exclusion](../2026-12-27-rank38-whole-no125-closure/) forces 125. With the theorem above, at most two formal supports remain in this branch. They consist of

    016  020  024  121  125  127  226  230  337

with or without 228. Neither support is shown to be realizable. The other three rank-38 branches and existence of the graph remain open.

## The two inequalities

Let D count unoriented genuine 016 lines. Let U and V count genuine 228 and 230 fields, respectively, each in the positive-charge orientation. Thus D = G016/2, U = 344 U228 and V = 344 U230 in the original station coordinates.

1. **Throughout this branch**, the rational certificate below gives

       D − U/4 + V/16 > 168,    hence    16D + V ≥ 2689 + 4U.     (1)

2. **Only when V = 0**, the six-support theorem forces genuine 125, so the [weighted endpoint inequality](../2026-12-27-rank38-weighted-station-root-158/) applies for either value of the 228 presence flag. It gives

       3792D ≤ 572913 + 176U.                                  (2)

If V = 0, (1) gives D ≥ 169, whereas the published integer ceiling accompanying (2) is D ≤ 158. Even the auxiliary upper bound on U used to get 158 can be omitted. The weaker of the two certificates below gives D > 155 + U/4 at V = 0. Multiplication by 3792 gives

    3792D > 587760 + 948U > 572913 + 176U,

since U ≥ 0. This contradicts (2). No claim is made that (2) continues to hold in the presence of genuine 230.

## How the grid count enters (1)

The key is to keep the number of nonliteral 339 images in the [grid collision inequality](../2026-12-27-native042-grid-incidence-stock/). Put J = C222 and L = C339 − 231 − 22J. Write G for the number of induced nine-site rook grids, P for the number of triangular prisms and Dg for the sum of binomial(d,2) over triangles of grid degree d. Let b1,b2 count nongrid prism images with one and two preimages, respectively. The [collision count](../2026-12-22-literal042-marked-r21-and-prism-collisions.md) and [bad-prism multiplicity bound](../2026-12-27-native042-transfer-no-petersen/) give the following for the number ℓ of distinct literal 042 lines.

    ℓ ≥ 3696 − P − 2Dg − 2b2
      = 3696 − 6G − 2Dg − b1 − 4b2
      ≥ 3696 − 16G − 4L ≥ 2688 − 4L.

Here P = 6G + b1 + 2b2, b1 + b2 ≤ L, Dg ≤ 5G and [G ≤ 63](../../../theory-2026-12-13/conway-99/grid-bound-63/). This keeps the actual 339 and Hoffman counts in the same inequality.

In the [native 042 count](../2026-12-25-rank38-unique-042-stock/) the old constant 5107 consists of 4158 nonunit lines and a lower bound of 949 literal lines. Replace the latter by 2688 − 4L. Using the [raw edge form, section 3](../2026-12-25-rank38-independent-042-whole-entry-bracket/), the nonnegative row called `prism042` becomes

    C042/2 − 6846 + 4L − 560S + 132E − 14Θ − 27Ψ − 1155J − 140W + 3r.

The symbols in this row have the following original-coordinate definitions. W denotes the genuine native 028 count, to distinguish it from U above.

    S = C123 − 99                       E = 693 atom770
    Θ = 693 atom3803                    Ψ = 295218 atom912 − 96S + 10E
    W = C028/2 − 6S + E                 r = 693 atom486 − 26S + 6E + 2Θ + 4Ψ

Equivalently, this row is the previous `rawedgebase` minus 1739 plus 4L. This replacement counts the literal population once.

## Exact certificates and scope

Each file supplies a rational v, strictly positive multipliers for nonnegative rows and signed multipliers for zero rows. The checker reconstructs the identity

    D − U/4 + V/16 − v = Σ positive weights × nonnegative rows
                          + Σ signed weights × zero rows.

| File | Nonnegative rows | Equalities | v lies in | Uses joint rows |
| --- | ---: | ---: | --- | --- |
| [bound.json](bound.json) | 65 | 71 | (168, 169) | Yes |
| [reduced.json](reduced.json) | 67 | 69 | (155, 156) | No |

Both identities use only the two absence equations G018/2 = 0 and G026/2 − 4G121 = 0 beyond the station color equalities. In particular the raw 026 shell stays available, and neither identity assumes V = 0. No Fano count, histogram, graph symmetry or presence of 125 is fixed in (1).

The inputs are the [station atlas and color rows](../2026-12-23-rank38-four-family-overlap-2986/), [quadratic inequalities on all 513 admissible histograms](../2026-12-21-rank38-six-type-convex/), and, for the stronger identity, the [allfourth rows](../2026-12-26-rank38-fourth-angle-five/). The two named inequalities besides `prism042` are the [121 bound](../2026-12-21-all-rank-two-direction-cap/) and the [Hoffman matching](../2026-12-24-unrestricted-hoffman-fano-matching.md). The two certificates share these results.

Run from this directory with standard-library Python.

```sh
python3 -IB verify.py
python3 -IB ../2026-12-27-rank38-weighted-station-root-158/square_ends.py ../2026-12-27-no230-228-cap/price.b64
```

The first command reads the existing archives, checks their decoded hashes and verifies all 138 entries directly. In a separate check, both identities also held in the [221-coordinate loader](../2026-12-27-rank38-no230-uniform-15029/), with every additional angle coordinate zero. The second command replays the published local upper bound on 98,002 profiles. These checks use the mathematical inputs above as lemmas.
