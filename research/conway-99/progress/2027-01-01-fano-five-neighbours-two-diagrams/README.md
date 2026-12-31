# Only two signed configurations remain around five four-neighbours

Zhang, Yongxian

In station rank 38 and in every palette, suppose that five distinct Fano axes have absolute product four with a central Fano f. Among the ten pairs of these neighbours, the absolute-two pairs form **either one edge or a matching of two edges**. All others are absolute-one pairs. There is a single possible signed type for each case, up to genuine relabeling on f. This is a necessary classification, not evidence that either type occurs.

Label the five squares on f as follows, using zero-based coordinates 0..6 and 7..13 on its two shores:
```
0: 0,1,9,13     1: 0,2,7,11     2: 1,2,8,12
3: 3,4,10,12    4: 5,6,8,10
```
The middle square 2 meets the other four. The other arms split into {0,1} and {3,4}; exactly the four left–right pairs have disjoint squares. Orient every arm by f-product +4. In both remaining configurations the signed products are positive on intersecting squares and negative on disjoint ones. The absolute-two matching can be taken to be {03}, or {03,14}; all possibilities are given by genuine central relabelings. In particular each given neighbour is in at most one of the blue pairs. The 6-by-6 finite signed Gram has rank exactly five in both cases.

For any selected family let s₅ be its number of degree-five vertices in the absolute-four graph. Its ten pairs of neighbours now supply at least eight actual absolute-one pairs, hence **8s₅ ≤ m₁**, counting unordered pairs in the same family. No pair is paid at distinct centres because there are no four-cycles. More locally, at a fixed vertex u, if t of its neighbours have four-degree five, those t distinct centres supply at least 3t distinct absolute-one neighbours of u (four from each centre where u is unmatched). The argument only uses degrees within the chosen family.

**Coverage and proof.** [The previous five-neighbour conditional theorem](../2027-01-01-fano-five-neighbours-at-least-six-one/) handles five and more absolute-two pairs, and the [no-two theorem](../2027-01-01-fano-five-neighbours-no-two-twelve/) handles zero. For exactly one through four use the same fully named five-square pack, its actual stabilizer (all 21 packs covered), exact finite square discriminant, real signed/support projections, simultaneous 24-site support trace filters, 15-site partial degree tests and 50-class population equations. Here the complete enumeration is 1,160 signed labelled diagrams in 186 orbits. The finite determinant kills 406, the individual 24-site board test kills 508, and a failed real positive-semidefiniteness test kills 19. Six labelled diagrams are explicitly retained, in two orbits of sizes four and two. The remaining 221 labelled diagrams are 39 orbits.

For each of those 39 orbits, the verifier reproduces every candidate column using only integer tests, then replays an unmarked price or a sequence of marked exclusions. All the conditions and formulas for this step are given in the preceding conditional theorem. In brief: after pinning one physical site x, charge the remaining old population b−p(x), divide the other exterior sites by actual adjacency to x, and impose the exact truncated neighbour counts, fourteen shared-root co-degrees, and signed-arm colour degrees. Neighbour pairs with two shared old roots are impossible; any known common neighbour of a same-sign pair must belong to its opposite support shore. Every integer price has nonnegative value on each still-admissible column and negative value on the required total. A previously disproved pin can then be removed; a compulsory tag cannot lose all its types. The 39 contradicted orbit tables contain 19,977 unmarked columns, 147 marked elimination steps, and 1,017 nonzero integer multipliers in total. The six merely retained labels do not rely on feasibility, an optimization solver, or a numerical stop rule.

Reproduce with the standard library:
```
python3 -IBu verify.py ../2027-01-01-fano-five-neighbours-no-two-twelve ../2027-01-01-fano-coedge-four ../2027-01-01-fano-five-neighbours-at-least-six-one
```
The last dependency supplies the exact 24-site marked-cell filter; the previous proofs are not re-solved. The optional final arguments select layers 1 to 4 rather than all four at once.
