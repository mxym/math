# Simultaneous minimal stabilizer completion on tree cuts

A Pauli syndrome has both quantum crossing constraints and classical parities, and treating them alike can waste an exponential factor. This note gives an exact structural decomposition: over **every cut of a supplied tree at once**, a commuting Pauli group has a complete stabilizer extension with exactly the minimum entanglement forced by that group. It gives, with [positive-network readout pruning](FactorPositiveTreeAffineReadout.md), a deterministic additive simulation of all syndrome point probabilities when the quantum crossing rank is logarithmic. There is no bound on the number of commuting checks or on the rank of the remaining classical parity readout.

## 1. Statement: same minimum on every laminar cut

Ignore Pauli phases for the linear algebra. Let \(V=\mathbb F_2^{2n}\) with the Pauli symplectic pairing \(\omega\), and let \(S\subset V\) be an isotropic subspace (the binary labels of the given commuting checks). A subset \(A\) of qubits gives the coordinate projection \(p_A\) and the restricted form
\[
  \omega_A(u,v)=\omega(p_Au,p_Av),\qquad
  2e_A=\operatorname{rank}(\omega_A|_S).
\]
A family of subsets is **laminar** if two members are either disjoint or one contains the other. The leaf-subtree sets of a rooted tree are laminar.

**Completion theorem.** For any explicit laminar family \({\cal A}\), a deterministic polynomial-time binary linear-algebra algorithm constructs a Lagrangian \(L\supset S\) such that
\[
        \operatorname{rank}(\omega_A|_L)=2e_A
              \quad\text{for every }A\in{\cal A}.
\]
Every chosen consistent sign sector of \(S\) therefore contains a pure stabilizer state whose entanglement entropy is \(e_A\) bits and whose Schmidt rank is \(2^{e_A}\) across each cut simultaneously. Both minima are optimal even compared with arbitrary pure states of the sign sector. The ranks are purely algebraic, so the same unsigned completion can be used for all syndrome values.

## 2. Split the central elements before choosing logical axes

For \(A\in{\cal A}\), let \(\operatorname{rad}_A S\) be the radical of \(\omega_A\) on \(S\). Enlarge the stabilizer labels to
\[
       T=S+\sum_{A\in{\cal A}}p_A(\operatorname{rad}_A S).
\]
These additions can all be made at once. A projected generator commutes with \(S\) by its defining radical condition. Two projected generators supported on disjoint members commute. If \(A\subset B\), then for \(u\in\operatorname{rad}_A S,\ v\in\operatorname{rad}_B S\),
\(\omega(p_Au,p_Bv)=\omega_A(u,v)=0\).
Thus \(T\) is isotropic. There is no need to choose phases for the new independent generators until the end.

For every cut \(A\) the following two facts hold:
\[
        \operatorname{rank}(\omega_A|_T)=2e_A,\qquad
        \operatorname{rad}_A T=(T\cap V_A)+(T\cap V_{A^c}).
\]
To see this, project individual generators of \(T\) onto \(A\). A source member \(B\) disjoint from \(A\) contributes zero; one containing \(A\) gives the projection of an \(S\)-element; one contained in \(A\) contributes its whole supported \(T\)-element. Consequently \(p_A T=p_A S+(T\cap V_A)\). The second summand pairs to zero against all of \(p_A T\), because its elements are supported in \(A\) and commute globally with \(T\). This proves rank invariance. If \(t\in\operatorname{rad}_A T\), write \(p_A t=p_A s+t_A\) with \(s\in S,t_A\in T\cap V_A\). Its radical condition forces \(s\in\operatorname{rad}_A S\), so \(p_A s\in T\) by construction. Therefore \(p_A t,p_{A^c}t\in T\). The reverse inclusion in the radical identity is immediate from the support and global isotropy.

## 3. Compatible logical symplectic splittings

The logical space \(Q=T^\perp/T\) is symplectic. Let \(U_A\subset Q\) be the classes with representatives supported in \(A\) in \(T^\perp\). We claim
\[
                  Q=U_A\mathbin{\perp}U_{A^c}
\]
as a direct orthogonal sum for each cut. For a representative \(g\in T^\perp\), the functional \(\omega_A(g,\cdot)\) on \(T\) kills \(\operatorname{rad}_A T\), since every projected radical element lies in \(T\). Hence it is represented by \(\omega_A(t,\cdot)\) for some \(t\in T\). Both restrictions of \(g+t\) now commute with \(T\): the pairing on \(A\) was canceled and the sum of the two partial pairings is zero. They give the desired two representatives. They pair to zero by disjoint support. If a class has both an \(A\) and an \(A^c\) representative their sum is in \(T\) and in its \(A\)-radical, since both representatives commute with \(T\). The radical splits locally in \(T\), so the class was zero. This proves the direct decomposition, including nondegeneracy of each summand.

