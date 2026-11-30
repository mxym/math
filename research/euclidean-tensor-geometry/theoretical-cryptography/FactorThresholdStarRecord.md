# Exact conditional simulation of parity-guarded Clifford records with a star of threshold orders

Here the output is the entire normalized conditional vector for a **specified** record, not merely a test that the record is uniform. The algorithm applies to a checkable class of static Clifford measurements on independent equatorial states, permits an arbitrarily long record of probability \(2^{-(m-k)}\), and uses \(4^k\operatorname{poly}(m)\) arithmetic steps for \(k\) retained qubits. In particular \(k=O(\log m)\) is allowed. The star restriction below is essential to the argument; general BQP is not being simulated. The test is for a supplied local-axis chart (or for the chart obtained from a specified initial axis choice), not a search over all charts.

## 1. The local-axis chart gives amplitudes as well as rank tests

Let \(G\) be the unsigned binary isotropic label space for \(m-k\) independent recorded commuting Pauli measurements on \(m\) resource qubits. The state at each site is pure equatorial in the \(XY\) plane. Pick any product choice of one of \(X,Y\) at each site whose axis space meets \(G\) trivially. If the record is uniform for all independent equatorial angles, this holds for every axis choice; it can be checked at the chosen one by elimination. A local Clifford carries the chosen axis to \(Z\) and the other to \(X\), possibly with a sign. From now on the local state vectors \(\eta_j\) are in their transformed \(XZ\) planes.

Since \(G\) now has no pure-\(Z\) kernel, it has the graph form
\[
              G=\{(a,Ha):E a=0\},\qquad H=H^T,\quad \operatorname{rank} E=k ,
              \tag{1}
\]
over \(\mathbb F_2\). One constructs it by taking the \(X\)-projection \(V\) of \(G\), finding a matrix \(E\) for \(V^\perp\) as row space, and extending the prescribed \(Z\) map on \(V\) to a symmetric matrix. In a basis extending a basis of \(V\), the columns of the congruence matrix on \(V\) are known, their principal block is symmetric by isotropicity, and the rest can be completed by symmetry. Different symmetric extensions differ by \(E^T R E\) for a symmetric \(R\), since their difference is a symmetric form that vanishes on \(V\) in both arguments. Thus the existence of each constant block and each inclusion order specified below is independent of this extension, up to reversing the relevant orders.

The guarded principal condition in this chart is exactly the one from [guarded axis recognition](FactorGuardedAxisRecognition.md): a failure of uniformity occurs iff there is a nonzero \(a\) such that
\[
                 E a=0,\qquad \text{for all }i\in\operatorname{supp}(a),\ (Ha)_i=0 .
                 \tag{2}
\]
Indeed for axes \(X\) on \(S\), \(Z\) off \(S\), the constraint is \(a\) supported on \(S\) with \(Ha\) vanishing on \(S\). One can take \(S=\operatorname{supp}(a)\). No other stabilizer can appear in the same record character. In particular, for a fixed local input with both transformed \(X,Z\) components nonzero at every site, condition (2) is also exactly the failure of uniformity of its numerical record, not merely failure over a formal angle family. In the notation of the earlier note, whenever the baseline there has invertible symmetric block \(A_0\), this chart gives exactly its \(H=I+U^T A_0^{-1}U\), \(E=C_0 A_0^{-1}U+V_0\), where \(U,V_0\) collect the columns of the linked updates. This follows by sending original coordinates \((x,z)\) at each site to \((z+\xi_0x,x+z+\xi_0x)\); any resulting Pauli sign is handled below. The local-axis chart can also be built directly as above and does not require that \(I+H\) be invertible.

Write \(D_H|x\rangle=i^{\sum_j H_{jj}x_j}(-1)^{\sum_{i<j}H_{ij}x_ix_j}|x\rangle\). The unsigned label of \(D_H X^aD_H^\dagger\) is \((a,Ha)\). The difference from the actual signed group, combined with the specified signs of its record, is a character on \(V=\ker E\); compute a linear extension \(x\mapsto\ell\cdot x\). Put \(g=m-k\). An orthonormal basis of the recorded eigenspace consists of
\[
             2^{-g/2}D_H\sum_{Ex=b}(-1)^{\ell\cdot x}|x\rangle ,
             \qquad b\in\mathbb F_2^k .
\]
When (2) never holds, the record probability is \(2^{-g}\); hence the decoded normalized vector in this basis is
\[
 v_b
    =\sum_{Ex=b}(-1)^{\ell\cdot x+\sum_{i<j}H_{ij}x_i x_j}
               (-i)^{\sum_j H_{jj}x_j}\prod_j\eta_{j,x_j}.
             \tag{3}
\]
This formula is exact even with exponentially many possible records. Its logical basis is a Clifford basis: a binary coordinate change identifies the cosets of \(V\), and diagonal Cliffords and Hadamards implement the displayed isometry. For a particular physical Clifford circuit, the conversion to its retained-wire basis is calculable by Pauli tableau comparison after the specified record; Pauli observables or the entire \(2^k\)-dimensional state may be expressed in that basis.

