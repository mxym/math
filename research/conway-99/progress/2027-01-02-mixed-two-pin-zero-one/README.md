# Neither 125 receipt of a perpendicular two-point Fano/ordinary pair has two positive edges

Zhang, Yongxian

Let A₂ count the unoriented Fano/ordinary axis pairs of inner product zero with exactly two common support points in an SRG(99,14,1,2). Write n_j for the number of true 125 fields, oriented to have sum −11, whose seven positive sites induce j edges. Then

    2 A₂ ≤ n₀+n₁.

This drops the two-edge shelf from the [paired 125 invoice](../2027-01-02-mixed-perpendicular-two-pin-traces/); it does not invoice the pair twice. There is no rank or missing-field hypothesis. This proof does not exclude (1,1) or every A₂ pair.

**Pins.** Orient f and d so their two common points x,y belong to the positive Fano shore, with d(x)=1,d(y)=−1. They are nonadjacent. The linked invoice gives exactly two ordinary sites outside the Fano which are Fano-blind, one on each shore. All other ordinary-private points see one neighbor on each Fano shore. Blind sites miss both shores and are independently placed. The receipts are (3I−A)eₓ−f−d and (3I−A)eᵧ−f+d. All seven positive vertices of each lie in the 28-point union, whose induced graph therefore determines their positive-edge counts. The two receipts are distinct and cannot be reused by another source by the [whole 125 invoice](../2026-12-24-mixed-fano-016-and-ff-125-whole-inventory.md).

**Alignment and coverage.** Fix the bipolar ordinary 16-point graph (the verifier lists its eight rows). Each of its eight high vertices sees two sites on each shore. On either shore the eight pairs with only one common neighbor in the core occur exactly once as the two neighbors of a high. Thus the high footprints give a bijection between the two lists of deficient pairs. From all 8! bijections the [labeled high atlas](../2027-01-02-mixed-path-four-one-orbit/) retains 1,820 distinct hosts using only necessary common-neighbor and trace-supply bounds. On each host the remaining low trace multiplicity for opposite sites i,j starts at 2−Aᵢⱼ and is reduced once for every high seeing both. Each high trace itself occurs once and there are eleven empty traces.

The eight shore-preserving ordinary automorphisms put the 32 possible ordered nonedges x,y into four orbits of eight. For each representative retain **all 1,820 hosts**, hence 7,280 aligned entries. The 168 shore-preserving Fano symmetries are transitive on the 42 ordered distinct same-shore pairs, so place the first two Fano positives at x,y in that order. Their pointwise stabilizer has order four; it fixes each ordinary label, including every labeled high. Its four permutations are computed from the Fano graph.

**Rebuild the 28-point union.** Give each of the seven Fano negatives an available ordinary footprint with the prescribed incidences at x and y. On the ordinary-private sites these seven masks are disjoint: each bright private site has a unique Fano-negative neighbor. Their union there must omit exactly the two opposite-sign blind sites; these are not adjacent to each other. Every ordinary-private point already adjacent to x or y is bright and must be in the union. The remaining positive Fano incidences of the bright points form a partition among the remaining five Fano positives. Empty parts are allowed, and every footprint spent at either stage is debited. This specifies every edge of the union. Check degree/codegree upper bounds, the two induced cores, independence of ordinary highs and of Fano blinds. The positive-edge counts on all surviving named boards are:

|Sorted counts on the two 125 receipts|Named boards|
|---|---:|
|(0,0)|79,652|
|(0,1)|128,776|
|(0,2)|208|
|(1,1)|5,648|
|(1,2) or (2,2)|0|

**Eliminate the 208.** On this domain retain the lexicographically least list of twelve ordinary footprints under the four Fano permutations fixing x and y individually. There are 52 representatives; no ordinary high or root alignment is changed. Attach eight separate high labels. A Fano-private vertex with a high footprint *must* be identified with the uniquely labeled high having that exact mask; no other Fano vertex can be that high. All other highs remain distinct new vertices. Non-forced high-to-Fano adjacencies are **unknown**, not fixed as nonedges.

Run the unmodified [geometric consistency checker](../2027-01-02-mixed-path-four-unique-ordinary/) with exactly one Fano. Every two-Fano-specific loop is empty. The checker tests degree and common-neighbor capacities, the bright/blind rule, independence of blind sites, exact trace counts on the two supports, and simultaneous integral exterior incidences. Any search limit is a possible return, never a rejection. All 52 representatives fail. The entire calculation uses integer arithmetic. The driver checks the upstream files by SHA-256, regenerates the hosts and symmetries, and compiles in a temporary directory:

    python3 -IBu verify.py

Optional arguments: the one-orbit and unique-ordinary upstream directories, respectively.
