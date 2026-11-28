# Logarithmic verifier overhead for robust quantum promise composition

This note concerns explicit circuits, not classical or quantum access to a physical external oracle. It gives a quantitative implementation of the *robust* use of a promise subroutine; it does not identify a total completion of an arbitrary promise problem.

## The compiler

Let Π=(Y,N) be a promise problem with a uniformly specified quantum verifier V. For y∈Y its acceptance probability is at least 2/3; for y∈N it is at most 1/3. A completion is any Boolean function F agreeing with these two labels on Y,N. Let Q be a uniformly specified outer quantum computation using q≥1 coherent XOR calls to a fixed F of this kind, and assume that for every completion F it decides a task Γ with bounded error on its own promised inputs. The calls may be adaptive or in superposition. The query address register can include a length tag and use a common polynomial padded length ℓ. We defer all measurements and use pure input/ancilla registers.

**Theorem.** For 0<ε≤1/4, Q can be compiled to an ordinary uniform quantum circuit, with no promise-oracle calls, whose error on Γ is at most the original worst-case error plus ε. It uses O(q log(q/ε)) applications of V or V†, and additional size polynomial in the outer circuit size, q, ℓ, the verifier size, and log(1/ε). The dictionary for the unaided case has q payload slots. A trusted pure quantum advice version has the same verifier-use bound, with additional polynomially many qubits and gates in 1/ε for the programmable tests described below.

Thus a **total** task for which this robust outer correctness has already been proved is a total BQP language (or an advised one in the advised version); the reduction never asserts that the original inner promise Π has a total BQP completion. If P=BQP for total languages, the unaided total outer task is then in P. This is not an equivalence between total and promise collapses.

## A random completion that need not be exact on every address

Amplify the verifier coherently with fresh work registers and reversible majority to error at most η=ε/(16q²) on the promised inputs, using O(log(q/ε)) calls. Write U_z for the resulting unitary for input z, p_z for its output-flag probability, and D for the conceptual random table of independent bits Pr[D(z)=1]=p_z. No such table is materialized. Couple D to a genuine random completion F by changing its promised entries to their required bits and leaving the remaining entries alone. Conditional on F, entries are independently flipped from F to D: at a promised entry the flip probability is e_z≤η, and outside the promise it is zero. This precisely uses the independence of the *whole* product table, without conditioning on the exponentially unlikely possibility that every promised entry is correct.

