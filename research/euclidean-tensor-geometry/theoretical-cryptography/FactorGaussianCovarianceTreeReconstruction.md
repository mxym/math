# Exact tree tensors from fermionic covariance and reduced-entry queries

This note gives an exact bit-complexity reconstruction in an ordinary qubit tensor basis. It uses density-matrix entries as Gram data, rather than dividing by possibly tiny nonzero Schmidt singular values numerically or computing algebraic Schmidt-vector coordinates. For a pure fermionic Gaussian state these entries can be queried from its covariance, including for noncontiguous sets of modes. The noncontiguous Jordan–Wigner sign affects the bond bounds and cannot be omitted.

## 1. A pure-state reconstruction lemma

Let a nonzero pure state \(\psi(x_1,\ldots,x_n)\) on \(n\) qubits be given indirectly. On a supplied rooted tree with one qubit per leaf and maximum child count \(c\), suppose we can query any computational-basis entry of the normalized reduced density matrix \(\rho_A\) at a subtree leaf set \(A\) (including the root). Suppose these values belong to a fixed exactly represented number field, can be produced with polynomial bit bounds, and are accessible in polynomial time. Let \(R\) bound the Schmidt ranks of \(\psi\) across the given cuts.

**Gram reconstruction lemma.** A deterministic procedure of time polynomial in the input size and \(R\), for fixed \(c\), constructs explicit tree tensors for \(\psi\) up to a nonzero common scalar. The bond on a cut can be exactly its Schmidt rank. No amplitude oracle, Schmidt square roots or supplied pivot indices are required.

For a subtree let \(r_x\) denote the row of the flattening with inside string \(x\) and coordinates indexed by outside strings. Its Gram entries, up to the globally common normalization, are \(\rho_A(x,y)=\langle r_y,r_x\rangle/\|\psi\|^2\). At a leaf the two local strings are the candidates; select a linearly independent row basis with exact Gram elimination. At an internal node the candidates are all tuples of selected child strings. They span all rows: any child's row relation holds as a vector over all its complement coordinates, hence holds after fixing all other child strings. Apply these relations for one child at a time to reduce an arbitrary parent row to the candidate span. Thus there are at most \(R^c\) candidates at a node, and exact Gram solves both select a row basis and give the coefficients expressing each candidate in the selected basis.

Use these coefficients as the node tensor, with a parent row index and the selected child row indices. At leaves also include the actual local bit. Contracting the tensors now performs those same successive row expansions. The root row space is one-dimensional; set its surviving reference scalar to \(1\). This yields exactly \(\psi/\psi(x_*)\) for a selected nonzero root string \(x_*\); the phase of \(\psi(x_*)\) is immaterial. A bound on the oracle bit size gives polynomial bit size for every coefficient by determinant bounds on the Gram solves over the fixed field. There is no accumulation of numerical errors along the tree. If desired the procedure checks a promised maximum rank by aborting when the exact row-basis size first exceeds it.

## 2. A covariance oracle for physical qubit matrix units

Use the usual physical order of \(n\) fermionic modes under the Jordan–Wigner representation. Let \(c_0,\ldots,c_{2n-1}\) be their physical Majoranas. The pure Gaussian state is given by the real antisymmetric covariance
\(\Gamma_{jk}=\tfrac{i}{2}\langle[c_j,c_k]\rangle\), with entries in a fixed exactly represented real subfield and hence with contractions in its extension by \(i\). A rational covariance is sufficient. The two-point function is
\[
                  \langle c_jc_k\rangle=\delta_{jk}-i\Gamma_{jk}.
\]
Wick's rule gives the expectation of an **ordered** product of an even number of linear Majorana forms as a Pfaffian: the upper triangle is the ordered pair expectation, and the lower triangle its negative. It gives zero for an odd product. Multilinearity extends the Majorana rule to arbitrary linear forms, including repeated factors. This is not the skew part of the two-point function when two forms overlap; the anticommutator's diagonal term is needed.

To query \(\rho_A(x,y)\) we need the expectation of the physical operator
\(\bigotimes_{j\in A}|y_j\rangle\langle x_j|\), identity elsewhere. At mode \(j\) put
\(a_j=(c_{2j}+i c_{2j+1})/2\), with its conjugate \(a_j^\dagger\). The diagonal units are \(a_j a_j^\dagger\) and \(a_j^\dagger a_j\). The off-diagonal physical units are \(a_j\) or \(a_j^\dagger\) times the Jordan–Wigner prefix \(\prod_{\ell<j} Z_\ell\). In this convention \(Z_\ell=-i c_{2\ell}c_{2\ell+1}\). Therefore each whole matrix unit in the computational product basis is a known scalar times one ordered product of \(O(n^2)\) linear Majorana factors. Expanding exponentially many Pauli monomials is not required. The corresponding Pfaffian is computed by exact elimination in polynomial bit time. This proof uses physical matrix units, so it works for **any** \(A\), independent of contiguity. It does not claim the same single-product formula for arbitrary per-qubit projectors in a rotated product basis.

Combining §1 and §2 already gives exact physical qubit tree tensors whenever the actual tree Schmidt ranks are polynomial. No covariance eigenvectors or nonzero-vacuum convention are needed, including for odd parity or singular reduced covariances. A pure covariance can also be computed exactly from an explicitly given standard-form fermionic Gaussian circuit whenever its Majorana rotations and initial covariance are supplied over a fixed field; propagate the covariance with those ordinary linear matrices.

## 3. From covariance rank to a physical tree bond

