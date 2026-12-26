# Six exterior support points cut the red-free single-double 026 capacity from eleven to three

Zhang, Yongxian

For an unoriented true nonunit raw-026 axis with exactly one coordinate of magnitude two, **at most three genuine 018 decompositions can form a red-free family**, at any rank. Red denotes absolute scalar product 14 between the full differences w=x−y. For rank 38 without genuine 016, 026 and 337 this and the [double-double cap 21](https://github.com/mxym/math/commit/93da27eb047d7fe8a52867957f924e9060f14dac) give **E5≤30g, g≥1972, and at least 293 physically doubled 121 edges**. We do not exclude the remaining J=0 subface or the entire rank.

## Why only six further vertices need to be named

Choose the unique orientation giving q=d_p−c a single positive double at p; c is the genuine 121 with p an isolated positive. Use the complete [29-site diagram and its four physical orbits](https://github.com/mxym/math/commit/0c2ec607f4f6f3519e4903d1b20c4302469b2228). Besides p, this diagram contains all 14 of its neighbors, and the other four positive and ten remaining negative vertices of c. The complete q on it consists of +2 at p, **six zero tips** Y in positions 1–6, twelve negative and ten positive singles in positions 7–28; q vanishes outside. The old generator canonicalizes only the explicit duplicate multiplicity labels and their named star automorphisms; it checks all 71,616 / 140,154 / 122,588 / 7,436 complete boards.

In x+y=q the two signed-unit 018s both have +1 at p. Their positive shores are independent, hence x and y must both vanish on its six zero tips. The full difference w=x−y has sum zero, squared norm 46, w_p=0 and w=±1 at the 22 singles. On a q-zero point it can only be 0 or ±2. Thus **precisely six** exterior sites carry ±2, since 46−22=24. For a given named 22-signature s let m=(12−Σs)/4 of those sites carry +2, the others −2. This count is exact, not a cutoff. The six sites constitute the entire support beyond the 29-site diagram for *both* 018s.

Every exterior residual site v has exactly two parents among the complete 14-neighborhood of p. Every pair of nonmate parents occurs at most once: the other available common neighbor besides p is unique. If v has sign σ=±1 (w_v=2σ), it cannot see a signed singleton i with w_i=σ: either x would have adjacent like signs or y would. It cannot see another residual with the same sign either. As Aq=−4q and q_v=0, it sees equally many positive and negative q singles. Write k for their total. From Aw=−4w it must have exactly 4−k/2 neighbors among the selected opposite-sign residual sites. In particular k is even, k≤8, and the new induced graph is bipartite. No edges to outside these 35 are needed to evaluate the eigen-equations.

On a signed old singleton i the required number of residual neighbors is exactly (4+s_i (A_old s)_i)/2, all on the opposite side. At a zero tip i the difference between the required numbers of positive and negative residual neighbors is b_i=−(A_old s)_i/2. Consequently the two numbers there are max(b_i,0)+u_i and max(−b_i,0)+u_i for some integer u_i≥0. The total number of parent contacts of the positive residuals must be 2m (and 2(6−m) for the negative residuals), fixing Σu_i. The code tries all distributions on the six zero tips, rejecting only invalid capacities. Each of the old pair budgets is 2−A_ij−(A_old²)_ij, i≠j.

## Exact 35-point feasibility and families

A cheap first test assigns signed-single demands to unlabeled opposite-color residual sites, quotienting permutations of sites that have exactly the same partial incidence. It checks capacities and that each completed site's positive and negative q contacts balance. A bounded search that gives up **keeps** the signature. The stronger continuation explicitly generates all potential residual rows: choose any still-available pair of p-star parents, and any subset of the remaining fourteen old sites permitted by the signs. Each row is checked for q balance, induced old-site common-neighbor bounds, the residual degree above and absence of like-sign edges. This step omits no exterior site of a real decomposition. Rows for each sign are selected to meet the *exact* old-site incidence targets and cumulative pair budgets. When branching on a deficit coordinate, earlier alternatives are omitted only after trying them as the first selected row that covers that deficit, an exhaustive partition of unordered selections. In particular two physically equal parent labels cannot be silently used twice. All bipartite edges between the two residual sides are enumerated (at most nine binary choices), with the required degrees. On all 35 vertices the program checks common-neighbor ceilings and both original 018 fields. At a neutral site of an 018, t, the number of neighbors in its positive shore, is also its number in the negative shore, and t≤3: (A²1_P)_v=18−t while the t negative neighbors already contribute 4t. This needs no assumption on other fields.

The outer stage uses the preceding 29-site proof's integral projection lower matrix H with denominator 8192. Floating arithmetic only proposes integer witnesses; the final inequalities and signs are exact. Coherent signatures of different decompositions must simultaneously have scalar products ±2 or ±6 when red is forbidden, and the residual Gram on any selected signatures must be positive semidefinite. The code branches over those exact products and uses nonnegative three-row minors and integer determinant tests on the scaled residual Gram. Admitting an inconclusive bounded search is always conservative. The old multiplicity bound, applied before any deep test in every board, has maximum one for each physical orbit. Family search uses proper independent-color bounds for a weighted clique, old pair residual tests, individual 35-point possibilities, and the simultaneous signed Gram tests. Graph realizability of an accepted local configuration is *not* assumed; zero families at the target four is the exclusion.

## Reproduction and physical consequence

Compile once and run all four jobs. Full named-board counts, zero unclosed families and per-signature multiplicity one are required for exit zero.

    c++ -O3 -std=c++20 check.cpp -o check
    ./check 0 1
    ./check 0 2
    ./check 0 4
    ./check 5 4

In the three genuine absences all splits are red-free, there are 3g one-double axes, g two-double axes and no signed-unit 026. Therefore E5≤(3·3+21)g=30g. The earlier [full J=1 exclusion](https://github.com/mxym/math/commit/0c2ec607f4f6f3519e4903d1b20c4302469b2228) already leaves J=0. A fresh exact certificate on all 221 original coordinates gives g≥411810756061033974683071025427254111814478262898656/208949075915747087693667891873997807586462341721 >1970. Because g is even, this means **g≥1972**. The sum of line multiplicities on 693 edges is g/2, each multiplicity at most two; at least g/2−693≥293 edges are doubled. The former price required only 75.

The numerical search for a dual is not used by the verifier. Use the same source.zip and base.py pinned by the SHA fields of the preceding original-221 replay:
   
    python3 -I verify.py source.zip base.py cert.json

The geometry itself does not use rank 38. The final ledger uses rank 38 and the stated three absences.


## Independent full replay

An independent cloud-side rerun compiled the frozen C++ source, then completed all four disjoint named-board orbits: 71,616 / 140,154 / 122,588 / 7,436, each reporting zero unresolved families and maximum multiplicity one; all 341,794 boards were covered. The 221-coordinate verifier separately returned PASS with 144 nonzero multipliers, including 80 strict positive inequality weights. No sampled or interrupted run is used.