Here is a useful quantitative bound. For any q-query quantum circuit, fixed F and independent flips of probabilities e_z≤η, the difference in expected acceptance after noise is at most 4q²η. Indeed its acceptance a(d) is a multilinear real polynomial of degree at most 2q in the Boolean entries d_z, by the [polynomial method](https://arxiv.org/abs/quant-ph/9802049): each XOR query introduces matrix elements affine in those bits, and acceptance squares amplitudes. For 0≤t≤1 let D_t independently flip entry z of F with probability te_z/η. Then g(t)=E[a(D_t)] is a univariate polynomial of degree at most 2q in [0,1] with 0≤g(t)≤1. Apply the elementary Markov polynomial inequality to 2g((u+1)/2)−1 on [−1,1]. It gives |g'(t)|≤(2q)² on [0,1], so |g(η)−g(0)|≤4q²η. This implies

    | E_D a(D) − E_F a(F) | ≤ 4q²η.                            (1)

No nonadaptive query assumption is made. Equivalently one can use a hybrid state bound 2q sqrt(η), but (1) improves the ε dependence of the necessary flip rate and is sufficient for deciding Γ. The bound is of sharp order for product noise: if all entries initially vanish and flip with common η, the mark-detection probability of Grover search with Θ(q) iterations and one verification query is at least c q²η when q²η is smaller than an absolute constant and the number of entries M satisfies Mη≥a sufficiently large constant. Indeed the marked fraction is in [η/2,2η] with constant probability by binomial concentration, and then the Grover formula sin²((2j+1)arcsin sqrt(fraction)) is Θ(q²η) with j=Θ(q). On the all-zero table the detection probability is zero. This lower example is only for the noise comparison, not a lower bound on the compiler or on BQP.

## Exact simulation of the table in polynomial space and gates

Let a be the work-register width of U_z, including its flag, and let |β⟩=|0^a⟩ initially. The verifier can use the read-only computational register z coherently, copying z if an internal mutable register is needed. The following exponential-register presentation is just to identify the circuit's output channel.

In the presentation with one cell B_z per address, the global table initially is the product of U_z|β⟩, over z. The outer query at address z XORs that cell's flag into the response bit, without changing the cell. The cell flags persist, so upon tracing out these cells the outer output is exactly the mixture of computations Q^D, with the product distribution of D above. This holds even when work and flag are entangled: the flag subspaces are orthogonal, the query never changes them, and tracing the table kills cross terms between different flags.

Conjugate every query and the initial state by the global product of U_z. The table now initially contains only |β⟩ cells. The query at address z acts on **that single cell only** by

    U_z  ;  XOR(flag, response)  ;  U_z†.                        (2)

The other cells are untouched. In the decomposition of one cell into its blank line span{|β⟩} and its orthogonal complement, the joint state after t queries lies in the span of tables with at most t nonblank cells. This follows inductively since (2) modifies at most the addressed cell on each address branch. Thus the exponentially large space is only an explanatory device, not a resource of the compiler.

Use a canonical linear encoding of this sparse table sector: the occupied addresses are sorted in q padded slots; each has an occupancy bit, its address, and an arbitrary quantum payload orthogonal to |β⟩. Unoccupied slots have zero address and payload |β⟩. An extra scratch payload starts in |β⟩. Distinct address sets give orthogonal encodings, so the encoding extends by linearity and isometry, also for superpositions and entanglement with the outer algorithm.

One query is implemented by extracting the cell at the coherent address z into the scratch, doing (2), and reinserting it. Here is the reversible extract, explaining in particular why the operation never records an irreversible history of queried addresses.

1. Compute the presence flag f and insertion index j, the number of occupied keys strictly less than z, from the sorted slot addresses.
2. If f=1, swap payload j with the scratch, erase the key using XOR with z and toggle the occupancy bit, then cyclically shift the suffix of slots left so the new empty slot is at the end. If f=0 the records do not change.
3. The number of remaining keys less than z is still j, so recompute it to erase that index. The scratch is orthogonal to the blank exactly in the f=1 branch. Use the coherent test of membership in this orthogonal complement to XOR f back to zero. With the blank |0^a⟩, this is a computational zero test.

This is an isometry on canonical inputs induced by a reversible circuit with no auxiliary outputs besides the intended scratch and modified records. Its inverse, used for reinsertion after (2), first recovers f from the scratch test, uses the same insertion index, inserts an occupied cell if required, and erases f from the updated address list. This applies to every scratch vector by linearity. The total never exceeds q occupied slots: before the tth query at most t−1 slots were occupied, and the query modifies only one cell. All moves use comparisons, XORs and swaps of O(q) explicit records, and they preserve the outer address register. Therefore no arbitrary-address RAM primitive or exponential circuit is assumed. The verifier and its inverse each appear once per outer query at the amplified level. Correctness of the output channel now follows from the conceptual table circuit, and (1) gives the claimed bounded error.

## Unknown trusted pure advice as the blank

One can extend the same idea to a fixed trusted pure advice state for the inner verifier. In this case define |β⟩ to comprise the copies of the advice for one amplified evaluation and its zero registers. The ideal gate (2) still has one-cell support, but the blank test cannot assume knowledge of that state's basis. Retain the same sorted address arithmetic; replace only its two membership tests per query as follows.

With R reference copies of |β⟩, let C cyclically permute the scratch and these R registers, and let P=(I+C+⋯+C^R)/(R+1), the orthogonal projector onto the cyclic fixed subspace. For any |w⟩⊥|β⟩, the R+1 cyclic shifts of |w⟩|β⟩^⊗R are orthonormal, so

    ||P(|w⟩|β⟩^⊗R)|| = ||w|| / sqrt(R+1).

On |β⟩^⊗(R+1), P acts as the identity. Thus the implementation I−2P of the blank reflection approximates (I−2|β⟩⟨β|)⊗I with Euclidean error at most 2/sqrt(R+1) on inputs with fresh reference copies, also for entangled scratch: the shifted branches of the perpendicular component remain orthogonal. This is a known programmable reflection construction; see [Schoute–Grinko–Subaşı–Volkoff](https://arxiv.org/abs/2411.03648).

For completeness, take R+1 a power of two. A uniform superposition of cyclic shifts and its inverse, with a phase of −1 on the zero selection register in between, implements I−2P with that register clean: the averaged block is P, and vectors in its image are fixed by every shift. This can be controlled by controlling the phase only. The usual control-Hadamard sandwich converts the controlled reflection into an approximate XOR of the blank indicator; an extra X changes it to the nonblank indicator. All are finite-gate controlled swaps and reversible arithmetic. Take R=O(q²/ε²), increasing to one of these powers minus one, and reuse the same reference copies. The ideal controlled tests leave these references unchanged. A hybrid telescoping over at most 2q tests therefore bounds total state error by 4q/sqrt(R+1), and it suffices to take the constant large enough that extra probability error is at most ε/2. No claim is made that approximate intermediate dictionaries remain exactly canonical. The bound compares the physical unitary to the ideal canonical evolution, so it does not assume that invariant for the perturbed state. The initial q+1 blank cells and the reference copies are independent trusted advice copies supplied at the outset, not cloned. If the inner advice depends on the query length, give each blank the tensor product of copies for the polynomial set of possible lengths and use its tagged block.

This completes the proof of the compiler; in the no-advice case the dictionary logic is exact, and in the advised case the noise loss ε/4 from (1) and the test loss ≤ε/2 are within budget.

## Prior work and exact boundaries

* [Miloschewsky–Podder–Rudolph, Theorem 5.1 and Corollary 5.2](https://arxiv.org/abs/2609.07945) already prove robust PromiseBQP self-lowness, also with trusted advice, using independent hashed thresholds. In the unaided displayed proof their partition has order q² intervals and each query uses order q⁴ log q verifier runs for constant total loss. The same closure conclusion here follows by a different compiling route, with O(q log q) verifier uses at constant error; the novelty claimed is this resource bound and the product-noise acceptance estimate in this composition, not the closure theorem.
* The compressed-oracle machinery goes back to Zhandry, with the arbitrary product-distribution recording model explicitly used by [Hamoudi–Magniez](https://arxiv.org/abs/2002.08944) and abstract compressed product machinery studied further in [On the Cryptographic Futility of Non-Collapsing Measurements](https://arxiv.org/abs/2510.05055). The sorted-cell presentation here gives the polynomial circuit realization needed for the robust-completion application without any cryptographic assumption or target, rather than asserting a new general recording method.
* [Buhrman–Newman–Röhrig–de Wolf](https://arxiv.org/abs/quant-ph/0309220) study fault-tolerant query algorithms and perturbations of Boolean inputs. The model in (1) flips a randomly drawn table once and keeps it coherent and consistent across all calls; it is not noise refreshed on each call, and the inner verifier need not agree with one unknown bit value off the promise.
* Theorem 4.6 of [Miloschewsky–Podder–Rudolph](https://arxiv.org/abs/2609.07945) gives an oracle where P=BQP=AWPP on total languages but PromiseBQP is not contained even in PromiseP/poly. It rules out a general relativizing step from equality on languages to equality on all promises; it does not decide those equalities without oracles. This compiler eliminates robust calls only when the specified outer task already has uniform correctness over every completion. It does not give a method to supply that quantifier for arbitrary circuits, or prove P=BQP.

Exact finite replay:

    python3 theoretical-cryptography/verify_factor_robust_promise_compilation.py

The replay compares the reduced density of exact small compressed circuits and explicit product-table mixtures, and checks dictionary and cyclic-reference identities. It is not an implementation of exponentially large circuits or a security experiment.
