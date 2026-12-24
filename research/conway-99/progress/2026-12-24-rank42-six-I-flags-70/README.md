# A six-point 444 quartet has at most 70 high flags

Zhang, Yongxian

On the previously fixed rank-42 no-Fano, 48-host, four-444 quartet face with six common positive sites, let z be the number of zero-flag hosts. The other 48−z hosts each have exactly two flags. The [full finite 23-station argument](https://github.com/mxym/math/commit/c4d814f59dc6768511d9bd9b88bc4fb3d7c800d4) already excluded z≤8. Here the four **entire** further integer inventories z=9,10,11,12 are impossible. Therefore z≥13 and the total number of such flags is at most 70. This is not a contradiction for the whole face, and makes no assertion about the 13-point alternative.

Apply the previously proved, unchanged 23-site projection, full class list (3I/0O and 4I/1O), cohort caps, pair intervals, three-class Gram test, and total low-contact budget, setting L=13−z. The reason no higher-I class is needed is general: a two-flag host with five I sites would need two O sites missing these five, whereas every O site meets at least two I. A 4I/1O footprint permits multiplicity at most two: three such hosts would pairwise share 8, and their triple common intersection would contain the same five selected sites rather than the necessary 3 or 4. All possible 62 edgeless-I and 184 single-I-edge labeled-up-to-permutation physical diagrams are retained; the certificate does not use separate exclusions for any of them.

There is one additional necessary test. For a selected multiplicity at each of several types, draw a link when the already certified integer interval for the number of low contacts between the two whole cohorts consists of just one integer. On a clique in this link graph every entry of the actual residual Gram, after multiplication by the positive common factor 4D, is fixed:
```
G_ii = D(m_i²+8m_i) − m_i² K_ii
G_ij = m_i m_j (D−K_ij) − 4D e_ij .
```
Here D and K are exactly as defined in the linked argument. G must be positive semidefinite on every clique simultaneously. It suffices to check all maximal cliques in the final selected inventory, because their principal submatrices retain this property. Bron–Kerbosch enumerates those cliques, including a maximum-neighbor pivot only for ordering. During search we may additionally reject an already selected principal block consisting entirely of four-I types (all share at least two I), or of types containing a specified I pair: all off-diagonal prices there are fixed to zero. No case is lost. For size below four the exact pair and already applied triple tests suffice (the checker simply makes no new cut). We deliberately never assign a fixed price to a pair whose interval has more than one possible integer.

The fraction-free positivity test requires nonnegative pivots. A zero pivot with a nonzero remaining off-diagonal forces a negative 2×2 minor; otherwise the entire null row and column may be skipped. A positive pivot permits the Schur update, with positive exact-divisible Bareiss scaling. Thus negative rejection is in exact integers, including singular blocks. No numerical eigenvalue test is used.

Companion: `python -I sixI-70.py` or split four independent commands with a single argument 9, 10, 11, 12. The output has zero surviving integer host multiplicity allocations in both sets of diagrams for every argument; these are allocations of actual hosts across their possible footprints, not counts of hypothetical graphs. For z=12 the early principal-block implementation visits 9,604,349 and 1,192,560 search nodes in the two classes. No lower bound on the total number of flags is inferred here.


Independent cold replay of all four z values and both graph catalogs: no surviving allocation. Final solver node counts for z=9–12 respectively 1731315/265209, 3283036/430134, 5496059/706471, 9604349/1192560. All four processes exited 0.
