# A two-part stabilizer frontier for exact Pauli propagation

Consider a word of Pauli rotations with an input stabilizer state and one final Pauli \(Q\). List the axes in **backward propagation order** as \(p_1,\ldots,p_T\), using unsigned binary symplectic labels in \(V=\mathbb F_2^{2n}\); retain the signed stabilizer tableau and the signed Pauli products separately. Let \(S\subseteq V\) be the binary label space of the input stabilizer and let \(\omega\) be the usual anticommutation form. At a cut after \(j\) rotations define the past and future spans
\[
                    A_j=\operatorname{span}(p_1,\ldots,p_j),
        \qquad      B_j=\operatorname{span}(p_{j+1},\ldots,p_T).
\]
Write \(\pi:V\to V/S\) for the syndrome quotient map. Define two cut ranks
\[
r_j=\dim\big(\pi(A_j)\cap\pi(B_j)\big),\qquad
c_j=\operatorname{rank}\big(\omega:(A_j\cap S)\times B_j\to\mathbb F_2\big).
\]

**Theorem.** One Pauli expectation can be evaluated deterministically and exactly in
\[
                       2^{\max_j(r_j+c_j)}\operatorname{poly}(n,T)
\]
time over a fixed number field, with polynomial overhead in the input gate bit lengths. With efficiently computable angles one can instead obtain any inverse-polynomial additive accuracy within this bound. In particular, a logarithmic combined frontier gives a deterministic polynomial-time decision. Neither small input-syndrome cut rank alone nor small anticommutation cut rank alone suffices as a general exact-evaluation criterion: precise counting examples for both are given below.

This is a criterion for the listed order and the specified input stabilizer, not for an optimal reordering or for arbitrary inputs. It is not a separation of the unrestricted decision classes.

## 1. Prune impossible syndromes and collapse the irrelevant stabilizers

Let \(q\) denote the binary label of \(Q\). At checkpoint \(j\), every Pauli path label is in the affine space \(q+A_j\): the sine branch adds \(p_i\), while the unchanged/cosine branch does not. When a label \(v\notin S+B_j\), every later path remains outside \(S\) at the end. Its Pauli expectation on the input stabilizer is zero. Such a label can be discarded before exploring any of its continuations.

A different simplification combines labels. Put
\[
                K_j=(A_j\cap S)\cap B_j^\perp .
\]
For \(s\in K_j\), let \(D_s\) be the signed input stabilizer element of label \(s\); then \(D_s|\psi\rangle=|\psi\rangle\). It commutes with **each** future rotation since its label lies in \(B_j^\perp\). If two viable labels differ by \(s\), their operators have the form
\[
                 P(v)=\mu\, P(v+s)D_s,\qquad
                 \mu\in\{1,-1,i,-i\},
\]
with \(\mu\) computed by exact Pauli multiplication including the signed tableau. Their contribution to the final expectation is therefore interchangeable after putting \(\mu\) into the coefficient. For viable \(v\), the multiplier commutes with \(P(v)\) since \(v\in S+B_j\) and \(s\in S\cap B_j^\perp\); the phase here then reduces to a real sign. An unsigned representative without that sign would in general be wrong. This equivalence concerns future readout, not equality as operators.

The exact algorithm propagates a coefficient dictionary. At each gate expand each retained representative into the standard one or two Pauli terms from conjugation. Test feasibility in \(S+B_j\), then reduce the labels modulo \(K_j\) with a fixed binary row echelon form, multiplying coefficients by the phase above and summing matching representatives. Using elements of \(K_j\subseteq A_j\) keeps every representative inside \(q+A_j\). Correctness follows inductively from linearity, the exact pruning implication and the future commutation of \(D_s\). At the last checkpoint any valid representative evaluates by the signed stabilizer tableau, and the sum is the exact expectation. All relevant subspaces, cuts and ranks are explicit binary linear algebra.

If the viable affine space is nonempty, its direction is
\[
                         A_j\cap(S+B_j).
\]
Its image under \(\pi\) is exactly \(\pi(A_j)\cap\pi(B_j)\), with kernel \(A_j\cap S\). The kernel of the pairing map from \(A_j\cap S\) to \(B_j^*\) is \(K_j\). Subtracting dimensions shows that the number of viable equivalence classes is exactly \(2^{r_j+c_j}\) before any accidental zeros. If the viable set is empty the output is zero. Each representative contributes at most two gate terms, giving the claimed time bound. Coefficients are sums of at most exponentially many products of \(O(T)\) gate factors and unit phases, so each exact fixed-field coordinate has polynomial bit length. If rounding trigonometric factors, a direct absolute path-by-path error bound uses at most \(2^T\) paths, hence \(O(T+\log(1/\varepsilon))\) additional scalar precision bits suffice before the same exact dyadic computation.

