# At least two distinct multiply incident singleton sites in the zero- or one-edge three-shore configuration

**Zhang, Yongxian.** Assume three distinct equal-lift seven-shores in an SRG(99,14,1,2), as defined in the [matching theorem](../2027-01-01-three-seven-shores-matching/README.md). The seven common double-hit sites form D. The eleven blind sites B see no shore and the sixty singleton sites L see exactly one vertex in each shore. Write e for the number of edges in D.

**Scope.** For the e=0,1 cases studied here at least two *different physical sites* of L each see at least two sites of D. There is no rank, palette, cap or symmetry-of-the-graph hypothesis. Different sites need not have different two-element neighbor sets. This is not by itself an exclusion of either edge count.

## First 39 vertices

The 21 shore vertices consist of three centers C, twelve near leaves N and six far leaves; Y is +1 on D, −1 on the eighteen leaves and all B, and zero elsewhere. It has charge 2 and square 36. Its neighbor equation gives, at i in D, 2+deg_D(i) incidences with B and 6−2deg_D(i) with L. At a blind vertex the B-degree equals its D-degree. A singleton with D mask m sees at most one center, and has 1+|m|+|N(v)∩C| blind neighbors. The geometric reasons why neither a five-hit blind nor a four-hit singleton is possible and why a three-hit singleton's D neighbors are independent are given in the [one-edge paper](../2027-01-01-three-shores-one-edge-inventory/README.md); these particular reasons do not assume one edge.

Start from all 3,270 (e=0) or 5,642 (e=1) 28-station parents of the [rank-independent matching atlas](../2027-01-01-three-shores-two-blind-caps/README.md). For a distinct pair i,j in D the residual coupon count is 2−Kij−(K²)ij. If there is one large L tag, try every legal size-two or size-three tag and deduct its pair coupons. If there is none, make no deduction. All remaining pair coupons must be supplied by B. Try its size-three/four masks in increasing list order; they cannot repeat or overlap another site's tag in three places because two sites have at most two common neighbors. The two-bit blind tags with multiplicity are now forced by the residual coupon counts; blind singletons are forced by the seven B-degrees; empty blind tags are fixed by the total eleven. Sort the masks solely to quotient the irrelevant names of B. Forbid an edge between two blinds already sharing two D neighbors. Complete every B–B edge using the pinned backtracker from the one-edge paper. This uses the explicitly supplied D matching degree in both sectors, not a one-edge-only inventory.

With no large L tags the 46 and 262 necessary tables respectively leave no 39-site diagram. With one, the 1,155 and 6,514 tables leave 928 and 18,147 diagrams; these are candidate diagrams, not realized graphs. Both tag table streams and both nonempty 39 streams have pinned SHA-256s. No orbit-size weighting is used.

## Place the unique nominated singleton

For each 39-site diagram the large singleton row is tried with all three shore coordinates, its D tag, the exact number of blind neighbors, and all previously named singleton adjacencies when extending a board. For any named graph K, write V for the binary exterior-by-interior neighbor matrix and H for exterior adjacency; M=VᵀV=12I+2J−K−K², d=diag M, W=HV=2J−V(I+K), T=VᵀW=2·1dᵀ−(I+K)M, and WᵀW=12M+2ddᵀ−M²−T. Check filled common-neighbor slots and the matching inside the prospective row's neighborhood. The integral field Z=2·1+4Y+2d_C+d_N−d_D has charge one and square 65−14e, with d_U=(3I−A)1_U. Subtract known coordinates from its sum and square. On each required neighbor set and its complement its integer square-sum is at least that of the most balanced values with the required sum. No cost-37-only sign exclusions are imported.

Both 27I+J−9K and 44I−2J+11K are positive semidefinite. For a one-site border with cross vector b and new diagonal y test D²y−bᵀ[D(B+Bᵀ)−BᵀG B]b≥0 for each Gram G, using an integer matrix B and positive integer D. This is the actual quadratic form at (−Bb,D). A floating-point inverse merely suggests B; no floating infeasibility, PSD or rank decision is accepted. |B_ij|≤2000, D≤8192, |G_ij|≤42 and n≤49 throughout. Each entry of the bracket is bounded by 2·8192·2000+49²·42·2000²; the 1-norm of an actual b is ≤2·49+11·14, so all sums fit signed 64-bit (the unused two-site product test uses 128-bit).

After naming the large singleton, every further exterior D-tag is either empty or unary. The seven exterior unary sizes are the residual degrees at D, the eighth by subtraction. Inside each unary fiber, the sum of the ith V column equals M[D_j,i], and its W sum equals T[D_j,i]. Null-fiber sums follow from full column sums d_i and 14d_i−Σ_j Mij. Binary marginals bound each VᵀV entry; the bounds 0≤W_wi≤2−V_wi also bound VᵀW within each fiber. Test integer minimum square sums for columns of V,W,V+W,2V+W, all signed two-column combinations, and signed triples of V,W. Every right side is the exact squared length from the above Grams, not an estimate.

Finally enumerate the explicit row options on the same physical coordinates. Each shore triple occurs at most once, since otherwise two exterior sites share three neighbors. Impose every required first and second incidence, all tag populations and the triple upper bounds by elementary forced assignment. An inequality still undecided after the finite propagation limit is kept; no search cutoff discards a case. Exactly 7 and 550 forty-site diagrams, with their ordered row classes, enter the final verifier.

## Close the full 557-board domain

On each 40-site diagram form the complete list of possible remaining rows. Impose degree, pair and exact D-tag sums and the upper bound one on each of the 343 three-shore signatures as above. If a 0/1 variable is forced to one, name it. Otherwise choose a still-unpaid named pair (diagonal degrees allowed) with minimum candidate count and try *every* remaining row hitting it. Since the demand is positive, every actual completion is covered; alternatives need not be disjoint. The new site's complete incidences with the named sites determine its adjacencies to all of them. After branching, recheck degrees, moments, both PSD bounds and integral class energies on the larger diagram. At a child, exterior rows are obtained by appending either adjacency bit to each not-yet-forbidden parent row; therefore no actual incidence is lost. A previously selected candidate cannot recur, as it would repeat all three shore coordinates. A depth limit of 49 named vertices or a node guard of 4,000 per initial board returns **open** and would make the verifier fail.

The complete numbers of checked nodes by actual core size are:

| D edges | 40 | 41 | 42 | 43 | 44 | 45 | 46–49 | total | open |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 7 | 40 | 6 | 0 | 0 | 0 | 0 | 53 | 0 |
| 1 | 550 | 1,653 | 773 | 308 | 46 | 26 | 0 | 3,356 | 0 |

No terminal or budget exception remains. The most expensive initial board took 175 nodes. These node counts include repeated candidates if arising through different branches. This second step uses neither LP nor an externally supplied price bank.

## Replay

Python 3, NumPy, C++17. Place this directory beside the two linked packages, then run `OPENBLAS_NUM_THREADS=1 python3 -IB verify.py`. Other checkout layouts may set `--orbit PATH --blind PATH` to the two-blind-caps and one-edge-inventory directories respectively. Eleven upstream sources are pinned individually. `--edges 0` or `--edges 1` replays an entire single sector in an empty temporary directory. Scipy is not used for certificate verification.
