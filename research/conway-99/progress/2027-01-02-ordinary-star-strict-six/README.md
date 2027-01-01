# A strict heavy-pair deficit at every nonempty ordinary star

Zhang, Yongxian

Work in a hypothetical SRG(99,14,1,2) of station rank 38 without ordinary light pairs. Put mₓ equal to the number of ordinary 016 axes through x, Pₓ equal to the number of unordered pairs of those axes sharing a full square through x, and e equal to the number of sites with mₓ=0. Write D for the total number of ordinary axes and b₄ for their number of unordered heavy pairs (absolute product four). Then

    mₓ>0   ⇒   Pₓ ≤ 6mₓ−1,
    b₄ ≤ 24D−⌈(99−e)/4⌉,       23b₄ ≤ 548D.

Thus even one nonempty star prohibits equality in the [six-per-unit bound](../2027-01-02-ordinary-star-six-per-line/README.md). Indeed ΣPₓ=4b₄ and Σmₓ=16D; since mₓ≤23, we also have 23Pₓ≤137mₓ at every site, including an empty one. The two global bounds are alternative ways to express the loss, not cumulative charges.

## Testing equality

Keep the [seven-color occupancy cut](../2027-01-02-ordinary-star-occupancy-cut/README.md) and the [conditions at high tips](../2027-01-02-ordinary-star-six-per-line/README.md). In particular an active tip of load t≥12 is central on each of its lines, and at most two such tips occur at a point. Add the [twelve-occupant theorem](../2027-01-02-ordinary-coedge-cap-twelve/README.md): omit t>12, and at t=12 omit any row with a fivefold label or with δ<24. Keep all other necessary scalar tip rows, including those not individually known to be realizable. All cited incidence bounds used here concern actual ordinary lines, not all neutral differences.

Suppose Pₓ≥6mₓ at a nonempty site with k active tips and j matched pairs of active tips. The local identity Σδ=30mₓ−4Pₓ now implies **Σδ≤6mₓ**, with the sum over tips. The [pointwise inequality](../2027-01-02-ordinary-coedge-deficit-nine/README.md) 13Pₓ+18k≤93mₓ already excludes a triple whenever ⌊(93mₓ−18k)/13⌋<6mₓ. The active-star population caps and mate range leave 60 triples. They are generated from the bounds, not taken from the certificate.

For 48 triples use one integer combination directly. The other 12 use incidence cuts: nine mark all tips with t≥4, and three mark all tips incident with at least three labels of occupancy 3, 4 or 5. Each cut exhausts all marked-set sizes h=0,...,k. At each h and for any union of colors, with degree w at the current tip and marked indicator ε, the valid inequality Σ εw≤Σ min(w,h−ε) comes from counting directed incidences ending at marked tips. The subset capacities and all row indices are the same as in the six-per-unit test; the stored scale 138 identifies the coefficient 6, and the assumed target now admits equality rather than testing only larger integers.

There are 216 prices and 1,305 nonzero multipliers. For each price, the verifier requires nonnegative weights on upper bounds, nonnegative value on every generated tip column, and strictly negative value on the target. Thus no nonnegative combination can give the necessary totals. The proof does not assume independence between neighboring stars.

Run `python3 -IBu verify.py` with Python 3.10+ and its standard library; the pinned [nonuniform-edge generator](../2027-01-02-ordinary-no-uniform-four-edge/) is read as a sibling, or its directory may be passed as the first argument. Numerical linear programming served only to find multipliers.
