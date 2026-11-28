# Ordinary quantum return probabilities at a leaf remain hard at large girth

Here the Hamiltonian is the **unweighted adjacency matrix** of a finite graph specified by a classical neighbor program. One begins at a specified basis vertex and estimates the ordinary probability of returning there at one given time. There is no prepared wave packet, reference superposition, postselection, or weight in the query graph.

**Result.** For every fixed integer a≥1, bounded-gap circuit acceptance reduces, by a deterministic polynomial-time nonadaptive **Turing reduction**, to inverse-polynomial additive estimates of such return probabilities on simple connected bipartite graphs of maximum degree three, girth at least (log₂ D)^a, and a marked **leaf**. All queries for one reduction use the same graph and same leaf, at polynomially bounded times. This is a Turing hardness result, not a claim of single-time many-one completeness or of 3-regularity. A uniform deterministic algorithm for the indicated estimates would imply P=BQP for total languages. The estimation task itself is quantum polynomial time by ordinary sparse Hamiltonian simulation and sampling.

The reduction starts from the [cubic single-vertex return construction](./FactorConstantGapCubicVertexReturn.md). Use its simple connected bipartite 3-regular graph G, adjacency A, marked old vertex v and evolution time t. It supplies a constant-gap hardness in the original ordinary return probability. It is enough to learn the original diagonal amplitude to sufficiently small constant additive error and then square its modulus. We give a general graph transformation from any such G, including all the error scales.

## 1. Subdivision and unweighted dimer teeth

Replace each old edge by a path of length ℓ=4q+1, with L=ℓ−1≥4 interior sites numbered 1 through L from one endpoint. At sites 2 and L−1 attach identical pendant trees; each is joined by a single bond to its host site.

Each tooth has a full binary rooted tree with m₀=2^(r+1)−1 node labels. At each such label j put a dimer (a_j,b_j) with its matched edge; for each parent j and child k add the edge b_j–a_k. Attach the host to the root a_0. This is a tree. At one specified deepest leaf label j_* replace b_(j_*) by two identical pendant leaves both adjacent to a_(j_*). There are no edges between them. All bonds of the physical graph have weight one. Its maximum degree is three: old degrees are unchanged, the two hosts each gain one bond, an internal b_j has its matched edge and at most two children, and the doubled a_(j_*) has at most its parent and its two leaves. The two hosts are distinct already at L=4. The graph is simple, connected, bipartite, and the pendant trees introduce no cycles. Thus its girth is ℓ times the old girth.

Use as marked vertex one of the two leaves in the tooth at host site 2 of an edge incident to v (or its reflected host if v is the other endpoint). All other choices are fixed by the topology. The antisymmetric basis vector of each pair of doubled leaves is a zero eigenvector. Its orthogonal complement over all these pairs is equivalent to a weighted graph H on one symmetric leaf per pair, with only its last matched dimer edge having weight √2. This weight is **only an analysis of the invariant even sector**; the graph queried always uses the two real leaves and unit edges. Both the even-sector graph and full graph are bipartite, and ||H||≤3 by compression. At a doubled pair whose symmetric leaf is b, the ordinary return probability of one physical leaf is exactly
```
p_phys(τ) = [(1 + u_b(τ))/2]^2,     u_b(τ)=⟨b| exp(−iτH) |b⟩ .
```
Indeed the starting basis vector is the sum of its symmetric and antisymmetric vectors divided by √2, the antisymmetric one is fixed, and the two sectors are orthogonal. The even-sector amplitude is real by bipartiteness and is between −1 and 1, so its sign is recovered from `u_b=2 sqrt(p_phys)−1` without an ambiguity. Clipping a probability estimate to [0,1] before taking the root makes the amplitude error at most twice the square root of the probability error.

## 2. Exact zero-frequency identities on the interior

