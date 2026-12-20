# A triangle hull with 36 wing sites: the tree determinant and an exact rank-38 contact test

Zhang, Yongxian.

Let G be an SRG(99,14,1,2), A its adjacency, and T=(p,q,r) any triangle. Its three 12-point exclusive neighbor sets are the wings. On these 36 sites, C denotes the **adjacency matrix** (or its graph). Each vertex has exactly one neighbor on each wing: its mate on its own wing and one across each of the other two. These statements follow by counting common neighbors with the three vertices of T; the edges between two wings and those within a wing are perfect matchings. Set L=3I−C. There are 60 vertices outside the 39-site hull. Each sees exactly two vertices in each wing.

Write H=27I−9A+J, Hplus=44I+11A−2J, and M=3I−A+4J over F7. H and Hplus are positive multiples of the two real projectors; H=9M modulo 7. When applying the binary test below we assume rank(M)=38 and use its known square nonsingular quotient. A positive local assignment is *not* necessarily a 99-vertex graph.

## One fixed principal minor

**Theorem.** The rank of the 39-site principal M over F7 is 1+rank(L). If C is connected, delete an arbitrary one of the 12 vertices in each wing; the resulting 36-site principal minor of H has determinant **4·9^34·τ(C)**, where τ counts spanning trees.

The subspace V of wing-supported vectors of sum zero on each of the three wings has dimension 33 and is orthogonal to the six center/wing constant vectors over both R and F7. Its Gram form is nonsingular in F7 (12 is a unit), and the restriction of the operator M to V is L. L on the three wing constants is 3I−J, of rank 2 over F7. The 39-site constant block has rank 3: it contains the invertible three-center principal minor of M (diagonal 0, off-diagonal 3, determinant 54); its radical contains the three independent columns of (4I+A) at the centers. Each such column is completely supported in the hull and annihilated by H. This proves the first assertion.

Over the reals, when C is connected, the product of the nonzero eigenvalues of L is 36τ by the matrix-tree theorem. Removing the nonzero constant eigenvalues 3,3 leaves det(L|V)=4τ. H on V is 9L. On the six-dimensional constant part its three nonzero eigenvalues are 48,63,63: on the totally symmetric center/wing constants the block is [[12,−72],[−6,36]], and on an individual center/wing contrast it is [[36,−108],[−9,27]]. The kernel columns Y=(4I+A)e_p,e_q,e_r have Gram 21I+9J, determinant 21²·48, and on the three deleted rows they restrict to a permutation of I₃. For a PSD matrix of corank three, the principal minor deleting a row triple equals the product of its nonzero eigenvalues times det(Y_deleted)^2/det(YᵀY); this follows by orthonormalizing the kernel and taking complementary minors of an orthogonal matrix. Substitution gives 4·9^34·τ.

In particular rank 36 holds exactly when C is connected and 7 does not divide τ. In that case the rank-36 square class is χ₇(τ). The binary residual plane at full rank 38 therefore has determinant in the class τ and splits exactly when τ is a nonsquare in F7. No use of this particular binary plane is justified for an exceptional lower-rank hull.

## One new vertex, and two

A candidate exterior word w has six 1s, two in each wing, and none at the triangle. Put u=w−1/6 on the 36 wing sites. The centered part lies in V. A necessary real condition, using the inverse on V (or pseudoinverse together with image conditions at singularities), is
```
uᵀ L⁺ u ≤ 37/12,        uᵀ (7I−L)⁻¹ u ≤ 19/5.
```
Indeed the old-new columns of H and Hplus are 1−9w and −2+11w. On V the two old blocks are 9L and 11(7I−L). Their constant-column quadratic costs are respectively 1/4 and 1/5: the constant terms have preimages taking values 1/12 and −1/30 on the three centers and zero elsewhere. Subtract from the new diagonal 28 and 42. These optional real filters are not used to remove words in the finite-field search below.

For generic rank 36 the analogous F7 constant cost is 1: the old-to-new column 4−w has a constant preimage 3 on the centers and zero in the wings. A new true vertex must have a vector b in the residual plane with b·b=−1−uᵀL⁻¹u. For different new vertices with words w,v and adjacency e∈{0,1}, their residual product must be 3−e−uᵀL⁻¹(v−1/6). The implementation uses the exactly equivalent Schur formula at an invertible principal block B of size 36, with old column h=4−w: its residual diagonal is −h[B]ᵀM[B,B]⁻¹h[B], and off-diagonal it is 4−e−h[B]ᵀM[B,B]⁻¹k[B]. Represent all possible b in F7² with the form diag(1,det M[B,B]); this enumerates both choices at isotropic zero norm, including the zero vector. At a complete selection of all 60 exterior words one also has Σ b=0 and Σ_{words touching an individual old wing site} b=0: factor the full M=XQXᵀ, use M1=0 and M²=0 and choose residual coordinates orthogonal to the old span. The same identities give Σ b bᵀ=0.

## A test hull with actual data

Label the three wings X,Y,R by 0,...,11. X mates are i↔i xor 1 and the X–Y, X–R matchings are the identity. The other matchings, in ascending input order, are:
```
Y mates: 3 2 1 0 5 4 9 8 7 6 11 10
R mates: 4 11 8 10 0 9 7 6 2 5 3 1
Y→R:    11 4 2 9 7 0 10 1 6 5 3 8
```
Here τ=1,164,877,211,070 ≡ 6 (mod 7) and the bare hull has rank 36. This hull came from a genuinely feasible 57-site three-mark *local* diagram. The latter has rank 51 and is not a candidate whole graph.

