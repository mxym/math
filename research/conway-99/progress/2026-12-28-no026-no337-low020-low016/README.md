# Concentration of low-020 graphs onto two, three or four true 016 axes

Zhang, Yongxian

In rank 38 suppose the actual 026 and positive-charge 337 shelves are empty. Write L for the number of actual unoriented neutral 020 axes and D for the corresponding ordinary 016 count. Then:

- If L ≤ 137, **D = 2**.
- If L ≤ 143, **D ∈ {2,3}**.
- If L ≤ 145, **D ∈ {2,3,4}**.

This is a restriction on a single graph, not an exclusion of the surviving pairs (D,L). The earlier result [L≥131](https://github.com/mxym/math/commit/362eda47824039d639725afc91b1bdb24c472f01) is unchanged. No hypothesis excludes 018. D=0 is already impossible, and D≤148, by the results in that link.

## Full physical price for the possible overcount at angle two

For distinct ordinary 016 fields orient the pair to have nonnegative product j. Let b_j count physical unordered unoriented pairs. Let Be and Bn count j=2 pairs having two opposing stations, adjacent and nonadjacent respectively. A shared graph edge connects two agreement cells or two opposition cells of opposite signs. At j=2 without two oppositions there is at most one shared edge: without any opposition there are two agreements; with one opposition the isolated one-opposition case is excluded by the [no026 pencil and real-pair proof, including with 018 present](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24). In the exceptional cases there are at most four agreement-cell edges and only Be can have an extra opposing edge. Thus all angle-two collisions total at most b2+4Be+3Bn. At j=0,1,4 the earlier bounds 2,1,4 hold; other angles are excluded in this palette.

For clarity we use two genuine resource bounds, rather than the native 123 population. Let E=693(344 a769−343 a770) count actual positive edges on genuine positive-charge 123s; F=G014/2 counts physical Fano axes. Each Be issues two distinct positive-edge-rooted genuine 123 receipts. The two sign choices have different marked roots; the [unique-123-root theorem](https://github.com/mxym/math/commit/912c2417379dd031cdf13f07fecbe7c7936226d0) and the signed 016 Sidon theorem recover a unique parent pair. Hence 2Be≤E. For Bn the [induced-matching proof, section 3](https://github.com/mxym/math/commit/7c0df399a84cfdd0f50989c4565c2e98bfd6f91c) gives Bn≤3F. Its hypotheses in this use are as follows. At a nonadjacent opposing pair subtract the two corresponding station shifts from the difference, obtaining a unit Fano. On a fixed oriented Fano, each opposite nonedge ticket is injective into the split two-source equations. The proof that these tickets are a matching, and that different tickets have both crossed adjacencies, uses only the allowed distinct 016 products 0,±1,±2,±4 (no sum of two has magnitude 7), the norm bound for a two-source sum, and the actual Fano plane. The induced matching in its order-two incidence graph has size ≤3. Thus no assumption excluding genuine 018, 125, 228 or 230 is being transferred from the original section's surrounding application.

Consequently if r_e ordinary axes cross physical edge e, the physical *upper* bound for the number of their unordered pairwise collisions is C=2b0+b1+b2+4b4+2E+9F. All nonzero r_e occur among at most 1386−g/2 edges, g the number of actual 121 fields of positive charge, and Σr_e=32D. On those edges binom(r_e,2)≥tr_e−t(t+1)/2 for any integer t≥1. So t(t+1)(2772−g)−128tD+4C≥0. Each of these separately valid rows is applied to the same graph; we do not add a second budget of Fanos or 123s.

## Exact disjunction

The ten rational combinations in the archive run in the *original* 221 coordinates. Each assumes only the specified D interval, the common absent shelves and L≤c; the latter is used in the proven orthogonal-box bound Q≤5cL/12. Under that assumption each derives L>c, hence rejects that entire interval at that cap. The complete data are:

| D | 1 | 3 | 4 | 5–6 | 7–16 | 17–32 | 33–42 | 43–55 | 56–85 | 86–148 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| c | 155 | 137 | 143 | 145 | 145 | 145 | 145 | 145 | 145 | 145 |
| ceiling of the derived conditional lower bound | 159 | 139 | 144 | 148 | 148 | 151 | 155 | 147 | 151 | 181 |

Exact rational intercepts are printed by the verifier. As in the [previous disjunction](https://github.com/mxym/math/commit/362eda47824039d639725afc91b1bdb24c472f01), the single-graph secant on 2Σb_j=D(D−1) is valid on each full integer interval, exact on a singleton. No LP feasibility claim or floating point separation is used. Standard-library replay: python3 -IB verify.py, or pass the original 2986 atlas ZIP, small-shelf verifier and three-stock verifier. It rebuilds the exact signed/positive rows, verifies the archive hash and all component identities, and tests complete coverage of all positive D≠2.

Independent maintainer-side cold replay exited 0: all ten interval certificates and all 1190 terms, exact 221 residuals, complete positive-D coverage except D=2 under the stated caps. The three D-concentration conclusions were reproduced.