The even-sector tooth adjacency D_t has the bipartite block C=P+N from its a to its b sites: P is diagonal one except √2 at j_*, and N has a 1 from each parent column to each child row. Thus N is nilpotent by depth, and ||P^(-1)N||≤√2 with the same bound on its j-th power by multiplication. It follows that
```
||D_t^(-1)|| = ||C^(-1)|| ≤ Σ_(j=0)^r 2^(j/2) ≤ 4 sqrt(m₀).
```
The inverse column of D_t at a_0 has entries ±1 on the b sites except ±1/√2 at the symmetric leaf, and zero on the a sites. To see this, solve Cx=e_0 down the tree; the value at a child is minus its parent's value divided by its own diagonal. Its squared norm is exactly m₀−1/2, and the root diagonal of the inverse is zero.

Let J be the unweighted path adjacency on the L bare interior sites of one old edge. It is invertible since L is even. Direct recurrence gives
```
(J^(-1))_(1,L) = −1,  (J^(-1))_(1,1)=(J^(-1))_(L,L)=0,
||J^(-1)e_1||²=||J^(-1)e_L||²=L/2,
J^(-1)e_2=e_1,   J^(-1)e_(L−1)=e_L .
```
For example the solution to Jx=e_1 has x_(2j)=(-1)^(j−1) and odd positions zero; at L divisible by four this gives −1 at the far endpoint. Both inverse columns have disjoint parity supports. Solving at a general site by the same recurrence shows entries of J^(-1) are in {0,±1}, so its norm is at most L.

Write F_edge for the block on the path interiors plus its two teeth in the even sector. Its matrix has path block J, the two disjoint tooth blocks D, and off-diagonal attachment block B. Each attachment is between a host and the corresponding tooth root a_0, so B D^(-1) Bᵀ=0. Conversely Bᵀ J^(-1) B=0: the two host inverse columns are supported at the two different endpoints, not at the hosts. Block inversion therefore gives
```
F_edge^(-1) =
[ J^(-1)                −J^(-1) B D^(-1) ]
[ −D^(-1) Bᵀ J^(-1)      D^(-1)          ] .
```
Moreover J^(-1)B has norm 1 (select two independent root axes and send them to the two endpoint axes), whence ||F_edge^(-1)||≤L+12 sqrt(m₀). Choose m₀≥L². At endpoint e_1 its inverse column comprises J^(-1)e_1 and only the proximal tooth's negative root inverse column; e_L has the reflected pattern. Consequently their inverse overlap is zero and each squared column norm is exactly L/2+m₀−1/2. Also the inverse matrix entries between the two endpoints and on their diagonal are unchanged from J.

Now put F equal to the direct sum of these identical interior blocks, and E for the old-to-interior incidence. Every old vertex attaches to three distinct sites and no such site belongs to two different old vertices. Write
```
μ = 1 + 3(L/2 + m₀−1/2).
```
Then ||E||=√3, ||F^(-1)||≤13 sqrt(μ), and the three vertex-interface identities are
```
H = [ 0  E ; Eᵀ  F ],
E F^(-1) Eᵀ = −A,
I + E F^(-2) Eᵀ = μ I .
```
The last identity uses the zero overlap of the two endpoint inverse columns of each edge, so the large tooth mass is uniform without any new bond at an old vertex.

## 3. Low spectral band and the marked-leaf readout

Define for |λ|<1/||F^(-1)||
```
S(λ) = λ I − E(λ I−F)^(-1)Eᵀ .
```
Each edge block is reflection-symmetric with the same two attachments. Thus its endpoint diagonal and off-diagonal resolvent entries are common functions of λ; old degree three implies S(λ) is a linear combination of I and A. In particular on an eigenspace of A of eigenvalue a₀∈[−3,3] it is a scalar s_(a₀)(λ). We have S(0)=−A and S'(0)=μ I. For |λ|≤4/μ and large μ, `|λ| ||F^(-1)||≤1/2`. Using S'(λ)=I+E(λ I−F)^(-2)Eᵀ and |(1−x)^(-2)−1|≤16|x| in this range gives
```
||S'(λ)−μ I|| ≤ 10^6 sqrt(μ).
```
For example the direct bound is 3·16 |λ|·13³ μ^(3/2). Thus every s_(a₀) is strictly increasing on this window, changes sign between its ends for sufficiently large μ, and has a unique root λ_(a₀) there with
```
μ λ_(a₀) = a₀ + O(μ^(-1/2)),      s'_(a₀)(λ_(a₀))/μ = 1+O(μ^(-1/2)).
```

