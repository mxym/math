# PromiseBQP-complete signed gaps of connected cubic matchings

For a square-free Boolean polynomial \(f\) in \(N\) named variables, write
\[
             {\rm gap}(f)=\sum_{x\in\mathbb F_2^N}(-1)^{f(x)},
             \qquad A(f)=2^{-N/2}{\rm gap}(f).
\]
There is a **polynomial-time recognizable class of bare degree-three polynomials**, specified below, for which distinguishing \(A(f)\le-1/3\) from \(A(f)\ge1/3\) is PromiseBQP-complete under deterministic polynomial-time many-one reductions. No circuit, wire ordering, width, decomposition, or normalization advice is part of the input. The scale is exactly \(2^{N/2}\), determined from the variable count. Moreover:

* The full variable–monomial incidence graph is connected.
* No variable occurs in more than three monomials, and the cubic monomials are pairwise disjoint.
* The support hypergraph is linear: distinct monomials share at most one variable. The graph of quadratic monomials can also be required to be a forest.

In particular, a deterministic polynomial-time solution of even this sparse fixed-gap promise problem suffices to give \(\mathsf P=\mathsf{BQP}\). This is a complete restricted model, not a classical solver or a class separation. We do not assert PromiseBQP membership of the same normalization for arbitrary cubic polynomials.

## 1. Recognition from the polynomial only

Constant terms are disallowed; binary monomial lists are understood to be reduced modulo two. Every named variable occurs. Let the quadratic graph have one vertex per variable and one edge per quadratic monomial. The class is the set of polynomials meeting the four sparsity/connection conditions above and passing the following stripping and scheduling tests.

1. Each degree-three vertex \(b\) of the **quadratic graph** has no linear or cubic monomial and has exactly one neighbor \(a\) of total occurrence one. The degree-three vertices are independent, and their nominated neighbors are distinct. Delete all these pairs \(a,b\) and their incident terms. Leaves of degree one in this condition refer to **total monomials**, not only to quadratic graph degree.
2. Among the remaining variables, each nontrivial quadratic component is a path with at least two vertices. Exactly one endpoint of each path has a linear monomial; orient from that endpoint. The number of paths is \(w\ge1\). Call their variables the core. The isolated quadratic vertices outside the core partition into triples, each carrying exactly the polynomial \(pqr+p\) on that triple alone. There are exactly \(w\) such triples. No monomial mixes them with the core after stripping. Every cubic core term uses three distinct paths, and no core variable has both a cubic and a linear term.
3. Make an event for a boundary Hadamard at each end of each path and for an interior Hadamard between each consecutive pair of path vertices. A linear term on a vertex places one \(Z\) event between its entering and leaving Hadamards. A cubic term places the **same** \(CCZ\) event between those two Hadamards on each of its three vertices. Each path's Hadamards are ordered along it. Require the combined constraint directed graph to be acyclic.

All of this is a polynomial-time test, including the tree/connectedness/sparsity conditions, the isolated triple check and the topological sort. In particular the orientation marks are visible in the ANF, and acyclicity is checked on these orientations rather than assumed from an absent gate list.

## 2. Exact calibration and quantum membership

A stripped pair \(a,b\) originally contributes \(ab+bx+by\), for two other vertices \(x,y\) that remain after removal. The recognition rule prevents \(x\) or \(y\) from being another stripped leaf or center: all centers are independent and every stripped leaf has only its center as a neighbor. For each assignment of the retained variables,
\[
          \sum_{a,b\in\mathbb F_2}(-1)^{ab+b(x+y)}=2 .
\]
These independent attachments therefore multiply the gap by \(2\) per pair. Since each adds two variables, they have no effect on \(A(f)\).

For an isolated calibration triple, \({\rm gap}(pqr+p)=2\): the \(p=0\) sum is 4 and the \(p=1\) sum is \(-2\). Thus its contribution to \(A\) is \(2^{-1/2}\) per triple.

Let the core have \(N_c\) variables. Topologically execute the recognized gates on \(w\) qubits, one per path, to get a circuit \(U\) over \(H,Z,CCZ\). The computational input and output for the amplitude are both all-zero. On a path with \(s\) variables there are \(s+1\) Hadamards, including the two boundaries, so the total is \(N_c+w\). Expand each Hadamard in the computational basis, with entries \(2^{-1/2}(-1)^{ab}\). The factors at the fixed all-zero boundaries add no phase. Between Hadamards the path variable is constant, so the diagonal gates contribute exactly their linear and cubic monomials. Hence
\[
           \langle 0|U|0\rangle=2^{-(N_c+w)/2}{\rm gap}(f_{\rm core}).
\]
The \(w\) calibration triples multiply \(2^{-N_c/2}{\rm gap}(f_{\rm core})\) by the missing \(2^{-w/2}\); the connectivity pairs contribute no normalized factor. Therefore for the **original** variable count and the unmodified input \(f\),
\[
                           A(f)=\langle 0|U|0\rangle .           \tag{1}
\]
The right side is real and bounded between minus and plus one. The Hadamard test on the reconstructed circuit distinguishes the two constant thresholds with bounded error. This proves PromiseBQP membership; malformed inputs may be rejected outside the promise.

