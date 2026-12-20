# Three-point color incidences and a repeated positive pair at rank 38

Zhang, Yongxian · 20 December 2026

Let a hypothetical SRG(99,14,1,2) have Seidel rank 38 over F7. We count actual signed-unit fields of the indicated charges, both orientations for neutral fields and just the displayed charge otherwise. The sum of the populations of 018, 026, and 337 is at least **2,459**. If 018 and 026 are absent, **at least 25,064 different 337 fields** exist; there is a *fixed unordered pair of positives* common to at least **seven** different 337 fields. If 016 is also absent, the corresponding bounds are **61,937** and **fifteen**. No negative triangles are assumed; these conclusions also hold if no marked negative triangles occur. They do not exclude any of these three families, rank 38, or the graph.

The pair count uses the known nonadjacency of the two positives of every 337. There are exactly 99·84/2 = 4,158 unordered nonedges. Count each distinct field once at its unique positive pair.

## The new linear identities

Write T_j for the four three-site induced shapes with j edges, and fix an ordered pair x,y of adjacency e=0 or 1. An outside point z has adjacency bits l,m to x,y. The counts of these points are 2−e for (1,1), 12 for each of (1,0),(0,1), and 71+e for (0,0). Let K_e(i,j) and K_T(i,j,k) denote folded mean marked-field populations over ordered realizations of the specified shape and order. For **one** field of a fixed color profile h, after colors i,j have been specified at x,y, exactly h(k)−[i=k]−[j=k] positions of color k remain. The mean over pairs gives the color-resolved equation
```
sum_{l,m} n_e(l,m) K_{e,l,m}(i,j,k)
   = (h(k) - [i=k] - [j=k]) K_e(i,j).
```
Here the order on the standard representative of the shape is permuted back to x,y,z. In particular this uses neither transitivity of the unknown graph nor independence of the marks. Uniformity of the third-point completions follows from the strongly regular parameters.

For a mixed raw shell use its signed-unit profile h as reference. Each corrected subfamily h' contributes on the right its actual directed (i,j)-pair count times (h'(k)−h(k)), divided by the fixed number 99(14 or 84) of ordered pairs. For 125 the exceptional field has one positive double, with multiplicity eight per oriented 016. For 026 its three exceptional profiles have respectively one negative double, one positive double, or both, with multiplicities 3,3,2 per 121. Their directed two-point colored incidence matrices are those in the previously published unitchart.py. The positive edge numbers are fixed for these three exceptional profiles (respectively 4,0,0). We do not impose a new equation on the mixed raw 127. The remaining input types here are 014,016,018,020,024,121,226,228,230,337. On 014 both the W and C sectors are covered; no assumption that the graph has such a root is needed.

This gives 644 written rational equations, of which 589 are individually nonzero modulo the old three-point linear equalities. Their residual row rank over Q is **31** in the old 180-coordinate chart, leaving a 149-dimensional homogeneous coordinate space (including its normalizing coordinate). These numbers refer to the **rank-38 three-point system**, not to the number of twelve-family support sets, extension types, or graph isomorphism classes.

## Bounds and their verification

All marked populations and their normalizations come from the [prior rank-38 three-point source and mother matrix](https://github.com/mxym/math/commit/991299211e8af622e26fbfeb4dda8b09f0d95f6c). For each of 018,026,337 the quadratic value at seven is nonzero. The W-folded (eligible per extension, divided by 8 and averaged) population is the graph-wide integer population divided by **344**, since a fixed field occurs in the fraction 8/(7³+1) of maximal extensions. A raw 026 should **not** be made zero when unit 026 is absent: its nonunit children from 121 are retained.

An extra nonnegative row used in the first certificate is U026 minus 8,316 times the ordered-shape W atom with the central zero and two positive endpoints of the 337. There are exactly 8,316 three-point paths (one for each choice of center and two nonadjacent neighbors), and each marked instance corresponds to a negative three-point path component in an oriented 026. Each such field has at most one such component, by the [signed-unit transfer theorem](../2026-12-20-unit-26-37-transport.md). The two other certificates do not need that additional inequality.

| Hypotheses | Objective | Exact lower bound before rounding | Positive terms |
|---|---|---|---:|
| none beyond rank 38 | 018+026+337 | 80083993901433/32568946304 | 57 |
| no 018 or 026 | 337 | 80083993901433/3195219208 | 48 |
| no 016,018,026 | 337 | 44998832233/726528 | 40 |

**Reproduce the certificates (standard library only):** extract the previous three-point mother package, then run `python verify-pop.py /path/to/shrink-tri0123-h-unit-pair-01-harm.json.gz` from the new archive. This also independently re-eliminates every one of the 644 written identities, verifies the rank increment, and checks each weighted coefficient of the three inequalities in the original coordinates modulo those equalities. Exact rational arithmetic only. The compressed marked-column dictionary is included.

**Regenerate the identities:** regenerate the intermediate raw charts using the method in the previous package (including its user/ sources and pydeps on the Python path when needed). Place global-tripcounts.py and reduce-global-trip.py in that directory, then run `python global-tripcounts.py` and `python reduce-global-trip.py`. The latter also implements optional published 337 negative-triangle inequalities; they need not be taken on trust for the three included proofs: verify-pop.py uses only the additional marked-path inequality identified above. The previous computational source used Python 3, NumPy, SciPy, SymPy and python-flint; candidate optimization is distinct from exact replay.

Archive: `rank38-global-color-trip-replay.tar.gz` (SHA-256 `b37520671f0facbc4890af7436ecf5d0982c5df254005279a30fba5656af861b`).
