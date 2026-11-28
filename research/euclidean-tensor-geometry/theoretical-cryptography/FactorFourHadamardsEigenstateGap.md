# Four Hadamards suffice for exact eigenstate-gap hardness

Let M be the acceptance operator of an explicit reversible-classical-plus-H circuit on its designated quantum input register with the other qubits initially zero. The eigenstate-gap test asks only whether **every eigenvalue** of M is in [0,1/4] ∪ [3/4,1]. This differs from asking the same question for the expectation on every input state.

* With zero H the eigenstate test is trivial. For a budget of at most one or two H it is **coNP-complete**.
* With a budget of at least four H it is **PSPACE-complete**. The case of at most three H is left open.
* The exact all-state test, in contrast, is coNP-complete at four H and PSPACE-complete starting at five H by the [separate all-state threshold theorem](./FactorFiveHadamardsSharpGlobalGap.md).

We use the [general PSPACE upper bound and addressed classical clock](./FactorGlobalAcceptanceGap.md). The new lower bound uses simultaneous inertia comparisons at both endpoints, rather than an operator-norm test. Neither task is the ordinary bounded-error decision of a circuit or a resolution of P versus BQP.

## 1. Two H: a path and cycle decomposition

An explicit circuit with two H can be written R₂ H₂ R₁ H₁ R₀, where the R_i are classical permutations and each H_i is block diagonal with Hadamard blocks on pairs of computational coordinates. Move the designated input and final accepting basis subsets past R₀ and R₂, respectively. In the common space just after H₁ and before R₁, the input and accepting subspaces are the transforms of those subsets by H₁ and R₁⁻¹H₂, respectively. Write each transformed subspace in a separate orthonormal basis, tiled by its own matching of computational coordinates. Each tile has rank zero, one or two:
 
* Rank zero supplies no basis vector.
* Rank one supplies a vector on the two coordinates with entries ±1/√2.
* Rank two supplies the two individual coordinate vectors, since the tile spans the full pair.

The squared singular values of the cross-overlap matrix of these bases are exactly the nonzero acceptance eigenvalues, with extra zero values immaterial. Multiply the overlap by two and consider its bipartite symmetric dilation, using the orthonormal vectors as vertices. Every computational coordinate contributes to at most one vector on each side. A singleton coordinate vector is incident to at most one edge, of weight magnitude 2 (paired with an identical coordinate vector) or √2. Every other nonzero edge between two rank-one vectors has magnitude 1, unless their two matching tiles are identical, in which case the only possible edge has magnitude 2 and is isolated. The rank-one vectors have degree at most two. Therefore components are isolated vertices, paths, or cycles. Long components have only magnitude-one edges, except possibly at the two endpoints of a path. The eigenstate-gap test fails exactly if some component has a positive adjacency eigenvalue in the open interval (1,√3).

A component of at least 21 vertices always fails. In a path remove its at most two endpoint coordinate vectors that might have a √2 edge. In a cycle remove one vertex and retain the remaining path. This leaves a unit-magnitude path on n≥19 vertices; its signs can be switched to plus by a diagonal orthogonal matrix. Its eigenvalues are 2cos(jπ/(n+1)), 1≤j≤n. The desired interval corresponds to j/(n+1)∈(1/6,1/3), which has at least three integer indices for n≥19. Principal interlacing loses at most one interval eigenvalue per removed vertex: between any two consecutive retained eigenvalues in the interval, the larger matrix has an eigenvalue in the same interval, counting multiplicity. Therefore at least one survives in the original long component.

For the complement of the gap test, guess a component vertex, and explore at most 21 vertices of its component. A vertex and its neighbors are computable in polynomial time: from its one or two support coordinates, query their opposite matching tiles and selection flags, using R₁, R₁⁻¹ and the classical descriptions of the designated subsets. If the component reaches size 21, certify failure. Otherwise, compare the component spectrum with 1 and √3 exactly, for example by inertia in the fixed-degree field Q(√2,√3) at the two endpoints. The component size is an absolute constant. This gives coNP membership. Fewer H may be padded with unused unmeasured H ancillas, which do not change M. With one H, use a single independent fair output bit and a Boolean formula F on the computational input; accept iff F(x) holds and the fair bit is zero. Then M is diagonal with entries 1/2 where F is satisfied and zero otherwise, proving coNP-hardness. With zero H the spectrum is always contained in {0,1}.

## 2. Four H: design of the accepting matrix

We will realize a rectangular zero-one matrix B as the accepting amplitude matrix B/4, so M=BᵀB/16. To prove failure it suffices and is necessary to find an eigenvalue of BᵀB in **(4,12)**.

