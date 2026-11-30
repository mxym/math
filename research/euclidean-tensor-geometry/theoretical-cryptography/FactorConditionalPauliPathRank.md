# A deterministic one-readout simulator at low nonlinear path rank

The restriction below is on a recognizable algebraic structure, **not** the total number of Hadamards, Pauli terms, non-Clifford gates, or gate depth. For this structure the physical expectation reduces to a bounded sum of ordinary cubic Boolean biases. This removes the incorrect implication from approximating an arbitrary unscaled path bias to approximating a general quantum computation. The coefficient here is calculated, and can be used only within the model.

Background includes real affine-quadratic stabilizer forms [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125), the cubic polynomial representation of suitable circuits [Montanaro](https://arxiv.org/abs/1607.08473), and computational results for a different shallow-magic model [Classical Simulability of Quantum Circuits with Shallow Magic Depth](https://doi.org/10.1103/PRXQuantum.6.010337). The pseudorandomness step is exactly [Viola, Theorem 2](https://www.cs.columbia.edu/~viola/papers/d.pdf), not a new generator.

## 1. Model and common polynomial form

There are n **data** bits and m **workspace** qubits. Start the data in a normalized real affine-quadratic packet: uniform magnitude on a nonempty affine space A with a quadratic sign. Start the workspace at zero. In the main region:

* Data operations are explicit affine permutations, Hadamards, and real diagonal signs whose Boolean phase has degree at most four.
* Workspace operations are arbitrary **fixed real Clifford** gates, with arbitrary entanglement and depth, and fixed real signed Paulis conditioned on explicit Boolean predicates of degree at most two of the **current computational data labels**.
* There is no workspace-conditioned operation on the data in this region. The readout is a single real Hermitian signed Pauli, including a final arbitrary real Clifford conjugation of one output Z. No postselection is involved.

The conditional operations are coherent controlled unitaries, not measured control. An explicit predicate can be implemented by reversible Boolean computation into clean temporary bits and uncomputation. The theorem uses the stated structured input, not a promised ability to recognize this decomposition in any circuit.

Let x be the initial data label and u collect the h data Hadamard output labels in chronological order. Fixed affine gates update a tuple of affine label forms F(x,u). A data H adds its usual old-label times new-label sign to a quadratic Q_H. For each conditional workspace Pauli, conjugate its fixed Pauli through the previous workspace Clifford skeleton to the input frame. A bare signed Pauli is (-1)^s X^a Z^b. Its conditional a,b bits are a,b times a substituted predicate g(x,u) of degree at most two. Composition adds the commutation sign g times b dotted with the current X label polynomial. Thus the final workspace basis label P(x,u) has degree at most two, and the remaining common sign R(x,u), including the initial and explicit data phases but **excluding Q_H**, has degree at most four. The common final workspace Clifford C is independent of x,u. Exact path expansion is consequently

    |Ψ〉 = 2^(-(dim A+h)/2) sum_(x in A, u)
             (-1)^(Q_H(x,u)+R(x,u)) |F(x,u)〉 ⊗ C |P(x,u)〉.       (1)

These are single formal polynomials on all labels, not separately fitted per history. Expanding them to ANF costs polynomially many coefficients.

## 2. Compute the exact path quotient

Define K to be the binary translation period space in u of **all** coordinates of P and of R, with x unchanged. It is a linear subspace, since common periods are closed under XOR. Let k=h−dim K, and let L be any full-row-rank map with kernel K. Then P,R depend on u only through r=L u. One can find K in polynomial bit time for the fixed degrees in this note, without enumerating 2^h shifts.

Start with the whole candidate direction space and coordinates aligned to it. At a step let d be the largest total degree of any monomial that contains a current candidate coordinate, across all polynomials. The degree-(d−1) coefficients of the derivative in a candidate direction are linear in that direction, obtained by deleting one shifted variable from each degree-d monomial. Set all these linear forms to zero. Every true period remains in their kernel, so restrict the candidate direction space to the kernel. Choose a basis and change path coordinates only, aligning the remaining candidate coordinates to that new subspace. No degree-d monomial involving one of those new free coordinates can remain: differentiation along its coordinate vector would otherwise exhibit a degree-(d−1) term, whereas affine substitution of the already lower-degree difference cannot raise its degree. Terms of higher degree in untouched coordinates remain independent of the free directions. Continue down in d. When no monomial contains a free direction, every vector of the remaining space is a period. Thus the output is exactly K. Linear algebra on the accumulated basis changes yields L and the lower-variable polynomials P(x,r), R(x,r). We do not claim minimality modulo just a particular input support, only the maximal global period space of these displayed polynomials.

This allows h to be arbitrarily large with k small. In particular k<=h, so an earlier simpler count of O(log input size) data mixers is a sufficient special case. Workspace Hadamards do not enter either count.

## 3. Eliminate arbitrary remaining Clifford paths without a mass penalty

Take the **pure data Clifford skeleton** (affine gates and H, omitting the nonlinear phases), and after the jth data H coherently XOR its current output bit into each of k clean recorder lines indicated by column j of L. This new real Clifford C_D has recorder output r=L u on each formal path. Let T_r=〈r|C_D|0^k〉 acting on the data. It is a contraction and need not be a unitary. Group (1) by r. For that group, apply the R(x,r) sign and attach P(x,r) at the **input labels**, and then apply T_r to the data and C to the workspace. Sum over groups without further normalization; this is amplitude grouping, not physical postselection.

For a data Pauli O_D, a cross-group matrix element needs

    T_s† O_D T_r = 〈0^k| C_D† (O_D ⊗ |s〉〈r|) C_D |0^k〉.

Expand |s〉〈r| as X^(s+r) times the product of k computational-basis projectors onto the bits of r. This is a signed sum of at most 2^k bare Paulis with coefficient magnitude 2^(-k). Clifford conjugation gives the same coefficient bound. The zero recorder input discards terms with nonzero recorder X label and evaluates the others as ±1. Thus every such input data operator is a sum of bare data Paulis with total coefficient magnitude at most one; we do not assume the raw sum of arbitrary Hadamard signs has this bound.

For a surviving data label X^a Z^b and a workspace label X^v Z^w (after conjugating C), the left data input must be x+a. If a is not in the direction of A the term is zero. The remaining workspace equality is

    P(x+a,s) + P(x,r) = v .

It is affine in x: it is the derivative of the **same** degree-two polynomial vector in the joint direction (a,s+r), with recorder value fixed at r. Combine these affine equations with A. On their nonempty solution affine space B the phase is

    R(x+a,s) + R(x,r) + b·x + w·P(x,r) + fixed sign,

of degree at most three, again by the same-polynomial derivative. Therefore, after choosing free coordinates on B, the term is a sign times

    2^(-k) * 2^(dim B−dim A) * E_(uniform free coordinates) (-1)^cubic.

At most 2^(3k) terms occur, and the total absolute mass of their physical coefficients is at most 2^(2k). This bound is independent of the **number h** of true data mixers. With k=0 the mass is at most 1 and there is just one affine-cubic expectation. No large support array, collection of all Pauli coefficients of the actual unitary, or leaf enumeration in h is required.

## 4. Uniform deterministic bit complexity and scope

Suppose k=O(log input length). To approximate the real physical bias within a rational absolute error ε>0, approximate the cubic signs to error at most ε/2^(2k) and sum with the exact rational weights. Degree two can be evaluated exactly by Gaussian elimination. For cubic degree, use three independent copies of a small-bias generator and enumerate their seeds; this is a deterministic average, not a Monte Carlo sample.

For clarity one elementary small-bias implementation is to enumerate a,b in F_(2^r) and output bits Λ(a b^i) for i=0,...,d−1 with a fixed nonzero binary linear functional Λ, where d is the number of free variables. The parity of any nonempty coordinate set has bias at most (d−1)/2^r: the univariate polynomial forming the corresponding sum of b^i has at most d−1 roots, and for each other b the nonzero linear functional of uniform a is balanced. A field of adequate size is found by deterministic enumeration of polynomial irreducibles (even trial factor testing suffices for the polynomial-in-field-size bound). In Viola's sign-expectation convention, choosing linear bias at most (δ/16)^4 gives degree-three error δ. Hence with δ=ε/2^(2k), the seed enumeration and all matrix work are polynomial in input length and 1/ε under the stated logarithmic-rank restriction. Those are worst-case bit bounds, not a claim of practical constants. The checker implements this valid finite average when chosen, but its large demonstration cases use elementary exact closed forms, not the enormous conservative seed space.

A promised single outcome gap can be decided by its sign using this estimate. This is a deterministic restricted model, not a uniform reduction of every BQP computation to low k. General work-to-data non-Clifford feedback, arbitrary controlled workspace Cliffords instead of fixed controlled Paulis, complex phases outside the real setup, or k larger than logarithmic are outside this proof. In particular the argument does not justify treating an arbitrary high-dimensional path normalization as a small constant.

## 5. Physical examples and a raw-width contrast

The normal form and the rank compiler agree with independent integer-vector evolution on 243 small real circuits including actual data mixing, entangling workspace Cliffords, different Pauli readouts, nontrivial affine inputs and signs. The period calculation is also independently checked by exhaustive formal shifts on 80 small examples. A 176-wire fixture with one, two or three actual data H after conditional-Pauli commutator phases gives exact physical biases 9/16, 81/256 and 729/4096, including cubic joined phases. The algebraic seed property is checked separately on small finite fields.

For a more direct rank example, start data bit x at plus and h other data bits at zero. Apply H to each of the latter and coherently toggle a workspace bit by the product of x and that wire's new label. These non-Clifford controlled-X gates are ordinary Toffolis. The final workspace bit is x times the XOR of **all** h H paths; its Z bias is exactly 1/2. There can be arbitrary further Clifford gates on the other workspace wires. The exact compiler finds k=1 and uses two joined terms even for 256 actual data H on 321 total wires. This is a simple parity regression, not evidence about typical circuits.

The advantage need not coincide with small **raw** Pauli transfer width. Here is a family showing the distinction for the local unfactored scopes of [the preceding transfer implementation](FactorDualTrialPauliTransfer.md). Take a cubic simple bipartite Ramanujan graph on n data vertices, decomposed into three perfect matchings. Such an infinite family exists by [Marcus–Spielman–Srivastava](https://arxiv.org/abs/1304.4132); matchings follow from bipartite regularity and Hall. Each matching is one layer of CCZs on its two data vertices and a private workspace target in that layer. Reuse the n/2 workspace targets across layers, with H on the workspace between layers. The final data Clifford sends the measured Z backwards to X on every data wire (CNOT fanout and a terminal H); workspace inputs are zero and data inputs plus. The central region has no data H and belongs to the proved model.

In that raw backwards transfer graph, the X labels on the data are identically one; no CCZ is skipped by the all-zero X test. Each data wire has a three-vertex chain of successive Z labels. A local gate scope couples both current data Z labels and their preceding nonconstant labels. Contract each chain to one vertex; the resulting graph contains the original bipartite graph as a minor. Linear treewidth follows: for sets B of size at most n/2 the spectral gap 3−2√2 yields edge boundary at least (3−2√2)|B|/2 by applying the Laplacian to a centered indicator. A balanced vertex separator either has size at least n/6 or leaves a union of components of size n/6 to n/2 with all boundary edges incident to the separator. Its size is therefore at least (3−2√2)n/36. A width-w decomposition has a balanced separator of size at most w+1 (choose a centroid of the bag tree after assigning each vertex to a bag). Thus no order makes every raw dense bucket small in this representation. This is not an obstruction after arbitrary refactorization or signed approximation.

For the **same physical circuit**, conditional on data x, let c_j(x) be the product of the two data bits controlling a workspace target in layer j. Its workspace evolution on |0〉 is Z^c3 X^c2 Z^c1|0〉. Comparing x with its all-bit complement, the two middle bits agree precisely when the middle pair is unequal; then they are both zero and the signed workspace overlap is one. Otherwise the overlap is zero. All middle pairs are disjoint, giving exact bias 2^(-n/2), already below 0.05 for n>=10. This is an exact observable shortcut, bypassing the raw width lower bound. The finite replay constructs ordinary sampled three-matching graphs and checks the minor and bias; it does not rely on them being Ramanujan or treat greedy upper widths as lower-bound certificates.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_conditional_pauli_path_rank.py

Run normal Python. The next substantive gap toward a general result is a compiler or approximation that forces a tractable common history dependence for *arbitrary* BQP circuits without destroying their physical acceptance gap. No such compiler or general equality is shown.
