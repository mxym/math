# Three uniform seven-islands: the seven double sites induce at most two edges

Research: Zhang, Yongxian.

**Conditional theorem.** If a strongly regular graph with parameters (99,14,1,2) contains the uniform three-seven-island configuration specified below, then its seven double-contact sites cannot span three edges. The known moment inequality implies they span at most three, hence the conclusion is at most **two**. No mod-7 or real rank, automorphism, or global nonexistence hypothesis is used.

## Starting configuration and coverage

Each of the three disjoint islands has vertices 0–6 and edges 01,02,03,04,12,34,56,15,35,26,46. Only the three highs (site 0 per island) have edges across islands, forming a triangle. The 11 zero sites Z, 60 single sites S and seven double sites D have exactly 0,1,2 neighbors **in each island**, respectively. The D-pairs along each island are 14,15,23,26,35,46,56, in some order. These are assumptions, not statements that every hypothetical graph contains the configuration.

For e=|E(D)|, d_i=deg_D(i), c_z=deg_D(z), b_s=deg_D(s), the established uniform-island moments are
`sum_Z c_z=14+2e` and
`sum_Z binom(c_z,2)+sum_S binom(b_s,2)=12-e-sum_D binom(d_i,2)`.
Since binom(c,2)≥c−1, this implies e≤3. If e=3 all inequalities are equalities, so (i) D induces a matching of three edges and an isolate, (ii) every S meets at most **one** D, and (iii) nine Z see two D and the other two each see one.

Use the [earlier uniform-islands low-cap package](../2026-12-20-conway-three-island-low-cap/README.md) for the complete normalized island-contact catalogue and its reduction of the e=3 slice. The three successive gates take **307 → 54 → 40 → 31** rows: residual D/Z degrees, the single-neighbor groups on a compatible Z graph, then at most four lows per double. The very first 307 rows include 27 nonmatching arrangements. The separate eight-single test takes 31 to 30, but is *not needed here*: this package processes **all 31**, not 30. The hand degree bound and standalone double-star search also add no exclusions within these 31 and are not needed. verify_scope.py checks the actual row keys, including all seven D adjacency masks, against the predecessor outputs. These counts are normalized tables, not complete graphs.

## Joint high-wing test

Let W_i be the neighbors of high i outside their triangle. Each W_i consists of its four island mids, which are already paired with each other, and eight single sites. They form four more disjoint edges, since each vertex neighborhood induces a matching. A member of W_i has exactly one neighbor in each other W_j: it is nonadjacent to high j; exactly two vertices see both, one of them high i. This is the only cross-wing completion rule used.

For the first wing enumerate each of its eight singles by its single site on each of the other two islands plus its full set of neighbors in D. It touches only its own high on the first island. By the moment equality each S contacts zero or one D. For each old site v, the quota of these eight rows touching v is `2−[v~h]−|N_old(v)∩N_old(h)|` when v is a possible contact and h the wing high. In particular the two opposing island sets have quotas (1,1,1,1,2,2), since their first four sites are mids and their last two lows. Each selected triple or individual D choice retains all old pair common-neighbor upper bounds. Fill all eight rows, then every one of their possible four-edge matchings under the same bounds.

For the second wing, the first eight singles and their four edges are now fixed in the old graph. A second-wing single touching a first-island mid already has its unique first-wing neighbor; it has no edge to a first-wing single. A second-wing single touching a first-island low must instead choose exactly one of the first-wing singles whose own second-island contact is a low. Their exact required degrees to the second wing are the same high-versus-old-vertex common-neighbor quotas as above. Filling all eight second-wing sites and all four matched pairs with these rules determines every edge on the resulting 44 sites (28 original + 8 + 8). This is only a necessary relaxation: it does not ask for the third wing or the rest of the graph.

The DFS chooses an unsatisfied old coordinate and tries every admissible next row incident to it. Increasing indices for successive choices at a given pivot are valid: in an actual solution choose its lowest not-yet-chosen row for that pivot. Identical old contact rows cannot represent two singles, since they would share their high and both other island coordinates. New pair upper bounds use `common+[adjacent]≤2`. A zero result for *one* ordered pair of wings suffices for a row: a true graph must permit every such pair. The third digit in cases.tsv is the unused high. Different charts may use different pairs; no global assumption that one pair suffices is made.

**All 31 have zero physical joint realizations**, with 33,837 first-layer search nodes, 7,096 completed first wings and 2,391,539 second-layer search nodes. In the two last charts, (833,1062) has 844 first-wing completions for W1→W2, and (839,1020) has 788 for W0→W2; their second stages span 1,038,101 and 617,796 nodes respectively. Neither produces a complete 44-site graph. None of the 31 final runs uses a cutoff, a modular rank criterion, or a floating point test.

**Rank control, not part of the proof.** With a different choice of wings, (814,1013) admitted eight 44-site arrangements on W0→W1, and (877,1132) admitted 36 on W1→W2; all exceeded rank 38 mod 7. For the theorem both instead use W2→W0 and have zero physical arrangements without any rank assumption.

## Replay

Copy the generated 28-site base and two outputs from the [earlier low-cap package](../2026-12-20-conway-three-island-low-cap/README.md), then:

    python3 verify_scope.py double14-A2uni28.tsv general_dz.log three_dz_full.log
    python3 replay.py > fresh.log
    diff results.log fresh.log

Scope output must be `307 54 40 31 31`. GCC C++17 and Python 3 standard library are sufficient. replay.py builds the checked source and invokes it with `2 0 ORDER 0`, meaning two wings, unlimited search, the chosen high order, rank tests disabled. It asserts both `NO` and zero physical completions for every chart. Every line includes the full chart key, selected order, and nodes:completions:rank7-rejections:rank5-rejections for each layer. This resolves exactly the entire e=3 branch in this particular configuration; e≤2 is not a construction or a global exclusion of the graph.
