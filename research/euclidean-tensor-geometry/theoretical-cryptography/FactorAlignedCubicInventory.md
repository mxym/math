# Occupied X-shifts of linearly aligned cubic phase states

**Scope.** An exact deterministic algorithm for one static commuting Pauli record on a specified class of Boolean cubic phase states. The input promises that the entire record is uniform; the running time depends on an objectively defined inventory size, and the algorithm can certify that it exceeds a budget. The sources include explicit families whose cubic form does not split into any blocks. This is not a compilation theorem for BQP, nor a simulator for arbitrary adaptive measurements or cubic phase inputs.

## The source and its readable support

Write \(V=\mathbb F_2^n\), with the usual dot product used to identify the second copy of \(V\) with the dual of the first. For an explicitly supplied multilinear Boolean polynomial \(f\) of degree at most three, let
\[
 |\psi_f\rangle=2^{-n/2}\sum_{u\in V}(-1)^{f(u)}|u\rangle,\quad
 q_a(u)=f(u+a)+f(u),\qquad
 W_a(b)=\sum_u(-1)^{q_a(u)+b\cdot u}.
\]
The expectation of the *ordered* operator \(X(a)Z(b)\) is \(2^{-n}W_a(b)\). Its support is unchanged by making the operator Hermitian. Let \(T\) denote the third polarization (the derivative in the three specified directions), and put \(v^TH(a)u=T(a,u,v)\). This is a symmetric alternating matrix linear in \(a\), with \(H(a)u=H(u)a\). The polar form of the quadratic \(q_a\) is exactly \(H(a)\).

The Fourier support of \(q_a\) is the affine subspace given by
\[
 b\cdot v=q_a(v)+q_a(0)\quad(v\in\ker H(a)).
 \tag{1}
\]
A violated condition cancels the sum under translation by \(v\). For the converse, square the sum, organize by the difference \(v\), and sum first over \(u\): only \(v\in\ker H(a)\) survive. Under (1), every surviving summand of the squared expression contributes \(2^n\), so \(W_a(b)^2=2^{2n-\operatorname{rank}H(a)}>0\).

Call the source **linearly aligned** if a supplied alternating matrix \(B\) satisfies
\[
 v^TBa=f(a+v)+f(a)+f(v)+f(0)\quad
 \text{whenever }T(a,v,\cdot)=0 .
 \tag{2}
\]
There is no algorithmic assumption that (2) can be tested for arbitrary \(f\) in polynomial time. Symmetry is the only issue for making the graphs below isotropic; any bilinear candidate can equivalently be taken alternating since \(v=a\) is always a constraint and forces zero quadratic evaluation for all \(a\).

By (1) and \((\ker H(a))^\perp=\operatorname{im}H(a)\), the union of all readable Pauli labels is exactly
\[
 \bigcup_{\xi\in V}D_{\xi},\qquad
 D_{\xi}=\{(a,(B+H(\xi))a): a\in V\}.
 \tag{3}
\]
Each \(D_\xi\) is Lagrangian for \(\langle(a,b),(x,z)\rangle=a\cdot z+b\cdot x\). Profiles \(\xi\) need not give distinct Lagrangians, and are counted with their original multiplicity. For a fixed shift \(a\), there is at most one label in each profile. Crucially, (3) gives simultaneous coverage of all readable labels, whereas (1) by itself only tests a supplied shift or word.

## Finding the occupied shifts without listing the Pauli words

Let \(G\) be the label span of \(g=n-k\) independent commuting signed Hermitian Pauli measurements, with signs corresponding to the selected record. The joint record is exactly uniform iff \(\langle P\rangle_{\psi_f}=0\) for every nonidentity measurement product \(P\), by character orthogonality on the outcomes. By (3) this is equivalent to \(G\cap D_\xi=\{0\}\) for every profile \(\xi\). Assume this promise. The pairing map \(D_\xi\to G^*\) then has rank \(g\): its annihilator in \(G\) is \(G\cap D_\xi^\perp=G\cap D_\xi\). Hence there are exactly \(2^k\) different shifts in \(G^\perp\cap D_\xi\) for every profile.

