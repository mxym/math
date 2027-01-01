# A twelve-occupant ordinary edge cannot meet an eighteen-line point

Zhang, Yongxian.

Assume the hypothetical SRG(99,14,1,2) has station 7-rank 38 and **no ordinary light pair**. At either end of an edge through twelve ordinary axes there are at most **seventeen** ordinary axes in total. Hence no other edge there has load ten or higher: on two rays at the same point the common lines must all use the uniquely determined square, and a square on the twelve-occupant ray contains at most four lines. This is a necessary bound, not a realization with seventeen axes.

## Pass from the finite form to the real endpoint

Start with the explicit 58 canonical incidence frames in the [eighteen-line endpoint theorem](../2027-01-02-ordinary-twelve-endpoint/README.md). The bytes and digest of input.txt are the checkpoint obtained from its full thirteen-profile generator. The pinned three-anchor routine reconstructs its 165 labelled Gram matrices. If there are at least 18 axes through p, choose any six outside the twelve. six.cpp enumerates all pairwise compatible six-subsets with the exact same candidate masks, residue rules, physical perfect matching, private-pair and 84-key budgets as the previous theorem. Its color bound now stops only when a clique cannot reach size six, not upon matching a previous incumbent. Each selected six-set records its masks and exact products; there are 940 records. The six exclusive mate pairs range over all perfect matchings avoiding every pair in any selected four-tip block. Add the fixed mate pair of q and its common cap. There are 7,400 labelled choices across the 940 cases.

Let G be the real 18-axis Gram, H the 18-by-14 zero-one matrix of their negative tip sets at p, and M the symmetric permutation matrix pairing the fourteen tips. With adjacency A, the orthogonal projector to the minus-four eigenspace is (3I−A+J/9)/7. The 14 projected station vectors at the tips, multiplied by √7, have Gram L=3I−M+J/9. Its inverse is (3I+M)/8−J/64, since M²=I, M1=1. The cross entries against the oriented ordinary fields are −√7 H. Therefore the full real Gram can exist only if
```
8G + 14J − 21 H Hᵀ − 7 H M Hᵀ
```
is positive semidefinite. The constant 14 follows from H1=4. minors.py checks this by symmetric fraction-free elimination: a negative diagonal is fatal, and at a stage with all zero diagonals all off-diagonals must also vanish. A positive pivot permits passage to its exact Schur complement; all denominators have positive sign. Thus no singular semidefinite case is lost. Precisely 113 of the 7,400 choices survive.

To avoid repeating certificates, orbits.py relabels tips and axes **separately**. It regards tip mates, membership, and the entire signed product as colors of corresponding edges in a finite weighted graph. Cells refine by the multiset of colors to each current cell; every individualization is tried before emitting the least terminal record. Thus a coinciding record exhibits the same mate permutation, four-set for every axis and signed Gram after an actual relabelling. The resulting 60 records exhaust the 113; no congruence class is substituted for a different physical case.

## All 84 nonneighbors of p

Each nonneighbor of p is keyed by its two distinct nonmate common neighbors with p, and conversely every such pair has exactly one remote station. Fix a key {a,b}. Let r_i be the number of its two tips in the four-set of line i. A positive owner i at this station has r_i≥1: in the ordinary core every other positive site shares at least one negative neighbor with p. A negative owner has r_i=0 by independence of its negative shore. If two lines both have r_i=2, they share the full square through p and a,b, so the station must be positive in every one of these lines and in no other line. If fewer than two have r_i=2, at most one line can be positive: two positive agreements force a full square containing them both. No rule forces a singly offered full pair to be positive in this relaxation.

Two negative owners of this station must have disjoint four-tip sets: together with another common negative tip, the square forced by the two negative agreements would contain p and force the remote station to be adjacent to p. Since the two lines agree at p and here and each opposite orientation occurs at most once, their product is nonnegative. Thus at most three pairwise-block-disjoint negatives are possible, using their 4-subsets of fourteen tips. A positive owner and a negative owner have product strictly less than two: for a two-tip intersection the no-light four-square has no opposite site; at one tip there are just the two agreements; at zero tips there is at most one of each type of agreement. This coarse bound allows all genuinely possible pairs. The exact proof does not require the separate sharper theorem on three opposite lines through a nonedge.

For every key enumerate all allowed choices (P,N) of positive and negative owners, including no owner if permitted, with signed incidence vector u. The station contributes one to the row for its key. Each line i must have seven remote positives and four remote negatives. For every pair of distinct axes the required remote product sum is the corresponding entry of G−J−HHᵀ (p and its fourteen neighbors have already been removed). At any tip j, the signed sum over all remote keys containing j is
```
4H[i,j] − 1 + H[i,mate(j)].
```
Indeed the eigenfield equation is Af=−4f and j already sees p with value +1 and its mate with value −H[i,mate(j)]. These are 84+36+153+252=525 integer equalities; each column is one real station choice. Every realizable star yields a nonnegative solution. For each of the 60 systems the verifier checks an integer combination nonnegative on every allowed column and strictly negative on the required target. This excludes all 18-axis configurations.

Run `python3 -IBu verify.py` with Python 3.10+ and a C++17 compiler and the linked upstream directory beside this package, or use `--up PATH`. The input checkpoint is verified against its digest in the upstream source; to regenerate it from all thirteen load profiles use that package's full `--checkpoint FILE` replay. No floating-point linear algebra, optimizer, or graph library is used for verification.

