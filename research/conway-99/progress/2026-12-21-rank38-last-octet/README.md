# Rank 38: the last eight-direction edge orbit is impossible

Zhang, Yongxian

**Theorem.** A physical rooted edge of a rank-38 Conway-99 candidate supports at most **seven** cost-21 reflection directions, with no shell-absence or automorphism hypothesis. Hence the graph-wide number of true oriented cost-21 markings is at most **8,060** also at rank 38 (already known at ranks 40 and 42). This is not a proof of graph nonexistence.

The [preceding octet compression](../2026-12-21-rank38-octet-two-024/README.md) certifies that the only possible eight-direction class up to projective axis symmetries is c=(0,3,5,6,12,15,17,18), and necessarily θ=6. That proof eliminated the 1,920- and 480-member orbits separately. We now reject the last 360-member orbit. The obstruction for this specific pattern is **rank-free over the reals**; the reduction to this as the last possibility used rank 38 modulo seven.

## The exactly determined projector Gram

Write p,q,t for a triangle, X,Y the twelve private neighbors of p,q, with transfer X_x~Y_x and mate edges x~x xor 1, and Z the twelve private neighbors of t. The remaining 60 sites are dark. Each of the eight directions has its own alternating signed dark six-cycle C_u, disjoint from the others; its differences have values s_u(x)=±1 on X, −s_u(x) on Y, ±2 on C_u and zero elsewhere. Here s_u(x)=(-1)^((c_u>>(x//2)) xor x) with exponent read modulo two. Each wing site has exactly one dark parent on each C_u: its sign is −s_u(x) at X and +s_u(x) at Y. The established four-crossing theorem gives exactly four crossing edges between each two cycles; their relative signs are prescribed by sign(s_u·s_v), with **two** of these for each compatible sign quadrant. Equality for the two halves follows either by its signed table or by summing the wing eigen-equations from each sign half. No unresolved placement of these two individual edges is specified.

Use 43 disjoint blocks: the 27 individual sites p,q,t,X_0,…,X_11,Y_0,…,Y_11, then the sixteen three-site sign classes H_i with i=2u for positive and 2u+1 for negative on C_u. Let P be their station-by-block indicator matrix. Let N=Pᵀ1 and E=PᵀA P, where A is the actual graph adjacency. Every entry of E is determined. The first 27 block edges are the root triangle, their private wing edges, internal mates and transfers as stated. The wing/half count is either 0 or 1 according to the unique parent sign; the three roots see no dark sites. Diagonal half counts are zero, opposite halves of a single cycle have six edges, other half pairs have two edges if sign-compatible, zero otherwise. All are edge incidences between blocks, not an assumed point-by-point alignment.

The adjacency eigenprojector onto its real −4 eigenspace is Π=(27I−9A+J)/63. This eigenspace has dimension **44**, not 42. For scaled vectors √63 Π1_B the Gram is G=27 diag(N)−9E+NNᵀ. Retain the 41 blocks dropping zero-based indices 2 and 25. The checker constructs their principal matrix I and an integer R satisfying R I=449820·Id exactly, so these 41 Gram vectors are independent under any putative realization. For every site x the single mandatory projection inequality is

gᵀ R g ≤ 28·449820,

where g_B=27[x∈B]−9d_B(x)+|B| on the 41 retained blocks and d_B(x) is the number of its neighbors in B. Indeed 28 is the squared norm of √63 Πe_x, while gᵀI⁻¹g is the squared norm of its projection to the block span. No cross-station rank-one condition, residual dimensional assumption, or floating-point inversion is used.

## Complete relaxed labeled station list

We count the 72 stations outside the first 27 singletons: 48 marked dark stations, 12 unmarked dark stations and 12 Z stations. A dark station sees nonmate pairs a⊂X, b⊂Y; a Z station sees singletons in X and Y. No x in a has x xor 1 in b (that pair already has both common neighbors in the wings). A target’s inner products against singleton blocks are thus 1−9·adjacency, with t adjacent just for a Z target. Write d_i for its actual contacts in the sixteen halves. For any cycle u not containing the target, the eigen-equation gives d_{2u}−d_{2u+1}=(Σ_{y∈b}s_u(y)−Σ_{x∈a}s_u(x))/2.

* At a marked station of C_j with sign σ, all four physical wing signs are −σ. Its own cycle contributes exactly two contacts of opposite sign. The other cycles have at most six of its eight dark contacts altogether. By the four-crossing sign theorem the displayed difference now determines the actual two nonnegative counts for each u≠j: one sign is zero. Keep every feasible footprint; no internal cyclic coordinates, parent bijections, or three-station bundles are guessed.
* For each dark outsider or Z target enumerate **every integer** pair of counts between 0 and 3 per half with the prescribed difference. Their combined total is at most 8 for a dark outsider, 10 for Z; any leftover contacts may go to unmarked dark vertices. No actual exterior graph or simultaneous compatibility is imposed. Duplicate count vectors arising from different labeled a,b are included in the scan.

The full labeled volumes before/after the exact single-station projection are:

| station | before | after |
|---|---:|---:|
| marked dark | 1,440 | 672 |
| unmarked dark | 105,188 | 13,532 |
| Z | 37,004 | 10,080 |

## Required signed sum of ordinary two-walk counts

Only three kinds of scalar rows are needed. For an actual occurrence of one of the 72 targets, its column values are d_i (F_i), d_i d_j (H_ij, i≤j), and [target adjacent to wing station w]·d_i (L_wi). Define v(w,i)∈{0,1} to be whether w sees the half H_i. The required global sums over these 72 are:

* F_i=30: the three sites have total degree 42, of which twelve incidences go to X,Y.
* H_ij=36[i=j]+18−E_ij−Σ_{w∈X∪Y}v(w,i)v(w,j), with E_ij the half/half entry. This is exactly 1_{H_i}ᵀ A² 1_{H_j}, minus the singleton contributions, using A²=12I−A+2J.
* L_wi=4+v(w,i). The full two-walk sum from w to H_i is 6−v(w,i). Its wing mate and transfer each see the complementary sign, and root contributions vanish, so subtract 2(1−v(w,i)).

Twelve orbit-weight seeds in the script specify an integer linear combination of these rows, expanded using actual word permutations, sign flips, and wing interchange (or simply regarded as a convenient table of numerical weights). The full RHS weight is **704**. The checker then examines every surviving labeled target profile, not just representatives; its weighted column is always nonpositive and its exact maximum is **0**. Summing the actual 72 target columns would give 704≤0, impossible.

For the population consequence: we now have m≤7 at θ=6, already m≤6 at θ=4 and m≤4 at θ≤3, with θ=5 impossible. Thus m≤4+θ/2. Summing over 693 physical edges, N121=2Σm≤5544+3·839=8061 since Σθ=3P and P≤839. The count N121 is even, so ≤8060. Run `python3 verify.py` with NumPy. Standard-library fractions plus NumPy integer products are used. All products fit the explicit int64 bound.

