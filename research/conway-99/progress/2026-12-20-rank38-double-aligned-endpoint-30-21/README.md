# Rank 38: a nonsaturated doubly aligned triangle chart cannot occur

Zhang, Yongxian.

Consider the triangle-root model for a hypothetical SRG(99,14,1,2). Pick roots 0,1,2, and shores P,Q,R of twelve vertices, each indexed 0 through 11, each with mate i xor 1; the root triangle and root-to-own-shore edges are present. The three transverse matchings are P_i Q_i, Q_i R_i, R_i P_{pi(i)}, where in this result

    pi = (3,4,1,6,2,9,0,11,7,10,5,8).

These specify the entire 39-point principal graph S, not only some induced edges. Among the connected doubly aligned tables this is table 30, terminal 21 (zero-based). The result excludes this entire labeled endpoint up to relabeling, not all 42 tables, and uses no automorphism of the full graph. It is conditional on global mod-7 rank 38 and its known square discriminant.

## Why one of just eight ordinary physical relations must exist

Use the full F7 Gram matrix G = 3I − A + 4J. Its rows/columns sum to zero and G(3I−A)e_root=0 by the SRG polynomial. The three root relations are supported on S; each has the constant −1 entries on precisely its own shore. Direct exact elimination on G[S,S] gives rank 34, determinant 5 (nonsquare) on the independent principal block printed by the checker. A nondegenerate 34-space of nonsquare discriminant inside the rank-38 square space has four-dimensional nonsquare orthogonal complement of Witt index one. All other old labels project into a totally isotropic subspace there, so the true dimension of the 39 labels is at most 35. The 39 labels thus have at least four global relations.

Subtract root relations so a nontrivial additional relation has all three shore sums zero (12 is a unit). Write it as (r,h) on roots and shores, with f the sum of its entries. Let C be the 36-by-60 incidence of old shore sites with far points. The far rows give C^t h = 4 f times the all-ones vector. Every near site has ten far neighbors, hence summing forces f=0 since 60 is a unit. The root rows give (4I−J)r=0, whence r=0. The near rows then give (3I−W)h=0, W the cubic graph on the 36 sites. Conversely these are all the required equations for a global relation. The kernel of the three zero-sum equations and the near equations is two-dimensional: it has exactly eight projective directions. The script checks all eight, with no native-lattice or integer lifting assumptions on h.

## Physical test on one direction

The columns of C are six-element contacts w, two distinct nonmate sites on each shore. For the old 39-point adjacency A_S, its restricted common-neighbor residual on the near sites is
D = (12I+2J−A_S−A_S²)[near,near] = CC^t.
D_ii=10. Every nonmate unordered pair inside one shore occurs exactly once; mates never occur. No two actual far vertices share the same six sites since they would have more than two common neighbors. Enumerate all 60³ combinations and keep only positive D on every pair, at most two among the old-neighbor contacts plus the direct contact at each old near vertex, and h·w=0 mod 7. These are only necessary checks; no global completion is assumed from bank membership.

The eight contradictions are of three different kinds:

* ROUND: for the supplied integers K,b, every remaining contact has k = sum_{i in w} K_i congruent to b mod 7. The integer tau=(k−b)(k−b−7)/98 is nonnegative. Its sum over sixty actual columns must be [K^tDK−10(2b+7)sum(K)+60b(b+7)]/98. On each of directions 2,4,6 the exact required total is −2.
* PART: group columns by the 60 nonmate pairs on each shore. The sum of the per-pair minimum tau is a lower bound, and when it equals the full budget all chosen words must attain their respective minimum. Columns above the full budget may always be dropped. The two zero-budget rounds remove 268 columns each. Then a budget of 2 has per-pair lower bound 3. This excludes directions 0,1,7. An empty bucket by itself proves impossibility; the checker uses the sentinel 100, above every nonnegative budget used.
* CERT: for directions 3,5 count physical old-pair targets D grouped by the residues h_i, separately for the three shore pairs within and the three pairs across. The 108 allowed six-residue patterns have nonpositive price under the supplied integer row weights, while the required total price is 1400. The checker assembles the targets from the physical matrix and evaluates every admissible contact pattern; there is no numerical linear programming dependency.

The contradiction is to a mandatory ordinary physical relation. It is **not** a vanishing theorem for the whole graph's rank-38 case or the other terminal matchings of this coarse table.

## Replay

Python 3.8+ standard library; in this directory:

    python3 check.py certificate.json

Exact ray outputs (bank size is after its charge condition):
```
0 PART bank 13344 final quota 3 > 2 after deleting 536
1 PART bank 13348 final quota 3 > 2 after deleting 536
2 ROUND bank 10212 negative exact cost -2
3 CERT bank 10470 patterns/required/upper 108 1400 0
4 ROUND bank 10212 negative exact cost -2
5 CERT bank 10470 patterns/required/upper 108 1400 0
6 ROUND bank 10212 negative exact cost -2
7 PART bank 13344 final quota 3 > 2 after deleting 536
```
