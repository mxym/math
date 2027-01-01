# Closing a double matching among the seven double hits
**Author: Zhang, Yongxian.** This document concerns only a putative SRG(99,14,1,2) with three distinct seven-shores of equal lift under (3I−A), one pair of which gives the signed unit +3 eigenvector of squared norm 14. The physical root graph, notation D,B,L and ordering of the 21 shore points are those of the [three-shore matching paper](../2027-01-01-three-seven-shores-matching/README.md). No modular rank or palette assumption occurs. The certificate tests the remaining two-edge domain only, not the cases of one or zero edges.

## Domain and reproducible partition
Use the proven full-domain reductions: a double matching in D has at most one two-near saturated end, [two blind caps](../2027-01-01-three-shores-two-blind-caps/README.md), only simple distinct size-two large singleton labels, with no singleton hitting two matched ends, and no blind hitting three matched ends. The [previous large-singleton theorem](../2027-01-01-three-shores-all-high-independent/README.md) eliminates one-label tables and all tables without a matched-end/isolate (mixed) label. We do **not** need its stronger assertion of mutual nonadjacency when replaying the search below. In particular the search does not assume the number of tags is the number of underlying diagrams, or that distinct tags give an unmarked-graph injection.

Rebuild all 415800 ordered placements and all 2600 canonical necessary diagrams. Applying each incidence and prior reduction, and regenerating all B and large-L tags from the unmodified upstream enumerator, produces the following exact table:
```
      q=0     q=1    q=2    q=3
 m=1  1046    2426
 m=2   903    5652   6311
 m=3   111    2527   7532   4493
```
Here m is the number of singleton sites with two D neighbors and q the number of those tags which hit a matched end. Thus exactly 11963 and 14552 tables fall into the two remaining rows. The ordered key is (parent id, within-parent generated table id); every key is unique. Each row splits into 128 disjoint congruence shards; a routing list chooses precisely one of two verified algorithms for each table. Their reductions differ in strength, not in the physical assumptions. The register binds the original source bytes and all per-key terminal-blind counts and search counts. The verifier reconstructs the entire domain before following those routes; no list of alleged nonrepresentatives or absent graph signatures is an input.

## Enumerating remaining edges
Fill all eleven blind vertices reciprocally, with degree inside B equal to the number of neighbors in D, respecting current compulsory and forbidden edges, local subdegrees, nonnegative missing codegrees, and the seven neighborhood matchings at D. The support of these initial restrictions and the real field Z, the charge-one integer field of square 37, are proved in [two blind caps](../2027-01-01-three-shores-two-blind-caps/README.md). The slower alternate route merely omits some of the following early tests. If K is the named adjacency and V the incidence from the unnamed vertices, the missing codegree matrix is M=VᵀV=12I+2J−K−K². For the unnamed adjacency H, T=VᵀHV has (i,j)-entry 2M_jj−M_ij−Σ_{k~i}M_kj and must be entrywise nonnegative. When a B row is fixed, it gives the exact remaining M-values against D and all old shores. Each of the at most three large L sites contributes zero or one to its hidden neighbor set; their choices and the remaining unary and empty D-bins must sum to its exact degree. The three-matched-label route can condition the Gram of the eleven blinds on their sum, since their individual B degrees are known. The two-row unfinished alternatives are excluded only by an exact negative integral Gram witness. Full descriptions of these tests are in the blind-cap and preceding large-singleton packages.

From each surviving 39-vertex diagram, branch on either a complete missing large singleton row or the entire missing star of one of the four matched ends. A new singleton has exactly one member of each shore, the required D-tag, precisely 1+c+k blind neighbors (c center hits, k D neighbors), and arbitrary incidence to previously added singletons. On a star the old neighbors not already mated are paired bijectively with distinct new rows, and the rest of the new rows form all perfect matchings. The D-tag inventory and the sums of all row columns around the chosen root are exact. After a root is completed its other nonneighbors must see two of its known neighbors. Row pairs cannot share all three shore vertices. Every remaining neighbor and its complement pay the minimum integer squared sum at fixed cardinality and sum, by balancing integers; the total must fit the true residual Z budget. The two numerical linear algebra routines merely propose bounded integer changes of vectors; exclusions use an exactly negative integer quadratic form. In the bordered test the integer Schur expression is the squared length of the new vector after subtracting a named integer-linear combination and multiplying by a common integer. All integer magnitudes and witness bounds are as in the pinned source. The extra path test on the three-site route can use P=d_{v,x,t,y}−Y for any mixed t with matched end x, mate v and isolated y; its negative double is unique if present. The proof, all signs and residual charge inventories are in the preceding large-singleton paper. No unsigned shell is simply declared empty.

Cutoffs to find a smaller branching list are used only when the selected list itself is complete. A terminal surviving full star set or a node limit returns the entire starting core as UNKNOWN. The replay requires no such returns, an empty unknown file, and a one-to-one handoff of all surviving 39-vertex cores from the first search to the second.

**Reproduce:** place this directory beside `2027-01-01-three-shores-two-blind-caps` and run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -IB verify.py --jobs 2`. Optionally use `--level 2` or `--level 3` and `--lo 0 --hi 128`; any smaller interval proves only its named part. `--record DIR` saves per-shard receipts. Python 3, NumPy, and a C++17 compiler suffice; each invocation uses a fresh temporary directory.


## Complete per-route count

Columns: large tags, routing class, original tables, visited blind nodes, surviving blind-completed cores passed to the full-star search. Every row has zero terminal survivors and zero unresolved budgets.

```
2 0 1116 1711320 69065
2 2 10847 12484558 1042111
3 0 1873 8568463 407197
3 3 12679 22983471 1981442
```

The four disjoint rows cover 26,515 remaining physical tables. Together with the four previously removed sectors (4,486) this exhausts exactly 31,001. **Therefore D cannot have two edges**, and the seven D span at most one edge in any three-shore configuration satisfying the opening hypotheses. No exclusion of the containing three-shore family as a whole is asserted.