## 2. The threshold-star family and its exact uniformity criterion

Suppose the columns of \(E\) take exactly \(k\) distinct linearly independent values (no zero column), giving classes
\(B_0,\ldots,B_{k-1}\). Use \(B_0\) as the center and the others as arms. The conditions are:

1. On each class \(B_j\), the diagonal of \(H\) is constant \(d_j\) and its off-diagonal entries are all \(1+d_j\).
2. Between any two arm classes the entries are constant, possibly different for different pairs of arms.
3. For every arm \(B_j\) the center neighborhoods into \(B_j\) are **strictly** nested. In the increasing neighborhood order \(<_{j}\) of the center, the neighborhood of each arm vertex in the center is a suffix, possibly empty or full. Strictness means there is an arm threshold between each consecutive pair of centers in \(<_{j}\).

These hypotheses, including the appropriate class choice as center, can be checked by sorting and comparing finite bit rows. The linear independence implies that \(E a=0\) is precisely the requirement of even selected cardinality in every class. In every even selection, any selected vertex has within-class row sum \(d_j+(1+d_j)=1\). All between-arm constant blocks contribute zero to the parity seen by every selected vertex. These statements hold even for empty selected classes.

**Claim.** In this family exact uniformity is equivalent to every four-element set of centers having a center that is an extreme element (first or last) in **every** arm order restricted to the four. Equivalently there is an ordering that repeatedly deletes a common extreme of the remaining centers until at most three centers remain. The last three need not have a common extreme.

Here is the proof. For a proposed even selected center set \(S\) with \(|S|=2r>0\), order its elements from 1 to \(2r\) along an arm. A selected leaf must see an odd number of selected centers, in order to cancel its own internal one. Its suffix threshold on \(S\) is therefore after an odd number of elements. The chosen leaves of that arm have even count. Adding their suffixes modulo two gives a union of some of the disjoint consecutive pairs
\[
                         (2,3),(4,5),\ldots,(2r-2,2r-1)
                         \tag{4}
\]
in its order. Conversely every such union is attainable: for each chosen pair use the two suffix thresholds bounding it, which exist by strictness. Add these chosen leaf selections modulo two if a boundary is used twice, using one fixed leaf at each relevant boundary. The result still has even size and every selected leaf satisfies its parity equation. If \(S\) is empty, no selected leaves can meet their equation; if \(|S|=2\), every list (4) is empty.

Thus the remaining center equations can be met exactly when a selection of edges from the union of the pair matchings (4), keeping track of their arms, has odd degree at every vertex of \(S\). Over \(\mathbb F_2\) this holds exactly when each connected component has even order: necessity follows by summing the equations within a component, and sufficiency follows by solving on a spanning tree from its leaves. In particular, a common extreme is isolated and precludes a witness.

For a four-element set, the union of the pair edges has no isolated vertex precisely when there is no common extreme. A graph on four vertices without isolates has only even-order components, so this is then an explicit bad witness. Conversely suppose a larger set has no common extreme. A family of two-element sets with empty intersection has either two disjoint members or three members forming a triangle: start with one pair and choose members missing each endpoint, using pairwise intersection if there is no disjoint pair. Apply this to the first/last pairs of the arm orders on the larger set. Their union uses at most four vertices. Keep those vertices and, if necessary, add another to make four. The retained arm extremes in these two or three orders do not change, so those four centers have no common extreme. Consequently the four-point test ensures that every set of at least four centers has a common extreme. It also gives the greedy deletion order. Conversely the earliest deleted center of any four is a common extreme of those four if the order is valid until three remain. This proves the claim and gives a deterministic polynomial-time recognizer even when the number of arms is not fixed. The case of no arms is interpreted vacuously.

For two arms with distinct center ranks, the condition is exactly the known permutation class
\(\operatorname{Av}(2143,2413,3142,3412)\), obtained by reading the second order along the first (the class is invariant under inversion). A forbidden four consists of disjoint middle pairs, equivalently disjoint extreme pairs. The characterization of this abstract permutation class as separable and skew-merged is prior work; the parity-guarded star identification, including the arbitrary number of arms and the last-three exception, is the link used here.