Take one classical permutation clock as in the [addressed reversible history construction](./FactorGlobalAcceptanceGap.md#pspace-hardness-of-both-exact-quantum-variants-with-at-most-11-h-gates), of length T=2^a−1≥3. Its configuration transitions are permutations U_t on the work-label register, locally computable in both directions; the initial word z₀ and final accepting predicate are explicit. Define one bipartite cell for each (time,work-word); its column labels and row labels are separate. An ordinary cell contains four columns and four rows, one port and three spare labels on each side. All sixteen local edges are present except the edge joining the two ports. Add a forward clock edge from the column port at (t,z) to the row port at (t+1,U_(t+1)(z)). These edges are not multiplied by any phase.

Make the known initial cell (0,z₀) *left critical*: replace its local matrix by a single column port attached to three separate unit row leaves; there is no ordinary row port (or it is isolated). On every accepting final cell make the transposed replacement, a *right critical* cell. A right critical cell retains the row port and three column leaves but no column port. Thus accepting computation is equivalent to the presence of a spine containing two critical ends. All other spines have at most one. Because all transition maps are permutations, there are no edges between distinct spines. Padding labels, when used, are isolated.

Each edge can be colored by one of four matchings, with an explicit local rule. In an ordinary cell number port and spares 0,1,2,3 and use color (row+column) modulo four. The only omitted edge is the zero-zero one, leaving color 0 free at either port. All clock edges use color 0, and critical leaf edges use colors 1,2,3. Each color thus specifies an involution of the disjoint union of row and column labels, exchanging the corresponding partners and fixing unmatched labels. Computing this move requires only a local clock permutation or its inverse, a critical predicate and a constant-size cell rule. The move can be implemented by reversible classical compute, swap and uncompute, with clean scratch registers.

Use two H gates to prepare a uniform four-color register, apply the color-selected involution to a label whose side bit is initialized to column, and use two H to recombine color. Accept only when color is all zero and the label side is row. On this branch each colored edge contributes amplitude 1/4; unmatched fixed labels never reach the row side. Ancillas for the involution and predicates introduce no additional H. This realizes exactly B/4 using four H gates. In particular all row and column degrees are at most four.

## 3. Inertia at the lower endpoint

Analyze one spine. Write x_t for its port-column variable whenever present, and y_t for the three spare-column variables of an ordinary cell or the three leaf-column variables of a right critical cell. In an ordinary cell the output port receives x_(t−1)+sum_i (y_t)_i, where x_(−1)=0. Each of the three spare rows receives x_t+sum_i (y_t)_i. A left critical cell outputs x₀ at three rows. A right critical cell outputs x_(T−1)+sum_i (y_T)_i at its sole active row. View BᵀB−4I as the quadratic form ||B(x,y)||²−4||(x,y)||².

For an ordinary cell its y-block at this threshold is 4J₃−4I₃. It has one positive eigenvalue eight and two negative eigenvalues −4. Eliminate this block. In terms of x_(t−1) and x_t the resulting local contribution is

    (5/8) x_(t−1)² − (18/8) x_(t−1)x_t − (35/8) x_t².

Indeed along the unit all-ones direction the y-block is eight, and its cross term coefficient vector before elimination equals √3(x_(t−1)+3x_t); expansion gives the displayed result. The left critical cell contributes −x₀², as no y variables are present there. A right critical cell's y-block is J₃−4I₃, negative definite with eigenvalue −1 along the unit all-ones direction. Eliminating it contributes +4 x_(T−1)², with no remaining port column in that cell.

Let m be the number of ordinary cells on this spine. The eliminated blocks contribute exactly m positive eigenvalues. The remaining port Schur complement S has off-diagonal −9/8 and constant internal diagonal −30/8. At a critical endpoint its diagonal is −3/8; an ordinary first endpoint has the internal diagonal and an ordinary last endpoint has diagonal −35/8. These descriptions apply since T≥3, so both ends cannot affect the same port column.

Multiply by minus and switch alternating port signs so the off-diagonal of −S is −9/8. Put u=9/8 and r=1/3; then the ordinary internal diagonal is u(r+r⁻¹)=30/8 and a critical diagonal is ur=3/8. With at most one critical endpoint the resulting form is positive definite. For one critical at the left, with k port coordinates, a lower comparison is

    sum_(j=0)^(k−2) (u/r)(x_(j+1)−r x_j)² + ur x_(k−1)².

The right-first case is its reversal, and no critical endpoint only adds nonnegative diagonal. With two critical endpoints the last term becomes u(r−r⁻¹)x_(k−1)²; the vector x_j=r^j makes it strictly negative. Thus BᵀB has exactly m eigenvalues **strictly above 4** with at most one critical end, and more than m with both ends critical.

## 4. Inertia at the upper endpoint

At threshold 12 the ordinary y-block is 4J₃−12I₃; eliminate its two negative orthogonal directions, leaving one all-ones variable per ordinary cell with diagonal zero. Right critical leaf columns have block J₃−12I₃, negative definite; eliminating it changes the contribution on the preceding x-coordinate to (4/3)x_(T−1)². Left critical cells have no spare variables.

The remaining matrix is of the form

    [ K   Cᵀ ]
    [ C    0 ],

where C has row √3(x_(t−1)+3x_t) for each ordinary t. In increasing time its rows have distinct pivots at x_t, so C has full row rank m even if the left endpoint is critical and no row occurs there. K is diagonal and strictly negative: from its baseline diagonal −12, a port receives 3 from the local triple of rows and at most 4/3 from its outgoing port, so every diagonal is at most −12+3+4/3<0. Eliminate K; the remaining −C K⁻¹ Cᵀ is positive definite. Thus there are exactly m eigenvalues **strictly above 12** and none equal to 12, for every endpoint choice.

Subtracting these inertia counts, positivity in the open interval (4,12) occurs exactly if both ends are critical. At least one ordinary cell always gives high eigenvalues; low eigenvalues may coexist, which is precisely why an analogous claim about *all input states* would not hold. Applying the two counts to every disjoint clock spine, the eigenstate test fails exactly when the PSPACE decider accepts. The reduction is uniformly polynomial in the PSPACE instance length and uses exactly four H. Complement closure and the known upper bound give PSPACE-completeness for every fixed budget h≥4.

Normal replay:

    python3 theoretical-cryptography/verify_factor_four_h_eigenstate_gap.py

The verifier checks the exact two-threshold inertias and the explicit four-color amplitudes on small clocks. It also compares the two-H overlap decomposition to direct integer Hadamard amplitudes, and checks the long path/cycle property in small exact cases. Its finite tests do not replace the general interlacing or clock arguments.
