# Result: none of the 15 singular Z graphs occurs in this branch

Zhang, Yongxian.

At original rank 38, under the genuine support-14 binary-island setup, three D--D edges, and two leaves on Z, every realizable Z must satisfy 1ᵀ(3I-A_Z)^{-1}1 < 20 strictly. In the published inventory of 2175 topologies, 66 violate positivity, 15 have equality and 2094 are strict positive. Seven of the 15 were already excluded by the denominator-six or denominator-fourteen arguments. Here the eight denominator-two types all fail, across all 216 old double markings. Thus all 15 singular cases are removed; no claim of existence for any strict positive candidate is made. See the separate 85 strict-case certificates for a further independent reduction to at most 2009.

Each of the eight 31-site tables has exact integer row proofs excluding 197 of the 216 marks. Five of the same 19 residual marks were excluded by the published 21-site proof. For the remaining 14 per type, exhaust actual D placements modulo relabelings of Z and all necessary single-site extensions through the virtual rank-38 form. Each of the 112 terminal status rows is zero (no surviving placement and no cutoff). Complete realized 38-site relative placements before later testing were not treated as distinct hypothetical graphs.

type 0 actual 14, D nodes, trials, complete, Gram, maxdepth 259 60063 19 12 1
type 1 actual 14, D nodes, trials, complete, Gram, maxdepth 26062 13129038 1562 4164 3
type 2 actual 14, D nodes, trials, complete, Gram, maxdepth 46609 26485011 2492 5895 3
type 3 actual 14, D nodes, trials, complete, Gram, maxdepth 488648 252217497 15355 54105 3
type 6 actual 14, D nodes, trials, complete, Gram, maxdepth 4859 1910596 74 1438 4
type 7 actual 14, D nodes, trials, complete, Gram, maxdepth 639137 375104698 3444 14368 4
type 8 actual 14, D nodes, trials, complete, Gram, maxdepth 582144 367793482 1118 2524 3
type 9 actual 14, D nodes, trials, complete, Gram, maxdepth 4351749 3301416572 21146 78301 4
Totals 6139467 4338116957 45210 160807 4

The 4,338,116,957 count is raw mask-loop trials, not four billion different diagrams. The more informative counts are 45,210 complete relative D placements, 160,807 subsequent search nodes and at most four additional physical points needed on a tested branch. The verifier compares every per-domain receipt. The search binaries do not need a SAT/LP solver.

Run `python3 replay_join.py` in the layout described in README.md. It reruns both the row-certificate and the full relative-position search; to verify only the saved receipt bookkeeping use `python3 replay_join.py --check-table`, which is not a new full search.