For clarity about the narrowing search, a true cost-21 marking at pq has its two signed dark triples forming a six-cycle, three edges missing from K₃,₃. On X and Y each dark sees two parents opposite its sign, and each of the 24 active wing sites sees exactly one dark on that marking. On the selected face {018,024,121}, any double marking at the same edge has disjoint, uncrossed cycles, and its two signed wing colorings differ on exactly three out of six mate axes. Consequently a dark on one of these cycles has zero neighbors on the other; its four X/Y parents have two of each sign in that *other* coloring. On the passive wing R, the signed neighbor count into each cycle equals minus one half the sum of the two active wing signs at the R-site's two active mates. Each passive vertex sees at most two darks of either sign: if it saw all three, any opposite dark neighbor would give two common neighbors on an edge, and without one the signed difference would be 3 instead of 0 or ±1.

To compute possible paired wing signs, the two active wings form alternating cycles of lengths 4a. Each cycle has one independent sign up to simultaneous negation. The two signs of a double must flip on entire components with total weight a equal to 3. Here these weights are (2,1,2,1) on XY, (5,1) on XR, and (6) on YR. Therefore only XY admits a double and there are precisely eight unordered wing color pairs to test, not eight known graphs.

Each dark contact word is generated from all triples of unpaired 2-subsets of wing sites, pruning only obvious old pair/degree impossibilities. There are 114,690 such words before assigning a marking. An individual selected positive or negative dark covers two X and two Y sites of its sign block. Give every selected word every possible residual vector of its prescribed norm. For two selected words calculate their required adjacency as the Schur kernel minus the residual product modulo 7. If the points are on different cycles, this must be zero; same-sign darks of one cycle are nonadjacent and already have an internal common neighbor. Opposite signs of one cycle must have adjacency 0 or 1 (with exactly two of three at completion). All selected pairs must satisfy the remaining old common-neighbor budget. Distinct selected dark points cannot have the same X parent pair; each nonmate pair in X has p as one common neighbor and a unique other. Search these true necessary conditions by exact cover on the four twelve-site sign blocks. An optional work limit returns UNKNOWN; only an exhaustive return with no solution is accepted. The first residual vector can be taken in a single orthogonal-group orbit per nonzero norm; both zero and nonzero isotropic possibilities are retained at norm zero.

Remaining/reported cases are listed separately: the 39-shell lemma is universal, but a search exclusion for a specific bare shell is not an exclusion of all other triangle hulls or all rank 38.

## Completed fixture exclusion

In any rank-38 Conway graph with selected native short-shell support contained in {018,024,121}, a triangle with the displayed 39-site bare hull has **at most three (unoriented) charge-one cost-21 edge directions**. At XR and YR a double is structurally impossible; at XY the entire eight allowable sign pairs fail. Thus this hull cannot witness the required four-direction triangle on this support. No assumption on the originally plotted 57-point wedge is used in the exclusion. The bare hull without a double is not excluded; neither are the other hulls, the whole selected support, or rank 38. More generally the test rules out these two orthogonal uncrossed signed six-cycles on this hull under rank 38, whenever the local physical conditions stated above hold.

The authentic positive fixture is the 57-site local triple, not the subsequent rank-38 test. The verifier checks its signed equations and pair budgets independently; only its displayed top-left 39 by 39 block is used by the search.

The exterior word generator was rerun independently from that fixture, using only exact integer arithmetic: 147,382 raw words with remaining old-pair capacity; 114,690 after testing each old/new joint-neighbor budget. The residual norm histogram (0 through 6) is 16,550 / 16,256 / 16,362 / 16,394 / 16,430 / 16,313 / 16,385. The Python exporter makes no spectral floating-point rejection. Each of the eight searches returned NO_EXTENSION, not UNKNOWN. The text expected.log gives the four signed contact counts and node counts at each depth for every one. Search stops within depth six in every case. In the C++ log the first depth is zero contacts, and each next depth adds one fully lifted contact.

The residual masks are 49-bit sets. At the first assigned residual vector, the search keeps one representative of its nonzero-norm isometry orbit; at prescribed norm zero it keeps the zero vector and a nonzero isotropic representative. This is valid before assigning any other residual vector by the extension theorem for finite-field quadratic spaces. Alternatively omit the first-vector normalization for a slower symmetry-free test. Physical truncation never produces NO_EXTENSION.

Extract the [self-contained replay archive](rank38-triangle-wing-shell-replay.tar.gz) into a fresh writable directory (SHA-256 `ee4de97cb2bc687398177c8da1eadf6321d46be7a4c2e8c13bd0937d4e86c43a`). Use Linux, C++17, Python 3.10+ and NumPy; no graph package, SAT solver, online inputs or floating-point tests required:
```sh
./replay.sh
```
The generated NPZ workspace is about 65 MiB. The exporter enumerates all four groups of signed contacts separately, so equal raw exterior words may appear as alternatives; the solver forbids simultaneous reuse. Replay produces the full output in actual.log and checks it against expected.log.

References for the global premises: [rank-38 determinant and finite-field setup](https://github.com/mxym/math/blob/ed60c3461ade70ed9b01d64ac15e692d9207014a/research/conway-99/progress/2026-12-20-rank38-fano-stars/README.md#setup); [uncrossed double and the previously checked t range](https://github.com/mxym/math/commit/54644cd5e9166b0f4e8687d9a639902b0b4bc066). The numeric t bound itself is not used by the eight searches.
