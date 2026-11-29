# The Pauli anticommutation occurrence threshold is two versus three

Consider an explicitly ordered word of Pauli rotations \(e^{-i\theta_j P_j}\) with a given stabilizer input and one final Pauli \(Q\). Build the **augmented anticommutation graph** with one vertex per actual rotation occurrence and one designated root vertex for \(Q\). Two vertices are adjacent exactly when their Pauli labels anticommute; duplicate labels are still distinct occurrences. This graph is not the spatial interaction graph and is not formed after automatically discarding Clifford-angle rotations.

**Theorem.** If this graph has maximum degree at most two, the output expectation has an exact deterministic polynomial-time algorithm for fixed algebraic sine and cosine data (and an additive algorithm under uniform precision descriptions). With maximum degree at most three, the standard promised one-bit decision is PromiseBQP-complete. In the lower bound the input is all-zero, the readout is a single \(Z\), every actual rotation axis has Pauli weight at most **three**, and all angles are from a fixed finite alphabet of multiples of \(\pi/8\). The augmented graph can be made triangle-free. No postselection or intermediate measurement is used.

The lower bound does not say that the two-local Pauli-axis version at degree three is hard. Nor does it imply P differs from BQP.

## 1. Exact evaluation on paths and cycles

For one Pauli \(A\), conjugation by a rotation about \(P\) leaves \(A\) unchanged if \(P\) commutes with it. If they anticommute the backward update is
\[
                \cos(2\theta)A+\sin(2\theta)(i P A).
\]
The second term is again a scalar times a Hermitian Pauli. Expand backward starting at \(Q\), and index each branch by the set \(S\) of occurrences at which the sine term is selected. Given \(S\), there is at most one branch. Scan the actual backward order; reject a sine choice at a commuting axis, otherwise multiply the chosen sine or cosine factor and update the signed Pauli; if it commutes and no sine is chosen the factor is one. Finish by evaluating the final signed Pauli on the input stabilizer.

The current unsigned Pauli label is the binary sum of \(Q\) and the previously selected axes. When a sine is legal, the new axis has odd anticommutation with that sum, so it is adjacent to at least one selected earlier vertex or to \(Q\). Thus any nonzero \(S\) together with the root is connected in the augmented graph. The converse need not hold; checking order and the parity of each update is essential.

When the graph has maximum degree two, the root component is an isolated vertex, path, or cycle. Its connected subsets containing the root are intervals, cyclic arcs, and the full cycle; there are \(O((T+1)^2)\) of them. Enumerate them and sum their exact branch values. Each branch uses polynomially many binary Pauli multiplications, stabilizer membership operations, and scalar arithmetic operations. For a fixed number field the bit length stays polynomial under products of \(O(T)\) given field elements and polynomially many sums. With efficiently evaluable sines and cosines, round each scalar with enough bits before the same enumeration; each exact scalar is at most one in magnitude and the total number of terms is polynomial, so polynomial precision suffices. In neither version is the sparsity of the **entire** backward Pauli support an extra assumption.

## 2. A grid with degree-four axes only at known split points

We first compile over two-site \(XX\) and \(YY\) pulses and one-site \(X,Y\) pulses. Every pulse is one Pauli rotation and all angles are from a fixed finite set. Define the two-pulse pair operation
\[
                      V=e^{-i\pi XX/4}e^{-i\pi YY/4}.
\]
It fixes \(|00\rangle,|11\rangle\) and swaps \(|01\rangle,|10\rangle\) with factor \(-i\). In particular, with \(S=\operatorname{diag}(1,i)\),
\[
 V(|\phi\rangle|0\rangle)=|0\rangle S^\dagger|\phi\rangle,\qquad
 (S\otimes S)V=\mathrm{SWAP}\,CZ.
\]
The transfer equality also holds for entangled \(|\phi\rangle\) by linearity. Write \(G=\mathrm{SWAP}\,CZ\). It yields an exact ordinary controlled phase with only two applications and local Clifford pulses:
\[
 CZ=(S^\dagger\otimes S^\dagger)(H\otimes I)G(I\otimes HSH)G(H\otimes I).
\]
This is the same local identity as in the [physical incidence construction](FactorThreeGateIncidence.md). To check it, \(G(I\otimes X)G=X\otimes Z\) and \(HSH=e^{i\pi/4}e^{-i\pi X/4}\); the two final inverse phases leave exactly \(CZ\). All required one-site \(H,S,T\) and their inverses can be expressed, up to irrelevant scalar phases, by a constant number of \(X,Y\)-axis pulses with angles multiples of \(\pi/8\). For example a \(\pi/2\) Bloch rotation about \(Y\) conjugates \(X\) to \(-Z\), producing \(Z\)-axis pulses as needed.

Compile a standard \(\{H,T,CZ\}\) source to sequential nearest-neighbor operations on a logical line (ordinary SWAP routing, with the swaps themselves expressed in that source alphabet). Use a physical grid with one column per logical qubit, and move the full live row down to fresh sites by \(V\) on each vertical pair, then into the next row, all the way through the computation. Reserve separated **marked rows** at multiples of four. Between successive marked rows the transport phases \(S^\dagger\) cancel exactly for each logical qubit. Use marked rows either for a single local elementary pulse (one per site) or for the two-pulse \(V\) on one horizontal pair. Reproduce a horizontal \(G\) by a horizontal \(V\) plus its \(S\) corrections on later marked sites; the transport between these rows is the identity on the live register. Choose at least four-row separation and add a guard interval before final readout. There are polynomially many rows. This is an exact unitary implementation on the all-zero input, with every retired site reset to zero by the transfer identity, not by a reset operation or measurement.

