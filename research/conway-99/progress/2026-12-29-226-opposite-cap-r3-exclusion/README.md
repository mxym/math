# Three shared far isolates are impossible for opposite-cap 226s on one positive pair

Zhang, Yongxian

At every rank and on every palette, two distinct genuine 226 fields with the same two positives and opposite negative caps share at most **two** negatives in the square-blind far reservoir. The r=3 payment to shape 5.0 in the [four-layer theorem](https://github.com/mxym/math/commit/7a687e8813d37577b731962ff9b91b38bfedbfb7) can be **deleted**. This excludes only this type of source pair, not every 454 with five negative doubles, nor the remaining r=0,1,2 layers. The argument below uses only the real physical graph identities and integer counts. No numerical rank filter is used at any stage of the verifier.

## The 17-site board

Retain the earlier notation. If r=3 necessarily s=11, and each of V_p,V_q has three common zero tips and three common negative tips. The three shared far negatives t0,t1,t2, denoted T3, are isolated in each mother's negative shore. At each of p,q their two-tip labels on the three common zeros run over all pairs. Index its three tips by i, where tip i misses t_i and sees the other two. All other four corner sets, the square leaves, the mothers and the near incidences are as in the cited four-layer theorem.

The order of the 17 vertices is p,q,h,z; four leaves ph,pz,qh,qz; the three T3; the three common zero tips of p and then the three of q. The four leaves are independent. None of the six tips sees a leaf: the two secondary positions in each positive zone have opposite signs between the two mothers by the [square-reservoir theorem](https://github.com/mxym/math/commit/b9af7fa5126b4bbcf41abf30900354aba349494a); all other tips see no leaf. Tips of one zone are independent because they already share their corner and one far site. Tips of opposite zones with the same label share two far sites, so cannot be adjacent. The only unspecified edges on this board are thus six cross-zone edges between *different* labels. We include both possibilities on all six (64 choices), quotient simultaneous permutations of the three labels and exchange of p and q. Reject a board if an internal pair already has more than 2-[edge] common neighbors. Five orbits remain, represented by the cross index pairs
~~~
none; 01; 01,10; 01,12; 01,12,20.
~~~
These need not be realizable. Write E for the board adjacency and b,c for the restrictions of the real fields, both positive at p,q, both negative at the leaves and three far sites; b(h)=-1,c(z)=-1, all other unlisted entries zero.

## All exterior classes and literal degrees

Each of the 82 remaining vertices has a class g given by (zone, negative in b?, negative in c?). The 13 populated classes are as follows. In each V_p,V_q the remaining population, in order (both negatives, only b, only c), is (3,2,2). In V_h there are four c-only negatives and six zeros; in V_z four b-only negatives and six zeros. Outside all four corner stars there are two b-only, two c-only and 47 zero stations; the three shared sites there have already been named. The six zeros in each V_h,V_z have **exactly one** T3 neighbor: there are six incidences, none at the other four tips, and no two T3 vertices have any common neighbor left in these zones. A common tip negative in both fields sees no leaf: it cannot be a secondary position. An exterior negative outside all four stars is isolated in its corresponding negative shore, hence sees no leaf. All exterior negatives avoid T3.

Use A,B for the two private eleven point sets, respectively b-negative only and c-negative only, J for the common negatives, P for the two positives. The [same-positive deficit](https://github.com/mxym/math/commit/1be08ee0974dc69427f60c066426701fde5429c6) gives independent A,B, cross degree four and the exact common-neighbor deficit two. At a site let k be its number of A neighbors. Sites of A have k=0 and those of B have k=4. At a site outside A,B the number of B neighbors is also k. The deficit is zero at private sites, C(k-2,2) on P, C(k,2) on J, and C(k-1,2) elsewhere, summed over all sites. Binomials use the polynomial x(x-1)/2. The total is two and sum_J k=sum_P k=6. Indeed at p and q there are eight b-negative neighbors, five of which are shared (two leaves, three common tips). At a leaf k=1: one of the two mothers uses its negative cap as unique negative neighbor, whereas the other has a different unique negative neighbor. Each t has k=0, each of the six named common zero tips has k in {0,1,2,3}. These observations account for all 17 board costs; only the last six are unknown.

Enumerate the complete 2^17 possible incidence columns x of an exterior vertex into the board. Its zone is determined by adjacency to the four corners. Enforce remaining pair codegrees, total degree, and the exact known class restrictions above. Write f,g for its two negative bits and p' for its positive-neighbor count (one in V_p,V_q; zero otherwise). The actual totals of neighbors in A,B,J,any remaining site are respectively
~~~
 k,    k+4(f-g),    4-4f+p'-k,    14 minus their sum.
~~~
This follows from (Adj+4I)b=(Adj+4I)c=-4·1. Subtract all already named contacts separately in these four categories. Enumerate every nonnegative **integer** allocation y_j of the remaining neighbors to the 13 exterior classes with these residual totals. The entry y_j cannot exceed that population (less one for self), nor the class's color residual. The sum to a particular V_w cannot exceed the remaining codegree with w, namely 2-x_w-(Ex)_w. Within its own corner wing the vertex sees at most its one mate. These are necessary local constraints; there is no assumption of an equitable partition or graph realization for the resulting columns.

## Why the target is a necessary integral combination

The base rows of external.py encode, in order: the 13 class sizes, residual board degrees and 136 pairwise codegrees, the two field equations at each board site, the board rows of Adj²1_A=(12I-Adj+2J)1_A, total k=154 and sum_J k=6, and the values of k on the board. In those equations the vector of k-values on the board is E1_{A∩board}+Σ_{ext∈A}x; substitution is literal. For each of the last six tips add four choices of k and require exactly one choice. Its cost completes the total deficit two.

The additional rows in price.py are, for each named vertex w and exterior class j, the sum of the common-neighbor identities with every site of j. If n_j is its population, the RHS is 2n_j. A column (x,y) with class t contributes
~~~
 x_w y_j + [t=j] ((I+E)x)_w .
~~~
The first term counts unmarked middles; the E term counts marked middles; the identity term restores the adjacency subtracted from the nonadjacent codegree two. Further rows equate the numbers of undirected edges from class i to class j counted in the two directions. The final row keeps the deficit itself. All these identities concern the same graph and class populations.

For efficiency, average a possible realization over all simultaneous label permutations preserving the selected board, interchange p,q if it preserves the board, and interchange h,z *together with the names b,c*. No graph symmetry is assumed: each relabeling of the same hypothetical graph meets all the necessary rows with the same target. When b,c are interchanged the new A-degree is the old B-degree k+4(f-g). Within the six known zero tips these two degrees are equal. Classes and all integer allocations are relabeled as well, not just the 17-bit columns. For each orbit of the preliminary (class,k,x) row choose one representative; generate all legitimate integer allocations at that representative. For each allocation sum its complete columns over every group element, not just distinct images. The same operation is applied to the six one-of-four choices. Thus a physical solution would express |group| times the target as the sum of **88** such group-summed columns, with multiplicities: 82 exterior sites plus six choices of named degrees.

For each board the stored integer row w yields strict excess
~~~
 |group| (w·target) − 88 max(0, max_columns w·column) > 0 .
~~~
The verifier rebuilds every integer column before testing the price. The deficit coefficient is also nonpositive (only the upper bound two would suffice). In particular, no floating feasibility status, inverse, or spectrum calculation appears in the checker. The price matrix and accumulation bounds are checked prior to each fixed-width storage or integer dot product. The counts including the averaged one-of-four choices are 9450,24864,15714,22337,8898, a total of 81263; the strict gaps are respectively 2824,296,96,1036,4500. This exhausts the five board types and proves the claim.

Replay from this directory: `OPENBLAS_NUM_THREADS=1 python3 -B verify.py`. Requires NumPy only, no network, solver, random input or data from any exploratory run.