This gives nonvacuous families of unbounded size with increasing \(k\). For example use the same order on \(r\) centers in each of \(k-1\) arms, and one leaf for each of the \(r-1\) internal gaps of each arm. Put all \(d_j=1\), take between-arm blocks zero, and let \(E\) be the class indicator matrix. Equations (1) then specify an actual signed commuting Pauli group for arbitrary \(r,k\); conjugating the resource axes back to \(XY\) realizes the desired static Clifford instance. Taking \(r=2^k\) gives \(k=\Theta(\log m)\). The chart has a growing complete bipartite subgraph between a suffix of the centers and leaves with earlier thresholds, so bounded graph treewidth of the chart is not the reason for tractability.

## 3. Deterministic transfer for the normalized vector

First remove every leaf whose adjacency to the current center set is constant. Delete one common extreme center, then again remove every newly constant leaf, and continue until at most three centers remain. In each arm order the remaining centers form one contiguous interval. Every already processed leaf is constant on all remaining centers. Moreover within an arm, all remaining leaves see exactly the same adjacency to each already processed center: before the next center removal their thresholds lie strictly inside the remaining interval; when an extreme is removed, all thresholds are on the same side of that vertex. This stays true while the newly constant leaves are being removed. Edges within a class and between arm classes are constant. Thus, at every prefix before the terminal block, any two unprocessed vertices of the same class have identical adjacency to the processed positions.

To compute (3), store two parity bits for each class. One records the selected processed parity for the final \(E x\). The other records the parity from processed vertices adjacent to any vertex of that future class, which is well-defined whenever the class is nonempty. At the next bit \(x_i\), multiply by
\[
                 \eta_{i,x_i}(-i)^{H_{ii}x_i}
                        (-1)^{\ell_i x_i+\mathrm{current\ crossing\ parity}\cdot x_i} .
\]
Update the syndrome parity of its own class, and the crossing parities of future classes by their adjacency to \(i\) times \(x_i\). Each intermediate table therefore has at most \(2^{2k}\) entries. At the terminal center block explicitly try at most eight assignments. Its internal edge phase and its interaction with the processed prefix are computed directly. Fold its individual edge phases into the unary weights of the remaining leaves, not into a single class-wide sign: those leaves may distinguish the last centers. After that the remaining edges are all constant on class pairs, so the same parity transfer on the remaining leaves applies. Sum into the \(2^k\) output amplitudes and sum the at most eight contributions.

For inputs from a fixed algebraic gate/angle alphabet, the exact sums use a fixed number field (also containing the constant local Cliffords). Product length is \(m\) and at most \(2^m\) terms are added, so the integer coefficient bit lengths are polynomial in the input size. For arbitrary efficiently approximable local pairs, rounding to \(O(m+\log(m/\epsilon))\) bits suffices for normalized error at most \(\epsilon\): before dividing out the record amplitude the process is a projection of norm one, and the division costs at most \(2^{m/2}\), while product-input perturbations telescope. The table and bit costs are therefore polynomial for \(k=O(\log m)\), including conversion to the desired retained-wire Clifford basis and bounded-observable estimates. The record-probability scale is not silently dropped: it is the exact factor cancelled between the basis amplitudes and the success normalization in §1.

## 4. Precedents and limits

The [binary quadratic-form description of stabilizer maps](https://arxiv.org/abs/quant-ph/0304125) and [simulation from bounded entanglement width](https://arxiv.org/abs/quant-ph/0608060) are standard; the latter does not derive a width bound from uniformity in this star family. [Albert, Atkinson and Vatter](https://doi.org/10.1112/blms/bdr022) study the stated four-pattern permutation class. [Mhalla et al.](https://arxiv.org/abs/1006.2616) distinguish equiprobability from a gflow. Our peeling algorithm is in the Pauli-axis chart (1) and is not an ordinary gflow of an arbitrary measurement geometry. Nothing here assumes a gflow, or asserts exact class recognition on arbitrary uniform graphs. In particular, each arm must have strict center neighborhoods; without this, some of the odd boundaries in (4) need not be available. The independence of the class syndrome columns and the constant leaf blocks are also part of the theorem.

This gives positive conditional-state simulation with a growing number of retained qubits under an exact structural promise. It supplies neither a compiler of arbitrary constant-gap BQP circuits into this family nor a BQP separation. Run \(\texttt{python3 verify_factor_threshold_star_record.py}\) for exact binary and Gaussian-integer checks.
