# Two-prism triangles have at most ten actual intersection-three splittings

Zhang, Yongxian

Work on the rank-42 determinant-49, no-Fano, N412, (M,S)=(0,1) face of the [eleven-splittings theorem](../2026-12-25-rank42-actual-triangle-eleven/README.md), with its actual signed 333 pairs. For every graph triangle C contained in at most **two** actual 3-by-3 rook grids, its number p_C of unordered intersection-three splittings satisfies **p_C ≤ 10**. Previously g_C=2 could have had eleven. This is a restriction on an actual stock, not a whole-rank or whole-face exclusion. In particular if h is the number of graph triangles on three or more grids then Σ_C p_C ≤ 2310+h. Every grid has at least two private lines (see [the local inputs](../../grid-bound-64/pairs.md#1-local-inputs)), whence 3h ≤ 4G; the known G≤63 gives Σ_C p_C ≤2394. This last estimate need not be optimal.

## Roots, signs, and localized diagonal energies

The [triangle-grid theorem](../2026-12-25-rank42-physical-triangle-grid-prices/README.md) shows that the 36-site cubic wing L at C consists of connected components of sizes multiples of six, its components of size six are precisely the g_C true triangular prisms, and p_C ≤7+k where k is its component count. At g_C≤1 the earlier bound is ten. With g_C=2 and p_C=11 the remaining 24 sites must split as two connected twelve-blocks; otherwise k≤3. Put Y=C∪L and R equal to the remaining 60 graph vertices. The dimension of the −4 subspace vanishing on Y is 7+k=11. The eleven actual H sign columns on R are linearly independent and hence span it. If D=diag(n) records the four signed sector populations, Z is their membership matrix, and y=Zᵀσ for a row σ of H, then
```
 K = [[1,2,0,−2],[2,1,2,0],[0,2,1,2],[−2,0,2,1]],
 HᵀH = 4(14I+ZKZᵀ),    Π_rr=(11−yᵀ(14I+KD)⁻¹K y)/56.
```
Here y_i can independently range over −n_i, −n_i+2,…,n_i for the necessary diagonal test. These equations and the genuine sphere, not a guessed sign list, are from the cited theorems.

There is a useful additive rational expression for the geometric side of the same diagonal. Every r∈R has exactly two neighbours in each of the three label classes in L; in a wing component B of size m it has m/6 contacts. For the latter assertion, the nonnegative sum over each label on B is constant by cubic harmonicity or directly: the vector with value 1 on B, value −m/36 on all of L added to it, and zero on C lies in the kernel of (3I−A+J/9)_YY, since each label has m/3 sites in B. Orthogonality of every outside column of this positive-semidefinite matrix to that kernel gives the stated count. Let F_B(r) be the set of contacts. For the graph Laplacian L_B=3I−A_B, define E_B=1_Fᵀ L_B^+ 1_F, rational since L_B^+=(L_B+J/m)⁻¹−J/m. Then
```
  7Π_rr = 37/12 − Σ_B E_B.
```
Indeed the station column b=(3I−A+J/9)_{Y,r} equals 1/9 on C and 1/9−1_F on L. Its block-mean part equals 1/9 on C and −1/18 throughout L; a preimage under (3I−A+J/9)_YY is constant 1/12 on C and zero on L, of b-cost 1/36. Its remaining part restricts to d_B=(1/6)1_B−1_F on B. Put u_B=L_B^+d_B and u_C=0. Each u_B has mean zero; its total on every label, summed over all components, is zero as well: 3 times the total of u on any one label equals the total of d on that label plus the total of u over all L (each wing vertex has one neighbor of each label). The total of d on each label vanishes by balance. Thus u solves the remaining station equations, including the three C rows. The residual cost is Σ E_B and the original diagonal 28/9 minus 1/36 is 37/12, proving the formula. For a prism the one-contact energy is 47/180: its vertex-transitive Laplacian has nonzero eigenvalues 2,3,3,5,5. Consequently each site with contacts in the two twelve-blocks of energies x,y has Π_rr=(37/12−47/90−x−y)/7.

## The full two-block test

A connected twelve-block has four sites in each label. Name its first two class-to-class matchings A–B and A–C identically; B–C is any of 24 permutations, and there are three matchings within each of the three classes. This gives all 648 neutral templates. Simultaneous permutation of the four indices only relabels its sites. After the connectivity and common-neighbor ceilings, 35 representatives remain, retaining the three named classes. For two sites i,j in a block the number of remote vertices with exactly those two contacts is
```
 c_ij=2−[i∼j]−[label(i)=label(j)]−|N_B(i)∩N_B(j)|.
```
Every common neighbour not already in Y is in R. As each r has exactly two sites in B, these are true multiplicities. Group these positive counts by their exact rational energies x; each histogram has total 60. The 35 representatives produce 15 distinct energy histograms. It is valid to merge histograms because the next necessary test uses no individual label or orientation. No restriction on relative label permutation between the two blocks is imposed.

For each of the 120 unordered pairs of histograms and each of the 364 labelled sector populations with sum eleven, join a left energy x and a right energy y if their geometric diagonal is among the possible sector-sign diagonals. The 60 actual vertices would give a nonnegative integral transport between the two histograms along these allowed pairs. The verifier tests reachability by exact bipartite augmenting paths with integer residual capacities. All but one histogram pair fail for all sectors; both copies of the exceptional histogram have twelve energies 103/180, 24 energies 109/180 and 24 energies 127/180. This pair is feasible in the transportation relaxation only for n=(0,4,3,4),(3,4,0,4),(4,0,4,3),(4,3,4,0). These are formal survivors, not actual neighborhoods.

For each of these four populations, enumerate all sign sums compatible even with any possible pair of energies. In the sector of size three every admissible y has y_i²=1. The global squared sum over the 60 vertices would be 60. In fact it equals the squared norm of the sum of those three H columns, namely 4(14·3+3²)=204 by the diagonal entry K_ii=1. This is impossible.

Run `python3 -I -B two.py` (standard library only). The verifier constructs all boards, histograms, sign populations and transports from scratch using exact arithmetic; no solver, graph samples or precomputed tables are needed.