Here is a sufficient cut bound using only the covariance; it also explains a necessary distinction between mode and qubit bipartitions. Let \(\Gamma_{A,A^c}\) denote the crossing block on the paired Majorana indices, and set
\[
     r_A=\tfrac12\operatorname{rank}_{\mathbb R}\Gamma_{A,A^c}.
\]
In fermionic order with all of \(A\) first, the Schmidt rank is \(2^{r_A}\). One proof is to write \(\Gamma=\begin{pmatrix}M&C\\-C^{\mathsf T}&N\end{pmatrix}\). Purity gives \(\Gamma^2=-I\), so \(I+M^2=CC^{\mathsf T}\). The reduced Gaussian state on the first subsystem has covariance \(M\). Bring \(M\) to its real skew normal form; each mode has the two occupation probabilities \((1\pm\lambda_j)/2\), with \(|\lambda_j|\le1\), and these modes are independent by the Gaussian moment rule. Exactly \(\tfrac12\operatorname{rank}(I+M^2)=r_A\) modes are mixed, giving the asserted rank.

The fermionic reordering that groups \(A\) multiplies the original computational amplitudes by
\[
    (-1)^{\sum_{i\in A,\ j\in A^c,\ j<i} x_i x_j}.
\]
For a single interval \(A\), this is the product of the parity of \(A\) with the parity of the complement to its left. Since the pure Gaussian state has a fixed total parity, on its support the sign depends only on the outside string. Thus it is a local column phase and the physical qubit Schmidt rank for a single interval is exactly \(2^{r_A}\).

More generally if \(A\) is a union of \(u_A\) consecutive runs, the binary coefficient matrix of the reordering sign has rank at most \(u_A\): sites in one run have the same complement prefix. The matrix of signs across the two strings has ordinary rank at most \(2^{u_A}\), by grouping identical row characters. Taking an entrywise product with this sign matrix increases rank by at most that factor, since a rank decomposition of the sign matrix writes the result as a sum of diagonal row and column rescalings. Thus the physical bond is bounded by \(2^{r_A+u_A}\), and the \(u_A\) loss is zero in the single-interval case. Everything in these sufficient rank tests is known by exact covariance linear algebra over the input field. The reconstruction can instead use the actual ranks when the sufficient bound is loose.

For a concrete warning, use four modes and \(A=\{1,3\}\), \(A^c=\{2,4\}\). The normalized even Gaussian state formed from the product of the two pair-creation factors on these mode pairs has physical amplitude \(1/2\) at \(0000\), at the occupation of either pair alone, and \(-1/2\) at full occupation. The minus sign is from putting \(a_1^\dagger a_3^\dagger a_2^\dagger a_4^\dagger\) in physical order. The crossing covariance is zero; the physical qubit flattening on the two even strings per side is proportional to \(\begin{pmatrix}1&1\\1&-1\end{pmatrix}\), so its rank is two, not one.

## 4. Application to many Pauli checks

The [laminar stabilizer completion and readout scheme](FactorLaminarStabilizerCompletion.md) now applies with **only covariance supplied** as state input: after reconstruction, a commuting Pauli syndrome with small restricted symplectic cut ranks is measured through its graph tree tensor and the [positive-tree affine pruning](FactorPositiveTreeAffineReadout.md). With fixed tree arity and number field, polynomial time for inverse-polynomial additive precision follows when both the state bond bound and the Pauli cut rank exponent are \(O(\log n)\) (for interval-only trees the state exponent is just \(r_A\)). There may be linearly many measured generators and no rank bound on the surviving classical parity labels. Unlike estimating one Pauli expectation, the task concerns joint syndrome outcomes and simultaneous lower estimates for the full implicit syndrome distribution. It is not an algorithm for unrestricted Gaussian/Clifford circuits, arbitrary rank-mixing trees, or general \(P\) versus \(BQP\).

The standard-library finite replay checks Wick queries against independent dense rational Gaussian states generated by Majorana plane rotations, then reconstructs exact trees with noncontiguous cuts from those queries. It verifies 1848 Gram reconstruction clauses and 180 full amplitudes in 12 examples, and separately checks the zero crossing covariance with a nontrivial qubit cut in the four-mode example.

### Related work

- [Bravyi, Lagrangian representation for fermionic linear optics](https://arxiv.org/abs/quant-ph/0404180), gives the Gaussian covariance and Wick machinery. [Surace and Tagliacozzo, Fermionic Gaussian states: an introduction to numerical approaches](https://arxiv.org/abs/2111.08343) cover related normal forms and tensor-state methods.
- [Oseledets–Tyrtyshnikov, TT-cross approximation for multidimensional arrays](https://www.sciencedirect.com/science/article/pii/S0024379509003747), give tensor-train interpolation. The present exact tree construction uses *reduced matrix-element queries*, ensuring that selected child row spans suffice without entrywise full-tensor pivot searches.
- [Liu–Wu–Tu–Xiang, Efficient conversion from fermionic Gaussian states to matrix product states](https://arxiv.org/abs/2408.01155), already convert covariance to MPS via Schmidt-mode constructions. Covariance-to-MPS is therefore not claimed new. The specific differences here are a fixed-field exact Gram algorithm, arbitrary supplied qubit trees (with explicit sorting-sign allowance when using fermionic ranks), and its use for high-rank joint Pauli syndromes. [Extending Simulability of Cliffords and Matchgates](https://arxiv.org/abs/2410.10068) gives single-Pauli expectations in a broader circuit setting, a different output task.
