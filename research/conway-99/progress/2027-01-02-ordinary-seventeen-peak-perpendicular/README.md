# Every perpendicular ordinary misses the central site of a coherent seventeen with top cut

Zhang, Yongxian

Let A₀,…,A₁₆ be an oriented coherent seventeen of genuine ordinary 016 fields in an SRG(99,14,1,2), and suppose its completed sign cut (L,K) is (1,27). Let e be its sign vector and z the unique negative site of the auxiliary function δ defined in [the two top-cut paper](../2027-01-02-ordinary-seventeen-peak-pair/README.md). **Every genuine ordinary field g perpendicular to all seventeen satisfies g(z)=0 and e·g=0.** This is one common missing physical site, irrespective of how many such g there are. No modular rank, Fano hypothesis or absent shell is assumed.

Consequently two perpendicular coherent seventeens **cannot both have the top cut (1,27), even when both cover every site**: the present theorem forces an empty site in the second bucket, which the cited two-cut theorem excludes. Nor can one have (1,27) and the other (7,23), since the latter has no zero-load site among its surviving single-site types in [the exact majority ledger](../2027-01-02-ordinary-seventeen-triply-covered/README.md). This excludes two pairs of cut classes at rank 42 with 34 ordinary axes, not the whole 34-axis endpoint.

## The singleton case

The cited paper proves δ=ΣAᵢ+(A−2I)e/2 has seven positive sites C and one negative z (here A is graph adjacency). For each member Aᵢ, δ·Aᵢ=0; for the proposed perpendicular g we have δ·g=−3e·g∈6ℤ. When z is unoccupied by the original seventeen, the stated result follows from that paper. Otherwise its load is one: write F for its unique positive field. The seven positive sites are independent; precisely six neighbor z. Their unique nonneighbor t has e(t)=+1 and F(t)=+1. If g passes through z, orient g(z)=+1. If a of its four negative neighbors belong to C, then
```
δ·g = −1−a+g(t).
```
It is either 0 or −6. The former requires g(t)=+1, impossible: the orthogonal g and F would share z,t on one shore of each, contrary to the [rank-free no-copositive theorem](../2026-12-26-zero-016-no-copositive/README.md). Hence g(t)=−1, all four negative neighbors of z are among the six sites, and e·g=2. The sign is fixed only for this contradiction.

Label the eight sites in order z, two with e=−1, t, and four others with e=+1. Their loads are 1,4,4,1,2,2,2,2; among the eight, only the six specified edges at z occur. On those labels δ·Aᵢ=0 balances the incidences of each field individually. The two four-sites have at most one common label, since each pair of fields has just one negative intersection. Choose and normalize the labels on these sites and on z; then distribute their remaining required occurrences among the five positive sites. Applying the two-site physical flags of [the marked-site theorem](../2027-01-02-ordinary-seventeen-site-load/README.md) leaves 24 indexed completions, all equivalent. No eight-site Gram filter is needed. With labels numbered from zero the eight incidence masks are
```
256, 15, 240, 256, 24, 36, 66, 129.
```
Thus nine of the seventeen appear. The four last sites pair the distinct members of the two four-sets bijectively, so any permutation of those four sites lifts to a permutation of field labels, and the two high sites can be exchanged. There are just three cases for the four neighbors selected by g, according as they contain zero, one, or both high sites. Their indices together with t are respectively {3,4,5,6,7}, {1,3,4,5,6}, or {1,2,3,4,5}; all five have g=−1. Only z has g=+1 among the eight.

## Exact three-price census

For a site y among the remaining 91 take its coherent data (m,d,e), the mask p of its memberships among the nine named fields, its eight edge bits M, and the value g(y). The other eight fields are not individually identified. Since δ(y)=0, d=m+6 and the number of edges from y into C minus its edge to z is 1+(3−m)e. Intersections of the known neighborhoods respect the physical codegrees 2−[edge], both for y and a root and for a pair of roots after adjoining y. At every root the overlap with y is exactly the popcount of p against its incident label mask. The ordinary single- and two-site cut flags are imposed, with m≤6. This gives 3,224 physical columns before the new sign. If y neighbors z it cannot be in g (all four signed neighbors of z are named); g(y)=−1 cannot see a known negative, and a site outside g cannot see more than two known negatives by the ordinary exterior height bound. Positive sites away from z are **not** restricted to any particular arrangement in the g nucleus.

Each remaining option has its integer demand column. The ten global cut moments and the twelve ordinary marked moments at each high site are those of the cited marked-site proof, with the contribution of its own site restored before subtracting all eight named sites. For the two high roots let a,b be adjacency to y and i,j their label overlaps there. Their combined rows sum (over all 99 sites) to
```
Σ (ab, ij, eij, aej, bei) = (2−h, 14l+2uv, 0, −4e₁l, −4e₂l),
```
where u,v are the root loads, h their adjacency and l their common-label count. This uses the equal signed-shore Grams 7I+J and A Aᵢ=−4Aᵢ. Finally the sums of |g|, g, eg are 16,0,2; each of the nine labeled products with g sums to zero, and the g-neighbor sum at every root x is −4g(x). Subtract all known root contributions. Three integer multipliers evaluate nonnegatively on every remaining option but negatively on the required totals: respectively −126, −6, −6. Thus the proposed g at z does not exist.

For an ordinary g avoiding z, at most four of the six neighboring sites of C can belong to g (at most two of each sign); t can add at most one. Hence |δ·g|≤5, so the same multiple-of-six identity gives e·g=0.

Run `python3 -IB verify.py` (Python standard library). It independently regenerates the singleton core, the 3,224 options before g, and the enlarged 5,596 / 5,678 / 5,764 signed domains. The three strict prices are integers. No support from a floating optimization, nor an assumed ordering of the eight unmarked fields, is required.
