# At least 1,921 distinct literal 042 lines, independently of rank or markers

Zhang, Yongxian

Let G count actual nine-point rook grids in a hypothetical SRG(99,14,1,2), P actual triangular prisms, d(T) the number of grids through a triangle, K=Σd(T)², H the number of triangles with d(T)≥4, and n₆ the number with d(T)=6. Write V for the number of **nongrid squares covered by two prism directions** (not the genuine 230 inventory). Let ℓ count different unordered literal native 042 lines from anticomplete triangle pairs, H₃ those with three representations.

**All ranks, no palette assumptions:**

    ℓ ≥ 1,921 + 2V + H₃.
    ℓ ≥ 1,959 − 3H + 2V + H₃.
    ℓ ≥ 1,963 − 6H + 2V + H₃.
    ℓ ≥ 1,793 + 14n₆ + 2V + H₃.

The first line improves the earlier rank-free constant 1,767 by 154 when discarding n₆. The fourth line improves the former constant with all its 14n₆ term intact. These are separate prices, never to be added. If H=0, at least 1,963 distinct literal lines are required. In particular this applies in rank 38 when g=2772, by the [double-121 high-triangle exclusion](https://github.com/mxym/math/commit/490cfacc9e8bbdf9db0ebf516adee0e4b1477b1c) and the cap four positive-charge 121 fields per edge. More generally each of the three disjoint-from-other-triangles edges of a high triangle must lose at least two potential 121 fields, so 6H≤2772−g. The unconditional count is about **axes**, not signed vectors. No graph or rank is excluded by this count alone.

## Exact prism parity

Let b₁,b₂ count the nongrid prism images having one or two actual prism preimages. From the [physical native-042 collision identity](../2026-12-27-native042-grid-incidence-stock/) and the [marked prism correspondence](../2026-12-22-native-C339-prism-fibers.md),

    ℓ = 3696−K−b₁−4b₂+H₃,      b₁+2b₂=P−6G,      b₁≥2V.

The last relation is a disjoint physical stock: the 2V one-edge-image prisms have multiplicity one. Consequently b₁≥2V+(P mod 2). The [unconditional prism bound P≤839](../2026-12-20-crossing-bound-1641/) gives 2P−(P mod 2)≤1677, even when P<839. Hence

    ℓ ≥ 2019 − (K−12G) + 2V + H₃.

The joint target K−12G, not K alone, preserves the cancellations between prisms already coming from actual grids and their grid collision stock.

## Joint grid prices

For k,l in the following table our certificates give K−12G−kH+l n₆≤q.

| k | l | q |
|---:|---:|---:|
| 0 | 0 | 98 |
| 3 | 0 | 60 |
| 6 | 0 | 56 |
| 0 | 2,4,6,8,10,12,14 | 110,128,146,166,186,206,226 |
| 3,6,9,12 | 14 | 196,166,137,108 |

The resulting lower bound is always 2019−q−kH+l n₆+2V+H₃. Give each point k times its number of high incident triangle-lines and minus l times its number of degree-six triangle-lines. Charge every grid −3 times (the sum of the six line degrees minus 12). Other objects have zero cost. Since each triangle has three vertices, full cost is precisely 3(kH−l n₆−K+12G).

We reuse exactly the [physical two-family catalogue and exclusions](../2026-12-28-high-grid-triangle-tariff/) with separate G≤62 and G=63 cases, including the old at-most-six and two-private-grid results. No G=63-only inequality is used below 63. No ad hoc sampled grid is removed. All 24,594 retained columns from the original 27,750 are re-evaluated for each target and each case. K is even: K=6G+2Σ binom(d(T),2). Thus if k,l are both even, we round down to the next even number if necessary.

The scaled dual coefficients are integers, nonpositive on upper-bound rows and unrestricted on equalities. For each column we compute its exact target residual and in case this is negative apply its worst value to at most 99+Gmax+2·231+6Gmax objects, exactly as in the [original eight-degree tariff](../2026-12-28-high-grid-triangle-tariff/). This is a conservative integer adjustment, not a floating tolerance.

## Reproduce

Run `python3 -IBu verify.py` in this directory. With a split checkout supply the original `conway99-six-v1.tar.gz` as the only argument. Its Git blob and the decoded source are pinned. The base64 certificate is compressed JSON; no solver is needed to replay the proof. Output lists all 28 rational upper bounds, each integer cap, and all 14 derived literal-line inequalities.