Define
\[
 A=\{a:\exists b,\ (a,b)\in G^\perp,\quad W_a(b)\ne0\},\qquad M=|A|.
\]
This set includes zero and \(M\ge2^k\). For fixed \(a\), the profiles in which it is represented in \(G^\perp\cap D_\xi\) solve
\[
 (H(a)x)\cdot\xi=a\cdot z+(Ba)\cdot x
 \qquad ((x,z)\text{ a basis vector of }G).
 \tag{4}
\]
Thus they form a possibly empty affine cylinder, counted exactly by binary elimination. If \(F\subset A\) is the inventory so far and \(Q\) is any prefix subcube of profiles, the integer
\[
 2^k |Q|-\sum_{a\in F}|\{\xi\in Q:\xi\text{ satisfies (4) for }a\}|
 \tag{5}
\]
is the count, with multiplicity, of unseen profile–shift incidences in \(Q\). It vanishes at the root iff \(F=A\). Otherwise split the prefix, follow any positive side, and at the leaf solve for the shifts of that profile by binary elimination. Different shifts are represented once in the leaf, so enumerating at most \(|F|+1\) candidates from that affine space finds a new shift. This uses at most \(O(n(M+1)^2)\) calls to polynomial-size binary linear algebra. Given a budget \(L\), stop after finding \(L\) shifts and testing the root deficit: positive certifies \(M>L\) in time polynomial in \(n+L\); zero certifies completion. All counts are at most \(2^{n+k}\).

## One exact quadratic sum per shift of a logical Pauli

Write \(\Pi=2^{-g}\sum_{P\in\widetilde G}P\), with \(\widetilde G\) the chosen signed measurement group. Uniformity gives \(\langle\Pi\rangle_{\psi_f}=2^{-g}\). For a commuting signed Hermitian Pauli \(O\), the selected-record expectation is therefore exactly
\[
 \frac{\langle\Pi O\Pi\rangle_{\psi_f}}{\langle\Pi\rangle_{\psi_f}}
   =\sum_{P\in\widetilde G}\langle OP\rangle_{\psi_f}.
 \tag{6}
\]
Only shifts in \(A\) can contribute. Fix \(a\in A\). If no label in \(O+G\) has shift \(a\), skip it; this is a linear solve. Otherwise choose one signed \(OP\) of that shift, written \(\gamma X(a)Z(b_0)\). The remaining terms of the complete algebraic fibre are obtained by right multiplication by the pure-\(Z\) subgroup of \(\widetilde G\), written \((-1)^{\ell(v)}Z(v)\) for \(v\in K=\{v:(0,v)\in G\}\), with \(\ell\) binary linear. Computing these signs only takes polynomially many Pauli products on known generator coordinates. Ordered Paulis introduce no new sign from a pure \(Z\) on the right. Without even listing the readable part of this fibre, its sum is exactly
\[
 \gamma\,2^{\dim K-n}
 \sum_{\substack{u\in V:\\ v\cdot u=\ell(v)\;\forall v\in K}}
 (-1)^{q_a(u)+b_0\cdot u}.
 \tag{7}
\]
This follows by binary character orthogonality on \(K\); including unreadable terms changes nothing. Gaussian elimination first restricts to the affine constraint space. The remaining sum is a binary quadratic Gauss sum. One direct elimination is to isolate a pair with cross term \(xy\), sum these two variables using
\(\sum_{x,y}(-1)^{xy+xL+yR}=2(-1)^{LR}\), and repeat on the remaining quadratic. If only linear terms remain, the answer is zero or a signed power of two. Here \(\gamma\) is a power of \(i\), and all exact dyadic numerator and denominator lengths are \(O(n+\log(M+1))\).

Equations (5)–(7) give deterministic bit complexity polynomial in \(n+M\) for any selected-record Pauli expectation. Computing a logical symplectic basis of \(G^\perp/G\) by binary elimination and evaluating its \(4^k\le M^2\) Pauli labels gives the whole conditional logical density matrix within the same type of polynomial bound. In particular it is not necessary to pay for an exponentially rare record by inverse-probability repetition, nor to enumerate its \(2^g\) signed terms. There is no bound here asserting \(M\) is always small.

## A graph class with a sharp alignment boundary

For any simple graph \(J\) let the shared coordinates be \(x_v\), and let each edge \(e\) also have its own distinct private coordinate \(y_e\). Define
\[
 f_J(x,y)=\sum_{e=uv\in J}y_e x_u x_v .
\]
Then **\(f_J\) is linearly aligned if and only if \(J\) is bipartite**. In the bipartite case one can take \(B=0\). Adding any Boolean polynomial of degree at most two just adds its polar matrix to \(B\).

To prove sufficiency, assign each variable \(i\) the pair color \((a_i,v_i)\in\mathbb F_2^2\) for a constrained pair in (2). The coordinate \(y_e\) of \(T(a,v,\cdot)\) says that the colors at the two endpoints of \(e\) are linearly dependent. For a cubic monomial its contribution to the right of (2) is one precisely when the three colors are nonzero and there are exactly two distinct colors: this is the parity of the number of common nonzero linear evaluations on the three colors. Thus the contributing edges have two equal nonzero shared colors and a different nonzero private color. At a shared vertex of nonzero color, the corresponding component of \(T(a,v,\cdot)\) is exactly the parity of the contributing incident edges. Indeed the term is the determinant of the other shared color and the private color; the former is either zero or agrees with the current shared color. Consequently the contributing edges form an even-degree subgraph, and in a bipartite graph their number is even by summing degrees on one side. This proves (2) with \(B=0\).

