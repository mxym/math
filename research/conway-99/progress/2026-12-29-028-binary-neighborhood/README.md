# Four orthogonal 018 splittings of a 028 with independent 022 shores are impossible

Zhang, Yongxian

**Any rank.** Fix a neutral norm-28 field `h` (unit or not), and a family of distinct actual unordered splittings `h/2 ± w_i` into genuine 018s. Assume its `w_i` are mutually orthogonal over the **reals**, and that the two shores of each `w_i ± w_j` are independent in the physical graph. Then the family contains at most **three** splittings. This is conditional on both hypotheses, not a cap on arbitrary four norm-18 vectors or on arbitrary 028s with unrestricted splits.

The published [rank-38 028 quotient bound](../2026-12-29-028-orthogonal-quotient/README.md) shows orthogonality for the two five-marker portfolios. The additional independence hypothesis is automatic in L (020 present, 230 absent), **not** asserted in W. Indeed `w_i±w_j` are unit 022s: they are differences of 018s and their squared norm is 22; an absolute value at least two would give charge-one square ≤17, below 21. If an oriented 022 `v` has adjacent positive entries `a,b`, then `d_a+d_b−v` has charge two, norm `36+22−28=30`, with values +1 at those two sites, and at all other sites ≤1. A value ≤−2 would yield, on adding its station field, charge three and norm ≤25 below 33. Thus it is a **genuine** 230, impossible in L; reverse signs for the negative shore. Genuine 018s have independent shores at all ranks; see the all-rank short proof in [the 024 invoice](https://github.com/mxym/math/commit/b08d3581542bdb16a5f2d1b3caabb0365b4460a8).

## Reduction to four balanced binary columns

Suppose four splittings exist and discard any others. Each `w_i²=11` and `h·w_i=0`. At any site `|h|≤2`. If `h=±2`, all eight corners have that same sign and `w_i=0` for each i. There cannot be two doubles with the same sign: reverse if needed to put +2 at x,y; then `h−d_x−d_y` has sum +22 and square `22−14Axy`. Equality is possible only with all its nonzero coordinates +1. If x,y are nonadjacent its x-coordinate is −1; if adjacent its square is <22. Thus the double count t is 0,1 or 2 and the two doubles, if both present, are opposite. For t=1 reverse to make the double positive. There are `s=28−4t` single sites. At h-zero sites at most one `w_i` is nonzero, since otherwise one of `w_i±w_j` would have a double.

At an h-single x write `c_i(x)=2h(x)w_i(x)∈{−1,+1}`. Each column is balanced by `h·w_i=0`; two are orthogonal because `w_i·w_j=0` and outside the singles the cross-products vanish. Hence every two-column pattern occurs `s/4` times. The four labels of each single site form its binary word. Its **actual h sign** is separate. The positive-single count is respectively 14,11,10 for t=0,1,2.

Same-sign single neighbours must have complementary labels: any agreed bit would place the two in one independent 018 shore. Opposite-sign single neighbours can differ in at most one bit: two differing bits give equal signs of `w_i` across the two vertices for both i, so one choice of `w_i±w_j` takes the same nonzero value at both, contrary to independent shores. A double has no neighbouring same-sign single (all corners contain the double), or same-sign double. At a positive single vertex x let r be its number of same-sign single neighbours and d indicate adjacency to the opposite double. Since `Ah=−4h`, it needs exactly `4+r−2d` negative-single neighbours; reverse signs for a negative single. In particular, to obtain an upper bound on the necessary cross-degree, add to `4−2d` the number of possible same-shore neighbours: the upper bound is the number of vertices of the same h-sign bearing the complementary word.

## Exhaustive finite check

`geometry.py` uses only Python's standard library and enumerates a necessary relaxation. It builds each next binary column by assigning how many copies of every old word take +. It enforces the correct count of + and of its intersections with all prior + sets, hence covers precisely the strength-two arrays. For prefixes of fewer than four columns it identifies permutations and independent bit flips, which correspond to reordering splittings and exchanging their two corners. The last extensions are kept literally; no assignment of a physical shore is removed by prefix normalization.

For a word with r copies on one shore, all their cross-neighbours lie in the opposite shore's Hamming-radius-one ball, size at most b. If d of those copies see the opposite double, at least `4r−2d` cross-incidences must be distributed over the b available singles. The sum of `choose(degree,2)` is at most `2 choose(r,2)−choose(d,2)`: every pair has at most two common neighbours and two double-adjacent copies already share that double. Balancing the incidences gives the minimum possible sum. The function `required` checks every d, including whether an individual can receive four (ordinary) or two (double-adjacent) neighbours. Partial shore assignments use **upper** bounds on available ball sizes; they cannot omit a real completion. Along with the sum of minimum required double adjacencies on each side this already suffices for t=0 and t=1. The latter double has exactly eight opposite single neighbours by `Ah=−4h`.

For t=2 let b be adjacency of the two doubles. Each double sees exactly `8−2b` opposite singles. In every one of the four columns, exactly `4−b` of these are assigned each way, as the two genuine 018s through the double each have exactly four opposite neighbours. Enumerate all these balanced subsets on each side. For each positive single enumerate all negative-neighbour subsets inside its Hamming ball with size between its required `4−2d` and that number plus the same-sign complementary-word multiplicity. Its number of neighbours which also see the positive double is at most `2−bd`, since the opposite double is already a common neighbour if `b=d=1`. Reverse the same check at negative singles. Depth-first row selection respects the column-degree intervals and the codegree-two limit (reduced by one when the two rows share a double). These are necessary conditions; no existence assertion is made from passing an intermediate filter.

| s | t | doubles adjacent? | four-column extensions | complete shore assignments after ball filter | assignments admitting the required crossing graph |
|---:|---:|:---:|---:|---:|---:|
|28|0| – |168|0|0|
|24|1| – |146|0|0|
|20|2|yes|48|48|0|
|20|2|no|48|1,488|0|

`python3 -IB geometry.py` regenerates all four rows without a table of precomputed representatives. The separate discovery implementation gave the same figures.

## Exact first-entry consequences

Use the [signed-residue baseline](../2026-12-29-018-signed-residue-triples/README.md); add the three local degree/second-moment secants for `0≤j≤3` also on the native 028 shelf. The nonnative shelf already has cap three. In the five-marker L case this gives

```
2369 ≤ N018 ≤ 2443,       B337 ≥ 56103,
a7 ≥ 76348,               a7−2 L22 ≥ 68186,     a7−18 L22 ≥ 2885,
a4−c4 ≥ 340729,           c4 ≥ 1393,
2(U0+U1) ≥ 375097.
```

In particular **some single true 022 must admit at least nineteen distinct unordered splits into genuine 018s**: each acute angle-seven pair contributes one oriented-sum split at its unique unoriented 022 axis, so otherwise `a7≤18 L22`. This strengthens the earlier three-split demand in L. The previous L upper bound was 2934: all 491 integer levels 2444–2934 are now excluded. `2(U0+U1)` is even, so there are at least 187,549 distinct actual `(22,22,28)` boxes and at least 750,196 actual negative `(4,7,7)` triples. The lower endpoint 2369 is from the five-marker demand theorem. These are **not** a closure of L or W. No formal 028 color is substituted for an actual split. Run `python3 -IB verify.py` for the full geometry plus all original 221-coordinate prices, optionally passing the same five source paths as in the signed-residue package.
