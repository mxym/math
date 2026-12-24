# All but two symmetric integer A3 template families are excluded

Zhang, Yongxian

The unrestricted A3 theorem in 2026-12-24-018-A3-rigid-five-sites yields c=5, exactly two small and three large common vertices, and the unique 14-mask palette therein. This note takes the same A3 notion: three actual oriented 018s all pairwise of product 9, equivalently four endpoints whose six differences have norm 18. This is a necessary template reduction, not the nonexistence of every such triple; two explicit highly symmetric cases remain.

**First reduction.** In the earlier rigorous verifier, invoke `python -I verify.py 5` with the accompanying prices-c5.json. Restricting a 4×5 physical panel to its actual two small and three large common sites gives 11 possible bipartite matrices (modulo row/column permutations, simultaneously compatible with all three containing A2s). Eight named integer prices exclude all but F0=(1,6), F1=(3,3), F2=(3,5), row masks on the two small sites with bits indexed by the three large ones. For each of the four endpoint positions i, let t_i∈{0,1,2} denote the type of its common 5-site board F_i, and let e_i∈{0,1} mean 11 or 12 edges in each panel of the A2 obtained by *omitting* endpoint i. Permuting all four labels simultaneously puts the pairs (t_i,e_i) in sorted order. There are 126 such integer assignments. Sixteen integer prices in the supplied JSON cover 121 of them, by the published exact checker. Exactly the following five survive **this particular relaxation**:
```
     t        e
     0000     0000
     0022     1100
     1122     1111
     1222     1111
     2222     1111
```
We eliminate the three middle lines as actual graph candidates.

**The complete 32-site assembly.** Besides four named F_i blocks (2 singleton-mask, 3 complement), there are three cut blocks B_U, U∈{3,5,9}, each with two vertices of mask U and two of complement 15−U. These blocks and the F_i partition all 32 nonzero-mask stations. Two distinct B blocks have no connecting edges: their cuts cross, so every chosen pair of nonempty masks from the two cuts has both nonempty intersection and nonempty common complement. Some ordered endpoint field thus takes +1 at both, impossible on an independent shore. Similarly, for i≠j the only allowed F_i–F_j links go small to small and large to large; the off-color pairs would have the same forbidden sign of a genuine 018. Inside each F or B only opposite signs meet.

For each incident pair F_i,B_U there is an entire nine-panel on its union: take the side V in {U,15−U} that contains i, let l be its other endpoint, then the A2 omitting l has this panel at i. Its small shore consists of two small F_i stations and the two B stations of mask V; the five others form the large shore. Enumerate all 4!5! labelings of the three complete graph candidates for e_l=0, or the one for e_l=1 (the published all-rank no-leaf and unrooted catalogues). Keep those reproducing the previously named graph F_i exactly, not just its degree multiset. Each yields a labeled internal 2×2 graph on B_U and all contacts from B_U to F_i. Normalize the B internal graph by independent permutations of its two shores; the two B orientations are not exchanged. Four choices, one per i, must share the same internal B graph. Once those are glued, all colors of every neighbor of each of the four B vertices in the union of the 32 sites are known; all outside vertices have zero value on the six fields. Thus require at every B vertex the six actual eigenvector identities A f=−4 f, blank height at most three, and the real common-neighbor quotas for pairs inside B. This yields the complete lists of B configurations used by the checker.

Each individual B's within-shore relabeling can be quotiented independently, and for the **first B only** we further take representatives under the product of automorphism groups of the four already fixed F_i boards. No independence is assumed for the other two B. For each glued triple enforce inter-B common-neighbor capacities and all the F-pair common-neighbor capacities already used by B and the four fixed F graphs. These are early necessary tests. There remain twelve missing binary matrices, two (2×2 and 3×3) for each pair i,j. At x in F_i, the relevant signed field w_i−w_j sees all F_h for h outside {i,j} and all 67 outside stations as zero. It must see four opposite neighbors; the as-yet missing degree into F_j is therefore 4 minus the known opposite neighbors in the three B blocks and F_i. By symmetry all column sums are known too. Reject negative/excessive sums or inconsistent row/column sums, enumerate *all* matrices with the prescribed margins independently, then join all twelve (smallest candidate list first). After each insertion reject only if two actual vertices already have more than 2−A_xy common neighbors. Using the current adjacency value for an undecided nonedge is conservative: it admits the larger budget of two. This yields a superset of graph-realizable completions, so no leaf proves actual exclusion.

**Exact output.** The three censuses below give B-list sizes after symmetries, then accepted B1/B2 pairs, B triples, those with feasible margins for all twelve links, and complete 32-site boards:
```
1122/1111    2,384,384       36        32      32       0
1222/1111   20,640,640     3019     91728   83976       0
0022/1100   16,1956,1956   5188    293972  108432       0
```
Run `node verify-three.js` with ordinary Node. No optimization packages, LP, input sample or floating point inequalities are used in this assembly. Hence any actual A3 must lie in 0000/0000 or 2222/1111. Removing these last two requires additional proof.