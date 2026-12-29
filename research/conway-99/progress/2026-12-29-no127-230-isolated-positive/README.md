# Thousands of 230s with an isolated positive on either remaining no-127 support

Zhang, Yongxian

In the rank-38 first entrance (genuine 018, no genuine 026), suppose there is no genuine 127. Write Vj for the number of positive-charge genuine 230 fields having j edges on their four positive points. That induced graph is a matching, so j=0,1,2. Count the fields themselves, not four-set keys and not root decompositions.

| genuine 228 | distinct 230 fields with at least one isolated positive, V0+V1 | isolated positive occurrences, 4V0+2V1 |
|---|---:|---:|
| absent | at least 6331 | at least 12824 |
| present | at least 6337 | at least 12836 |

Thus in either case there is a *single* station occurring as an isolated positive in at least 130 distinct genuine 230 fields. This does not show absence of either support. Different objective extrema need not be realized simultaneously.

Let V=V0+V1+V2, E=V1+2V2=693·344 a471, Q=8316·344 a2643, and L=L22 be the number of unoriented genuine 022 axes. By the [mutually missed edge theorem](../2026-12-28-230-disjoint-tricolour-bridge/two_edge_stock.md), V2≤L, also V2≤E/2. Thus V+L−E≥0, 2V−E≥0, and
```
V0+V1=V−V2 ≥ V−(39/40)L−E/80.
(4V0+2V1)/2=2V−E.
```
The [zero-cap stock](../2026-12-28-230-disjoint-tricolour-bridge/isolated_stock.md) gives 6V−3E−Q≥0. We rerun the [published cap-four inventory](https://github.com/mxym/math/commit/dcced22a75ddbec513a01529be9eb605284da6f0), with these physical inequalities available. The checker inspects every nonzero multiplier (the presence of a valid row in the cone is not a claim that it was needed). At the end, the left hand side of the first price is bounded above by the integer V0+V1, *not* itself treated as an integer. For the second price, round up 2V−E, which is integral, before doubling.

**Interpretation as a physical 131 inventory (all ranks).** For a positive p of a genuine 230 v let x=v−d_p, where d_p has charge 1, square 23, coordinate 3 at p, −1 on its neighbors and 0 elsewhere. Using d_p·v=7v(p)+2q(v)=11 gives q(x)=1, x²=31, x(p)=−2. No other negative double occurs; its positive doubles are precisely the positive neighbors of p in v. Conversely, every such raw 131 with a negative double at p yields v=x+d_p: q(v)=2, v²=31+23+2(−14+2)=30. All raw 230s are genuine by the cited purity proof, and v(p)=1. This inversion recovers the unique negative double and the entire field. Hence the last column counts **distinct actual raw 131s** with a negative double and no positive double; it is not a lower bound on genuine 131s. The cells with both signs doubled number exactly 2E. For completeness the bank of all raw 131s with a positive double (including those with both signs doubled) contains 22L actual raw 131s: x−d_q at a positive double is genuine 022, negative at q, and the inverse from any oriented 022 with a marked negative q has its unique positive double there. Larger magnitude coordinates are impossible by station shift: a negative triple gives charge 2 of cost ≤16, and a positive triple gives a nonzero neutral field of cost ≤8 (equality with zero would imply x=d_q with square 23). Thus among all raw charge-positive 131s (total R131 including the genuine ones) the genuine population is R131−4V−22L+2E. The bounds above use only the exact 230/022 pricing, not an assumption about how few raw 131s there are.

Reproduction: `python3 -IB verify.py` in a full checkout, or provide the five original inputs as in the cap-four inventory. Four strict rational certificates check all 221 coordinates, across the full J range (D=0 lies inside the verified 0..12 block).
