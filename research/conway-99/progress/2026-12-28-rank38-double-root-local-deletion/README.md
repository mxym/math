# Pricing shared and disjoint roots after stationwise deletion

Zhang, Yongxian

Work in the rank-38 fourth branch (no genuine 018 or 026). Write D for
unoriented 016 lines, U,V for genuine positive-charge 228,230 fields. Let
H be the number of double-root 228s and S,T the shared- and disjoint-root
230s. These are actual roots in the sense of [the global inverse](../2026-12-26-230-roots-global/), not all positive pairs. Thus H<=U,
S+T<=V. The following two bills hold *simultaneously*, but are not added:

    3792D <= 572913 + 176U + 948(V+T) - 298H,
      16D <=   2277 +   5U +   4(V+T) +   3H.                 (1)

Combining with [#312](https://github.com/mxym/math/pull/312) gives

    1185V + 948T >= 64380 + 772U + 298H,
        5V +   4T >=   412 -   U -   3H.

Only the *disjoint* second root increases the net 230 bill. In particular,
**V>=48 without 228 and V>=39 if 228 is present.** If T=0, the respective
bounds are **83 and 70**. These last two are conditional: this does not
exclude disjoint roots. Neither support is closed.

## Which pairs must be deleted?

For each pair of physical 016 lines with absolute product two, orient the
representatives acutely. Call it red if a same-sign agreement cell contains
two points (positives in both or negatives in both). This includes the
*pure* pair with exactly two common positive points. The cap on any such
cell is two by the [three-same-mark budget](../2026-12-26-all-rank-016-angle-five-independent-339/).
If the pair has q oppositions then it has 2+q agreements, with q=0,1,2.
When red, it has respectively 1,1,2 size-two agreement cells and 2,4,6
common support stations. Each size-two cell gives one actual 230 root by
the same-shore inverse. Orient positive on that cell: its signed sum is
fixed by the marked positive-charge field and root, hence its unordered
parent pair is unique by 016 Sidon. There is no extra factor for two
parents or sign orientations.

Let B count the red pairs with q=2, and R count all 230 root flags.
Then the total common-station incidences of red pairs are <=4R-2B.
Indeed the three costs per pair are bounded respectively by 4,4,8-2.
Consequently at each graph station p independently, in the set of lines
through p, delete one arbitrary endpoint of each remaining red edge.
The surviving family is independent in this conflict graph. Its size
k'_p satisfies

    sum_p k'_p >= 16D - 4R + 2B.

There need not be one globally consistent set of surviving lines. In the
cleaned family any absolute-two pair is pure, with exactly two agreeing
sites on *different* shores in acute orientation. An acute-one pair with
a repeated same-sign agreement creates an actual 228 rooted flag, again
unique at a given marked field/root. Such a pair has either two agreements
and one opposition (three common stations), or three agreements and two
oppositions (five common stations). There cannot be two oppositions of
the same sign in an acute-one pair, by the no-224 double-shift argument
in [the three-source theorem](../2026-12-27-opposite-cap-three/)
or the [actual 228 invoice](../2026-12-27-016-125-root-quartet/228.md).
It has precisely one repeated agreement cell. Deleting these blue edges at
each p as well costs at most 5(U+H) station-line incidences. The resulting
red-and-blue-clean local size is k''_p.

## Paying for shared 228 and 230 roots with the same B

The four cross parent pairs in a shared 230 all have product two and
oppositions at the leaves y,z. A shared 228 (necessarily shared, since
there are only three positive sites) has two such cross pairs. To see
this, let its two root pairs be xy,xz and their parent sums be
d_x+d_y-w and d_x+d_z-w. The global inverse gives y~z and each parent
on one side negative at the opposite leaf. A first-side parent f has
f.w=-3 and values +1,-1 at x,z, so its two cross products sum to 3.
Neither cross product can exceed two: a positive four-product has unit
difference, and absolute three is excluded by no 026. Thus the two
products are one and two; the same holds in each column. The two
oppositions at y,z for a product-two cross pair exhaust its
oppositions, since its four agreements already saturate the two cells.

Conversely, fix a physical B pair that actually arises in either count.
Its two opposition sites now uniquely fix y,z (ordered by station
labels). In an actual emission one opposition has each sign in the first
parent, so there are just two ordered acute choices for f,h with
f(y)=h(z)=+1: (f,h) or (-h,-f). For a given choice the other parents
obey f'-h'=d_y-d_z-f+h. This nonzero sum of *two signed 016s* fixes its
unordered split by Sidon. Exactly one member of this split has positive
product with f: the same-side f' has product 1 or 2, whereas -h' has
negative product by the preceding cross tables. Hence f',h' are uniquely
assigned. Both f,f' are positive at y. They can have at most one further
common positive site, so x is fixed, then w=d_x+d_y-f-f' is fixed. This
argument deals with both costs together; the same choice cannot separately
pay for a 228 and a 230. In total 4S+2H <= 2B. Since R<=V+S+T, the red
deletion loss is at most 4(V+T)-2H.

## Why the station estimates remain valid

We do **not** apply a no-230 bound for the entire graph to the present
graph. For one p take the red-clean family of lines through p, with its
actual, unmodified C8 cores and graph. The ingredients of the local
[weighted square endpoint proof](../2026-12-27-rank38-weighted-station-root-158/)
are hereditary under this restriction:

* No equal-sign triple occurs. On any opposite nonedge with first
  endpoint p, the [local cap-two proof](../2026-12-27-rank38-no230-opposite-cap-two/)
  explicitly permits 230 in the host whenever all magnitude-two pairs in
  the pencil are pure +2 with just the two marked sites. This is exactly
  what red-cleanliness forces: an acute clean two-pair has no
  oppositions; in the pencil it already agrees on both required sites.
* A four-product contact is a pure square. The exclusion of the empty
  graph, path and disjoint matching requires only the true 026 absence
  and shell floors. The two-star self-codegree obstruction uses the
  two individual C8 cores. The [one-edge exclusion](../2026-12-27-angle4-square-only/)
  uses two 121s derived from that actual pair, physical codegrees and the
  two core height bounds; 230 elsewhere is irrelevant. In the remaining
  pair spectrum zero has no repeated agreement cell; three, five and
  higher are absent; a two-pair with a repeated cell has been deleted.
  Thus any singleton conflict charged by the old proof is an actual blue
  angular-one pair, not a new unpriced contact.
* For the integers k'_p,A_p,C_p of that local family the same nine
  price vectors therefore give **237k'_p <=5787+80A_p+8C_p**. The
  local exact occupancy, tip-flow, and empty-slot counts are for the
  selected lines, not for omitted lines. Through-line square occupancy,
  outer-end matching and the 24-wing r=18 obstruction all involve just
  those selected lines through the same p. In particular, they are not
  constraints equating survivors at two different centers.
* In the first bill a blue pair can be charged only at the two ends of
  its unique repeated same-shore pair. In the second bill a blue pair
  with three agreements can pay on at most two directed edges at its
  unique two-star center, **or** at both ends of its unique single
  agreement edge in the blind bill, but not both. At different stations
  we only select subfamilies of the physical blue pairs, so the upper
  bounds remain sum A_p<=2(U+H), sum C_p<=2(U+H). No one-root
  assumption on 228 is imposed. These are potentially overlapping
  accounts and are weighted separately, not counted as disjoint fields.
* With both red and blue deleted, the extra local hypothesis of the
  [23-line station theorem](https://github.com/mxym/math/commit/b29075935da79a84f3aacc87da271a3d259842cd)
  holds: every singleton in the relevant diagonal bins is exclusive,
  no blue credit or blind repeat can be used, and four-products may
  only use a square. The same colored endpoint, mate and triangle
  census therefore gives k''_p<=23. If there were more, take exactly
  24 of that family: its exclusivity and hereditary constraints still
  hold. The proof forbids precisely such a 24-set with those local
  properties; the 228s or 230s elsewhere are not census variables.

Summing the weighted local inequality and, separately, sum k''_p<=99*23
gives (1). For integrality use 16D+V>=2689+4U. The checker eliminates
all stocks below the four stated integer thresholds under (1), reporting
a first compatible tuple in each relaxation, **not a graph**. It also
checks the red-cell table, blue costs, shared-root product tables, signed
choice and global accounting coefficients. It does not enumerate SRGs
or reprove the imported local certificates. Replay: `python3 -IB verify.py`.