If x is a unit eigenvector of A at a₀, its lift to an H eigenvector at λ=λ_(a₀) is `(x,(λ I−F)^(-1) Eᵀ x)`. Its squared norm is s'_(a₀)(λ) by the formula for S'. These lifts produce N orthogonal independent eigenvectors after normalization, where N is the old graph order. Distinct λ are orthogonal since H is symmetric, and if roots coincide their lift inner products are still diagonal in the old eigenbasis because their Gram form is S'(λ), also a linear combination of I and A. By principal-matrix eigenvalue interlacing there can be at most N eigenvalues of H in the gap (−g,g) of F where g=1/(13 sqrt(μ)): if F has n_- negative eigenvalues, H has at least n_- eigenvalues ≤−g and at least dim(F)−n_- eigenvalues ≥g. Thus these are all low eigenvalues, and all other eigenvalues of H have magnitude at least g.

We start at the symmetric leaf b in the proximal tooth of the marked old edge v–w. A lifted x has leaf numerator
```
g_L(λ) x_v + g_R(λ) x_w ,
```
where g_L,g_R are the leaf-to-endpoint entries of (λ I−F_edge)^(-1). At λ=0 the first has value σ/√2 for a fixed sign σ and the second is zero, by Section 2. The first derivative of g_L at zero vanishes: b and the proximal endpoint have opposite bipartite parity, and F_edge^(-2) preserves parity. The derivative of g_R is bounded by one in absolute value, not of order μ: the inverse column of b has path part a scalar of magnitude 1/√2 at the proximal endpoint and tooth part in only that proximal tooth. The inverse column of the distal endpoint has its tooth part in the other tooth, so their inner product consists only of that single path term, of magnitude 1/√2. The resolvent expansion for either entry has second-order remainder bounded by `2 |λ|² ||F_edge^(-1)||³` on the window. Therefore
```
g_L(λ)=σ/√2+O(μ^(-1/2)),     g_R(λ)=O(μ^(-1/2)).
```

Let P_low be the exact spectral projection to |λ|≤4/μ on H. Sum over an orthonormal eigenbasis of A as above. The normalized lifted spectral weights at b multiplied by 2μ differ from the original weights at v by total O(μ^(-1/2)). Indeed, expand the square of `g_L x_v+g_R x_w`, use `μ/s'_(a₀)=1+O(μ^(-1/2))`, and sum: both coordinate square totals are one, and the sum of their absolute cross products is at most one by Cauchy–Schwarz. The phases in the sum at time μt differ from the original phases at t by at most O(|t|/sqrt(μ)). Thus
```
| 2 μ ⟨b| P_low exp(−i μt H)|b⟩ − ⟨v|exp(−it A)|v⟩ |
        ≤ O((1+|t|)/sqrt(μ)).
```
All constants in this estimate are absolute. For instance, the derivative bound gives |μλ_(a₀)−a₀|≤4·10^6/sqrt(μ), the two leaf-entry bounds each cost at most 10^5/sqrt(μ), and the summed spectral-weight error is below 10^7/sqrt(μ) once sqrt(μ)≥10^8. Taking m₀ a full binary tree size at least `10^22 [L²+(1+|t|)²/ε²]` for 0<ε≤1 gives error ≤ε, with ample constant room for the remaining estimates. This is polynomial in the original parameters.

## 4. Recover the filtered amplitude from ordinary probability queries

