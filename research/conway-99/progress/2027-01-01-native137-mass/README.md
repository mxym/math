# The native 137 inventory forces at least 691 distinct 018 axes on L+226

Zhang, Yongxian

Let N,F denote the numbers of unoriented genuine 018 and Fano axes. In rank 38 with no genuine 016,026,121,230, the following bound uses no omissions of the 020,024,125,127,226,228,337 families:
    
    N ≥ 3748034/5425 + (6266/5425)(2−2F) + (679/3100)Δ.

Here Δ is an actual **excess number of native 137 fields**, not its normalized atlas probability. It is nonnegative. Thus F≤1 gives N≥691 (in particular the full L+226 face); F=0 gives N≥694, and F≤8 gives N≥675. For F=1 and N=691 the integer Δ must vanish. This does not prove attainability at 691, exclude all N, or assume that the original Hoffman population is zero.

**What Δ counts.** Use original (native) fields throughout. T=C123−99 and E count genuine native 123 fields and their positive edges. J=C222 counts the original Hoffman 22-cocliques; I=C028−12T+2E counts **oriented** genuine native 028s. Let K count the genuine native 236 fields (two independent exact shell readings in [the preceding 236 note](../2027-01-01-native236-odd-stock/README.md)). Then

    Δ = C137−14I−129T+27E−154J−K.

The [positive-double and Hoffman census](../2026-12-21-six337-97958-108381/README.md) gives exactly 14I+129T−27E distinct original 137s with positive doubles. For clarity: inverse a marked positive double by subtracting its station, giving a marked negative-single site in a raw 028. The 14I unit-source flags and the nonunit 028 contributions give 14I+144T−28E flags; the 15T−E double multiplicities are precisely the two-positive-double fields inverted to an unordered nonadjacent positive pair in a true 123. The separate 77J negative triples and 77J signed-unit 137s with a positive triangle do not spend any of those fields. The negative triple shifts to an original Hoffman indicator and is determined by its marked site outside that 22-set. The positive triangle is unique in its 137 by the [positive-tree theorem](../2026-12-21-raw137-positive-trees.md); it and the recovered 22-set are the other 77J construction. Neither construction assumes J=0. Native 014 is absent in rank 38; this is the native-shell condition in these censuses. We use none of the palette-restricted **numerical prices** of the old terminal six-type analysis.

Finally subtract the station at *each isolated positive* in a genuine original 236. The result has exactly one negative double, no positive double and no triple. That double uniquely recovers the site and the 236, so all these fields are distinct from each other and the three preceding pools. Every such 236 has at least one isolated positive. In particular Δ≥0; it includes all its isolated positives after the first. No disjointness between unrelated lower bounds for the same excess is assumed.

More explicitly, if K0,K1,K2m,K2p count the genuine native 236s with zero edges, one edge, two matching edges, or a three-vertex path respectively, then Δ≥6K0+4K1+2K2m+3K2p. Indeed these fields have 7,5,3,4 isolated positives. The remaining positive graph is three matching edges and one isolate; [the three-edge shape proof](../2026-12-21-last-six-H2-no-singleton/README.md) excludes a path plus another edge. At F=1,N=691 this leaves only the three-matching-edge shape and exhausts the stated 137 pools.

**Replay.** Run `python3 -IB verify.py /path/to/rank38-four-families.zip` next to [the previous directory](../2027-01-01-native236-odd-stock/) or supply its exact `rows.py` as an optional second argument. The zip is the concatenated base64-decoding of [the thirteen archive parts](../2026-12-23-rank38-four-family-overlap-2986/). Both input hashes are pinned. The 95 multipliers in price.json clear all 221 affine coefficients exactly; the checker verifies the signs of every multiplier, the four absent-family rows, and the exact coefficients on Δ and 2−2F. The slope is obtained by keeping those two terms on the right rather than dropping their inequalities. All other component and unrestricted color rows are the same input definitions as [the preceding certificate](../2027-01-01-native236-odd-stock/README.md). No optimizer enters the replay.

