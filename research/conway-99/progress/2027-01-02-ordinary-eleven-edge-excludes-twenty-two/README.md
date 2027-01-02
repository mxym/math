# Eleven ordinary axes on one edge preclude 22 at either end

Zhang, Yongxian

In a putative SRG(99,14,1,2) of station 7-rank 38, a site on 22 ordinary 016 axes has **at most ten such axes on each incident edge**. This holds on every palette, including in the presence of genuine 026. Equivalently, an edge carrying precisely eleven ordinary axes has at most 21 at either end. Here we also use the [point cap 22](../2027-01-02-ordinary-all-stars-cap-twenty-two/), the [edge cap 12](../2027-01-02-ordinary-coedge-cap-twelve/) and the [separate endpoint bound at load 12](../2027-01-02-ordinary-twelve-endpoint-seventeen/). We do not exclude all eleven-occupant edges or all sites of load 22.

## Put the eleven old axes on their actual tips

Suppose the point p is on 22 ordinary axes, eleven of them containing the edge pq. Orient all 22 positively at p. Its fourteen neighbors, or tips, are paired by adjacency into seven mate pairs. Put q and its mate aside. Each old axis uses q and a triple on the twelve remaining labels. Each of the other eleven axes uses four tips, allowed to include q's mate but **not** q.

Use the [eleven-occupant table](../2027-01-02-ordinary-eleven-deficit-nineteen/), with its hypothesis supplied by the [all-rank light-pair exclusion](../2027-01-02-all-rank-ordinary-no-light-pair/). The number of labels in the union of the old triples is either eleven or twelve. No label occurs more than four times. This includes the private labels, which occur only once. Two triples share at most one label. There must be a perfect matching on the twelve labels avoiding every pair appearing within a triple. The old axes have mutual product 4 if their triples intersect, and 0, 1 or 2 otherwise. In the latter case two minus the product counts the far cancellations. There are at least 16 cancellations over all pairs and at most eight charged to any one axis, by the [common-edge counts](../2027-01-02-fivefold-ordinary-ten-occupants/).

These are tests of necessary conditions. We need only the ordered triples on the p side and their signed products, not an assignment of all private roles or a simultaneous realization of the q side.

### The eleven-label input

Use the two relevant parts of the [thirteen-tip calculation](../2027-01-02-ordinary-maximum-star-fourteen/). Here we borrow only its enumeration of the old triples and Gram records, **not** its saturation argument, its ban on the extra mate or its budget for new pairs. With no label of degree one, the eleven degrees sum to 33 and the numbers of degrees two and four coincide. The six profiles in the cited proof give 2,253 Gram records. Otherwise erase just one singleton. This preserves every intersection and hence every Gram test; the induced matching on the remaining ten labels has at least four edges. The old enumeration of one pair and ten triples on ten labels gives another 1,412 Gram records. Restore the erased label on that pair. Whether it was a private label physically does not matter.

### The twelve-label input

Enumerate all positive multiplicities at most four. If there are a singletons and b doubletons, the counts at three and four are respectively 15−3a−2b and 2a+b−3. In particular a≤5. The [twelve-edge rooted construction](../2027-01-02-ordinary-twelve-endpoint/) is used on all nonnegative profiles, changing the degree sum from 36 to 33. No permission to discard singletons comes from the twelve-edge theorem. This construction takes one highest-degree label as distinguished, normalizes its disjoint pairs of partners, and lists residual packets of triples by all disjoint pair choices on remaining allowable labels. Its symmetry reductions preserve the already chosen packets. At zero residual degree it checks the mate matching. The number of triples is fixed by the degree sum.

Use the same four-anchor screen with eleven axes. A case with no such anchor is retained. Canonicalize the surviving incidence graphs on twelve label vertices and eleven block vertices with the two parts distinguished. Individualization continues until the label order is determined; sorting the transported block masks removes only the names of blocks. There are 3,873 resulting lists. Apply the three-anchor Gram enumeration with the remote cancellation tests; it checks availability of the required three anchors. This gives 31,188 Gram records. In particular all peripheral cases on twelve actual labels are covered simply by treating all the used tips as members of their actual triples. There is no requirement that all twelve labels be full.