Let \(\Pi_A\) be its symplectically orthogonal projection onto \(U_A\). For disjoint subsets the corresponding \(U\)'s are orthogonal; for nested subsets they are nested (by support). Thus for the laminar family all these projections commute. Split \(Q\) by their simultaneous zero/one subspaces, for example by intersecting each existing piece successively with the image and kernel of the next projection. The nonzero pieces are pairwise orthogonal and nondegenerate, since each further projection is a self-adjoint idempotent preserving the pieces. Choose an arbitrary Lagrangian in each piece by symplectic elimination. Their direct sum is a logical Lagrangian invariant under all \(\Pi_A\).

The preimage of this logical Lagrangian in \(T^\perp\) is the required \(L\). For any cut \(A\) it is spanned by \(T\) and representatives of the added logical Lagrangian supported separately on the two sides: invariance of the logical Lagrangian lets one split each logical class, and any lift differs by a \(T\)-element. All added single-side representatives are radical for \(\omega_A|_L\) because they commute globally with \(L\). Therefore they do not change the rank from \(\omega_A|_T\), proving the simultaneous completion theorem. All subspaces, intersections, projections and lift representatives require polynomial-size binary linear solves. There are at most \(\dim Q\) nonzero simultaneous pieces, not one for every putative eigenvalue string. Choose phases by retaining the original independent \(S\) signs and extending the signed generator list consistently.

For any full stabilizer \(L\) its reduced state on \(A\) has rank \(2^{|A|-\dim(L\cap V_A)}\) and is proportional to a projector, by the standard Pauli sum and partial trace. Moreover \((p_A L)^\perp=L\cap V_A\) within \(V_A\), and \(\operatorname{rad}_A L=(L\cap V_A)+(L\cap V_{A^c})\) by maximal isotropy. The dimension identities give \(\operatorname{rank}(\omega_A|_L)=2(|A|-\dim(L\cap V_A))\). This proves the entanglement value. For any pure codeword (not necessarily a stabilizer state), take a symplectic Gram basis of \(S/\operatorname{rad}_A S\) for the cut form. Its \(e_A\) pairs of restrictions in each side can be sent by Clifford operations *within* that side to standard \(X,Z\) axes; the paired restrictions have the same commutators on both sides by global isotropy. The resulting \(XX,ZZ\) checks force \(e_A\) Bell factors with the given signs, tensored with a state on the remaining qubits. Thus no pure codeword can have entropy below \(e_A\) or Schmidt rank below \(2^{e_A}\) on this cut.

The laminar hypothesis cannot simply be dropped. For \(S=\langle XXXX,ZZZZ\rangle\) on four qubits and cuts \(A=\{1,2\},B=\{1,3\}\), the cut ranks of \(S\) are both zero. An extension with \(\omega_A|_L=0\) must contain \(p_A S\), since \(p_A S\) commutes with \(L\) and \(L\) is maximal. Likewise it must contain \(p_B S\) if \(\omega_B|_L=0\). But \(X_1X_2\) and \(Z_1Z_3\) anticommute. Each cut separately has a zero-cost completion, but no joint zero-cost stabilizer completion exists.

## 4. Complete the readout without guessing a completion

**Simulation theorem.** Suppose a normalized or nonzero unnormalized qubit tree tensor state is supplied explicitly on a rooted tree with the qubits at its leaves and bounded child count. Given any commuting Pauli syndrome on its leaves, apply the completion theorem to that tree's cuts. For
\[
       E_*=\max_A e_A
\]
there is a deterministic additive scheme for all syndrome labels, with time polynomial in the tensor input size, \(2^{E_*}\), and \(1/\epsilon\), for fixed arity and a fixed exactly represented entry field. In particular \(E_*=O(\log n)\) and polynomial bond dimensions suffice for uniform deterministic polynomial time at inverse-polynomial precision. Classically normalized affine readout on the syndrome bits is allowed as well; it is still an affine test of the completed-basis outcomes.

Here are the details of the reduction.

