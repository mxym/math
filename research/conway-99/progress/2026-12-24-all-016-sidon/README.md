# Unique 016 decompositions and binary Sidon for all Fano/016 supports

Zhang, Yongxian

**Theorem.** In any SRG(99,14,1,2), every nonzero actual sum of two genuine signed integral norm-16 neutral fields has a unique unordered decomposition. In particular the previous capacity exceptions at squared norms 20, 22, 24 all disappear. Taking binary supports, the union of the genuine Fano (014) and norm-16 (016) lines is a Sidon set in the 99 physical coordinates: two unordered pairs of *distinct* lines never have the same XOR support. This does not assert existence or nonexistence of the graph.

### New exact step: an ordinary signed 020 has at most one 016 decomposition

Choose one orientation of d; write a decomposition as d=f−h and identify it with (−h,−f), so the count concerns unordered summands of d. If d has a decomposition, the [one-edge exclusion](https://github.com/mxym/math/commit/25bf1b1b847a020cd4c118370303aae4e2843623) forces both ten-point shores to be independent, and the [common six-set classification](https://github.com/mxym/math/commit/4e26d49ec36f0f1ca6aeb43f6be9c656cfc643b8) gives J=K3,3 minus two disjoint edges, three vertices of each sign. Let D be the twenty-point support. A second decomposition has a distinct normalized ten-point cut on D meeting the first in 4,5,6 sites and a disjoint cancelled J' (the [cross-summand theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-rank38-016-joint-axis-and-frame.md)). Use the [common-axis computation](https://github.com/mxym/math/commit/40e80c12aa8da50f005be532be4635a269593151) for the ordered C8 embedding, 190 joint D-pair bounds, collateral fields and the exhaustive 6-by-6 two-J adjacency completion; the verifier regenerates them.

Run the complete 57,920 reference mother census. Its relaxed maxima 1/2/3/4/5 occur on 38,972/16,536/1,770/612/30 reference boards. To test m≥2 one must keep **18,948** labels, including all 16,536 barely-double references. The fully specified colored 26-vertex graphs, with 6 colors J±, two pairs of private shores and the explicit simultaneous sign/source symmetries, give 3,698 physical classes. This is exact adjacency canonicalization by refinement with exhaustive tie individualization, not a degree-signature quotient.

### Outside words and scalar certificates

For any actual fixed partial graph on n vertices, assign each of the 99−n outside vertices its subset of neighbors in the distinguished graph. Their histograms are nonnegative integer measures (the certificate relaxes to nonnegative real measures). Each known point i has 14−deg(i) exterior neighbors; distinct old i,j have exactly 2−adj(i,j)−codeg_old(i,j) outer common neighbors. Conversely an exterior word W has at most 2−1_{i∈W} common neighbors in the old graph with i.

For each signed 016 with known support P,N, an outside word has t=|W∩P|=|W∩N| in {0,1,2}. The full zero-height set Z has 11 vertices and is acyclic; the height-two set H has eight and is independent. Thus remove words joining an old H to new H or twice joining an old Z component to new Z. If old zeros already violate independence or the forest condition, discard that mother. Impose the outer residuals of the total H,Z and for each old zero i of height h its identity deg_Z(i)−deg_H(i)=3h−2. For clarity, with V=|support|, A V=4V+2h (extend h by zero on the support); on a zero, A²V=32−2h=8h+2(Ah), so (Ah)_i=16−5h. Since there are 14−2h neighbors outside the support, this yields deg_Z(i)−deg_H(i)=(14−2h)−(16−5h)=3h−2. Only this last coordinate identity is used.

For a completed 32-point table, join the two source word tables on exactly the same 20-bit D projection; a d-height-four word is excluded by the genuine [high 020 theorem](https://github.com/mxym/math/commit/5a36a13d42bb66bc82011c2acb8561d37cebd6e3). Apply all residuals jointly to 32 points and four summand supports. Delete a collateral independent 022 at a high-four zero only if the eight signed neighbors induce four opposite matched pairs, as required by the [selected 022 theorem](https://github.com/mxym/math/commit/02f017b043c50992f30a23a1d8cf9b88227ea5bb). No other 022 exclusion is presumed. Every allowed word receives an integer price from the displayed rows; a contradiction requires (99−n) times the minimum word price **strictly greater** than the forced total price. All inequalities are checked as integers.


### Both endpoints are real 26-site mothers, not separate scalar inequalities

Among the 3,698 classes, 206 have an edge in the true independent H of a source, 678 contradict one integer row and 2,132 contradict a strictly separating integer price. The other **682** classes are merely not excluded at this stage; no feasibility certificate or actual graph is presumed for them. For a retained reference enumerate each alternative normalized cut and all ordered J' masks that fit the same twenty sites and both actual C8's. Test their 190 joint D-pair capacities, require a collateral six-set to be J7 whenever its lower-cost difference axis is 020, and require the second 26-site reference *also* to belong to the retained 682 classes. Complete each possible table on its 32 sites. Delete no candidate on the basis of approximate prices.

| Range within 682 retained classes | Roots with a completed bond | After D budget | Retained other reference | Labeled completed 32-site tables | Single row | Multirow |
| ---- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0:170 | 47 | 8,600 | 2,162 | 450 | 212 | 13 |
| 170:340 | 37 | 8,142 | 2,180 | 416 | 178 | 30 |
| 340:510 | 42 | 8,174 | 2,198 | 394 | 168 | 29 |
| 510:682 | 48 | 9,402 | 2,608 | 512 | 200 | 56 |
| Total | **174** | **34,318** | **9,148** | **1,772** | **758** | **128** |

The last two columns count colored 32-site certificates after isomorphism reduction *within each stream*, not a claim of 886 mutually distinct abstract graphs across streams. Each certificate prices the 67 remaining vertices on that same real 32-point matrix, with all four 016 supports fixed. **All 886 prices strictly contradict the outside incidence rows.** Thus a second decomposition does not exist for any orientation of a genuine 020.

### Why this removes the 022 and 024 exceptions, and no nonzero sum remains ambiguous

Suppose d=f+h=g+k had two different unordered signed decompositions into 016s at squared norm 22 or 24. The four oriented summands have scalar product d²/2>0 with d, and all four underlying lines are distinct: a shared summand would identify the other by subtraction, and its opposite cannot be a summand. The cited cross-summand lemma implies each cross product ≤6, while f·g+f·k=d²/2 is 11 or 12. Therefore at least one cross product is 6 (5+6 at 22, 6+6 at 24); name it f·g. The nonzero axis f−g=k−h has squared norm 20 and two unordered decompositions {f,−g} and {k,−h}. They are distinct because all four underlying lines are distinct. This contradicts the new theorem at 20. Hence m(022),m(024)≤1 as well, without excluding 020s from the graph.

For norm >24 use the established common-axis/long-cost uniqueness theorem; alternatively the same cross bound ≤6 makes f·g+f·k≤12. At norm 16 the sum itself is an 016 having exactly the two summands as +8 partners, with at most two such partners available. Norm 18 would require absolute product seven and norm below 16 would require absolute product >8 on two distinct lines, both impossible. Repeated equal summands are trivially unique at cost 64 by Cauchy equality. This covers nonzero sums; zero was expressly excluded.

The existing [binary-support theorem](https://github.com/mxym/math/commit/71d0a7973251e92f29ac18016c8c63d436d3def8) identifies **all** collisions in the union of 014/016 support pair words exactly with a multiply decomposed 020, 022 or 024. No such axis remains. Thus the exact number of distinct pair XORs is binom((N014+N016)/2,2). In the true 337 graph with edges of half squared distance 7 or 8, this extends the [previous two-color path lemma](https://github.com/mxym/math/commit/c4bb0e7c9d05f4b541f0fc317670ba88d9942aa8) to every pair of distinct endpoints: at most one common intermediate except at r=14,15,16, where two are possible only from the two orders of orthogonal steps. Every simple four-cycle is a genuine rectangle. These are graph-wide constraints, not endpoint reachability assertions.

### Native scope and reproduction

The direct inventory inequalities are 2T6+L28≤N020−E20, 2T5+L27≤N022, 2T4≤N024 in the old oriented convention (retain old local refinements jointly where applicable, including foreign-axis exclusions). The original rank-38 relaxation using the former common-axis covariance row gives R−B≥25,339 without 018 and selected E≤26+M≥35,072 without 018/026. At the old minimizing inventories G020=0 already forced the common-axis second-moment terms to vanish. Replacing the three maxima by one in that existing pricing family leaves these **integer thresholds unchanged**. Binary Sidon and the new rectangle condition are additional structural conclusions, not a numerical contradiction.

Run `python3 -I geometry.py .` with `cert26.b85` and `cert32.b85` beside it. These plain ASCII files each have four independently packed price streams; they do not store a graph catalogue, optimizer, or list of feasible mothers. Python's standard library suffices.