To prove necessity, suppose (2) holds for some \(B\). For a shared coordinate \(x_u\) and a nonincident private coordinate \(y_e\), select the two unit directions; the left coefficient \(B_{u,e}\) must be zero, because both polarized quantities vanish. For two different edges \(e=wu\) and \(e'=wv\), use \(a\) supported on the shared vertices \(u,v\) and the second direction supported on the two private coordinates \(y_e,y_{e'}\). The sole possible third polarization coordinate is \(x_w\), which cancels; the finite difference is zero because \(a_w=0\). It follows that \(B_{u,e}=B_{v,e'}\). Thus each coefficient \(B_{u,uw}\) of a shared endpoint and its edge coordinate depends only on the opposite endpoint \(w\), say \(c_w\) (with the degree-one case defining \(c_w\)). On a simple odd cycle take the first direction supported on all its shared vertices and the second on exactly its private edges. All third-polarization coordinates are zero: the shared ones count the two incident chosen edges, and the private ones see two pure shared positions. Chords add no term. The finite difference is one, but the bilinear expression is the sum of \(c_u+c_v\) around the cycle, which vanishes. This contradiction proves necessity.

## Not a disjoint bounded-cubic-block example

If \(J\) is connected and has an edge, its third-polarization tensor does not split into two independent nonzero-dimensional blocks by an invertible affine change of bits and adding a quadratic. This statement is about that specified group of transformations, not arbitrary quantum Clifford equivalence.

First the common radical is zero: evaluating the contraction on two shared unit vectors on an edge recovers the corresponding private coordinate; evaluating on a private unit vector and the opposite shared endpoint recovers a shared coordinate. For all edges incident to a fixed shared vertex \(u\), their private coordinate vectors span a subspace in which every nonzero contraction has rank two: it is \(dx_u\wedge \sum_v a_{y_{uv}}dx_v\). In any block decomposition of the tensor, contraction ranks add and a nonzero component has rank at least two by the zero radical and the alternating form property. Thus a vector of rank two has only one nonzero block component. A linear space of such vectors must lie entirely in one block, since two vectors from different blocks would have a rank-four sum. Incident stars share private edge vectors, so connectedness puts every private direction in the same block. Every other block would be in the radical of contraction by every private edge vector, i.e. in the intersection of the kernels of \(dx_u,dx_v\) over edges \(uv\). This forces all its shared coordinates to vanish and puts it in the already chosen block, hence makes it zero. For connected bipartite graphs of unbounded size the source is therefore unbounded even under this block-equivalence test. The dimension of an all-rank-two direction subspace is at least the maximum degree of the graph.

## Prior work, exact checks and the general simulation gap

- [Rossi et al., *Quantum Hypergraph States*](https://arxiv.org/abs/1211.5554) give the standard hypergraph-state setting. [Cercelescu, Koch and Pesah, *Polynomial-time simulation of non-Clifford quantum error correction*](https://arxiv.org/abs/2610.06811), Thm. 2(c) and Eq. (C.17), already give exact quadratic-Gauss evaluation of an individual Pauli query for a broader phase-state class, and a separate simulator for compatible trajectories. Single-word Gauss evaluation and the quadratic support theorem are not claimed new here. Equations (3)–(7) identify how to find **all occupied shift fibres** and to sum each measured-coset fibre as one exact query, under a different uniform-record condition.
- [Steinberg, Sullivan, Cao and Perlin, *Tailored Magic States for Algorithmic Primitives*](https://arxiv.org/abs/2611.28353), Lemma III.7 and Appendix B.7, give the affine-plus-quadratic equivalence in their free-operation class, use derivative ranks and classify reduction to disjoint CCZs. The graph-specific argument above uses **linear subspaces** of rank-two directions to exclude any nontrivial split of the cubic tensor under the stated bit transformations. The bipartite alignment criterion concerns Pauli support and not their resource-tier classification.
- The predecessor [support-fibre inventory on product equatorial sources](FactorSupportFibreInventory.md) uses product-axis profiles. Here the profile operators can be entangling Lagrangian graphs arising from a third polarization. The exact check `python3 verify_factor_aligned_cubic_inventory.py` (without `-O`) independently solves alignment constraints for every simple graph on at most four vertices, compares actual Walsh support to the union of profiles, checks prefix inventory and every tested signed fibre, and compares the full result with direct projection and exact integer amplitudes. It also exercises the high-degree rank-two contraction space.
- For the proposed \(P=BQP\) route, the simultaneous unresolved obligations remain: compile an arbitrary uniform quantum computation to this type of static record, preserve a constant decision gap, and bound cost by a polynomial in the original input, including \(M\) and construction of the certificate. The result does not provide any of those three for general circuits.
