# Rank 38: connected 24+12 triangle wings with harmonic dimensions four and one

Zhang, Yongxian · 2026-12-20. Under the rank-38 hypothesis for the Conway 99 graph, a triangle wing with connected components of orders 24 and 12, with centered harmonic dimensions four and one, respectively, must have **24-component atlas type A4**. On this last type it must lose **exactly one** of its five old harmonic directions on coupling to the 60 far sites. Its 30-dimensional old nondegenerate space then acquires four hyperbolic pairs: the remaining form after their removal has rank zero. This is not a construction or an exclusion of A4 with one loss, and it does not cover every wing or the whole graph.

All seven large component types in the previously published global 24-site atlas, and all three relative orientations of the three-edge-connected small type in the full connected 12-site atlas, are tested. Small types with a two-edge cut are already prohibited at rank 38; no additional symmetry assumptions are made. The earlier determinant [reduction](../2026-12-20-rank38-24-12-joint.md) shows that for every big type except A4 one loses exactly two directions, one pure big and one genuinely mixed. For A4 the determinant is square and permits either one or two losses. A loss of zero would require ten new dimensions on top of rank 30 and is impossible. The earlier contact ranks cap the loss at two.

## Enumeration of the two-loss branch

Use the physical six-word search and local multiset proof in the [A6 package](../2026-12-20-rank38-24-12-a6-d1/README.md). This overlay generalizes that package to all 21 relative input charts with the same integer four-word and per-site residue banks, the same per-site quota and non-overlap rules, and the same conservative budget treatment. In every possible two-loss case scale the pure h by its first nonzero coefficient and identify the mixed (f,g) by a fixed nonzero small generator g, with its big coefficient zero at the pivot of h. It has 342 possibilities per retained h/profile.

| Large type | Profile–map checks *per small orientation* | After station testing: B13/B26/B27 | After exact linear certificates |
|:--|--:|:--|:--|
| A0 | 2736 | 0 / 0 / 0 | 0 |
| A1 | 2052 | 0 / 0 / 0 | 0 |
| A2 | 2394 | 8 / 8 / 8 | 0 |
| A3 | 3762 | 0 / 0 / 0 | 0 |
| A4 | 2394 | 0 / 0 / 0 | 0 |
| A5 | 5130 | 0 / 0 / 0 | 0 |
| A6 | 684 | 0 / 0 / 0 | 0 |

The 57,456 checks count profile–mixed-map instances, not graph candidates up to isomorphism. Only the 24 A2 records survive station tests; none in A4 survive the *two*-loss branch. All three orientations are considered as a union because big line orbit reduction may exchange wing colours.

## Exact certificates beyond the stars

The A2 exceptions have a single big pure coefficient h=463 and profile index 0. The supplied old-site permutations preserve each component adjacency and apply the same colour permutation on both components. Direct equality of the two-dimensional hidden linear spaces under these permutations exhibits three exception orbits with sizes 6, 6 and 12, represented on B13 by mixed coefficients 112,168,1092. No assumption that such permutations extend to automorphisms of a full 99-graph is needed: they map the **constraint problems**. The script verifies every map on both adjacency matrices and checks that its image covers exactly the outputs of the station search.

For each representative allow every physical six-word (four big plus two small) consistent with the pure-profile big words, the little pair count, colour and the two harmonic equations. **Do not use the star search to delete any of these six-words.** The resulting larger systems have 1,260, 1,172 and 1,278 word variables. For each word take a variable y∈[0,1]. For each old site take nonnegative mixture coefficients for its admissible type-count profiles with sum 1: these also lie in [0,1]. The linear equalities prescribe (i) every one of the 630 physical old pair multiplicities, (ii) the global big four-word type counts and (iii) the per-site type counts as mixtures. For each triple of old sites at most one word using it can be chosen. Place these equalities and inequalities in the form Ex=b and Tx≤d.

Every feasible system and any integer multipliers l, m≤0 (only m is sign-constrained) obey

    bᵀl + dᵀm ≤ Σⱼ max(0,(Eᵀl + Tᵀm)ⱼ).

The three supplied integer witnesses violate this inequality by 15,250, 23,750 and 23,651. Floating-point optimisation was used to *find* the witnesses, not to check them. The verifier reconstructs all coefficients from the old components and integer profile banks, checks every multiplier sign and reports the gaps using unbounded integer arithmetic from Python's standard library. See certificates.json, check_farkas.py and isomorphisms.json. No SAT/LP optimiser is needed to repeat the exclusions. A genuine six-word configuration, or a missing pure-profile case or orbit, would invalidate the argument; no positive existence statement is inferred.

## Replay

Start in a working copy of the [A6 source folder](../2026-12-20-rank38-24-12-a6-d1/), or place its source files coh24dump.cpp, joinpfcheck.cpp and mmeta.py beside this overlay. Keep assertions enabled. Requires C++17, Python 3, NumPy and SymPy. No network, external solver, cached sample input, or accelerator is needed when replaying locally.

```sh
c++ -O3 -std=c++17 coh24dump.cpp -o coh24dump
c++ -O3 -std=c++17 joinpfcheck.cpp -o joinpfcheck
python3 run_d1.py            # all seven types and all three small orientations
# Or: python3 run_d1.py 2   # includes all 24 exceptions and integer witnesses
# After the A2 inputs were generated: python3 check_farkas.py
```

Run times and node-cap visits can depend on implementation details; an unknown subsearch is retained, never used as a contradiction. Receipts give the actual chart totals. This is the full two-loss exclusion in this specified atlas stratum, not a rank-38 nonexistence proof.

**Update on A4.** [Six of the seven purely large-side profiles](../2026-12-20-rank38-a4-pure-six/README.md) are excluded. The subsequent [complete exclusion of pure profile 2164](../2026-12-20-rank38-a4-pure2164-final/README.md) closes the pure single-loss branch for all three small orientations. The mixed single-loss branch remains separate.

For the mixed single-loss branch, [121 of 612 relation orbits](../2026-12-20-rank38-a4-mixed121/README.md) are excluded by edge marginals, and [five more](../2026-12-20-rank38-a4-mixed-five/README.md) by exact signed-field completions. [One six-per-shore orbit](../2026-12-20-rank38-a4-mixed-six/README.md) and [three weighted-short-field orbits](../2026-12-20-rank38-a4-mixed-weighted/README.md) are also excluded. A [continued batch using the same exact verifier](../2026-12-20-rank38-a4-mixed-weighted/continued-eight.md) excludes eight more. Two complete six-site searches, [weighted B13/f575](../2026-12-20-rank38-a4-mixed-weighted-six/README.md) and [unit-field B27/f478](../2026-12-20-rank38-a4-mixed-six/B27-478.md), exclude one orbit each. In total 140 of 612 mixed-loss orbits are excluded; the remaining 472 are not known to extend.
