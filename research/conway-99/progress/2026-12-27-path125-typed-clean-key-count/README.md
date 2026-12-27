# Path-bearing 125s: clean-square supply for every positive matching size

Zhang, Yongxian

Use the [all-rank dirty-pair identity](../2026-12-27-true125-clean-negative-square/) and the elementary [extra distinct key for a path](https://github.com/mxym/math/commit/204b4ff1b3b239b3b8d46dca6cccad7fb2fd2161). For each genuine 125 let a denote its number of positive edges, h its number of actual negative three-vertex path components and B its number of distinct clean signed squares. Let O count positive pairs contained in exactly one block of positive neighbors of a nonisolated negative. At every rank the following sharper table holds:

| (a,h) | Rooted block systems before / after isolated-edge pairing | O at least | B at least | Gain above the two-key baseline |
|---|---:|---:|---:|---:|
| (0,1) | 352 / 262 | 8 | **5** | 3 |
| (1,1) | 8,293 / 8,117 | 6 | **5** | 3 |
| (2,1) | 17,742 / 17,742 | 2 | **4** | 2 |
| (1,2) | 293 / 293 | 10 | **8** | 6 |
| (2,2) | 13,780 / 11,522 | 4 | **6** | 4 |

The counts are *necessary rooted local block systems*, not numbers of fields in a graph and not assertions that any displayed minimum is attained. There is no (0,2): two paths need four negative edges but at a=0 only three exist.

**Rooting with no loss.** The negative graph is a disjoint union of isolates, single edges and three-point paths, with a+3 edges. Its positive-neighbor blocks on seven points have sizes two for isolates, three for degree one and four for a path center. A positive pair can occur in at most two different dirty blocks. Any two negative vertices have at most two common positive neighbors, at most one when adjacent. Root a path and let C be its center's four positive sites and X the three remaining positives. Each leaf contains at least two points of X since it touches at most one C neighbor. Distinct leaves already share their negative center, so cannot have two common positive neighbors. Thus each leaf contains **exactly** one C site and exactly two X sites, their C sites differ, and their X pairs differ (and intersect once). There is a single rooted shape under permutations of C and X. Without loss fix C={0,1,2,3}, and the leaf blocks {0,4,5}, {1,4,6}. All remaining choices are enumerated with these labels fixed; in particular one cannot quotient the possible second center solely by its intersection size with C after fixing the leaves.

**Finite completion.** When h=2, try every other four-site subset with intersection at most two with C, and for each all choices of its two leaf triples satisfying the same actual adjacency and common-center bounds. Discard repeated blocks or intersections over two, and any positive pair contained in more than two dirty blocks. There remain r=3+a−2h negative components which are single edges; choose all sets of 2r distinct remaining triples. Each such triple must intersect any previously selected block in at most two; imposing the pair quotas on all seven positive sites during selection cannot lose any real core. Test whether these 2r triples have *some* perfect matching through intersections of size at most one. A real negative edge must satisfy precisely this necessary inequality. The verifier checks all matchings by recursively pairing the least remaining index with each possible mate. It does not demand that every pair of triples be adjacent, or infer nonexistence solely from the number of rooted types. For each admitted core count O and apply B=a+h+O/2+|Z|, with |Z|≥0. No missing positive-edge information or isolated negative information is implicitly imported: forgetting these constraints only enlarges the relaxation, which is safe for the stated lower bounds.

**Whole-inventory use.** If M_{ah} denotes the number of actual fields of a given type and A the total true 125 population, summing without overlap gives
```
ΣB ≥ 2A + 3M₀₁ + 3M₁₁ + 2M₂₁ + 6M₁₂ + 4M₂₂.
```
This substitutes for, rather than is added to, the earlier path-quantity increment. Equivalently the extra supply is at least 2Σh, with the further nonnegative additions M₀₁+M₁₁+2M₁₂. Thus 952 is replaced by 952 plus that same weighted increment on either rank-38 no-230 fourth support. To use after deleting near-edge or cap incidences, verify separately how much of this stronger supply remains. The table alone does not force positive M_{ah} or close either support.

Reproduce with Node, no packages: `node verify.cjs`. The checker verifies every integer histogram of O over the five enumerations.