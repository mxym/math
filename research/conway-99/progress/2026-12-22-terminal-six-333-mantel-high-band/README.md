# Rank 38 terminal six: 333 caps and low-degree 22-cocliques

> **Later result:** the entire former high window 100,229–100,248 has now been [excluded by integer trees](../2026-12-22-terminal-six-upper-tree-100228/README.md). The conditional demand bounds below remain valid, and the rank-free structural result is unchanged.

Zhang, Yongxian

On the terminal-six (H0,Q=1,T=E=0) branch, write B for the actual
337 population. With the certified upper B≤100248 and the certified
G014=0 on B≥100229, three exact dual combinations give:

| Lower threshold on B | Actual G333 cap | Unordered intersection-eleven pairs cap |
|---:|---:|---:|
| 100229 | 20 | 100 |
| 100240 | 16 | 64 |
| 100245 | 15 | 56 |

The right column uses the [rank-free Mantel bound](../2026-12-22-rank-free-333-intersection-eleven-mantel.md),
not an identification of all raw 022 fields with pairs of actual cocliques.
G333 measures actual positive-charge cost-33 unit negative fields, which
are exactly the carriers in the Mantel proof. The actual number of
22-cocliques is already at least 88 throughout the first band
([exact prior shell certificates](https://github.com/mxym/math/commit/8852e555217de91b10ceccdc531785a649094267)).
Hence at least 24 actual 22-cocliques have degree at most one in the
intersection-eleven graph at B≥100240; at least 32 do at B≥100245.
This does not exclude any of these bands by itself.

Replay with
`python verify.py OLD TRANSFER STATION UNRES CONVEX STOCK JOINT shells.json`,
using the same first seven inputs as the
[100248 exact upper package](../2026-12-22-terminal-six-exact-tree-100248/README.md).
The verifier uses the original low-tail source and the already published
full-deck row, adds the stated band ceiling, floor and actual G014 equality,
and checks each 49-term rational dual in the exact equality quotient.
Optional FLINT accelerates the exact RREF. No optimizer is used in replay.


## Consequence for actual favorable 569 images

In the same bands every actual 22-coclique is nonnative, since H=0.
By the [certified nonnative-axis tradeoff](https://github.com/mxym/math/commit/3902f5fb129bb25224b323ad716d84fc26f8b792)
and the shell bounds G123≤112, G222≤111 and G014=0, each of the K actual
cocliques has at least ceil((843754−2960·112−105·111)/95)=5270 favorable
337 incidences. An incidence maps (b,C) to w=b−1_C. For fixed w,C the
field b is recovered, and any two different inverse cocliques meet in
eleven; there are at most three inverse cocliques per w by the
[three-inverse bound](../2026-12-22-favorable569-three-inverses.md).
Write d(C) for the intersection-eleven degree of a coclique and give
each input incidence at C weight 1/min(3,d(C)+1). Every fiber of size f
has f≤min(3,d(C)+1) for each of its inverses, so the total weight of a
fiber is at most one. If each coclique supplies at least A favorable
incidences and the intersection-eleven graph has E edges, then
$$
 U\ge A\sum_C \frac1{\min(3,d(C)+1)}
    \ge A\max(K-E, (2K-E)/3).
$$
The last inequality uses the two pointwise lower bounds 1−d/2 and
(4−d)/6 and the degree sum 2E.

For A=5270, K≥88, and the proved E caps of 64 and 56, there must be
at least 196747 distinct actual favorable 569 images at B≥100240, and
at least 210800 at B≥100245. This strengthens the demand, not the
supply bound; it is not a contradiction.