## 3. Hardness with all the support restrictions

Let \(C\) be an arbitrary uniform real quantum computation on the all-zero input, with one measured computational output bit and acceptance probability \(p\). The gate set \(H,CCZ\) suffices for real-universal BQP through the [usual Hadamard–Toffoli universality](https://arxiv.org/abs/quant-ph/0301040) and a Hadamard on the Toffoli target to exchange it with (CCZ); \(Z\) is also permitted. Use the circuit \(U=C^\dagger Z_{\rm out} C\); its all-zero amplitude is \(1-2p\). Standard constant error \(p\ge2/3\) versus \(p\le1/3\) gives the required negative and positive alternatives. If a chosen universal-gate approximation consumes slack, first amplify the standard promise to leave fixed room.

The following changes are exact identities and polynomial in size. For every wire prepend, in time order, the sequence \(H,Z,H,H,Z,H\), which is identity, and append \(H,H\). Before every actual diagonal gate of \(U\), insert \(H,H\) on each of its participating wires, even if the adjacent gates already separate it. Do not cancel these added gates. The prepended identity puts a linear marker on the **first** variable between Hadamards; the appended consecutive Hadamards leave the **last** variable unmarked. The middle marker in the prepended identity is legal and cannot collide with another event. The inserted \(H,H\)'s give each actual diagonal gate a fresh segment variable on each participating wire. Each variable thus participates in at most one diagonal gate. The quadratic terms arise only from consecutive Hadamards on wires, since the actual diagonal gates are \(Z\) and \(CCZ\), not \(CZ\). The core is exactly the path form of Section 1 with all cubic terms disjoint and the scheduling graph acyclic.

Add \(w\) disjoint calibration triples, one per wire. To make the entire monomial hypergraph connected, order the \(2w\) entities as
\[
            {\rm wire}_1,\ {\rm triple}_1,\ 
            {\rm wire}_2,\ {\rm triple}_2,\ \ldots,\
            {\rm wire}_w,\ {\rm triple}_w .
\]
For each neighboring pair add a fresh \(a,b\) and terms \(ab+bx+by\), where \(x,y\) are chosen vertices of the two neighboring entities. Use distinct endpoints of the core path for its left and right attachments (a wire at the end of the chain needs only one). For a triple \(pqr+p\), use the two different coordinates \(q,r\) for its attachments. Then each center \(b\) has three quadratic edges and no other term. Its private leaf \(a\) is its unique neighbor of total occurrence one: on a wire the attachment vertex already had a path edge, and on a triple it already had a cubic term. None of the old variables acquires quadratic degree three; it had at most one quadratic edge if it was attached at all. These centers are therefore recognized exactly.

The full support is connected from the chain, independently of whether the original computation couples every wire. Every variable occurs at most three times: an internal wire variable has at most two Hadamard edges and one diagonal event; an attached marked endpoint has its original edge, one marker and one attachment; triple coordinates and new leaves are within the same bound. The new terms are only quadratic, so the cubic matching persists. Each cubic core term uses distinct paths and never contains both endpoints of a quadratic edge. Each triple cubic uses only its private original coordinates; no new quadratic edge joins two original variables. Consequently the full support hypergraph is linear. The quadratic graph is a forest: before attachments it is a disjoint union of wire paths and isolated triple vertices, and the attachments join different entities in a chain through fresh stars, each adding no quadratic cycle. The reduction is explicit and outputs only the monomial list. Equation (1) gives the exact signed constant gap in the declared \(2^{N/2}\) scale.

## Prior scope and verification

[Montanaro, *Quantum circuits and low-degree polynomials over \(\mathbb F_2\)*](https://doi.org/10.1088/1751-8121/aa565f), Propositions 1, 7 and 8, provides the Hadamard-to-polynomial identity, the Hadamard-pair occurrence-three trick for exact counting hardness, and BQP-hard additive approximation at a circuit-width-related scale. We use those ingredients and do not claim them. [Ji–Liu–Zhou](https://arxiv.org/abs/2606.18201) prove that optimal circuit width is NP-hard; our recognized wire orientation is deliberately not an optimal-width algorithm. Other BQP-hard signed partition functions are known, including [Geraci](https://arxiv.org/abs/0801.4833) and [De las Cuevas–Dür–Van den Nest–Martin-Delgado](https://arxiv.org/abs/1104.2517). The point here is the combination of a **bare recognized sparse Boolean ANF class**, cubic matching and connectedness, efficient reconstruction for the converse, and an exact normalization using only the total variable count by the private calibration triples and neutral connectors. Any claimed optimality or unrestricted membership would go beyond this proof.

Run `python3 verify_factor_connected_cubic_gap.py` in ordinary mode for the exact checks of the recognition, gap calibration, rejection of cyclic schedules and comparison with direct real circuit propagation. These finite checks do not substitute for the general reduction above.
