# The 70 bright sites of any Fano: an exact rank-six form at rank 38

Zhang, Yongxian. Fix any genuine signed neutral Fano field in an SRG(99,14,1,2). No native-residue, uniqueness, or marker-palette hypothesis is needed. Write A,B for its two independent 7-shores, R for their 7×7 cross adjacency (rows A), K for the 15 blind sites and X for the 70 bright sites. Below K0 means the 29-site principal matrix of the graph kernel; the full graph kernel is denoted by G0=27I+J−9Adj and its F7 rank by r.

**Result.** There is an explicit 65-dimensional subspace of the 70 bright coordinates on which the following actual symmetric form over F7 has **rank exactly r−32**. Thus at rank 38 the rank is six, even if there are several Fano axes. For each bright coefficient column y, sum its entries by the A-root and B-root to obtain two 7-vectors α,β. Let n=Ny be its 15-vector of blind-neighbor sums, and let Bx denote the ordinary adjacency matrix on the bright sites. The subspace is
```
V = {y : β−2Rᵀα = t·1 for some t in F7}.
S(y,y') = −yᵀy' − 2yᵀBx y' + 4αᵀα' + 4nᵀn' − 4tt'.
```
In particular on any independent bright subset of size s, A or B root labels and the three blind neighbors of each site alone give a necessary test on at least s−5 dimensions; the adjacency term is zero. For the 20-site anchor below this is a 15-or-more-dimensional rank-at-most-six test. This is a necessary test, not a proof that the Fano or the four-marker support is impossible.

## Real sites and the 29-point matrix

R is the complement of the Fano plane incidence; its row and column sums are four, and RᵀR=RRᵀ=2I+2J. Every bright site sees exactly one A-root, one B-root, and three blind points. Each adjacent root cell has one bright, each nonadjacent root cell two: all common neighbors of the two roots are bright. Each blind site sees 14 bright and the blind set is independent. These facts and both associated independent 22-sets are recalled/proved in the [Fano pair paper](../2026-12-29-hoffman-fano-pair/README.md) (see also [marked coset shells](../../marked-coset-shells/README.md)). In particular N is a 15×70 binary matrix, column sums 3, NNᵀ=12I+2J. In each row of N the selected bright edges form a simple 2-regular spanning subgraph of the 7×7 root cells: each root and each blind site are nonadjacent and have two common neighbors. Two bright sites in the same cell share both roots and so cannot share a blind point.

Over F7 the 29-point matrix has rank 22 by the [two-coclique calculation](../2026-12-29-hoffman-pair-seven-forest/README.md): p=15, h=dim ker(16I−RᵀR)=6. Alternatively write it M+J, with M=−I−2Adj29. The kernel of M consists of (−2Rv,v,0) for sum(v)=0, dimension six; the additional kernel vector x=3 on the shores and −1 on the blind set gives the rank-one correction. Every bright cross row evaluates to zero on x: it sees two roots and three blind sites and pairs with both endpoint coclique indicators by zero. On the six-dimensional kernel its evaluations, up to the common unit −2, are the classes [e_b−2Rᵀe_a] in F7^7/span(1). They span exactly the five-dimensional quotient 1-perp/span(1). All evaluation columns have zero sum; hold a fixed and take differences of b to get the entire zero-sum space before quotienting. Thus V has codimension five.

## Exact Schur form (mod seven)

Order the core as A,B,K. For y in V let s=sum(y). Its core pairing column is s·1−2(α,β,n). Choose l_B with sum(l_B)=−2t, and put l_A=2α−2Rl_B and l_K=2n. These solve M l=−2(α,β,n): in the B-equation use I−4RᵀR=−J mod 7. Also sum(l)=s, since α and β each sum to s, n sums to 3s, and 4 is the row/column sum of R. Therefore K0 l equals the core pairing. The y-vector, lifted by subtracting l in the core, is orthogonal to the entire core. The bright-bright principal pairing before lifting is −yᵀy'−2yᵀBx y'+ss'. The part subtracted by lifting is
```
ss'−2(l_Aᵀα'+l_Bᵀβ'+l_Kᵀn') = ss'−4αᵀα'−4nᵀn'+4tt'.
```
This gives exactly S, independent of the choice of l_B.

For completeness, rank adds 22+2·5+rank(S), not merely an inequality. After splitting the nonsingular 22-dimensional part of K0, pair five independent radical evaluations with five outside coordinates dual to them. Their nonsingular 10-dimensional block has the shape [[0,I],[I,*]]. Lift all remaining outside coordinates from V as above, then add radical vectors to cancel their pairings with the five outside partners: this does not change any of their mutually lifted pairings. The remaining two radical directions are perpendicular to everything. This is a congruence decomposition over F7 of the full 99-site matrix, proving the exact rank formula.

## Simultaneous real and finite tests on cycles

Treat each bright site as one edge of a complete bipartite multigraph on the 7+7 roots. There are 21 doubled cells. The integer cycle space (zero A and B sums) has a 57-element integral basis: the 21 two-edge differences and the 36 elementary rectangles made with a chosen representative in each cell and the first row and column. If L has these vectors as columns, or any desired subfamily of cycles, put
```
G = Lᵀ (9 I −3 Bx − NᵀN) L.
```
Over F7, 3G is the restriction of S to these cycles, and rank(G)≤r−32. Over the reals G is positive semidefinite of rank at most 16. Indeed the true G0 is 63 times the rank-44 orthogonal projector onto the −4 adjacency eigenspace. Its 29-point real block has rank 28: M0=27I−9Adj29 is invertible (the nonzero shore singular values are 4,√2), and 1ᵀM0^{-1}1=15/27−14/9=−1. For a cycle y the only core pairing is −9n on the blind sites and sum(n)=0; the solution to K0 l=(0,0,−9n) is supported there with values −n/3. The resulting real lifted Gram is exactly 3G, orthogonal to the 28-dimensional real core. This gives the asserted rank and positivity. On the 21 independent double-cell differences G has diagonal 12: paired bright stations do not neighbor one another and their two blind triples are disjoint.

There is an exact frame identity as well. For the full 57-column L, G(LᵀL)^{-1}G=21G and rank_R(G)=16. Indeed the real orthogonal complement of the 28-dimensional projected core in the −4 eigenspace consists exactly of its vectors vanishing on the core. The bright coordinates of any such vector have zero A- and B-root sums, hence belong to the cycle space. The Schur form 3G is 63 times the compression to these cycles of their orthogonal projector; the metric in the chosen basis is LᵀL.

## Application condition

On the sole four-family support {026,337,125,230} in the second rank-38 entrance, if F=1, every native 22-set is known from the cited Fano pair theorem to select two nonadjacent opposite roots and 20 bright sites, no blind sites. The 20 sites are independent and their 15×20 blind matrix has column sums three and row sums four. No bright site uses either selected root, so the two root partitions of these sites use just six rows and six columns. For their zero-margin cycles alone the dimension is at least 20−11=9 (as every column has one root of each type). The stronger modular V test above applies on dimension at least 15 with the same physical columns. Neither count assumes a symmetry of the graph, and the underlying theorem applies to independent bright subsets without this four-family assumption.

The standard-library `python3 -IB verify.py` reconstructs the 29-point kernel, the five external evaluations, the 57 integral basis vectors and the full Schur congruence on independently generated *algebraic* brightness matrices. The test matrices are not proposed graph configurations.

