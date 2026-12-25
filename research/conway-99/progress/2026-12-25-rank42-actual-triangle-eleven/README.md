# Actual graph triangles have at most eleven intersection-three decompositions

Zhang, Yongxian

Use the same rank-42 determinant-49, no-Fano, N412, (M,S)=(0,1) face as the [triangle-grid and price-twelve theorem](https://github.com/mxym/math/commit/6998d30dab2bafd2ea699b83c5b5e7872540c707). We prove **p_C≤11 for every one of the 231 actual graph triangles C**. Equivalently at most 22 actual equitable 33-sets can contain a given triangle. Thus Σ_C p_C≤2541, retaining the earlier stronger bound ten at zero or one grid. The [mixed-angle-eight plus pure-intersection-three inventory](https://github.com/mxym/math/commit/85840752be65cf4ca0b5b79464e69ef840c971af) now satisfies C8+J3≤795·41+231·11=**35136**. These statements neither exclude the whole face nor assume that the bound eleven is attained.

## The two complete remaining neighbourhood cases

Write Y=C∪L, where L are the 36 adjacent exterior vertices, and R for the 60 remote vertices. The −4 space vanishing on Y has dimension 7+k, with k the number of components of L. Let Π be its orthogonal projector. Every true splitting contributes a column of H, zero on Y and ±1 on R; choosing one of the two signs of each pair gives
```
 HᵀH=4(14I+ZKZᵀ),   K=[[1,2,0,−2],[2,1,2,0],[0,2,1,2],[−2,0,2,1]].
```
Z chooses one sector among four per column. Any twelve columns are independent. The preceding theorem leaves only k=5 or 6 for twelve splittings. At k=5 the component sizes are 6,6,6,6,12; at k=6 they are all six. Every size-six component is an actual triangular prism, and every r in R sees exactly one of its vertices. It also sees two L-neighbors of each of the three center labels. Consequently at k=5 it sees exactly two vertices of the twelve-block.

For exact projection, form W=27I−9A_YY+J on the 39 named sites and let B be a nonsingular principal submatrix of full rank. For any remote r put b_r=1−9A_{r,B} on its pivot sites. Then
```
 Π_rs=[1+27[r=s]−9A_rs−b_r B⁻¹ b_sᵀ]/63.
```
This is the Schur complement of the original −4 projector on the independent station projections; no unknown adjacency among remote vertices is used to compute its diagonal. For off-diagonals the unresolved edge is retained as both alternatives where appropriate.

### Five components: actual multiplicities of every remote footprint

The connected twelve-block has three label classes of four. Name the A-to-B and A-to-C cross matchings as identities. The three internal matchings have 3 choices each and the remaining cross matching has 24 choices. This enumerates all 648 labelled candidates: 636 connected, 366 also obey the upper common-neighbour test, and 15 up to permutations of the labels and consistent relabelling of the four positions. The common-neighbour check includes the known shared center label. This quotient is by permutations preserving the **whole** neighbourhood relations, not by selecting one representative vertex for an asymmetric equation.

For each unordered pair i,j in the twelve-block, exactly 2−A_ij−(A_YY²)_ij sites of R are adjacent to both: λ=1,μ=2 fixes the total number, and all Y witnesses are known. Each r has just two neighbours in the block, so this gives its exact footprint multiplicity. The four other labels are determined as a multiset by the two-per-label rule. Permuting the four prisms and independently interchanging their rows leaves Y unchanged, so all realizations of each such multiset give the same diagonal. We compute every positive-multiplicity diagonal, with total multiplicity 60 and trace 12 as cross-checks.

At this endpoint H spans the whole 12-dimensional space. For a sign row σ, let n_i be the sector sizes, D=diag(n), y_i the sum of its signs in sector i, and M=(14I+KD)⁻¹K. Then Π_rr=(12−yᵀMy)/56. At every one of the 15 neighbourhoods and every one of the 455 labelled compositions of twelve, **some required diagonal cannot occur** for any possible y. five.py tests the full Cartesian product of signed sums using exact rational numbers and integral dot products, not sampled sign rows or a numerical covariance.

## Six prisms: the missing one-dimensional real direction

Here Π_rr=13/60 at each remote point. If H has twelve columns, its orthogonal complement inside this space is a single line. The rational matrix of its projector has diagonal
```
 α(y)=13/60−(12−yᵀMy)/56 = (2d+15 yᵀ(dM)y)/(840d),
```
where d clears denominators of M. All nonzero integer numerators have **the same squarefree part c** (a rank-one rational matrix has square ratios of nonzero diagonal entries). Write them c h². Their total is 840d, so L0=840d/c is an integer and there is a signed integer column h on the 60 sites with Σh²=L0, zero on Y, eigenvalue −4, and Hᵀh=0. Indeed the normalized real missing column is h/√L0 up to its actual signs. No integrality of a general missing eigenvector is assumed. Zeros are admitted for all square classes.

For a fixed rooted r the other site's six real near neighbours are obtained from a word with two of each label and an unconstrained binary choice per prism. The six-prism permutations and row exchanges put r in the fixed word (0,0,2,2,4,4) without presuming a graph automorphism. Write c0 for the number of near neighbours shared with r and e for adjacency to r. Actual counts among the **other 59** vertices are
```
     (e,c0): (1,0) (0,0) (1,1) (0,1) (0,2)
      count:    2    15     6    24    12 .
```
Each of the six L neighbours is also adjacent to nine other remote vertices. For a pair of these six neighbours in distinct prisms, there is exactly one further remote common neighbour if their labels differ, and none if they agree (equal labels already share a center; no additional L point can be a witness between components). There are twelve differently labelled pairs. Thus c0=2 occurs twelve times; no c0>2 by μ. Each of the six edges from r to L has its cap in R, since the six L neighbours are mutually nonadjacent. The caps are distinct by λ and each has c0=1. The other two R-neighbours of r have c0=0. This proves the displayed ledger. Enumerating the exact projected products of all words and both e alternatives gives, in this order, 18,18,15,15,12 distinct rational values. We retain them all, including alternatives not known to be realizable.

## Whole-row integer certificate

The checker uses all labelled populations up to the eight sector permutations preserving K after allowed sign switches (455 compositions give 72 representatives). Sign switches preserve all real sign rows. For each population it treats every possible nonzero square class, including zero-numerator sites, or rules it out by divisibility. First, a 60-row population of types (y,h) must satisfy the second moments
```
 Σ yyᵀ=4V,      V=14D+DKD;      Σh²=L0.
```
At a rooted row fix the overall sign of the missing column to make its value h≥0; target values H0 are allowed with **both** signs. Write t for the target signed sector sums and u_i for the within-sector scalar product of its ±1 signs against the fixed root signs. Its exact range is −n_i+|t_i+y_i| through n_i−|t_i−y_i| in increments of four. For each root/target pair, a permissible projection must equal
```
   [Σu_i−yᵀMt]/56 + h H0/L0
```
and must belong to the appropriate true (e,c0) bucket derived above.

To make the exact price rows transparent, over **all** 60 target sites let sᵢ be the sum of their signs over group i, and uᵢ be their root-weighted sign sum. The following are direct consequences of HᵀH and Hᵀh=0:
```
 Σ s_i s_j=4V_ij,
 Σ u_i u_j=4(14[i=j] n_i +K_ij y_i y_j),
 Σ s_i u_j=4(14[i=j] y_i +K_ij n_i y_j),
 Σ H0 s_i=Σ H0 u_i=0,       Σ H0²=L0.
```
The columns of H and h sum to zero. Restricted to the eight remote neighbours of the root their sums are −4 times their root values. Weighted by c0, their sums over all remote vertices are zero too: for each of the six near neighbours of the root, a field vanishing there and on all Y has its R-neighbour sum zero. At the root itself (s,u,H0,c0)=(y,n,h,6). Removing this one row accounts for every displayed right-hand-side correction in six.py. All moment rows are enforced on one common target multiplicity, simultaneously with the five exact counts. No two fixed root *vertices* of unlike physical types are identified.

At impossible orbits a single moment can exceed its min/max capacity. The remaining obstructions are stored as sparse integer weights: every possible target column has nonnegative dot product, the required right hand side strictly negative. The two-step global-to-root filtering uses only already-disproved types, and stops only when there is no actual possible root or its global population is impossible. There are 187 one-row obstructions and 82 priced cases with 9,279 explicit columns; ten cases reach the full rooted tests. All are excluded. No viability follows from any intermediate relaxation.

**Independent replay** (Python with NumPy and SymPy; no solver or network in verification):
```
python3 -I -B five.py
python3 -I -B six.py
```
The included prices.json is the full frozen sparse certificate. SciPy is only used by the optional --generate mode to discover weights; default replay checks every retained coefficient, sign and strict inequality using integers. SymPy inversions and rational comparisons are exact. Bounded NumPy array arithmetic is integer with an explicit dot-product overflow check in the two root projections.
