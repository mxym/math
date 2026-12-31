# Thirty-two Fano axes require at least six four-contact pairs

Zhang, Yongxian

In station rank 38 and any palette, a family consisting of all F=32 genuine unoriented Fano axes has **at least six** pairs of absolute product four. Call these pairs strong, and write h for their number; call absolute two blue. The finite obstructions below apply also to selected families satisfying their stated degree hypotheses, with no completeness assumption.

**Two forbidden finite configurations.** Consider isotropic oriented vectors in the square-discriminant six-space over F7, up to sign. Call a nonzero residue ±2 blue, ±1 red and ±3 strong. In each case below there is no family satisfying all the hypotheses:
1. 27 vectors, all their mutual pairs red or blue, minimum blue degree 13, and a pair with 11 common blue neighbours.
2. 28 vectors, one distinguished strong pair and all other pairs red or blue, minimum blue degree 13, and 12 common blue neighbours of that distinguished pair.

The finite model and two-point stabilizer are those of [the previous 33-axis exclusion](../2027-01-01-fano-at-most-thirtytwo/), but neither of these obstructions is assumed there. The actual station-rank-38 Fano vectors have squared norm 14 and real pair products of absolute value 1,2,4, reducing to the indicated types. Orient the two anchors to product a=1,2 (case 1) or 4 (case 2). In a hyperbolic plane they are e and a e′, e·e′=1; its orthogonal complement has nonsquare determinant and is modeled by diag(1,1,1,3). Write another vector as te+ue′+v and choose its sign so u=1 or 2. Its product at the other anchor is at=±1,±2 and v·v=−2tu, giving 2,800 choices. Of these 700 have u=2 and at=±2. A pair from these domains is compatible if its product is ±1 or ±2; a zero, including at proportional vectors, does not count.

In each case the required common-blue set has at least six points in one t-layer. All v in that layer have the same nonzero norm. Fix its first point by transitivity, and use one representative for every second compatible point with specified inner product and dependence scalar (zero denotes independent). The span maps extend by Witt's theorem even for degenerate two-dimensional spans. This covers both t-layers and needs no graph automorphisms. Complete the same-layer set to six, then in both layers to 11 or 12, allowing duplicate rooted records. Greedy coloring bounds are used only when an independent-class cover proves that a clique of the target size is impossible.

For each such record form the candidate pool in the entire 2,800-point domain intersecting all chosen compatibility neighborhoods. Count blue degrees in the anchors, chosen points and entire remaining pool, rejecting fixed points below 13 and deleting optional points below 13 to stability. For survivors, branch on the required number of further compatible points, updating the same degree and coloring bounds. At a complete choice, discard the *unused* pool before checking minimum degree. The finite test is exact and neither a floating-point infeasibility check nor a count of unlabeled families.

**Actual incidence count.** Suppose F=32 and h≤5. Write d_i for an axis's strong degree, s_i for the weight of δ=5−k on its 14-site support, k the physical Fano occupancy, and b_i its blue degree. The [29-site deficit identities](../2027-01-01-fano-five-at-a-vertex-33-total-510/) give
```
b_i = 25−3d_i−s_i,       0 ≤ s_i ≤ 7−2d_i.
```
Thus its total red degree 31−b_i−d_i=6+2d_i+s_i is at most 13. Writing D=Σδ² gives Σb_i=565+D−6h since Σs_i=235−D. The [integer spectral deficit inequality](../2027-01-01-fano-32-two-high-layers/) gives D≥78+h, and D is odd because Σδ=47.

For each strong pair e let c_e be its number of common blue neighbours. If c_e≥11+h, discard at most h−1 endpoints within its common-neighbour set to obtain 12 mutually weak common neighbours. Protect these twelve and the two anchors. Every strong edge other than e now has an unprotected endpoint; delete at most h−1 endpoints without touching the protected set, then delete extra unprotected points to leave 28. This is possible for h≤5. Its anchors have blue degree at least 27−13−1=13, all other points at least 14. Finite obstruction 2 gives a contradiction: therefore c_e≤10+h.

Counting common blue neighbours over all unordered anchor pairs gives Σ binom(b_i,2). Delete strong anchor pairs, which cost Σ_e c_e. For each remaining pair trim its common neighbourhood to a weak set by removing an endpoint of every strong edge inside it. An edge e costs at most binom(c_e,2) deletions in total (both anchors must be common blue neighbours of e). Thus the total number of weak common neighbours retained, counted with their weak anchor pairs, is at least
```
Σ binom(b_i,2) − Σ_e binom(c_e+1,2).
```
Minimizing the first sum by equalization at the degree lower bound and using c_e≤10+h gives 6160,5976,5810,5579,5356,5062 at h=0,...,5. Every one exceeds 10(496−h). Hence some weak pair has eleven mutually weak common blue neighbours. Protect those thirteen points; delete an unprotected endpoint of each strong edge and, if necessary, further unprotected points to leave exactly 27. Each point has blue degree at least 26−13=13. This contradicts finite obstruction 1 and proves the claim.

**Verification.** Run `python3 -IBu verify.py` with a C++17 compiler. The six numerical inequalities and all three anchored domains are reconstructed from scratch without external data.
