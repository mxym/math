# Common site prices exclude eight more complete M48/Y4 layers

Zhang, Yongxian

Scope: selected rank-42 no-Fano palette, M=48, exactly four true 335 and four true 444 fields, normalized Y=t=1/2. In addition to the six upper W layers 604,606,…,614 in ad7c78bc, this proves exclusions at W=486,488,490,492,494,496,498 and 602. It does not exclude all M48/Y4.

Let a be the number of the 48 native 22-cocliques containing a given station. Sum the 143 public point-chart entries separately over each a from 0 to 48. Use n_a and the 13 nonnegative free physical entries as coordinates. Thus sum n_a=99, sum a n_a=22M, sum a²n_a=M(M+21)+14T. Impose the 13 global stock relations in the published master, and nonnegativity of each of its 143 affine coordinates in every stratum. All chart occurrences use their grade-normalized physical counts, not signed counts. The transpose of a price may have either sign on equalities; negative inequality prices from a numerical source, if any, are thrown away. Numerical discovery is not called during verification.

**Common energy rather than independent minima.** Use the previous exact conditional-energy rows (the common-point and six real-shell refund in the W522 witness, 9ac7b128). In the older universal price u, H_u(A2) is its convex-envelope relaxation of the stratum term. Replace that relaxation by the physical stratum sum. Retain the actual nonnegative local 143-row slacks and the differences from the 13 coordinate minima. The universal inequality has RHS H_u(A2)−u(t,W,E,T) before the six-shell refund. For each normalized shell (125,230,232,333,335,444) introduce one common mean-square slot. Its target test field is the sum of all native coclique vectors, centered; the code variable X is the negative of the sum of its centered projections. Each individual projection belongs to 14 M q/9+7Z for charge q. Therefore its second moment B obeys B ≥ −2η X−N(η²−49/4) for every midpoint η between consecutive allowed projections, with normalized shell mass N. Using the same B for all prices recovers their previous tangency and then refunds their old single-tangent cost. These rows are the already-used M48 conditional-energy equations restricted to the physical site variables, with no Y8-specific contact or eight-mark rule. Keeping a subset of the available midpoints makes the system weaker, not stronger.

**Price replay.** For every candidate, combine only checked rational rows and calculate the exact RHS. Each physical slot at a single site is at most its total normalized shell inventory. Across all sites, a given coordinate value x occurs at most 99 times per field, at most floor(norm/x²) when x≠0, and at most floor((norm−11q)/(x(x+1))) when x(x+1)>0, by the two signed integer budgets. For the six mean squares take the conservative upper bound 4,000,000 N: Cauchy gives each absolute single projection at most 48√(22×44)<2000. For residual negative price coefficients, subtract the full worst case. The code may use physical whole-population bounds and/or per-stratum bounds in combination; it computes an exact lower convex envelope on the two moments of n_a to do so. Every nonnegative distribution on integer a with the prescribed mean is a mixture of one- or two-point such distributions; the 48-coclique mean is not an integer. The second moment selects the corresponding point on the lower convex hull. If the resulting lower price exceeds the RHS, the whole physical candidate is excluded. Strict integer/rational comparisons only.

W | coarse E | full E,T | after previous universal cut | remainder
---|---:|---:|---:|---:
486 | 2 | 4 | 4 | 0
488 | 5 | 17 | 17 | 0
490 | 7 | 37 | 37 | 0
492 | 9 | 66 | 66 | 0
494 | 12 | 103 | 103 | 0
496 | 14 | 147 | 147 | 0
498 | 17 | 201 | 201 | 0
602 | 86 | 5049 | 158 | 0

Run `python verify.py /tmp` with verify.json beside verify.py and the same SHA-pinned source tree as 069e44ea/ad7c78bc. Python and SymPy suffice; no numerical LP package is used. The code imports the old input initialization but does not apply the eight-335 chart or its Y8 bounds.
Independent exact cloud replay: all eight full E,T domains matched the table and zero remaining candidates; process exit 0. Total full-domain count 5,624, with 733 after the previous universal cuts. The compressed numerical-discovery prices are replayed only as rational certificates.