## Extension vectors and physical masks

The ordered bank has 34,853 records. The old product matrix G has diagonal 16; work modulo seven, so the diagonal is 2. Its rank in each case is five or six. The checker takes independent columns I and verifies the corresponding principal block H is nonsingular. In the [nondegenerate six-space](../2027-01-02-ordinary-ten-three-eight-endpoints/) the old span has dimension equal to this rank: a Gram of rank five cannot come from vectors spanning the whole nondegenerate six-space. Thus a new vector with product column v on I has old products

    vᵀ H⁻¹ G[I,:].

Try every v with entries 0,1,2,4,6. The missing norm r is 2−vᵀH⁻¹v. At rank six require r=0. At rank five the one-dimensional complement has the square class of det(H), because the whole form has square determinant. Use the residual coordinate t with t²=det(H)·r. Try **all** roots; the scalar product of two extension vectors is then

    vᵀH⁻¹v′ + tt′/det(H).

At rank six use t=0. In particular the rank-five cases are not dropped and signs of nonzero tails are not chosen independently for different comparisons of the same vector.

For an additional four-set and an old or new block, use the [endpoint product rules](../2027-01-02-ordinary-twelve-endpoint/). The allowed products at tip intersection 0,1,2 are respectively {−1,0,1,2}, {0,1,2}, {4}; three shared tips are impossible. The residue 6 means −1. Against the old axes also impose the two separate budgets in that proof: at most four disjoint-tip products +2 and at most seven instances in total of disjoint-tip product −1 or one-tip product zero. A disjoint-tip +2 requires another negative agreement outside the tips, and each of the latter instances requires an opposite contact at a positive of the new axis other than p. In either count the relevant old negative sites are disjoint away from the tips, since the old axes already share the negative q. A new axis has four such negatives and seven other positives.

Use one candidate per compatible four-set and vector. Connect candidates only if their intersection and mutual product pass the tests. Distinct actual axes cannot require the same candidate since they cannot share three tips. Store all perfect matchings avoiding the old pairs and, for each candidate, the subset also avoiding that candidate's pairs. At every extension intersect these subsets; at least one common matching must remain. The use of q's mate needs no new matching choice.

## Private pairs and the simultaneous budget

For a partial selection of l blocks, including the eleven old ones, let A be the union of all six pairs in each block. Each block has one private pair unique to it and five full pairs. All selected full labels occur in the final star, so

    |A|−l ≤ 84−2·22 = 40.

Indeed the 22 blocks in the final star require 44 distinct extra positive sites in addition to their full labels. The right side stays 40 even at partial selections. A proposed block must contribute at least one unused pair (its own private one) and at most 41+l−|A| new pairs. No earlier block can lose all of its still unique pairs. Further, if r blocks are still needed, the union of available new pairs among the candidate masks must have size at least r, and there must be at least r different masks. All these tests are necessary even if earlier choices of private pairs are allowed to change.

At each node greedily partition the remaining candidate graph into independent sets. An r-clique must touch a color at least r. Branch on its last vertex in the order of increasing color, retaining earlier adjacent vertices and intersecting the matching sets. Coarse pair and matching tests are allowed to retain incompatible candidates, but never remove a compatible clique. Exhaustion gives no clique of size eleven in any record, contrary to the other eleven axes through p.

## Reproduction

Run `python3 -IBu verify.py` in this directory, with the other progress directories alongside it, or specify their common parent via `--root PATH`. This uses Python 3.10+ and C++17 (GCC or Clang with 128-bit integers). The verifier checks the cited sources, rebuilds the two banks in fresh temporary storage, checks the combined digest, and runs the entire extension search. To separate the stages use `--export FILE` to create a fresh checkpoint, then `--tail FILE` to verify its digest and rerun the extension search. No external solver, numerical tolerance, or precomputed candidate file is needed.
