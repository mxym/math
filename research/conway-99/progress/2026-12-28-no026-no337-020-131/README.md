# Without genuine 026 or positive 337, at least 131 genuine 020 axes

Zhang, Yongxian

In rank 38, if the genuine 026 and 337 shelves are empty, **L≥131** for L the number of all actual unoriented neutral 020 fields. This improves the [earlier threshold 115](https://github.com/mxym/math/commit/1497567048cea597f1408769f3aa9dc41844eb74). It excludes the whole 018-present/no026 face with B=0 and L≤130; it does not exclude graphs with L≥131 or with B>0.

Write D for the number of actual unoriented 016s. If D=0, B≥[2781](https://github.com/mxym/math/commit/0ef5ccc463ea723366357575aa60a773bde9a905), so in the stated case D≥1. With genuine 026 absent, D≤148 and g+8D≤2772 by the [single-star theorem](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24), where g counts actual positive-charge 121 fields. An ordinary 016 has eight points on each shore, four cross-neighbors at each, hence exactly **32 distinct crossing edges**. None carries two independent centered 121 directions, by [the rank-38 M1 theorem](https://github.com/mxym/math/commit/02da60cf949bc78d28dace8ab8d3c0da061c126f) and [angle-five exclusion](https://github.com/mxym/math/commit/63ec87200346086344be5a11706f4f241b24866a). These statements do not require that 018 be absent.

## Real edges and the pair histogram

Orient a pair of distinct ordinary 016s to acute inner product j. By the [complete genuine no026 pair discussion](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24), j=0,1,2,4. Their common graph edges join either two agreeing cells ++ to −−, or two opposing cells +− to −+. A cell has size at most two by the three-same-sign prohibition. At j>0 each opposing cell has size at most one by reversing one field and applying the negative-product co-positive prohibition. At j=0 all four cells have size at most one (the zero-product co-positive theorem). Thus the upper bounds for common edges at j=0 and 2 are respectively two and five. At j=4 the whole intersection is one signed square and contributes four. At j=1, a repeated agreement on one shore together with one or two oppositions is excluded in the cited pair classification; with just one agreement there are no oppositions, while with one agreement on each shore there is just one opposition. Hence at most one common edge. This gives the physical bound C=2b0+b1+5b2+4b4 for the total pairwise crossing-edge collisions, b_j the numbers of distinct unoriented source pairs.

Let K be the number of graph edges without two centered directions. At most two directions occur on any edge, and each is exactly two fields, so K≤1386−g/2. If r_e is its number of ordinary crossing sources, then Σr_e=32D and Σbinom(r_e,2)≤C. For integral t≥1, sum binom(r_e,2)≥t r_e−t(t+1)/2 over the K edges, including the unused ones, to get

    t(t+1)(2772−g)−128tD+4C ≥0.

Also for any h≤D, the union of the crossing edges of any h sources has size ≥32h−5 binom(h,2) by the first two inclusion-exclusion terms. It is contained in those K graph edges. Thus g≤2772−2[32h−5binom(h,2)]. The arithmetic in this paper uses h=min(7,lower D). In particular one actual 016 by itself costs 32 physical non-double edges, giving g≤2708, not 32 single-direction fields.

## Exact original-221 disjunction

Suppose L≤130. Let Q count actual (20,20,32) boxes. The published orthogonal-box bound gives Q≤5L²/12≤650L/12. On an interval u≤D≤v impose 2Σb≤(u+v−1)D−uv, exactly the chord consequence of 2Σb=D(D−1); for a singleton take the exact pair count. These conditions refer to one physical graph, not to averages of graphs of different D.

The verifier independently replays each original-221 dual using the [pinned three-stock source](../2026-12-26-rank38-three-stock-whole-rank) and its two input files. Intervals and ceilings of the derived lower bounds, **conditional on the tested L≤130**, are:

| D | 1 | 2 | 3–6 | 7–16 | 17–24 | 25–35 | 36–40 | 41–44 | 45 | 46 | 47 | 48 | 49–55 | 56–85 | 86–148 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ceil(lower bound on L) |164|131|140|149|153|143|137|133|132|131|131|132|133|141|176|

Every case contradicts L≤130. No LP feasibility tolerance is used. The check rejects gaps/overlaps in the D cover, negative inequality prices, duplicate rows, nonmatching rational component sums and non-strict intercepts. Run `python3 -IB verify.py` from the repository, or pass the original 2986 atlas ZIP, small-shelf verify.py and three-stock check.py as three inputs. The prices.b64 parts encode one hash-checked lossless JSON of fifteen original certificates.

Independent maintainer-side full cold replay exited 0; all 148 positive D values covered without gaps, 15 cases and 1857 terms with 221 exact component identities on each interval, every resulting bound strictly greater than 130.