## 2. Both pieces of the frontier matter at counting precision

**A constant commutation side.** Take the fixed-angle clause blocks of [the anticommutation treewidth obstruction](FactorAnticommutationTreewidth.md). Use its all-zero form, with a common \(X\)-only axis on the shared central bits. Each block independently converts its clause to a local \(Z\) expectation on its leaf (after its final local Hadamard), equal to one when satisfied and zero when unsatisfied. Instead of the binary cap, let block \(i\) use one CNOT from its leaf into a live parity bit \(b_i\). Transfer that bit to a fresh zero \(b_{i+1}\) using two CNOTs, one in each direction in the correct order, and proceed to the next clause. Read the last live \(Z\). At any fixed central assignment the resulting output expectation is the product of the local factors, so after tracing the center it is exactly \(\#F/2^c\).

Each block has a constant number of actual rotations. Outside the central bits only one live parity bit crosses between neighboring blocks; sharing central bits creates no anticommutations. Thus the augmented anticommutation graph in the listed order has a constant bound on the number of edges crossing each chronological cut, and the root can again have degree two by the two-CNOT final transfer. One can apply the earlier flag degree reduction, assigning each new pulse to its split occurrence's block. No edges can jump across nonneighboring original blocks and each block remains of constant size. The graph can thus simultaneously be subcubic and have constant chronological cutwidth and constant pathwidth. The rank of the past/future pairing on the entire two spans is at most the number of crossing edges (use their occurrence matrix); restricting its first argument to \(A_j\cap S\) cannot increase it. Therefore \(c_j=O(1)\) for all \(j\), yet exact or exponentially accurate evaluation is \(\#\mathrm P\)-hard. This case uses the Clifford+\(T\) angle alphabet.

**A zero syndrome side.** There is also a simple exact counting instance where every \(r_j=0\), using a different fixed alphabet of angles including \(\pi/32\). Run one \(Y\)-axis \(\pi/4\) pulse per central or clause-output bit, to prepare plus states from the all-zero input. Then perform only \(Z\)-type rotations. For clause \(i\), let \(F_i\) be the diagonal projector on the unsatisfied central assignments for that clause. Apply
\[
                     \exp\big(-i(\pi/4)Z_{t_i} F_i\big)
\]
to its plus leaf \(t_i\). This is a product of at most eight commuting Pauli rotations: write \(F_i\) as the product of its three literal-unsatisfied factors \((I\pm Z)/2\). Conditioned on the central assignment, the \(X_{t_i}\) expectation is \(\cos((\pi/2) F_i)\), exactly one on satisfying assignments and zero on unsatisfying ones. Read the product of all \(X_{t_i}\)'s, again recovering \(\#F/2^c\). Relative to the all-zero input, each prep rotation's nonzero syndrome is one distinct coordinate, appearing just once; all later phase rotations lie in \(S\) and have zero syndrome. No cut can have a nonzero syndrome in both spans. If a singleton Pauli readout is desired, conjugate the whole word by the CNOT star that maps the product of leaf \(X\)'s to a single \(X\). The conjugating Clifford preserves the all-zero state and its stabilizer, hence both cut-rank definitions are preserved; some Pauli weights can increase. The fixed-alphabet, bounded-weight version as written uses the explicitly given Pauli product readout.

Both hardness examples concern **exact** or sufficiently high precision; neither asserts a constant-gap class separation. In the second example the commuting \(Z\) part needs angles finer than \(\pi/8\), so it does not contradict the exact commuting-Clifford+\(T\) criterion.

## Prior work and comparison

[Standard Pauli propagation](https://www.nature.com/articles/s41534-024-00955-1) gives the sine/cosine transitions. [Pashayan et al.](https://arxiv.org/abs/2101.12223) exploit rank compression and stabilizer constraints in exact Born-probability calculation. The interface here is a per-cut future-equivalence quotient for one observable: prune on completion of the stabilizer syndrome, and merge equal-syndrome differences only when they also commute with the remaining word. The second test is different from treating the stabilizer phase as a fixed scalar regardless of future gates. [The augmented-degree boundary](FactorAnticommutationDegree.md) and [the active symplectic-rank simulation](FactorSymplecticCore.md) are distinct sufficient criteria.

[Exact regressions](verify_factor_stabilizer_frontier.py) compare quotient propagation including phases against uncompressed propagation, verify dimension counts and test the two different counting constructions.