No spectral filter is required of the query tool. Define a continuous even function χ of period 16, equal to 1 for |x|≤4/μ, decreasing linearly to zero at |x|=8/μ, and zero on the rest of [−8,8]. Since the rest of the spectrum lies outside g≥8/μ for large μ, χ(H)=P_low. This trapezoid is μ/4 times the convolution of the indicators of [−6/μ,6/μ] and [−2/μ,2/μ] on one period. Its Fourier coefficients c_j can be evaluated uniformly by the products of the two sinc integrals. In particular
```
|c_j| ≤ C min(1/μ, μ/j²)  (j≠0),     |c_0|≤C/μ
```
for an absolute C. The l1 sum is O(1), and the omitted tail beyond |j|>K is O(μ/K), by summing these bounds. Thus the operator error of the truncated Fourier series on H is O(μ/K), uniformly.

Use queries at times `| μt−(π/8)j |` for all |j|≤K, with K=poly(μ,1/ε) chosen to make the truncation error after multiplication by 2μ at most ε. The ordinary physical probability at each query yields the real even amplitude by Section 1. The absolute value of time does not change it. Approximate the times and coefficients by rationals with polynomial bit lengths; ||H||≤3 gives the needed Lipschitz bound in time. The shared bounded sum of |c_j| and the square-root error bound show that probability precision poly(ε/μ) suffices (for instance a sufficiently small constant times ε²/μ²). If needed, approximate each coefficient to O(ε/(μK)). All queries are fixed without their answers. The result approximates the normalized filtered amplitude and hence the original desired amplitude to O(ε). The query graph never changes with j, and the input at each query is the single marked leaf.

## 5. Succinct graph and arbitrarily large fixed-power logarithmic girth

Use the original N vertex labels, then for each oriented old incidence reserve L/2 interior positions counted inward from that endpoint. Each orientation has one tooth at its position 2. Link the two middle sites by finding the reciprocal port at the other old endpoint using its three-neighbor list. Each tree node label is an ordinary binary-heap index with its a/b marker, plus the one extra twin leaf. Thus all indices have contiguous rank/unrank formulas with polynomial-time arithmetic and a constant number of calls to the old neighbor circuit. The unweighted expanded order is exactly
```
D = N [1 + 3L/2 + 3(2m₀+1)] .
```
For a desired fixed exponent a, choose ℓ=1 mod 4 and increase it if necessary until ℓ≥ceil(log₂ D)^a after selecting m₀. This requires only polynomial values: log₂ D=log₂ N+O(log ℓ+log(2+|t|)+log(1/ε)), whereas ℓ increases geometrically, still using ℓ=1 mod 4. A sufficiently large polynomial in these bit parameters dominates its own logarithm to the fixed power a. Consequently the same reduction has the stated girth, polynomial times and polynomial precision. The graph is not required to be regular; the many degree-one and degree-two sites are part of the construction. In contrast, at maximum degree two a ball of radius O(|t|+log(1/ε)) has only that many vertices, and all required marked matrix powers can be computed there by direct dynamic programming. Truncating the exponential series at this degree has uniform error ε since the adjacency norm is at most two (bound the absolute factorial tail). Thus there is a direct deterministic polynomial algorithm in the degree-two case with the same time promise.

The [Childs continuous-time universality construction](https://arxiv.org/abs/0806.1972) and [Cifuentes et al.'s sparse time-evolution hardness](https://arxiv.org/html/2410.13937v2) concern different graph/readout specifications. The narrower source row-circuit result for a single original vertex is the linked cubic-return note. The addition here is the simultaneous high girth, **unweighted** maximum degree three, and actual ordinary probability measured at one leaf, via multiple times on the **same** graph. Neither a constant-gap single query nor P=BQP is established.

Run `python3 verify_factor_high_girth_leaf_return.py` in normal mode. The default replay checks the rational path and dimer Schur identities (including the far-end derivative), the graph and twin-sector moments, and finite Fourier diagnostics. An optional `--spectral` diagnostic additionally requires NumPy and SciPy. The asymptotic transfer and complexity bounds are the analytic proof above.
