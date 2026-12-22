# Rank 38 terminal six: 333 caps and low-degree 22-cocliques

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
If at least one inverse is one of the L degree-at-most-one cocliques,
there are at most two inverses in that fiber. Thus at least L·5270/2
different outputs have multiplicity at most two. If there are U different
outputs in all, summing fiber sizes gives 3U ≥ (K+L/2)·5270.

Consequently there must be at least 175667 distinct actual favorable
569 images at B≥100240, and at least 182694 at B≥100245. This strengthens
the demand, not the supply bound; it is not a contradiction.