1. **Obtain a low-cut graph measurement.** By single-site Clifford operations put the complete group \(L\) in graph form \((X,Z)=(I,\Gamma)\), with \(\Gamma\) symmetric and zero diagonal. One elementary construction is to increase the rank of the \(X\)-column matrix until it is full. If not full, a nonzero row combination has \(X\)-part zero and some \(Z_j=1\). Commutation implies the \(X\)-column at \(j\) is a combination of other \(X\)-columns, while the displayed row combination annihilates all \(X\)-columns and not the \(Z\)-column at \(j\). Swapping \(X_j,Z_j\) by a local Hadamard increases rank. After full rank, reduce the rows to \(X=I\); \(\Gamma\) is symmetric by commutation, and local phase gates remove its diagonal. Track all generator signs by the ordinary Pauli tableau. For graph labels the form across \(A\) has off-diagonal block \(\Gamma_{A,A^c}\) and its transpose, so the usual binary graph cut rank is exactly \(e_A\). Applying the graph's commuting CZ circuit and Hadamards diagonalizes this completed Pauli basis. Each original check is now a known signed \(Z\)-parity, so the requested syndrome is an affine label of the ordinary measured string.
2. **Build the CZ layer as a tree phase tensor network.** A computational word \(x_A\) in a subtree with leaf set \(A\) has boundary label \(s_A=\Gamma_{A^c,A}x_A\); there are \(2^{e_A}\) possible labels on that edge. At a parent, compute its label by adding the appropriate restrictions of the child labels. For the phase between two child sets \(B,C\), choose a fixed linear representative \(\widehat x_C\) for \(s_C\) by Gaussian elimination. The bilinear phase exponent is \((s_B|_C)\cdot\widehat x_C\), independent of the choice since \(\widehat x_C-x_C\) has zero \(\Gamma_{B,C}\) image. Multiply the signs for each unordered pair of children. Leaves give their basis-bit label, and each graph edge phase is counted exactly once at the common ancestor of its endpoints. Thus the graph CZ circuit is exactly an explicit diagonal tree tensor operator with edge dimensions \(2^{e_A}\). Its tensors can be enumerated in polynomial time in \(2^{E_*}\) at bounded arity; it does not enumerate full bitstrings.
3. **Use positive pruning on the resulting state.** Compose the graph phase tensors pointwise with the given state tensors, obtaining bond dimensions at most the products of their respective bond dimensions. The local Clifford factors and final Hadamards are absorbed into the leaves. The affine-label additive algorithm of [the positive tree note](FactorPositiveTreeAffineReadout.md) now applies with the indicated bit complexity. The update through the tree is simply addition of local parity contributions, so the required separate injectivity holds even when the final affine map has high rank. The same argument produces a sparse subdistribution giving a lower estimate for every syndrome and error at most \(\epsilon\) per label.

Neither the tensor nor the completion claims efficient synthesis of a low-bond state from an arbitrary input circuit. The polynomial simulation is conditional on the explicit tree tensors and the cut-rank bound of the measured subgroup. In particular it is not a resolution of \(P\) versus \(BQP\). Exact evaluation can still be \(\#P\)-hard at \(E_*=0\), by the affine product-state example in the positive tree note.

The exact Python companion tests 126 partial stabilizer spaces in random tree layouts, checks the full completion and its graph ranks, and verifies the tree phase formula against 9144 direct Boolean phases. It also independently enumerates all 15 completions of the crossing-cuts obstruction and verifies neither minimum can be attained jointly although each is attained separately.

### Prior ingredients and difference

- [Fattal et al., Entanglement in the stabilizer formalism](https://arxiv.org/abs/quant-ph/0406168), and [Audenaert and Plenio, Entanglement on mixed stabilizer states](https://arxiv.org/abs/quant-ph/0505036), analyze individual bipartitions and their Bell/classical normal forms. We use the usual bipartite facts. The completion above is one extension that attains all laminar cut optima simultaneously; it is not obtained by independently choosing a normal form for each edge.
- [Van den Nest, Dehaene and De Moor, Graphical description of the action of local Clifford transformations on graph states](https://arxiv.org/abs/quant-ph/0308151), give the graph/Clifford formalism. The bound on the graph in this note is computed from a *partial measured group* by the explicit simultaneous completion, not assumed from an arbitrary Clifford circuit description.
- [Liu and Clark, Classical simulability of Clifford+\(T\) circuits with Clifford-augmented matrix product states](https://arxiv.org/abs/2412.17209), give algorithms for a different Clifford-MPS simulation setting. Here a partial syndrome with potentially many checks uses a tree of bounded quantum crossing rank plus the unrestricted affine readout pruning; one does not expand the entire Pauli subgroup.