The spatial grid has one edge for each \(V\) pair, with two commuting Pauli-axis occurrences on that edge. Each site has spatial degree at most three. Horizontal endpoints have precisely two vertical edge neighbors and one horizontal edge, and have no local pulse. The augmented anticommutation graph counts the following adjacencies.

* An \(XX\) occurrence anticommutes with the \(YY\) occurrence on each *other* edge sharing one endpoint, and conversely. The two occurrences on its own edge commute. No disjoint edge contributes.
* A marked local \(X\) or \(Y\) commutes with all but the opposite axis on an incident vertical edge. The marked local pulse therefore has degree at most two, and changes an incident edge-axis degree by at most one. The singleton output \(Z\) has just the two last vertical-edge neighbors.
* Separation of the marked rows ensures no vertical edge meets two marks; a horizontal event is one mark with its two endpoints. Hence every vertical edge-axis degree is at most three. Each horizontal axis has degree exactly **four**: two opposite vertical axes entering the row, earlier in circuit order, and two leaving it, later in circuit order.

Before the split, the graph on rotation axes is bipartite by \(X\)-type and \(Y\)-type. The output root adds no triangle because its two neighbors are the commuting axes on one edge.

## 3. One flag splits each four-neighbor axis

For each horizontal axis occurrence \(v\), let \(u_1,u_2\) be its two anticommuting **later** neighbors. They are opposite-type axes on the two outgoing vertical edges at its distinct endpoints, and commute with each other. The triples \(\{v,u_1,u_2\}\) are disjoint for distinct \(v\): a vertical occurrence meeting a horizontal mark is opposite to just the one horizontal axis there, and the horizontal rows are separated.

Give each triple its own flag qubit initialized in zero. Make these changes in the actual word:

1. Replace \(P_v\) by \(P_v\otimes Z_f\), with the same angle.
2. Immediately after that occurrence apply \(A_f=e^{-i\pi X_f/4}\), a one-site Clifford pulse.
3. Replace the two later axes \(P_{u_i}\) by \(P_{u_i}\otimes (A_f Z_f A_f^\dagger)\), leaving their angles unchanged.

Along the true circuit the flag is the \(+1\) eigenstate of \(Z_f\) when the first gate acts, and the \(+1\) eigenstate of \(A_f Z_f A_f^\dagger\) at both later gates. It stays a product factor; the active data gates on its respective eigenspaces are unchanged. The final Pauli acts only on data. The extra factor in the later axes is a signed \(Y\), so every word is still a Pauli rotation of weight at most three with the stated angle alphabet.

In the occurrence graph the two edges \(v u_i\) disappear: the axes now anticommute once on data and once on the flag, hence commute. Their replacement is the three edges from the added \(X_f\) vertex to \(v,u_1,u_2\). No other adjacency changes: the two later axes carry the same flag Pauli, and other triples use disjoint flags. Thus \(v\) has degree three, the two later vertices have unchanged degrees, and the new vertex has degree three. The three neighbors of the new vertex are pairwise nonadjacent, so this preserves the absence of triangles. All splitting steps have disjoint triples and can be implemented together. Final measurement is the same known single \(Z\) on the specified live site, preserving source decision probabilities exactly.

This construction produces an explicit polynomial-length circuit on three-local Pauli rotations. A fixed finite set of such elementary matrices is executable in BQP by standard fixed-locality synthesis; containment does not require preserving the graph under a lower-level expansion. The upper and lower proofs count the displayed occurrences, including the flag's Clifford rotation. This yields a sharp maximum-degree threshold in the stated Pauli-axis model.

## Relation to prior work

[Chapman and Flammia](https://arxiv.org/abs/2003.05465) use the anticommutation graph to characterize quadratic-fermion reductions of Pauli Hamiltonians. The present graph includes a distinguished readout and actual repeated circuit occurrences, and evaluates an arbitrary chronological product, not a time-independent Hamiltonian spectrum. The Pauli-path expansion itself is standard; see [the Heisenberg propagation framework](https://www.nature.com/articles/s41534-024-00955-1). The upper fact used here is that exact sine choices can be enumerated as rooted graph intervals at degree two. [Zhou–Aharonov's spatially sparse transport](https://arxiv.org/html/2102.02991) and [Suzuki–Mitarai–Fujii's dual-unitary late-time universality](https://arxiv.org/html/2103.09211) already make use of swap-like transport. The degree-three lower relies on the flag axes changing the **augmented anticommutation graph** without changing the live computation; a bound on the physical interaction graph alone would not give it. [Symplectic-rank simulation](FactorSymplecticCore.md) addresses a different global graph parameter and precision regime.

[Exact regressions](verify_factor_anticommutation_degree.py) test path/cycle branch sums, grid incidence and flag rewrites, and rational or cyclotomic state-vector identities for the transport and split gadgets.
